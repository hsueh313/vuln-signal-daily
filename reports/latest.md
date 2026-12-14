# EPSS 漲幅日報 2026-12-13

- 比較基準：1 日 = 2026-12-12，7 日 = 2026-12-11
- 模型版本：v2026.06.15
- 門檻：1d ≥ 0.2、7d ≥ 0.3、新 CVE ≥ 0.1，且分數 ≥ 0.1

> ⚠ 今天（2026-12-14）的 EPSS 尚未發布，報告日期為 2026-12-13。
> ⚠ 2026-12-11 整批重算：397 個 CVE 單日變動 ≥ 0.1（版本號未變）。跨越這天的漲幅改以 2026-12-11 為基準。

## 1. 漲幅大、尚未進 KEV（預警空窗）：1 筆

| CVE | EPSS | 1日前 | 7日前 | Δ7d | 百分位(7日前→今) | 觸發 | KEV/勒索 |
|---|---|---|---|---|---|---|---|
| [CVE-2026-145705](https://nvd.nist.gov/vuln/detail/CVE-2026-145705) | 0.740 | 0.129 | 0.129 | 0.611 | 0.97→1.00 | jump_1d,jump_7d |  |

## 2. 漲幅大、已在 KEV：2 筆

| CVE | EPSS | 1日前 | 7日前 | Δ7d | 百分位(7日前→今) | 觸發 | KEV/勒索 |
|---|---|---|---|---|---|---|---|
| [CVE-2026-105519](https://nvd.nist.gov/vuln/detail/CVE-2026-105519) | 0.555 | 0.555 | 0.095 | 0.460 | 0.96→0.99 | jump_7d | KEV 2026-12-10 |
| [CVE-2023-28434](https://nvd.nist.gov/vuln/detail/CVE-2023-28434) | 0.327 | 0.065 | 0.065 | 0.261 | 0.94→0.98 | jump_1d | KEV 2023-09-19 |

## 3. KEV 近 7 天新增：12 筆

| CVE | 日期 | 產品 | 勒索 | 當日 EPSS |
|---|---|---|---|---|
| CVE-2026-140097 | 2026-12-11 | Vite Vite |  | 0.043 |
| CVE-2026-136858 | 2026-12-10 | JetBrains TeamCity |  | 0.108 |
| CVE-2026-147577 | 2026-12-10 | Fortinet FortiAnalyzer and FortiManager |  | 0.040 |
| CVE-2026-0342 | 2026-12-10 | Palo Alto Networks PAN-OS |  | 0.016 |
| CVE-2026-105519 | 2026-12-10 | Microsoft Windows |  | 0.555 |
| CVE-2026-23871 | 2026-12-09 | Meta Platforms WhatsApp |  | 0.016 |
| CVE-2026-52910 | 2026-12-09 | Linux Kernel |  | 0.007 |
| CVE-2026-142748 | 2026-12-09 | Microsoft .NET Framework | 🔒 | 1.000 |
| CVE-2026-145717 | 2026-12-09 | F5 BIG-IP APM |  | 0.125 |
| CVE-2026-144435 | 2026-12-09 | F5 AI Guardrails and Red Team |  | 0.025 |
| CVE-2026-131530 | 2026-12-09 | Cisco Secure Email Gateway |  | 0.100 |
| CVE-2026-145693 | 2026-12-07 | Microsoft Exchange Server |  | 0.238 |

## 4. KEV 近 30 天新增但 EPSS < 0.1（EPSS 落後，勿依 EPSS 降級）：24 筆

| CVE | KEV 日期 | 產品 | EPSS |
|---|---|---|---|
| CVE-2026-140097 | 2026-12-11 | Vite Vite | 0.043 |
| CVE-2026-147577 | 2026-12-10 | Fortinet FortiAnalyzer and FortiManager | 0.040 |
| CVE-2026-0342 | 2026-12-10 | Palo Alto Networks PAN-OS | 0.016 |
| CVE-2026-52910 | 2026-12-09 | Linux Kernel | 0.007 |
| CVE-2026-23871 | 2026-12-09 | Meta Platforms WhatsApp | 0.016 |
| CVE-2026-144435 | 2026-12-09 | F5 AI Guardrails and Red Team | 0.025 |
| CVE-2026-131530 | 2026-12-09 | Cisco Secure Email Gateway | 0.100 |
| CVE-2026-80326 | 2026-12-04 | Ping Identity PingIDM | 0.025 |
| CVE-2026-139934 | 2026-12-04 | Microsoft Azure API Management (APIM) | 0.097 |
| CVE-2026-87887 | 2026-12-03 | Acronis Acronis Backup | 0.048 |
| CVE-2026-125160 | 2026-11-30 | TYPO3 TYPO3 CMS | 0.009 |
| CVE-2026-133324 | 2026-11-25 | Mitel MiCollab | 0.010 |
| CVE-2026-133311 | 2026-11-25 | Mitel MiCollab | 0.011 |
| CVE-2026-133303 | 2026-11-25 | Mitel MiCollab | 0.016 |
| CVE-2026-133275 | 2026-11-25 | Mitel MiCollab | 0.009 |
| CVE-2026-103406 | 2026-11-25 | Hewlett Packard Enterprise (HPE) Juniper Session Smart Conductor and Session Smart Router | 0.018 |
| CVE-2025-41450 | 2026-11-25 | Danfoss AK-SM 800A Series | 0.051 |
| CVE-2026-132224 | 2026-11-24 | Optimizely Web Experimentation | 0.011 |
| CVE-2026-131914 | 2026-11-24 | Idunno AntiCsrf | 0.042 |
| CVE-2026-134624 | 2026-11-23 | N-able MailAssure | 0.019 |
| CVE-2026-76466 | 2026-11-20 | Cisco Expressway Series | 0.027 |
| CVE-2025-42884 | 2026-11-20 | SAP NetWeaver | 0.011 |
| CVE-2024-10441 | 2026-11-18 | Synology DiskStation Manager (DSM) | 0.031 |
| CVE-2026-123039 | 2026-11-13 | Check Point Multiple Products | 0.033 |
