# EPSS 漲幅日報 2026-12-30

- 比較基準：1 日 = 2026-12-29，7 日 = 2026-12-23
- 模型版本：v2026.06.15
- 門檻：1d ≥ 0.2、7d ≥ 0.3、新 CVE ≥ 0.1，且分數 ≥ 0.1

## 1. 漲幅大、尚未進 KEV（預警空窗）：5 筆

| CVE | EPSS | 1日前 | 7日前 | Δ7d | 百分位(7日前→今) | 觸發 | KEV/勒索 |
|---|---|---|---|---|---|---|---|
| [CVE-2004-1366](https://nvd.nist.gov/vuln/detail/CVE-2004-1366) | 0.656 | 0.656 | 0.155 | 0.501 | 0.97→0.99 | jump_7d |  |
| [CVE-2026-107328](https://nvd.nist.gov/vuln/detail/CVE-2026-107328) | 0.425 | 0.425 | 0.032 | 0.393 | 0.89→0.99 | jump_7d |  |
| [CVE-2004-1365](https://nvd.nist.gov/vuln/detail/CVE-2004-1365) | 0.406 | 0.406 | 0.074 | 0.332 | 0.95→0.99 | jump_7d |  |
| [CVE-2004-1367](https://nvd.nist.gov/vuln/detail/CVE-2004-1367) | 0.402 | 0.402 | 0.073 | 0.329 | 0.95→0.99 | jump_7d |  |
| [CVE-2026-149118](https://nvd.nist.gov/vuln/detail/CVE-2026-149118) | 0.293 | 0.025 | - | - | -→0.98 | jump_1d,new_cve_high |  |

## 2. 漲幅大、已在 KEV：3 筆

| CVE | EPSS | 1日前 | 7日前 | Δ7d | 百分位(7日前→今) | 觸發 | KEV/勒索 |
|---|---|---|---|---|---|---|---|
| [CVE-2026-123890](https://nvd.nist.gov/vuln/detail/CVE-2026-123890) | 0.746 | 0.746 | 0.138 | 0.608 | 0.97→1.00 | jump_7d | KEV 2026-11-20 |
| [CVE-2024-37152](https://nvd.nist.gov/vuln/detail/CVE-2024-37152) | 0.801 | 0.801 | 0.200 | 0.601 | 0.98→1.00 | jump_7d | KEV 2026-12-16 |
| [CVE-2026-125615](https://nvd.nist.gov/vuln/detail/CVE-2026-125615) | 0.825 | 0.825 | 0.264 | 0.560 | 0.98→1.00 | jump_7d | KEV 2026-12-23 |

## 3. KEV 近 7 天新增：19 筆

| CVE | 日期 | 產品 | 勒索 | 當日 EPSS |
|---|---|---|---|---|
| CVE-2026-107105 | 2026-12-30 | Trellix Trellix HX Console |  | 0.008 |
| CVE-2026-149566 | 2026-12-30 | Broadcom VMware vCenter |  | 0.013 |
| CVE-2026-13403 | 2026-12-30 | Trellix Trellix HX Console |  | 0.007 |
| CVE-2026-107101 | 2026-12-30 | Trellix Trellix HX Console |  | 0.008 |
| CVE-2026-94182 | 2026-12-30 | PaperCut PaperCut NG/MF |  | 0.008 |
| CVE-2026-160616 | 2026-12-30 | PaperCut PaperCut NG/MF |  | 0.005 |
| CVE-2026-160618 | 2026-12-30 | PaperCut NG/MF |  | 0.006 |
| CVE-2026-160619 | 2026-12-30 | PaperCut MF |  | 0.015 |
| CVE-2026-161211 | 2026-12-29 | Validator Nu.Validator |  | 0.063 |
| CVE-2026-52728 | 2026-12-29 | pluginsGLPI GenericObject |  | 0.021 |
| CVE-2020-15175 | 2026-12-29 | GLPI Project / Teclib GLPI |  | 0.698 |
| CVE-2026-149358 | 2026-12-29 | CAREL boss Supervisors |  | - |
| CVE-2026-152654 | 2026-12-28 | SonicWall SMA1000 Appliances |  | 0.027 |
| CVE-2026-139968 | 2026-12-28 | Six Apart Movable Type |  | 0.094 |
| CVE-2026-155261 | 2026-12-28 | Rocket Software Rocket Terminal Emulator |  | 0.016 |
| CVE-2026-156442 | 2026-12-23 | Quantum CatDV |  | 0.022 |
| CVE-2026-156441 | 2026-12-23 | Quantum CatDV |  | 0.030 |
| CVE-2026-125615 | 2026-12-23 | Six Apart Movable Type |  | 0.825 |
| CVE-2026-144980 | 2026-12-23 | Six Apart Movable Type |  | 0.013 |

## 4. KEV 近 30 天新增但 EPSS < 0.1（EPSS 落後，勿依 EPSS 降級）：47 筆

| CVE | KEV 日期 | 產品 | EPSS |
|---|---|---|---|
| CVE-2026-94182 | 2026-12-30 | PaperCut PaperCut NG/MF | 0.008 |
| CVE-2026-160619 | 2026-12-30 | PaperCut MF | 0.015 |
| CVE-2026-160618 | 2026-12-30 | PaperCut NG/MF | 0.006 |
| CVE-2026-160616 | 2026-12-30 | PaperCut PaperCut NG/MF | 0.005 |
| CVE-2026-149566 | 2026-12-30 | Broadcom VMware vCenter | 0.013 |
| CVE-2026-13403 | 2026-12-30 | Trellix Trellix HX Console | 0.007 |
| CVE-2026-107105 | 2026-12-30 | Trellix Trellix HX Console | 0.008 |
| CVE-2026-107101 | 2026-12-30 | Trellix Trellix HX Console | 0.008 |
| CVE-2026-52728 | 2026-12-29 | pluginsGLPI GenericObject | 0.021 |
| CVE-2026-161211 | 2026-12-29 | Validator Nu.Validator | 0.063 |
| CVE-2026-155261 | 2026-12-28 | Rocket Software Rocket Terminal Emulator | 0.016 |
| CVE-2026-152654 | 2026-12-28 | SonicWall SMA1000 Appliances | 0.027 |
| CVE-2026-139968 | 2026-12-28 | Six Apart Movable Type | 0.094 |
| CVE-2026-156442 | 2026-12-23 | Quantum CatDV | 0.022 |
| CVE-2026-156441 | 2026-12-23 | Quantum CatDV | 0.030 |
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
