# EPSS 漲幅日報 2026-12-16

- 比較基準：1 日 = 2026-12-15，7 日 = 2026-12-15
- 模型版本：v2026.06.15
- 門檻：1d ≥ 0.2、7d ≥ 0.3、新 CVE ≥ 0.1，且分數 ≥ 0.1

> ⚠ 2026-12-11 整批重算：397 個 CVE 單日變動 ≥ 0.1（版本號未變）。跨越這天的漲幅改以 2026-12-11 為基準。
> ⚠ 2026-12-15 整批重算：361 個 CVE 單日變動 ≥ 0.1（版本號未變）。跨越這天的漲幅改以 2026-12-15 為基準。

## 1. 漲幅大、尚未進 KEV（預警空窗）：0 筆

（無）

## 2. 漲幅大、已在 KEV：3 筆

| CVE | EPSS | 1日前 | 7日前 | Δ7d | 百分位(7日前→今) | 觸發 | KEV/勒索 |
|---|---|---|---|---|---|---|---|
| [CVE-2026-123903](https://nvd.nist.gov/vuln/detail/CVE-2026-123903) | 0.852 | 0.207 | 0.207 | 0.645 | 0.98→1.00 | jump_1d,jump_7d | KEV 2026-12-15 |
| [CVE-2026-140097](https://nvd.nist.gov/vuln/detail/CVE-2026-140097) | 0.564 | 0.048 | 0.048 | 0.516 | 0.92→0.99 | jump_1d,jump_7d | KEV 2026-12-11 |
| [CVE-2026-142119](https://nvd.nist.gov/vuln/detail/CVE-2026-142119) | 0.265 | 0.059 | 0.059 | 0.206 | 0.94→0.98 | jump_1d | KEV 2026-12-15 |

## 3. KEV 近 7 天新增：35 筆

| CVE | 日期 | 產品 | 勒索 | 當日 EPSS |
|---|---|---|---|---|
| CVE-2022-32793 | 2026-12-16 | Apple Multiple Products |  | 0.012 |
| CVE-2022-26771 | 2026-12-16 | Apple Multiple Products |  | 0.011 |
| CVE-2024-3157 | 2026-12-16 | Google Chromium |  | 0.009 |
| CVE-2026-120017 | 2026-12-16 | SAP NetWeaver AS ABAP and ABAP Platform |  | 0.004 |
| CVE-2025-29927 | 2026-12-16 | Vercel Next.js |  | 0.992 |
| CVE-2026-86934 | 2026-12-16 | Claris FileMaker Server |  | 0.003 |
| CVE-2026-58072 | 2026-12-16 | Veeam Service Provider Console |  | 0.005 |
| CVE-2026-58073 | 2026-12-16 | Veeam Service Provider Console |  | 0.003 |
| CVE-2026-41225 | 2026-12-16 | F5 BIG-IP |  | 0.004 |
| CVE-2025-54249 | 2026-12-16 | Adobe Experience Manager |  | 0.022 |
| CVE-2025-4576 | 2026-12-16 | Liferay Portal and DXP |  | 0.006 |
| CVE-2025-4123 | 2026-12-16 | Grafana Grafana |  | 0.974 |
| CVE-2025-4388 | 2026-12-16 | Liferay Portal and DXP |  | 0.039 |
| CVE-2025-46337 | 2026-12-16 | ADOdb ADOdb |  | 0.008 |
| CVE-2024-38474 | 2026-12-16 | Apache HTTP Server |  | 0.025 |
| CVE-2024-25608 | 2026-12-16 | Liferay Portal and DXP |  | 0.010 |
| CVE-2024-37152 | 2026-12-16 | Argo Project Argo CD |  | 0.023 |
| CVE-2023-45648 | 2026-12-16 | Apache Tomcat |  | 0.059 |
| CVE-2022-0342 | 2026-12-16 | Zyxel Multiple Firewalls |  | 0.949 |
| CVE-2026-142383 | 2026-12-16 | Fortinet FortiWeb |  | 0.025 |
| CVE-2026-131524 | 2026-12-16 | Cisco Secure Firewall Adaptive Security Appliance (ASA) Software and Secure Firewall Threat Defense (FTD) Software |  | - |
| CVE-2026-145705 | 2026-12-16 | Microsoft Windows |  | 0.769 |
| CVE-2026-142119 | 2026-12-15 | ONLYOFFICE Workspace |  | 0.265 |
| CVE-2026-123903 | 2026-12-15 | Broadcom VMware vCenter Server |  | 0.852 |
| CVE-2026-140097 | 2026-12-11 | Vite Vite |  | 0.564 |
| CVE-2026-136858 | 2026-12-10 | JetBrains TeamCity |  | 0.685 |
| CVE-2026-147577 | 2026-12-10 | Fortinet FortiAnalyzer and FortiManager |  | 0.040 |
| CVE-2026-0342 | 2026-12-10 | Palo Alto Networks PAN-OS |  | 0.043 |
| CVE-2026-105519 | 2026-12-10 | Microsoft Windows |  | 0.958 |
| CVE-2026-23871 | 2026-12-09 | Meta Platforms WhatsApp |  | 0.027 |
| CVE-2026-52910 | 2026-12-09 | Linux Kernel |  | 0.007 |
| CVE-2026-142748 | 2026-12-09 | Microsoft .NET Framework | 🔒 | 1.000 |
| CVE-2026-145717 | 2026-12-09 | F5 BIG-IP APM |  | 0.125 |
| CVE-2026-144435 | 2026-12-09 | F5 AI Guardrails and Red Team |  | 0.051 |
| CVE-2026-131530 | 2026-12-09 | Cisco Secure Email Gateway |  | 0.100 |

## 4. KEV 近 30 天新增但 EPSS < 0.1（EPSS 落後，勿依 EPSS 降級）：38 筆

| CVE | KEV 日期 | 產品 | EPSS |
|---|---|---|---|
| CVE-2026-86934 | 2026-12-16 | Claris FileMaker Server | 0.003 |
| CVE-2026-58073 | 2026-12-16 | Veeam Service Provider Console | 0.003 |
| CVE-2026-58072 | 2026-12-16 | Veeam Service Provider Console | 0.005 |
| CVE-2026-41225 | 2026-12-16 | F5 BIG-IP | 0.004 |
| CVE-2026-142383 | 2026-12-16 | Fortinet FortiWeb | 0.025 |
| CVE-2026-120017 | 2026-12-16 | SAP NetWeaver AS ABAP and ABAP Platform | 0.004 |
| CVE-2025-54249 | 2026-12-16 | Adobe Experience Manager | 0.022 |
| CVE-2025-46337 | 2026-12-16 | ADOdb ADOdb | 0.008 |
| CVE-2025-4576 | 2026-12-16 | Liferay Portal and DXP | 0.006 |
| CVE-2025-4388 | 2026-12-16 | Liferay Portal and DXP | 0.039 |
| CVE-2024-38474 | 2026-12-16 | Apache HTTP Server | 0.025 |
| CVE-2024-37152 | 2026-12-16 | Argo Project Argo CD | 0.023 |
| CVE-2024-3157 | 2026-12-16 | Google Chromium | 0.009 |
| CVE-2024-25608 | 2026-12-16 | Liferay Portal and DXP | 0.010 |
| CVE-2023-45648 | 2026-12-16 | Apache Tomcat | 0.059 |
| CVE-2022-32793 | 2026-12-16 | Apple Multiple Products | 0.012 |
| CVE-2022-26771 | 2026-12-16 | Apple Multiple Products | 0.011 |
| CVE-2026-147577 | 2026-12-10 | Fortinet FortiAnalyzer and FortiManager | 0.040 |
| CVE-2026-0342 | 2026-12-10 | Palo Alto Networks PAN-OS | 0.043 |
| CVE-2026-52910 | 2026-12-09 | Linux Kernel | 0.007 |
| CVE-2026-23871 | 2026-12-09 | Meta Platforms WhatsApp | 0.027 |
| CVE-2026-144435 | 2026-12-09 | F5 AI Guardrails and Red Team | 0.051 |
| CVE-2026-131530 | 2026-12-09 | Cisco Secure Email Gateway | 0.100 |
| CVE-2026-80326 | 2026-12-04 | Ping Identity PingIDM | 0.025 |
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
