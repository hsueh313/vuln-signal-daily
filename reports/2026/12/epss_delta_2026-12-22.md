# EPSS 漲幅日報 2026-12-22

- 比較基準：1 日 = 2026-12-21，7 日 = 2026-12-15
- 模型版本：v2026.06.15
- 門檻：1d ≥ 0.2、7d ≥ 0.3、新 CVE ≥ 0.1，且分數 ≥ 0.1

## 1. 漲幅大、尚未進 KEV（預警空窗）：4 筆

| CVE | EPSS | 1日前 | 7日前 | Δ7d | 百分位(7日前→今) | 觸發 | KEV/勒索 |
|---|---|---|---|---|---|---|---|
| [CVE-2026-127507](https://nvd.nist.gov/vuln/detail/CVE-2026-127507) | 0.506 | 0.073 | - | - | -→0.99 | jump_1d,new_cve_high |  |
| [CVE-2026-123007](https://nvd.nist.gov/vuln/detail/CVE-2026-123007) | 0.906 | 0.906 | 0.488 | 0.418 | 0.99→1.00 | jump_7d |  |
| [CVE-2003-0544](https://nvd.nist.gov/vuln/detail/CVE-2003-0544) | 0.274 | 0.069 | 0.069 | 0.204 | 0.94→0.98 | jump_1d |  |
| [CVE-2026-143945](https://nvd.nist.gov/vuln/detail/CVE-2026-143945) | 0.177 | 0.048 | - | - | -→0.97 | new_cve_high |  |

## 2. 漲幅大、已在 KEV：8 筆

| CVE | EPSS | 1日前 | 7日前 | Δ7d | 百分位(7日前→今) | 觸發 | KEV/勒索 |
|---|---|---|---|---|---|---|---|
| [CVE-2026-142383](https://nvd.nist.gov/vuln/detail/CVE-2026-142383) | 0.759 | 0.759 | 0.025 | 0.735 | 0.85→1.00 | jump_7d | KEV 2026-12-16 |
| [CVE-2026-123903](https://nvd.nist.gov/vuln/detail/CVE-2026-123903) | 0.860 | 0.860 | 0.207 | 0.653 | 0.98→1.00 | jump_7d | KEV 2026-12-15 |
| [CVE-2026-132165](https://nvd.nist.gov/vuln/detail/CVE-2026-132165) | 0.773 | 0.773 | 0.168 | 0.604 | 0.97→1.00 | jump_7d | KEV 2026-11-24 |
| [CVE-2026-140097](https://nvd.nist.gov/vuln/detail/CVE-2026-140097) | 0.595 | 0.595 | 0.048 | 0.547 | 0.92→0.99 | jump_7d | KEV 2026-12-11 |
| [CVE-2017-16651](https://nvd.nist.gov/vuln/detail/CVE-2017-16651) | 0.795 | 0.795 | 0.393 | 0.402 | 0.99→1.00 | jump_7d | KEV 2021-11-03 |
| [CVE-2026-94127](https://nvd.nist.gov/vuln/detail/CVE-2026-94127) | 0.666 | 0.666 | 0.349 | 0.317 | 0.98→0.99 | jump_7d | KEV 2026-09-22 |
| [CVE-2026-120705](https://nvd.nist.gov/vuln/detail/CVE-2026-120705) | 0.718 | 0.397 | 0.402 | 0.316 | 0.99→0.99 | jump_1d,jump_7d | KEV 2026-11-27 |
| [CVE-2019-1003029](https://nvd.nist.gov/vuln/detail/CVE-2019-1003029) | 0.967 | 0.744 | 0.744 | 0.223 | 1.00→1.00 | jump_1d | KEV 2022-04-25 |

## 3. KEV 近 7 天新增：39 筆

| CVE | 日期 | 產品 | 勒索 | 當日 EPSS |
|---|---|---|---|---|
| CVE-2026-138442 | 2026-12-22 | ServiceNow ServiceNow AI Platform |  | 0.016 |
| CVE-2026-145459 | 2026-12-22 | Apple iOS and iPadOS |  | 0.004 |
| CVE-2026-152070 | 2026-12-18 | Acronis Acronis Backup |  | 0.010 |
| CVE-2026-152079 | 2026-12-18 | Acronis Acronis Backup |  | 0.035 |
| CVE-2026-146888 | 2026-12-18 | Mitel MiCollab |  | 0.038 |
| CVE-2026-146879 | 2026-12-18 | Mitel MiCollab |  | 0.014 |
| CVE-2026-146868 | 2026-12-18 | Mitel MiCollab and MiVoice |  | 0.025 |
| CVE-2026-146859 | 2026-12-18 | Mitel MiCollab |  | 0.032 |
| CVE-2026-146857 | 2026-12-18 | Mitel MiCollab |  | 0.015 |
| CVE-2026-155117 | 2026-12-18 | Mitel MiCollab |  | 0.006 |
| CVE-2026-155111 | 2026-12-18 | Mitel MiCollab |  | 0.017 |
| CVE-2026-155112 | 2026-12-18 | Mitel MiCollab |  | 0.031 |
| CVE-2026-151754 | 2026-12-17 | Barracuda Networks Email Security Gateway (ESG) |  | 0.028 |
| CVE-2026-154269 | 2026-12-17 | Drupal Core |  | 0.017 |
| CVE-2026-133146 | 2026-12-17 | Ping Identity PingAM |  | 0.029 |
| CVE-2022-32793 | 2026-12-16 | Apple Multiple Products |  | 0.022 |
| CVE-2022-26771 | 2026-12-16 | Apple Multiple Products |  | 0.028 |
| CVE-2024-3157 | 2026-12-16 | Google Chromium |  | 0.019 |
| CVE-2026-120017 | 2026-12-16 | SAP NetWeaver AS ABAP and ABAP Platform |  | 0.013 |
| CVE-2025-29927 | 2026-12-16 | Vercel Next.js |  | 0.997 |
| CVE-2026-86934 | 2026-12-16 | Claris FileMaker Server |  | 0.105 |
| CVE-2026-58072 | 2026-12-16 | Veeam Service Provider Console |  | 0.014 |
| CVE-2026-58073 | 2026-12-16 | Veeam Service Provider Console |  | 0.016 |
| CVE-2026-41225 | 2026-12-16 | F5 BIG-IP |  | 0.009 |
| CVE-2025-54249 | 2026-12-16 | Adobe Experience Manager |  | 0.258 |
| CVE-2025-4576 | 2026-12-16 | Liferay Portal and DXP |  | 0.035 |
| CVE-2025-4123 | 2026-12-16 | Grafana Grafana |  | 0.988 |
| CVE-2025-4388 | 2026-12-16 | Liferay Portal and DXP |  | 0.171 |
| CVE-2025-46337 | 2026-12-16 | ADOdb ADOdb |  | 0.016 |
| CVE-2024-38474 | 2026-12-16 | Apache HTTP Server |  | 0.044 |
| CVE-2024-25608 | 2026-12-16 | Liferay Portal and DXP |  | 0.021 |
| CVE-2024-37152 | 2026-12-16 | Argo Project Argo CD |  | 0.200 |
| CVE-2023-45648 | 2026-12-16 | Apache Tomcat |  | 0.278 |
| CVE-2022-0342 | 2026-12-16 | Zyxel Multiple Firewalls |  | 0.998 |
| CVE-2026-142383 | 2026-12-16 | Fortinet FortiWeb |  | 0.759 |
| CVE-2026-131524 | 2026-12-16 | Cisco Secure Firewall Adaptive Security Appliance (ASA) Software and Secure Firewall Threat Defense (FTD) Software |  | 0.098 |
| CVE-2026-145705 | 2026-12-16 | Microsoft Windows |  | 0.808 |
| CVE-2026-142119 | 2026-12-15 | ONLYOFFICE Workspace |  | 0.341 |
| CVE-2026-123903 | 2026-12-15 | Broadcom VMware vCenter Server |  | 0.860 |

## 4. KEV 近 30 天新增但 EPSS < 0.1（EPSS 落後，勿依 EPSS 降級）：42 筆

| CVE | KEV 日期 | 產品 | EPSS |
|---|---|---|---|
| CVE-2026-145459 | 2026-12-22 | Apple iOS and iPadOS | 0.004 |
| CVE-2026-138442 | 2026-12-22 | ServiceNow ServiceNow AI Platform | 0.016 |
| CVE-2026-155117 | 2026-12-18 | Mitel MiCollab | 0.006 |
| CVE-2026-155112 | 2026-12-18 | Mitel MiCollab | 0.031 |
| CVE-2026-155111 | 2026-12-18 | Mitel MiCollab | 0.017 |
| CVE-2026-152079 | 2026-12-18 | Acronis Acronis Backup | 0.035 |
| CVE-2026-152070 | 2026-12-18 | Acronis Acronis Backup | 0.010 |
| CVE-2026-146888 | 2026-12-18 | Mitel MiCollab | 0.038 |
| CVE-2026-146879 | 2026-12-18 | Mitel MiCollab | 0.014 |
| CVE-2026-146868 | 2026-12-18 | Mitel MiCollab and MiVoice | 0.025 |
| CVE-2026-146859 | 2026-12-18 | Mitel MiCollab | 0.032 |
| CVE-2026-146857 | 2026-12-18 | Mitel MiCollab | 0.015 |
| CVE-2026-154269 | 2026-12-17 | Drupal Core | 0.017 |
| CVE-2026-151754 | 2026-12-17 | Barracuda Networks Email Security Gateway (ESG) | 0.028 |
| CVE-2026-133146 | 2026-12-17 | Ping Identity PingAM | 0.029 |
| CVE-2026-58073 | 2026-12-16 | Veeam Service Provider Console | 0.016 |
| CVE-2026-58072 | 2026-12-16 | Veeam Service Provider Console | 0.014 |
| CVE-2026-41225 | 2026-12-16 | F5 BIG-IP | 0.009 |
| CVE-2026-131524 | 2026-12-16 | Cisco Secure Firewall Adaptive Security Appliance (ASA) Software and Secure Firewall Threat Defense (FTD) Software | 0.098 |
| CVE-2026-120017 | 2026-12-16 | SAP NetWeaver AS ABAP and ABAP Platform | 0.013 |
| CVE-2025-46337 | 2026-12-16 | ADOdb ADOdb | 0.016 |
| CVE-2025-4576 | 2026-12-16 | Liferay Portal and DXP | 0.035 |
| CVE-2024-38474 | 2026-12-16 | Apache HTTP Server | 0.044 |
| CVE-2024-3157 | 2026-12-16 | Google Chromium | 0.019 |
| CVE-2024-25608 | 2026-12-16 | Liferay Portal and DXP | 0.021 |
| CVE-2022-32793 | 2026-12-16 | Apple Multiple Products | 0.022 |
| CVE-2022-26771 | 2026-12-16 | Apple Multiple Products | 0.028 |
| CVE-2026-0342 | 2026-12-10 | Palo Alto Networks PAN-OS | 0.043 |
| CVE-2026-52910 | 2026-12-09 | Linux Kernel | 0.007 |
| CVE-2026-23871 | 2026-12-09 | Meta Platforms WhatsApp | 0.027 |
| CVE-2026-144435 | 2026-12-09 | F5 AI Guardrails and Red Team | 0.051 |
| CVE-2026-87887 | 2026-12-03 | Acronis Acronis Backup | 0.049 |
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
