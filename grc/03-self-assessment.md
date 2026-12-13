# School Network & IT Self-Assessment

A fill-in checklist for a school (or an MSP assessing a client school). Copy this file into a **private** location before filling it in – a completed assessment is a roadmap of your weaknesses.

**How to score**

| Status | Meaning |
|---|---|
| ✅ Met | In place and you have evidence |
| 🟡 Partial | Exists but incomplete, or no evidence |
| ❌ Gap | Not in place |
| ❔ Unverified | Couldn't check yet |
| N/A | Doesn't apply (say why) |

**Priority** = Impact (H/M/L) × Effort (H/M/L). Start with High impact / Low effort.

Framework references for every row are in [02-framework-crosswalk.md](02-framework-crosswalk.md). A worked example is in [../example-school/07-gap-assessment.md](../example-school/07-gap-assessment.md).

---

## Assessment details

| Item | Value |
|---|---|
| School / site | |
| Assessor | |
| Date | |
| Scope | (e.g., network only / full IT) |
| Method | (console review / interviews / testing) |
| Funding context | E-Rate? ☐ Yes ☐ No · Cyber insurance? ☐ Yes ☐ No |

## A. Network architecture

| # | Question | Status | Evidence / notes |
|---|---|---|---|
| A1 | Students, staff, servers, management, facilities (cameras/HVAC/doors), voice, IoT and guest are on separate VLANs | | |
| A2 | Those VLANs are in separate **firewall zones** with default-deny between them (not "Allow All" internally) | | |
| A3 | Students and staff are on different networks | | |
| A4 | IoT/"gadget" devices are on an internet-only network, not on server or staff VLANs | | |
| A5 | Management interfaces (gateway, switches, APs, cameras, hypervisor) are reachable only from IT sources | | |
| A6 | Default/VLAN 1 is unused or locked down | | |
| A7 | Guest network is isolated from private ranges | | |
| A8 | Staff Wi-Fi uses WPA2/WPA3-Enterprise (RADIUS); PMF enabled | | |
| A9 | Student Wi-Fi uses Enterprise or per-device keys (not one shared PSK) | | |
| A10 | Internet has failover; core has no single daisy-chain failure points | | |

## B. Filtering and threat prevention

| # | Question | Status | Evidence / notes |
|---|---|---|---|
| B1 | Content filter enforced on **every** network minors use (tested from each SSID; results saved) | | |
| B2 | School devices are filtered off-campus (if required by your internet safety policy) | | |
| B3 | Board-adopted internet safety policy exists and the public meeting is documented (CIPA) | | |
| B4 | Protective DNS filtering on all networks | | |
| B5 | Gateway IPS/IDS enabled and alerts reviewed | | |
| B6 | Email has SPF, DKIM and DMARC (enforcing) | | |
| B7 | EDR/managed AV on all staff computers and servers | | |

## C. Identity and access

| # | Question | Status | Evidence / notes |
|---|---|---|---|
| C1 | MFA on every admin console (network, M365/Google, SIS, hypervisor, backup) | | |
| C2 | MFA on all remote access (VPN, remote tools) | | |
| C3 | MFA for all staff email and SIS | | |
| C4 | List of all admin accounts, including MSP technicians, reviewed in the last 90 days | | |
| C5 | Accounts disabled same day when staff leave | | |
| C6 | Admins use separate admin accounts | | |
| C7 | VPN peers/users inventoried; unused removed; VPN access limited to what's needed | | |
| C8 | Break-glass account exists, is documented and monitored | | |

## D. Assets, configuration and vulnerabilities

| # | Question | Status | Evidence / notes |
|---|---|---|---|
| D1 | Inventory of network devices with location, model, firmware, mgmt IP | | |
| D2 | Inventory of apps/SaaS holding student data, with data-privacy agreement status | | |
| D3 | Network documentation (topology, VLANs, SSIDs, firewall) is current | | |
| D4 | Firmware and OS patching on a defined schedule | | |
| D5 | Default passwords changed on all devices | | |

## E. Logging, detection and response

| # | Question | Status | Evidence / notes |
|---|---|---|---|
| E1 | Gateway/firewall logs sent to a central collector | | |
| E2 | Identity and email logs (M365/Google) retained and searchable | | |
| E3 | Logs kept ≥ 90 days | | |
| E4 | Written incident response plan with contacts, MSP role and insurer hotline | | |
| E5 | Plan includes state incident reporting (Minnesota: MNIT/BCA within **72 hours**, Minn. Stat. 16E.36) | | |
| E6 | Plan includes breach-notification steps (Minnesota: Minn. Stat. 13.055) | | |
| E7 | Tabletop exercise in the last 12 months | | |
| E8 | Member of K12 SIX and/or MS-ISAC | | |

## F. Recovery

| # | Question | Status | Evidence / notes |
|---|---|---|---|
| F1 | Network device configs backed up automatically | | |
| F2 | Server, file and SIS data backed up | | |
| F3 | Cloud tenant data (M365/Google) backed up | | |
| F4 | At least one offline/immutable or off-site copy | | |
| F5 | Restore tested in the last 12 months | | |

## G. Governance and privacy

| # | Question | Status | Evidence / notes |
|---|---|---|---|
| G1 | A named person owns cybersecurity risk and reports to the board at least yearly | | |
| G2 | Policies exist: acceptable use, internet safety, data privacy/vendor, incident response, backup | | |
| G3 | Risk register with owners and target dates | | |
| G4 | Vendor contracts include data-security terms and prohibit commercial use of student data (MN 13.32) | | |
| G5 | Parents notified of curriculum/testing/assessment tech providers with data access (MN 13.32) | | |
| G6 | Any remote access/monitoring of student school-issued devices is documented and limited to allowed purposes (MN 13.32) | | |
| G7 | K-8 apps vetted for COPPA before approval | | |
| G8 | Annual staff security-awareness training | | |
| G9 | Latest cyber-insurance questionnaire reviewed against this assessment | | |

---

## Summary

| Section | ✅ | 🟡 | ❌ | ❔ |
|---|---|---|---|---|
| A. Network architecture | | | | |
| B. Filtering & threat prevention | | | | |
| C. Identity & access | | | | |
| D. Assets & configuration | | | | |
| E. Logging & response | | | | |
| F. Recovery | | | | |
| G. Governance & privacy | | | | |

## Remediation plan

| # | Action | Item(s) | Owner | Effort | Impact | Target date | Status |
|---|---|---|---|---|---|---|---|
| 1 | | | | | | | |
| 2 | | | | | | | |
| 3 | | | | | | | |
| 4 | | | | | | | |
| 5 | | | | | | | |

## Sign-off

| Role | Name | Date |
|---|---|---|
| Assessor | | |
| School leader | | |
