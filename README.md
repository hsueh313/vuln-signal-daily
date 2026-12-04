# vuln-signal-daily

每日比對 EPSS 分數漲幅並對照 CISA KEV，找出正在被利用或即將被利用的 CVE。

- **EPSS**：每日全量 CSV（`epss.empiricalsecurity.com/epss_scores-YYYY-MM-DD.csv.gz`）
- **KEV**：CISA 官網，失敗時改用 GitHub 鏡像 `cisagov/kev-data`
- 原始 CSV 不存入 repo，每次執行自動下載最近 7 天
- GitHub Actions 每日執行，結果 commit 至 `reports/`

## 取得結果

| 檔案 | 內容 |
|---|---|
| `reports/latest.md` | 最新一天的報告（給人看） |
| `reports/latest.csv` | 最新一天的 EPSS 漲幅清單（可匯入試算表 / SIEM） |
| `reports/latest.json` | 最新一天的完整結果（給程式讀） |
| `reports/YYYY/MM/epss_delta_YYYY-MM-DD.{md,csv,json}` | 歷史每日報告 |

```bash
curl -sL https://raw.githubusercontent.com/hsueh313/vuln-signal-daily/main/reports/latest.json | jq '.kev_new_7d'
```

## 報告內容

| 段落 | 說明 |
|---|---|
| 1. EPSS 漲幅大、尚未進 KEV | EPSS 先升溫、CISA 尚未確認，預警價值最高 |
| 2. EPSS 漲幅大、已在 KEV | 已確認在野利用，且攻擊熱度持續上升 |
| 3. KEV 近 7 天新增 | 不論 EPSS 分數，皆應優先處理 |
| 4. KEV 近 30 天新增但 EPSS < 0.1 | EPSS 尚未反映的已知利用，勿因 EPSS 低而降級 |

### 觸發條件（第 1、2 段）

只看當日 EPSS ≥ 0.1 的 CVE，符合任一即列入：

- `jump_1d`：比前一日漲 ≥ 0.2
- `jump_7d`：比 7 日基準漲 ≥ 0.3
- `new_cve_high`：7 日基準時尚不存在，首次出現即 ≥ 0.1

### 整批重算偵測

EPSS 有時會整批重算分數（模型換版，或版本號不變但資料批次更新），當天數千個 CVE 同時大幅變動。程式偵測到以下任一情況即判定為重算日：

- 檔頭 `model_version` 改變
- 單日有 ≥ 300 個 CVE 分數變動 ≥ 0.1（平常日約 1–20 個）

重算日之後的漲幅改以重算當天為基準；重算日當天只輸出第 3、4 段。報告開頭的 ⚠ 警告會註明。

## JSON 欄位

| 欄位 | 說明 |
|---|---|
| `date` | 報告日期（EPSS 資料日期） |
| `baseline_1d` / `baseline_7d` | 實際使用的比較基準日；重算後可能與「前 1 / 7 天」不同 |
| `warnings` | 警告訊息（重算、KEV 下載失敗、EPSS 未發布等） |
| `kev_ok` | KEV 是否下載成功；**為 `false` 時 KEV 相關判斷皆不可信** |
| `epss_jump_not_in_kev` / `epss_jump_in_kev` | 第 1、2 段 |
| `kev_new_7d` | 第 3 段 |
| `kev_low_epss` | 第 4 段 |

## 本機執行

只需 Python 3.9+，無外部套件。

```bash
python3 epss_delta.py --db epss.db --out reports                    # 最新一天
python3 epss_delta.py --db epss.db --out reports --date 2026-12-03  # 指定日期
EPSS_LOCAL_DIR=./data python3 epss_delta.py --db epss.db --out reports  # 讀本機 CSV
```

`EPSS_LOCAL_DIR` 內的檔名須為 `epss_scores-YYYY-MM-DD.csv` 或 `.csv.gz`。

## 設定

門檻在 `epss_delta.py` 開頭：

| 參數 | 預設 | 說明 |
|---|---|---|
| `JUMP_1D` | 0.20 | 單日漲幅門檻 |
| `JUMP_7D` | 0.30 | 7 日漲幅門檻 |
| `NEW_CVE_MIN` | 0.10 | 新 CVE 首次分數門檻 |
| `FLOOR` | 0.10 | 當日分數下限 |
| `MASS_SHIFT` | 300 | 整批重算判定門檻 |
| `KEV_LAG_DAYS` | 30 | 第 4 段回溯天數 |

環境變數：

| 變數 | 說明 |
|---|---|
| `REPORT_KEEP_DAYS` | 歷史報告保留天數，`0`（預設）= 全部保留；在 workflow 中設定 |
| `EPSS_LOCAL_DIR` | 讀本機 CSV，不下載 |
| `KEV_URL` | 指定 KEV 來源（優先於預設來源） |

## 限制

- EPSS 是機率模型，可能落後實際利用數週至數月；KEV 應作為主要依據
- 重算日當天真正升溫的 CVE 會一併被排除，由第 3、4 段 KEV 清單補足
- 門檻依 2026 年 11–12 月資料訂定，可依誤報量調整
