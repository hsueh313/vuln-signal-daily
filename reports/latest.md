# EPSS 漲幅日報 2026-12-10

- 比較基準：1 日 = 2026-12-09，7 日 = 2026-12-03
- 模型版本：v2026.06.15
- 門檻：1d ≥ 0.2、7d ≥ 0.3、新 CVE ≥ 0.1，且分數 ≥ 0.1

> ⚠ 今天（2026-12-11）的 EPSS 尚未發布，報告日期為 2026-12-10。

## 1. 漲幅大、尚未進 KEV（預警空窗）：5 筆

| CVE | EPSS | 1日前 | 7日前 | Δ7d | 百分位(7日前→今) | 觸發 | KEV/勒索 |
|---|---|---|---|---|---|---|---|
| [CVE-2026-125812](https://nvd.nist.gov/vuln/detail/CVE-2026-125812) | 0.472 | 0.504 | 0.073 | 0.399 | 0.95→0.99 | jump_7d |  |
| [CVE-2026-129245](https://nvd.nist.gov/vuln/detail/CVE-2026-129245) | 0.216 | 0.216 | - | - | -→0.98 | new_cve_high |  |
| [CVE-2026-121827](https://nvd.nist.gov/vuln/detail/CVE-2026-121827) | 0.130 | 0.130 | - | - | -→0.96 | new_cve_high |  |
| [CVE-2026-145705](https://nvd.nist.gov/vuln/detail/CVE-2026-145705) | 0.109 | 0.013 | - | - | -→0.96 | new_cve_high |  |
| [CVE-2026-130196](https://nvd.nist.gov/vuln/detail/CVE-2026-130196) | 0.108 | 0.108 | - | - | -→0.96 | new_cve_high |  |

## 2. 漲幅大、已在 KEV：5 筆

| CVE | EPSS | 1日前 | 7日前 | Δ7d | 百分位(7日前→今) | 觸發 | KEV/勒索 |
|---|---|---|---|---|---|---|---|
| [CVE-2026-142748](https://nvd.nist.gov/vuln/detail/CVE-2026-142748) | 0.991 | 0.092 | - | - | -→1.00 | jump_1d,new_cve_high | KEV 2026-12-09 🔒勒索 |
| [CVE-2026-136716](https://nvd.nist.gov/vuln/detail/CVE-2026-136716) | 0.553 | 0.553 | 0.056 | 0.498 | 0.93→0.99 | jump_7d | KEV 2026-11-27 |
| [CVE-2026-80325](https://nvd.nist.gov/vuln/detail/CVE-2026-80325) | 0.324 | 0.324 | 0.007 | 0.317 | 0.54→0.98 | jump_7d | KEV 2026-12-04 |
| [CVE-2023-25915](https://nvd.nist.gov/vuln/detail/CVE-2023-25915) | 0.283 | 0.030 | 0.029 | 0.254 | 0.88→0.98 | jump_1d | KEV 2026-11-25 |
| [CVE-2026-72530](https://nvd.nist.gov/vuln/detail/CVE-2026-72530) | 0.275 | 0.022 | 0.022 | 0.253 | 0.83→0.98 | jump_1d | KEV 2026-08-20 |

## 3. KEV 近 7 天新增：15 筆

| CVE | 日期 | 產品 | 勒索 | 當日 EPSS |
|---|---|---|---|---|
| CVE-2026-136858 | 2026-12-10 | JetBrains TeamCity |  | 0.017 |
| CVE-2026-147577 | 2026-12-10 | Fortinet FortiAnalyzer and FortiManager |  | 0.010 |
| CVE-2026-0342 | 2026-12-10 | Palo Alto Networks PAN-OS |  | 0.004 |
| CVE-2026-105519 | 2026-12-10 | Microsoft Windows |  | - |
| CVE-2026-23871 | 2026-12-09 | Meta Platforms WhatsApp |  | 0.015 |
| CVE-2026-52910 | 2026-12-09 | Linux Kernel |  | 0.004 |
| CVE-2026-142748 | 2026-12-09 | Microsoft .NET Framework | 🔒 | 0.991 |
| CVE-2026-145717 | 2026-12-09 | F5 BIG-IP APM |  | 0.044 |
| CVE-2026-144435 | 2026-12-09 | F5 AI Guardrails and Red Team |  | 0.025 |
| CVE-2026-131530 | 2026-12-09 | Cisco Secure Email Gateway |  | 0.024 |
| CVE-2026-145693 | 2026-12-07 | Microsoft Exchange Server |  | 0.031 |
| CVE-2026-139934 | 2026-12-04 | Microsoft Azure API Management (APIM) |  | 0.097 |
| CVE-2026-80325 | 2026-12-04 | Ping Identity PingIDM |  | 0.324 |
| CVE-2026-80326 | 2026-12-04 | Ping Identity PingIDM |  | 0.025 |
| CVE-2026-87887 | 2026-12-03 | Acronis Acronis Backup |  | 0.048 |

## 4. KEV 近 30 天新增但 EPSS < 0.1（EPSS 落後，勿依 EPSS 降級）：30 筆

| CVE | KEV 日期 | 產品 | EPSS |
|---|---|---|---|
| CVE-2026-147577 | 2026-12-10 | Fortinet FortiAnalyzer and FortiManager | 0.010 |
| CVE-2026-136858 | 2026-12-10 | JetBrains TeamCity | 0.017 |
| CVE-2026-0342 | 2026-12-10 | Palo Alto Networks PAN-OS | 0.004 |
| CVE-2026-52910 | 2026-12-09 | Linux Kernel | 0.004 |
| CVE-2026-23871 | 2026-12-09 | Meta Platforms WhatsApp | 0.015 |
| CVE-2026-145717 | 2026-12-09 | F5 BIG-IP APM | 0.044 |
| CVE-2026-144435 | 2026-12-09 | F5 AI Guardrails and Red Team | 0.025 |
| CVE-2026-131530 | 2026-12-09 | Cisco Secure Email Gateway | 0.024 |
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
