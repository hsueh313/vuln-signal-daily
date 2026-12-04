#!/usr/bin/env python3
"""
epss_delta.py - 每日 EPSS 漲幅偵測（找出正在被武器化的 CVE）

每天跑一次：
  python3 epss_delta.py --db epss.db --out reports/

做的事：
  1. 下載當日與往前 7 天的 EPSS 全量 CSV（本機已有就不重抓）
  2. 下載 CISA KEV（官網失敗改用 GitHub 鏡像）
  3. 偵測模型換版 / 整批重算，必要時把比較基準移到重算當天
  4. 計算 1 日 / 7 日漲幅，偵測新 CVE 高分，對照 KEV
  5. 輸出 reports/YYYY/MM/ 每日報告（md/csv/json）與 reports/latest.*

只用 Python 標準函式庫。EPSS 約每天 13:30 UTC（台灣 21:30）發布，
建議 cron 排在台灣時間 22:30 之後。
"""
import argparse
import csv
import datetime as dt
import gzip
import io
import json
import os
import sqlite3
import sys
import urllib.error
import urllib.request

EPSS_URL = os.environ.get(
    "EPSS_BASE_URL", "https://epss.empiricalsecurity.com"
) + "/epss_scores-{date}.csv.gz"
KEV_URLS = [u for u in [
    os.environ.get("KEV_URL"),
    "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json",
    "https://raw.githubusercontent.com/cisagov/kev-data/main/known_exploited_vulnerabilities.json",
] if u]
UA = {"User-Agent": "epss-delta/1.0 (SOC threat intel)"}
LOCAL_DIR = os.environ.get("EPSS_LOCAL_DIR")  # 離線測試：放 epss_scores-YYYY-MM-DD.csv(.gz)

# ---- 門檻（依實際誤報量調整）----
JUMP_1D = 0.20       # 單日漲幅
JUMP_7D = 0.30       # 7 日漲幅
NEW_CVE_MIN = 0.10   # 7 天前不存在的 CVE，首次分數就 >= 此值
FLOOR = 0.10         # 漲完後至少要到這個分數才算（排除 0.001 -> 0.05 這種）
RETENTION_DAYS = 10  # SQLite 只需涵蓋 7 日視窗；每天約 19 MB
REPORT_KEEP_DAYS = int(os.environ.get("REPORT_KEEP_DAYS", "0"))  # 歷史報告保留天數，0 = 全部保留
KEV_LAG_DAYS = 30   # 第 4 段只列近 N 天進 KEV 但 EPSS 仍低的
MIN_ROWS = 100_000   # EPSS 檔案筆數低於此值視為不完整，不寫入
MASS_SHIFT = 300     # 單日 |Δ|>=0.1 的 CVE 數超過此值 = 整批重算（平常日 < 20）


def http_get(url, timeout=120, tries=3):
    """暫時性錯誤（逾時、連線失敗、5xx）重試；403/404 直接拋出給呼叫端判斷。"""
    import time
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code < 500 or i == tries - 1:
                raise
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            if i == tries - 1:
                raise
        time.sleep(5 * (i + 1))


def init_db(con):
    con.executescript(
        """
        CREATE TABLE IF NOT EXISTS epss(
            d TEXT, cve TEXT, epss REAL, pct REAL,
            PRIMARY KEY(d, cve)) WITHOUT ROWID;
        CREATE TABLE IF NOT EXISTS meta(
            d TEXT PRIMARY KEY, model_version TEXT, rows INTEGER);
        """
    )


def have_day(con, d):
    return con.execute("SELECT 1 FROM meta WHERE d=?", (d,)).fetchone() is not None


