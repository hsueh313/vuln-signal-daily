# EPSS 漲幅日報 2026-12-04

- 比較基準：1 日 = 2026-12-03，7 日 = 2026-12-01
- 模型版本：v2026.06.15
- 門檻：1d ≥ 0.2、7d ≥ 0.3、新 CVE ≥ 0.1，且分數 ≥ 0.1

> ⚠ 2026-12-01 整批重算：3297 個 CVE 單日變動 ≥ 0.1（版本號未變）。跨越這天的漲幅改以 2026-12-01 為基準。

## 1. 漲幅大、尚未進 KEV（預警空窗）：1 筆

| CVE | EPSS | 1日前 | 7日前 | Δ7d | 百分位(7日前→今) | 觸發 | KEV/勒索 |
|---|---|---|---|---|---|---|---|
| [CVE-2026-125682](https://nvd.nist.gov/vuln/detail/CVE-2026-125682) | 0.235 | 0.235 | - | - | -→0.98 | new_cve_high |  |

## 2. 漲幅大、已在 KEV：7 筆

| CVE | EPSS | 1日前 | 7日前 | Δ7d | 百分位(7日前→今) | 觸發 | KEV/勒索 |
|---|---|---|---|---|---|---|---|
| [CVE-2026-61500](https://nvd.nist.gov/vuln/detail/CVE-2026-61500) | 0.553 | 0.553 | 0.060 | 0.493 | 0.93→0.99 | jump_7d | KEV 2026-11-30 |
| [CVE-2026-119977](https://nvd.nist.gov/vuln/detail/CVE-2026-119977) | 0.571 | 0.571 | 0.081 | 0.490 | 0.95→0.99 | jump_7d | KEV 2026-11-03 |
| [CVE-2025-48927](https://nvd.nist.gov/vuln/detail/CVE-2025-48927) | 0.534 | 0.534 | 0.122 | 0.412 | 0.96→0.99 | jump_7d | KEV 2025-07-01 |
| [CVE-2026-19490](https://nvd.nist.gov/vuln/detail/CVE-2026-19490) | 0.742 | 0.742 | 0.333 | 0.410 | 0.98→0.99 | jump_7d | KEV 2026-09-09 |
| [CVE-2025-25181](https://nvd.nist.gov/vuln/detail/CVE-2025-25181) | 0.937 | 0.937 | 0.548 | 0.388 | 0.99→1.00 | jump_7d | KEV 2025-03-10 |
| [CVE-2018-5430](https://nvd.nist.gov/vuln/detail/CVE-2018-5430) | 0.865 | 0.865 | 0.481 | 0.384 | 0.99→1.00 | jump_7d | KEV 2022-12-29 |
| [CVE-2026-55255](https://nvd.nist.gov/vuln/detail/CVE-2026-55255) | 0.692 | 0.692 | 0.312 | 0.380 | 0.98→0.99 | jump_7d | KEV 2026-07-07 |

## 3. KEV 近 7 天新增：9 筆

| CVE | 日期 | 產品 | 勒索 | 當日 EPSS |
|---|---|---|---|---|
| CVE-2026-139934 | 2026-12-04 | Microsoft Azure API Management (APIM) |  | 0.015 |
| CVE-2026-80325 | 2026-12-04 | Ping Identity PingIDM |  | 0.007 |
| CVE-2026-80326 | 2026-12-04 | Ping Identity PingIDM |  | 0.006 |
| CVE-2026-87887 | 2026-12-03 | Acronis Acronis Backup |  | 0.018 |
| CVE-2026-125160 | 2026-11-30 | TYPO3 TYPO3 CMS |  | 0.009 |
| CVE-2026-61500 | 2026-11-30 | Rejetto HTTP File Server (HFS) |  | 0.553 |
| CVE-2026-120705 | 2026-11-27 | OSGeo GeoServer |  | 0.227 |
| CVE-2026-129243 | 2026-11-27 | OSGeo GeoServer |  | 0.712 |
| CVE-2026-136716 | 2026-11-27 | Drupal Core |  | 0.056 |

## 4. KEV 近 30 天新增但 EPSS < 0.1（EPSS 落後，勿依 EPSS 降級）：28 筆

| CVE | KEV 日期 | 產品 | EPSS |
|---|---|---|---|
| CVE-2026-80326 | 2026-12-04 | Ping Identity PingIDM | 0.006 |
| CVE-2026-80325 | 2026-12-04 | Ping Identity PingIDM | 0.007 |
| CVE-2026-139934 | 2026-12-04 | Microsoft Azure API Management (APIM) | 0.015 |
| CVE-2026-87887 | 2026-12-03 | Acronis Acronis Backup | 0.018 |
| CVE-2026-125160 | 2026-11-30 | TYPO3 TYPO3 CMS | 0.009 |
| CVE-2026-136716 | 2026-11-27 | Drupal Core | 0.056 |
| CVE-2026-133324 | 2026-11-25 | Mitel MiCollab | 0.010 |
| CVE-2026-133311 | 2026-11-25 | Mitel MiCollab | 0.011 |
| CVE-2026-133303 | 2026-11-25 | Mitel MiCollab | 0.016 |
| CVE-2026-133275 | 2026-11-25 | Mitel MiCollab | 0.009 |
| CVE-2026-103406 | 2026-11-25 | Hewlett Packard Enterprise (HPE) Juniper Session Smart Conductor and Session Smart Router | 0.018 |
| CVE-2025-41450 | 2026-11-25 | Danfoss AK-SM 800A Series | 0.051 |
| CVE-2023-25915 | 2026-11-25 | Danfoss AK-SM 800A Series | 0.029 |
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
| CVE-2026-19868 | 2026-11-06 | SonicWall SonicOS SSLVPN | 0.080 |
| CVE-2024-27834 | 2026-11-04 | Apple Multiple Products | 0.010 |
