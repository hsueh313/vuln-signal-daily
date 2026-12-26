# EPSS 漲幅日報 2026-12-26

- 比較基準：1 日 = 2026-12-25，7 日 = 2026-12-19
- 模型版本：v2026.06.15
- 門檻：1d ≥ 0.2、7d ≥ 0.3、新 CVE ≥ 0.1，且分數 ≥ 0.1

## 1. 漲幅大、尚未進 KEV（預警空窗）：6 筆

| CVE | EPSS | 1日前 | 7日前 | Δ7d | 百分位(7日前→今) | 觸發 | KEV/勒索 |
|---|---|---|---|---|---|---|---|
| [CVE-2026-127507](https://nvd.nist.gov/vuln/detail/CVE-2026-127507) | 0.506 | 0.506 | 0.073 | 0.433 | 0.95→0.99 | jump_7d |  |
| [CVE-2026-123007](https://nvd.nist.gov/vuln/detail/CVE-2026-123007) | 0.906 | 0.906 | 0.488 | 0.418 | 0.99→1.00 | jump_7d |  |
| [CVE-2026-107328](https://nvd.nist.gov/vuln/detail/CVE-2026-107328) | 0.425 | 0.032 | 0.032 | 0.393 | 0.89→0.99 | jump_1d,jump_7d |  |
| [CVE-2026-3854](https://nvd.nist.gov/vuln/detail/CVE-2026-3854) | 0.802 | 0.516 | 0.516 | 0.287 | 0.99→1.00 | jump_1d |  |
| [CVE-2026-66066](https://nvd.nist.gov/vuln/detail/CVE-2026-66066) | 0.534 | 0.329 | 0.329 | 0.205 | 0.98→0.99 | jump_1d |  |
| [CVE-2026-155980](https://nvd.nist.gov/vuln/detail/CVE-2026-155980) | 0.130 | 0.026 | - | - | -→0.97 | new_cve_high |  |

## 2. 漲幅大、已在 KEV：10 筆

| CVE | EPSS | 1日前 | 7日前 | Δ7d | 百分位(7日前→今) | 觸發 | KEV/勒索 |
|---|---|---|---|---|---|---|---|
| [CVE-2026-123890](https://nvd.nist.gov/vuln/detail/CVE-2026-123890) | 0.746 | 0.138 | 0.138 | 0.608 | 0.97→1.00 | jump_1d,jump_7d | KEV 2026-11-20 |
| [CVE-2024-37152](https://nvd.nist.gov/vuln/detail/CVE-2024-37152) | 0.801 | 0.200 | 0.200 | 0.601 | 0.98→1.00 | jump_1d,jump_7d | KEV 2026-12-16 |
| [CVE-2026-125615](https://nvd.nist.gov/vuln/detail/CVE-2026-125615) | 0.825 | 0.825 | 0.264 | 0.560 | 0.98→1.00 | jump_7d | KEV 2026-12-23 |
| [CVE-2026-120705](https://nvd.nist.gov/vuln/detail/CVE-2026-120705) | 0.718 | 0.718 | 0.397 | 0.321 | 0.99→0.99 | jump_7d | KEV 2026-11-27 |
| [CVE-2019-1579](https://nvd.nist.gov/vuln/detail/CVE-2019-1579) | 0.703 | 0.442 | 0.442 | 0.261 | 0.99→0.99 | jump_1d | KEV 2022-01-10 🔒勒索 |
| [CVE-2024-40766](https://nvd.nist.gov/vuln/detail/CVE-2024-40766) | 0.453 | 0.220 | 0.220 | 0.233 | 0.98→0.99 | jump_1d | KEV 2024-09-09 🔒勒索 |
| [CVE-2020-1464](https://nvd.nist.gov/vuln/detail/CVE-2020-1464) | 0.626 | 0.397 | 0.397 | 0.230 | 0.99→0.99 | jump_1d | KEV 2021-11-03 |
| [CVE-2016-1010](https://nvd.nist.gov/vuln/detail/CVE-2016-1010) | 0.417 | 0.193 | 0.193 | 0.223 | 0.97→0.99 | jump_1d | KEV 2022-05-25 |
| [CVE-2026-131914](https://nvd.nist.gov/vuln/detail/CVE-2026-131914) | 0.257 | 0.042 | 0.042 | 0.215 | 0.92→0.98 | jump_1d | KEV 2026-11-24 |
| [CVE-2022-21971](https://nvd.nist.gov/vuln/detail/CVE-2022-21971) | 0.743 | 0.539 | 0.539 | 0.203 | 0.99→1.00 | jump_1d | KEV 2022-08-18 |

## 3. KEV 近 7 天新增：6 筆

| CVE | 日期 | 產品 | 勒索 | 當日 EPSS |
|---|---|---|---|---|
| CVE-2026-156442 | 2026-12-23 | Quantum CatDV |  | 0.011 |
| CVE-2026-156441 | 2026-12-23 | Quantum CatDV |  | 0.016 |
| CVE-2026-125615 | 2026-12-23 | Six Apart Movable Type |  | 0.825 |
| CVE-2026-144980 | 2026-12-23 | Six Apart Movable Type |  | 0.013 |
| CVE-2026-138442 | 2026-12-22 | ServiceNow ServiceNow AI Platform |  | 0.033 |
| CVE-2026-145459 | 2026-12-22 | Apple iOS and iPadOS |  | 0.018 |

## 4. KEV 近 30 天新增但 EPSS < 0.1（EPSS 落後，勿依 EPSS 降級）：34 筆

| CVE | KEV 日期 | 產品 | EPSS |
|---|---|---|---|
| CVE-2026-156442 | 2026-12-23 | Quantum CatDV | 0.011 |
| CVE-2026-156441 | 2026-12-23 | Quantum CatDV | 0.016 |
| CVE-2026-144980 | 2026-12-23 | Six Apart Movable Type | 0.013 |
| CVE-2026-145459 | 2026-12-22 | Apple iOS and iPadOS | 0.018 |
| CVE-2026-138442 | 2026-12-22 | ServiceNow ServiceNow AI Platform | 0.033 |
| CVE-2026-155117 | 2026-12-18 | Mitel MiCollab | 0.006 |
| CVE-2026-155112 | 2026-12-18 | Mitel MiCollab | 0.031 |
| CVE-2026-155111 | 2026-12-18 | Mitel MiCollab | 0.017 |
| CVE-2026-152079 | 2026-12-18 | Acronis Acronis Backup | 0.032 |
| CVE-2026-152070 | 2026-12-18 | Acronis Acronis Backup | 0.009 |
| CVE-2026-146888 | 2026-12-18 | Mitel MiCollab | 0.038 |
| CVE-2026-146879 | 2026-12-18 | Mitel MiCollab | 0.014 |
| CVE-2026-146868 | 2026-12-18 | Mitel MiCollab and MiVoice | 0.025 |
| CVE-2026-146859 | 2026-12-18 | Mitel MiCollab | 0.056 |
| CVE-2026-146857 | 2026-12-18 | Mitel MiCollab | 0.016 |
| CVE-2026-151754 | 2026-12-17 | Barracuda Networks Email Security Gateway (ESG) | 0.073 |
| CVE-2026-133146 | 2026-12-17 | Ping Identity PingAM | 0.029 |
| CVE-2026-58073 | 2026-12-16 | Veeam Service Provider Console | 0.016 |
| CVE-2026-58072 | 2026-12-16 | Veeam Service Provider Console | 0.014 |
| CVE-2026-41225 | 2026-12-16 | F5 BIG-IP | 0.009 |
| CVE-2026-120017 | 2026-12-16 | SAP NetWeaver AS ABAP and ABAP Platform | 0.013 |
| CVE-2025-46337 | 2026-12-16 | ADOdb ADOdb | 0.016 |
| CVE-2025-4576 | 2026-12-16 | Liferay Portal and DXP | 0.035 |
| CVE-2024-38474 | 2026-12-16 | Apache HTTP Server | 0.050 |
| CVE-2024-3157 | 2026-12-16 | Google Chromium | 0.019 |
| CVE-2024-25608 | 2026-12-16 | Liferay Portal and DXP | 0.021 |
| CVE-2022-32793 | 2026-12-16 | Apple Multiple Products | 0.022 |
| CVE-2022-26771 | 2026-12-16 | Apple Multiple Products | 0.028 |
| CVE-2026-0342 | 2026-12-10 | Palo Alto Networks PAN-OS | 0.051 |
| CVE-2026-52910 | 2026-12-09 | Linux Kernel | 0.007 |
| CVE-2026-23871 | 2026-12-09 | Meta Platforms WhatsApp | 0.027 |
| CVE-2026-144435 | 2026-12-09 | F5 AI Guardrails and Red Team | 0.051 |
| CVE-2026-87887 | 2026-12-03 | Acronis Acronis Backup | 0.049 |
| CVE-2026-125160 | 2026-11-30 | TYPO3 TYPO3 CMS | 0.009 |