def load_epss_day(con, d):
    """下載並存入某日 EPSS。回傳 True/False（該日檔案不存在時 False）。"""
    if have_day(con, d):
        return True
    if LOCAL_DIR:
        p = os.path.join(LOCAL_DIR, f"epss_scores-{d}.csv")
        if os.path.exists(p + ".gz"):
            text = gzip.decompress(open(p + ".gz", "rb").read()).decode("utf-8")
        elif os.path.exists(p):
            text = open(p, encoding="utf-8").read()
        else:
            return False
    else:
        try:
            raw = http_get(EPSS_URL.format(date=d))
        except urllib.error.HTTPError as e:
            if e.code in (403, 404):
                return False
            raise
        try:
            text = gzip.decompress(raw).decode("utf-8")
        except (OSError, EOFError, UnicodeDecodeError) as e:
            print(f"[!] EPSS {d} 檔案損毀：{e}", file=sys.stderr)
            return False
    f = io.StringIO(text)
    first = f.readline()
    model = ""
    # 例：#model_version:v2025.03.14,score_date:2025-12-01T12:55:00Z
    if first.startswith("#"):
        for part in first.lstrip("#").strip().split(","):
            k, _, v = part.partition(":")
            if k.strip() == "model_version":
                model = v.strip()
    else:
        f.seek(0)
    rows, bad = [], 0
    for r in csv.DictReader(f):
        try:
            e, p = float(r["epss"]), float(r["percentile"])
            if r["cve"].startswith("CVE-") and 0 <= e <= 1:
                rows.append((d, r["cve"], e, p))
            else:
                bad += 1
        except (KeyError, TypeError, ValueError):
            bad += 1
    if len(rows) < MIN_ROWS:  # 不完整的檔案不寫入，否則會被快取住、之後每天都比錯
        print(f"[!] EPSS {d} 只有 {len(rows)} 筆（壞列 {bad}），視為不完整，略過", file=sys.stderr)
        return False
    with con:
        con.executemany("INSERT OR REPLACE INTO epss VALUES (?,?,?,?)", rows)
        con.execute("INSERT OR REPLACE INTO meta VALUES (?,?,?)", (d, model, len(rows)))
    print(f"[+] EPSS {d}: {len(rows)} rows, model={model or '?'}", file=sys.stderr)
    return True


def resolve_latest(con, start):
    """從 start 往回找最近一個已發布的日子。"""
    for i in range(4):
        d = (start - dt.timedelta(days=i)).isoformat()
        if load_epss_day(con, d):
            return d
    sys.exit("[-] 近 4 天都抓不到 EPSS 檔案")


def nearest_day(con, target, max_back=3):
    """取得 target 那天（或往前最近幾天）的資料，用來當比較基準。"""
    for i in list(range(max_back + 1)) + [-1, -2]:  # 先往前找，找不到再往後 1~2 天
        d = (target - dt.timedelta(days=i)).isoformat()
        if load_epss_day(con, d):
            return d
    return None


def load_kev():
    """依序嘗試 CISA 官網、GitHub 鏡像。全部失敗也不中斷 EPSS 主流程。"""
    for url in KEV_URLS:
        try:
            data = json.loads(http_get(url, timeout=60))
            print(f"[+] KEV {data.get('catalogVersion')} 共 {len(data['vulnerabilities'])} 筆（{url}）",
                  file=sys.stderr)
            return {v["cveID"]: v for v in data.get("vulnerabilities", [])}
        except Exception as e:
            print(f"[!] KEV 下載失敗：{url}：{e}", file=sys.stderr)
    return {}


def model_of(con, d):
    r = con.execute("SELECT model_version FROM meta WHERE d=?", (d,)).fetchone()
    return r[0] if r else ""


def shift_count(con, a, b):
    """a -> b 之間 |Δ| >= 0.1 的 CVE 數。"""
    return con.execute("""SELECT COUNT(*) FROM epss x JOIN epss y ON y.cve=x.cve
        WHERE x.d=? AND y.d=? AND ABS(y.epss-x.epss) >= 0.1""", (a, b)).fetchone()[0]


def find_mass_shifts(con, start, end):
    """回傳 (start, end] 之間發生整批重算的日子。版本號不變也可能整批重算。"""
    a, b = dt.date.fromisoformat(start), dt.date.fromisoformat(end)
    while a <= b:  # 視窗內每一天都要載入，才不會把重算日算錯
        load_epss_day(con, a.isoformat())
        a += dt.timedelta(days=1)
    ds = [r[0] for r in con.execute(
        "SELECT d FROM meta WHERE d>=? AND d<=? ORDER BY d", (start, end))]
    out = []
    for a, b in zip(ds, ds[1:]):
        ma, mb = model_of(con, a), model_of(con, b)
        if ma and mb and ma != mb:
            out.append((b, f"模型版本 {ma} → {mb}"))
            continue
        n = shift_count(con, a, b)
        if n >= MASS_SHIFT:
            out.append((b, f"{n} 個 CVE 單日變動 ≥ 0.1（版本號未變）"))
    return out


