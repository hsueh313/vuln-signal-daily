# EPSS 漲幅日報 2026-12-09

- 比較基準：1 日 = 2026-12-08，7 日 = 2026-12-02
- 模型版本：v2026.06.15
- 門檻：1d ≥ 0.2、7d ≥ 0.3、新 CVE ≥ 0.1，且分數 ≥ 0.1

> ⚠ 今天（2026-12-10）的 EPSS 尚未發布，報告日期為 2026-12-09。

## 1. 漲幅大、尚未進 KEV（預警空窗）：6 筆

| CVE | EPSS | 1日前 | 7日前 | Δ7d | 百分位(7日前→今) | 觸發 | KEV/勒索 |
|---|---|---|---|---|---|---|---|
| [CVE-2026-125812](https://nvd.nist.gov/vuln/detail/CVE-2026-125812) | 0.504 | 0.215 | 0.073 | 0.431 | 0.95→0.99 | jump_1d,jump_7d |  |
| [CVE-2022-31061](https://nvd.nist.gov/vuln/detail/CVE-2022-31061) | 0.752 | 0.514 | 0.514 | 0.238 | 0.99→1.00 | jump_1d |  |
| [CVE-2026-125682](https://nvd.nist.gov/vuln/detail/CVE-2026-125682) | 0.235 | 0.235 | - | - | -→0.98 | new_cve_high |  |
| [CVE-2026-129245](https://nvd.nist.gov/vuln/detail/CVE-2026-129245) | 0.216 | - | - | - | -→0.98 | new_cve_high |  |
| [CVE-2026-121827](https://nvd.nist.gov/vuln/detail/CVE-2026-121827) | 0.130 | 0.130 | - | - | -→0.96 | new_cve_high |  |
| [CVE-2026-130196](https://nvd.nist.gov/vuln/detail/CVE-2026-130196) | 0.108 | - | - | - | -→0.96 | new_cve_high |  |

## 2. 漲幅大、已在 KEV：7 筆

| CVE | EPSS | 1日前 | 7日前 | Δ7d | 百分位(7日前→今) | 觸發 | KEV/勒索 |
|---|---|---|---|---|---|---|---|
| [CVE-2026-136716](https://nvd.nist.gov/vuln/detail/CVE-2026-136716) | 0.553 | 0.547 | 0.056 | 0.498 | 0.93→0.99 | jump_7d | KEV 2026-11-27 |
| [CVE-2026-61500](https://nvd.nist.gov/vuln/detail/CVE-2026-61500) | 0.553 | 0.553 | 0.065 | 0.489 | 0.94→0.99 | jump_7d | KEV 2026-11-30 |
| [CVE-2025-48927](https://nvd.nist.gov/vuln/detail/CVE-2025-48927) | 0.534 | 0.534 | 0.122 | 0.412 | 0.96→0.99 | jump_7d | KEV 2025-07-01 |
| [CVE-2025-25181](https://nvd.nist.gov/vuln/detail/CVE-2025-25181) | 0.937 | 0.937 | 0.548 | 0.388 | 0.99→1.00 | jump_7d | KEV 2025-03-10 |
| [CVE-2018-5430](https://nvd.nist.gov/vuln/detail/CVE-2018-5430) | 0.865 | 0.865 | 0.481 | 0.384 | 0.99→1.00 | jump_7d | KEV 2022-12-29 |
| [CVE-2026-55255](https://nvd.nist.gov/vuln/detail/CVE-2026-55255) | 0.692 | 0.692 | 0.312 | 0.380 | 0.98→0.99 | jump_7d | KEV 2026-07-07 |
| [CVE-2026-80325](https://nvd.nist.gov/vuln/detail/CVE-2026-80325) | 0.324 | 0.324 | - | - | -→0.98 | new_cve_high | KEV 2026-12-04 |

## 3. KEV 近 7 天新增：11 筆

| CVE | 日期 | 產品 | 勒索 | 當日 EPSS |
|---|---|---|---|---|
| CVE-2026-23871 | 2026-12-09 | Meta Platforms WhatsApp |  | 0.005 |
| CVE-2026-52910 | 2026-12-09 | Linux Kernel |  | 0.002 |
| CVE-2026-142748 | 2026-12-09 | Microsoft .NET Framework |  | 0.092 |
| CVE-2026-145717 | 2026-12-09 | F5 BIG-IP APM |  | - |
| CVE-2026-144435 | 2026-12-09 | F5 AI Guardrails and Red Team |  | - |
| CVE-2026-131530 | 2026-12-09 | Cisco Secure Email Gateway |  | - |
| CVE-2026-145693 | 2026-12-07 | Microsoft Exchange Server |  | 0.031 |
| CVE-2026-139934 | 2026-12-04 | Microsoft Azure API Management (APIM) |  | 0.097 |
| CVE-2026-80325 | 2026-12-04 | Ping Identity PingIDM |  | 0.324 |
| CVE-2026-80326 | 2026-12-04 | Ping Identity PingIDM |  | 0.025 |
| CVE-2026-87887 | 2026-12-03 | Acronis Acronis Backup |  | 0.048 |

## 4. KEV 近 30 天新增但 EPSS < 0.1（EPSS 落後，勿依 EPSS 降級）：28 筆

| CVE | KEV 日期 | 產品 | EPSS |
|---|---|---|---|
| CVE-2026-52910 | 2026-12-09 | Linux Kernel | 0.002 |
| CVE-2026-23871 | 2026-12-09 | Meta Platforms WhatsApp | 0.005 |
| CVE-2026-142748 | 2026-12-09 | Microsoft .NET Framework | 0.092 |
| CVE-2026-145693 | 2026-12-07 | Microsoft Exchange Server | 0.031 |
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
| CVE-2023-25915 | 2026-11-25 | Danfoss AK-SM 800A Series | 0.030 |
| CVE-2023-25914 | 2026-11-25 | Danfoss AK-SM 800A Series | 0.022 |
| CVE-2026-132224 | 2026-11-24 | Optimizely Web Experimentation | 0.011 |
| CVE-2026-131914 | 2026-11-24 | Idunno AntiCsrf | 0.042 |
| CVE-2026-134624 | 2026-11-23 | N-able MailAssure | 0.019 |
| CVE-2026-76466 | 2026-11-20 | Cisco Expressway Series | 0.027 |
| CVE-2026-123890 | 2026-11-20 | Broadcom VMware vCenter | 0.049 |
| CVE-2025-42884 | 2026-11-20 | SAP NetWeaver | 0.011 |
| CVE-2024-10441 | 2026-11-18 | Synology DiskStation Manager (DSM) | 0.031 |
| CVE-2026-123039 | 2026-11-13 | Check Point Multiple Products | 0.033 |
| CVE-2026-20320 | 2026-11-10 | Cisco BroadWorks | 0.027 |
| CVE-2026-125350 | 2026-11-10 | Google Chromium | 0.068 |
| CVE-2026-111793 | 2026-11-10 | Openwave Messaging Limited Webtop Media Transcoder | 0.013 |
| CVE-2026-123218 | 2026-11-09 | IBM Aspera Faspex | 0.010 |
