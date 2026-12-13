# Framework Crosswalk – School Network & IT Controls

One row per practical control. Use the left columns to decide **what to do**, the right columns to **cite why** in a report, board memo, insurance questionnaire or E-Rate audit.

> CIS v8.1 safeguard numbers and NIST CSF 2.0 subcategories are listed as a convenience – verify against the official documents before formal use. K12 SIX and CISA CPG items are referenced **by name** because their numbering changes between editions (K12 SIX 2026; CISA CPG 2.0, Dec. 2025).

**IG** = CIS Implementation Group (IG1 = essential hygiene, IG2 = larger/more sensitive environments).

## A. Network architecture

| Control | What "good" looks like in a school | CIS v8.1 (IG) | NIST CSF 2.0 | CISA CPG | K12 SIX | Legal driver |
|---|---|---|---|---|---|---|
| Segment networks by role | Separate VLANs **and firewall zones** for students, staff, servers, management, facilities (cameras/HVAC/doors), voice, IoT, guest | 12.2 (IG2), 3.12 (IG2) | PR.IR-01 | Network segmentation | Network segmentation | FERPA (reasonable methods); MN 13.32 |
| Filter between segments | Default-deny between zones; explicit allows for AD/DNS/print/RADIUS | 13.4 (IG2) | PR.IR-01 | Network segmentation | Network segmentation | – |
| Isolate guest | Captive portal; block RFC 1918 after auth; client isolation | 12.2 (IG2) | PR.IR-01 | Network segmentation | – | CIPA (if minors use guest) |
| Isolate IoT | Internet-only zone; mDNS proxy for casting; no PSK on server VLANs | 12.2, 13.4 (IG2) | PR.IR-01, ID.AM-01 | Network segmentation | Network segmentation | – |
| Protect management plane | Management VLAN reachable only from IT sources/VPN admins; no mgmt UI on user VLANs | 4.2, 4.6 (IG1); 12.3 (IG2) | PR.PS-01, PR.AA-05 | Secure configuration | – | – |
| Secure Wi-Fi | Staff on WPA2/WPA3-Enterprise (RADIUS); students Enterprise or per-device PSK; PMF on | 12.6 (IG2) | PR.AA-03 | – | – | FERPA |
| Network resilience | Dual WAN / failover; core without single daisy-chain points | 12.2 (IG2) | PR.IR-03 | – | – | – |

## B. Filtering and threat prevention

| Control | What "good" looks like | CIS v8.1 | NIST CSF 2.0 | CISA CPG | K12 SIX | Legal driver |
|---|---|---|---|---|---|---|
| Content filtering for minors | Filter enforced on **every** SSID and wired port minors use, and on school devices off-campus per policy; test results kept | 9.3 (IG2) | PR.PS-05 | – | Block malicious web content | **CIPA / E-Rate** |
| DNS filtering | Protective DNS on all networks | 9.2 (IG1) | DE.CM-01 | – | Block malicious web content | – |
| IDS/IPS | Gateway IPS at least in detect mode, alerts reviewed | 13.3 (IG2) | DE.CM-01 | – | Sanitize network traffic | – |
| Email security | SPF/DKIM/DMARC; phishing protection | 9.5 (IG2), 9.6 | PR.PS-05 | Email security | Email security | – |
| Endpoint protection / EDR | EDR on staff Windows/Mac; managed Chromebooks | 10.1 (IG1) | DE.CM-09 | – | EDR | Cyber insurance |

## C. Identity and access

| Control | What "good" looks like | CIS v8.1 | NIST CSF 2.0 | CISA CPG | K12 SIX | Legal driver |
|---|---|---|---|---|---|---|
| MFA for admins | MFA on UniFi console, M365/Google admin, SIS admin, hypervisor | 6.5 (IG1) | PR.AA-03 | MFA | MFA | Cyber insurance |
| MFA for remote access | VPN/remote tools require MFA | 6.4 (IG1) | PR.AA-03 | MFA | MFA | Cyber insurance |
| MFA for staff email/SIS | All staff with access to student records | 6.3 (IG1) | PR.AA-03 | MFA | MFA | FERPA |
| Account inventory & offboarding | Quarterly review; same-day disable on separation; MSP tech accounts included | 5.1, 5.3 (IG1) | PR.AA-01, PR.AA-05 | Account revocation | Account management | FERPA; MN 13.32 |
| Least privilege | Separate admin accounts; no daily-use admin | 5.4 (IG1) | PR.AA-05 | Separate user/privileged accounts | – | – |
| Remote access restricted | VPN peers inventoried; VPN zone limited to what admins need | 13.5 (IG2) | PR.AA-05, PR.IR-01 | – | – | – |