def analyze(con, today, d1, d7):
    q = """
    SELECT t.cve, t.epss, t.pct,
           a.epss AS e1, b.epss AS e7, b.pct AS p7
    FROM epss t
    LEFT JOIN epss a ON a.d=? AND a.cve=t.cve
    LEFT JOIN epss b ON b.d=? AND b.cve=t.cve
    WHERE t.d=? AND t.epss >= ?
    """
    out = []
    for cve, e, p, e1, e7, p7 in con.execute(q, (d1, d7, today, min(FLOOR, NEW_CVE_MIN))):
        reasons = []
        delta1 = None if e1 is None else e - e1
        delta7 = None if e7 is None else e - e7
        if delta1 is not None and delta1 >= JUMP_1D and e >= FLOOR:
            reasons.append("jump_1d")
        if delta7 is not None and delta7 >= JUMP_7D and e >= FLOOR:
            reasons.append("jump_7d")
        if e7 is None and e >= NEW_CVE_MIN:
            reasons.append("new_cve_high")
        if reasons:
            out.append(dict(cve=cve, epss=e, pct=p, epss_1d=e1, epss_7d=e7,
                            pct_7d=p7, d1=delta1, d7=delta7, reasons=reasons))
    return out


def esc(s):
    """Markdown 表格內容跳脫，避免產品名稱裡的 | 或換行弄壞表格。"""
    return str(s).replace("|", "\\|").replace("\n", " ")


def fmt(x, nd=3):
    return "-" if x is None else f"{x:.{nd}f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default="epss.db")
    ap.add_argument("--out", default="reports")
    ap.add_argument("--date", help="YYYY-MM-DD（預設：今天 UTC，抓不到就往前找）")
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)
    con = sqlite3.connect(args.db)
    init_db(con)

    start = dt.date.fromisoformat(args.date) if args.date else dt.datetime.now(dt.timezone.utc).date()
    today = resolve_latest(con, start)
    t = dt.date.fromisoformat(today)
    d1 = nearest_day(con, t - dt.timedelta(days=1))
    d7 = nearest_day(con, t - dt.timedelta(days=7))
    kev = load_kev()

    # ---- 模型換版 / 整批重算偵測 ----
    warnings = []
    m_today = model_of(con, today)
    if args.date and today != args.date:
        warnings.append(f"指定日期 {args.date} 的 EPSS 尚未發布或下載失敗，改用 {today}。")
    elif not args.date and today != start.isoformat():
        warnings.append(f"今天（{start}）的 EPSS 尚未發布，報告日期為 {today}。")
    if not kev:
        warnings.append("KEV 下載失敗：本日所有 CVE 都會顯示為「未進 KEV」，第 3、4 段為空，請勿據此判斷。")
    shifts = find_mass_shifts(con, d7 or d1 or today, today)
    for sd, why in shifts:
        warnings.append(f"{sd} 整批重算：{why}。跨越這天的漲幅改以 {sd} 為基準。")
    # 有換版或整批重算：基準日往後推到最後一次重算當天
    rebase = shifts[-1][0] if shifts else None
    if rebase == today:
        d1 = None                      # 今天就是重算日，1 日漲幅不可信
        d7 = None
        warnings.append("今天本身是重算日，只輸出 KEV 相關清單；明天起恢復漲幅判斷。")
    elif rebase:
        if d1 and d1 < rebase:
            d1 = None
        if d7 and d7 < rebase:
            d7 = rebase

    hits = analyze(con, today, d1, d7) if (d1 or d7) else []
    if d7 is None:  # 沒有 7 日基準時，new_cve_high 會把所有 CVE 當新的，要排除
        hits = [h for h in hits if h["reasons"] != ["new_cve_high"]]

    for h in hits:
        k = kev.get(h["cve"])
        h["in_kev"] = bool(k)
        h["kev_added"] = k["dateAdded"] if k else ""
        h["ransomware"] = (k or {}).get("knownRansomwareCampaignUse", "") == "Known"
        h["product"] = f'{k["vendorProject"]} {k["product"]}' if k else ""
        # 排序：還沒進 KEV 的（預警空窗）優先，再看 7 日漲幅
        h["_rank"] = (h["in_kev"], -(h["d7"] if h["d7"] is not None else h["epss"]))
    hits.sort(key=lambda h: h["_rank"])

    # KEV 近 7 天新增
    kev_new = sorted(
        (v for v in kev.values()
         if (t - dt.timedelta(days=7)).isoformat() <= v.get("dateAdded", "") <= today),  # 補跑舊日期不含之後才加入的
        key=lambda v: v["dateAdded"], reverse=True)

    # ---- 輸出 ----
    md = [f"# EPSS 漲幅日報 {today}", "",
          f"- 比較基準：1 日 = {d1 or '無'}，7 日 = {d7 or '無'}",
          f"- 模型版本：{m_today or '?'}",
          f"- 門檻：1d ≥ {JUMP_1D}、7d ≥ {JUMP_7D}、新 CVE ≥ {NEW_CVE_MIN}，且分數 ≥ {FLOOR}", ""]
    for w in warnings:
        md.append(f"> ⚠ {w}")
    if warnings:
        md.append("")

    not_kev = [h for h in hits if not h["in_kev"]]
    in_kev = [h for h in hits if h["in_kev"]]

    def table(rows):
        lines = ["| CVE | EPSS | 1日前 | 7日前 | Δ7d | 百分位(7日前→今) | 觸發 | KEV/勒索 |",
                 "|---|---|---|---|---|---|---|---|"]
        for h in rows:
            kv = ("KEV " + h["kev_added"] + (" 🔒勒索" if h["ransomware"] else "")) if h["in_kev"] else ""
            lines.append(f'| [{h["cve"]}](https://nvd.nist.gov/vuln/detail/{h["cve"]}) '
                         f'| {fmt(h["epss"])} | {fmt(h["epss_1d"])} | {fmt(h["epss_7d"])} '
                         f'| {fmt(h["d7"])} | {fmt(h["pct_7d"],2)}→{fmt(h["pct"],2)} '
                         f'| {",".join(h["reasons"])} | {kv} |')
        return lines

    md += [f"## 1. 漲幅大、尚未進 KEV（預警空窗）：{len(not_kev)} 筆", ""]
    md += table(not_kev) if not_kev else ["（無）"]
    md += ["", f"## 2. 漲幅大、已在 KEV：{len(in_kev)} 筆", ""]
    md += table(in_kev) if in_kev else ["（無）"]
    md += ["", f"## 3. KEV 近 7 天新增：{len(kev_new)} 筆", "",
           "| CVE | 日期 | 產品 | 勒索 | 當日 EPSS |", "|---|---|---|---|---|"]
    for v in kev_new:
        r = con.execute("SELECT epss FROM epss WHERE d=? AND cve=?", (today, v["cveID"])).fetchone()
        md.append(f'| {v["cveID"]} | {v["dateAdded"]} | {esc(v["vendorProject"])} {esc(v["product"])} '
                  f'| {"🔒" if v.get("knownRansomwareCampaignUse")=="Known" else ""} | {fmt(r[0] if r else None)} |')

    # EPSS 與 KEV 不一致：KEV 確認在野利用，但 EPSS 還很低（模型落後的盲區）
    lag = []
    for cid, v in kev.items():
        r = con.execute("SELECT epss FROM epss WHERE d=? AND cve=?", (today, cid)).fetchone()
        if r and r[0] < 0.1 and (t - dt.timedelta(days=KEV_LAG_DAYS)).isoformat() <= v.get("dateAdded", "") <= today:
            lag.append((v["dateAdded"], cid, f'{v["vendorProject"]} {v["product"]}', r[0]))
    lag.sort(reverse=True)
    md += ["", f"## 4. KEV 近 {KEV_LAG_DAYS} 天新增但 EPSS < 0.1（EPSS 落後，勿依 EPSS 降級）：{len(lag)} 筆", "",
           "| CVE | KEV 日期 | 產品 | EPSS |", "|---|---|---|---|"]
    md += [f"| {c} | {d} | {esc(p)} | {e:.3f} |" for d, c, p, e in lag[:50]]
    if len(lag) > 50:
        md.append(f"| … | | 另有 {len(lag) - 50} 筆，見 JSON | |")

    hist_dir = os.path.join(args.out, today[:4], today[5:7])   # reports/YYYY/MM/
    os.makedirs(hist_dir, exist_ok=True)
    md_path = os.path.join(hist_dir, f"epss_delta_{today}.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")

    csv_path = os.path.join(hist_dir, f"epss_delta_{today}.csv")
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["cve", "epss", "epss_1d", "epss_7d", "delta_1d", "delta_7d",
                    "pct", "pct_7d", "reasons", "in_kev", "kev_added", "ransomware", "kev_product"])
        for h in hits:
            w.writerow([h["cve"], h["epss"], h["epss_1d"], h["epss_7d"], h["d1"], h["d7"],
                        h["pct"], h["pct_7d"], "|".join(h["reasons"]), h["in_kev"],
                        h["kev_added"], h["ransomware"], h["product"]])

    # ---- 固定檔名 + JSON，方便其他人直接抓 ----
    import shutil
    latest_json = os.path.join(args.out, "latest.json")
    try:
        prev = json.load(open(latest_json, encoding="utf-8")).get("date", "")
    except (OSError, ValueError):
        prev = ""
    update_latest = today >= prev  # 補跑舊日期時不覆蓋 latest.*
    if update_latest:
        shutil.copyfile(md_path, os.path.join(args.out, "latest.md"))
        shutil.copyfile(csv_path, os.path.join(args.out, "latest.csv"))
    else:
        print(f"[i] {today} 早於目前 latest（{prev}），latest.* 不更新", file=sys.stderr)
    def clean(h):
        return {k: v for k, v in h.items() if not k.startswith("_")}
    payload = {
        "date": today,
        "baseline_1d": d1, "baseline_7d": d7,
        "model_version": m_today,
        "warnings": warnings,
        "kev_ok": bool(kev),
        "kev_count": len(kev),
        "thresholds": {"jump_1d": JUMP_1D, "jump_7d": JUMP_7D,
                       "new_cve_min": NEW_CVE_MIN, "floor": FLOOR},
        "epss_jump_not_in_kev": [clean(h) for h in not_kev],
        "epss_jump_in_kev": [clean(h) for h in in_kev],
        "kev_new_7d": [{"cve": v["cveID"], "dateAdded": v["dateAdded"],
                        "product": f'{v["vendorProject"]} {v["product"]}',
                        "ransomware": v.get("knownRansomwareCampaignUse") == "Known"} for v in kev_new],
        "kev_low_epss": [{"cve": c, "dateAdded": d, "product": p, "epss": e} for d, c, p, e in lag],
    }
    for p in [os.path.join(hist_dir, f"epss_delta_{today}.json")] + ([latest_json] if update_latest else []):
        with open(p, "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)

    # ---- 歷史報告清理（REPORT_KEEP_DAYS > 0 才會刪）----
    if REPORT_KEEP_DAYS > 0:
        cut = (t - dt.timedelta(days=REPORT_KEEP_DAYS)).isoformat()
        removed = 0
        for root, _, files in os.walk(args.out):
            for fn in files:
                if fn.startswith("epss_delta_") and fn[11:21] < cut:
                    os.remove(os.path.join(root, fn)); removed += 1
            if root != args.out and not os.listdir(root):
                os.rmdir(root)
        for root, dirs, _ in os.walk(args.out, topdown=False):  # 清掉空的年月資料夾
            for d in dirs:
                p = os.path.join(root, d)
                if not os.listdir(p):
                    os.rmdir(p)
        if removed:
            print(f"[+] 刪除 {removed} 個超過 {REPORT_KEEP_DAYS} 天的歷史報告", file=sys.stderr)

    # ---- 保留期清理 ----
    cutoff = (t - dt.timedelta(days=RETENTION_DAYS)).isoformat()
    with con:
        con.execute("DELETE FROM epss WHERE d < ?", (cutoff,))
        con.execute("DELETE FROM meta WHERE d < ?", (cutoff,))
    con.execute("VACUUM")

    print(f"[+] {len(not_kev)} 筆未進 KEV、{len(in_kev)} 筆已在 KEV、KEV 7 日新增 {len(kev_new)} 筆")
    print(f"[+] {md_path}\n[+] {csv_path}")


if __name__ == "__main__":
    main()