## D. Assets, configuration and vulnerabilities

| Control | What "good" looks like | CIS v8.1 | NIST CSF 2.0 | CISA CPG | K12 SIX | Legal driver |
|---|---|---|---|---|---|---|
| Hardware inventory | Gateways, switches, APs, cameras, servers listed with location and mgmt IP | 1.1 (IG1) | ID.AM-01 | Asset inventory | Asset inventory | – |
| Software / SaaS inventory | Approved app list with DPA status | 2.1 (IG1) | ID.AM-02 | – | Vendor risk | COPPA; MN 13.32; FERPA |
| Network documentation | Topology, addressing, VLAN/SSID/firewall docs kept current | 12.4 (IG2) | ID.AM-03 | – | – | – |
| Firmware / patching | Network gear and servers on current firmware; defined cadence | 7.3, 7.4 (IG1), 12.1 (IG1) | PR.PS-02, ID.RA-01 | Patch known exploited vulns | Patch management | Cyber insurance |
| Secure configuration | Default creds changed; unused services off; config standard written down | 4.1, 4.2 (IG1) | PR.PS-01 | Change default passwords | – | – |

## E. Logging, detection and response

| Control | What "good" looks like | CIS v8.1 | NIST CSF 2.0 | CISA CPG | K12 SIX | Legal driver |
|---|---|---|---|---|---|---|
| Central logs | Gateway, firewall, AD/IdP, M365/Google logs to a collector | 8.2 (IG1) | DE.CM-01, DE.AE-03 | Log collection | Logging | MN 13.055 (investigate breaches) |
| Log retention | ≥ 90 days searchable | 8.3 (IG1), 8.10 (IG2) | DE.AE-03 | Secure log storage | Logging | MN 13.055 |
| Flow logs | NetFlow/flow data for the gateway | 13.6 (IG2) | DE.CM-01 | – | – | – |
| Incident response plan | Written plan with contacts, MSP role, **72-hour MN report**, insurer hotline | 17.1–17.3 (IG1) | RS.MA-01, RS.CO-02 | Incident response plans | Incident response | **MN 16E.36**; MN 13.055 |
| Threat sharing | Member of K12 SIX and/or MS-ISAC | 17.2 (IG1) | ID.RA-02 | – | Threat intel | – |

## F. Recovery

| Control | What "good" looks like | CIS v8.1 | NIST CSF 2.0 | CISA CPG | K12 SIX | Legal driver |
|---|---|---|---|---|---|---|
| Backups | Automated, includes network-device configs, SIS/file data, tenant data | 11.1, 11.2 (IG1) | PR.DS-11 | System backups | Backups | Cyber insurance |
| Isolated copy | Offline/immutable or off-site copy | 11.4 (IG1) | PR.DS-11 | System backups | Backups | Cyber insurance |
| Restore testing | Restore tested at least yearly, documented | 11.5 (IG2) | RC.RP-03 | – | Backups | – |

## G. Governance

| Control | What "good" looks like | CIS v8.1 | NIST CSF 2.0 | CISA CPG 2.0 | K12 SIX | Legal driver |
|---|---|---|---|---|---|---|
| Named risk owner | Board-visible owner of cyber risk | – | GV.RR-01, GV.RR-02 | Governance | Leadership | – |
| Policies | AUP, internet safety (CIPA), privacy/vendor, IR, backup | – | GV.PO-01 | Governance | – | CIPA; FERPA |
| Risk register | Gaps tracked with owner and date | – | GV.RM, ID.RA-06 | Governance | Self-assessment | – |
| Vendor risk management | DPAs, security terms in contracts, MSP obligations defined | 15.1 (IG1), 15.2 (IG2) | GV.SC-01…10 | Vendor/supplier cybersecurity | Vendor risk | **MN 13.32** (contract safeguards); FERPA; COPPA |
| Security awareness | Annual staff training, phishing simulations | 14.1 (IG1) | PR.AT-01 | Cybersecurity training | Training | CIPA (student online-safety education) |
| Annual review | Self-assessment + board report + tabletop | – | GV.OV-01, ID.IM-01 | Governance | Self-assessment | – |
