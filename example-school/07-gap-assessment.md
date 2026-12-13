# Gap Assessment – Northwind Academy (fictional worked example)

**Scope:** the UniFi network configuration documented in files 01–06.
**Method:** settings read from the UniFi console only; nothing changed. Items that can't be judged from the console are marked *Unverified* and need follow-up.
**Frameworks:** CIS Controls v8.1 (IG1/IG2) · K12 SIX Essential Cybersecurity Protections (2026) · CISA Cross-Sector CPGs 2.0 · NIST CSF 2.0 · FERPA · CIPA/E-Rate · Minnesota Government Data Practices Act. See the [framework crosswalk](../grc/02-framework-crosswalk.md) for how these relate.

> Control IDs are a convenience; verify against the official documents before quoting them in a formal report.

**Status key:** ✅ Met · 🟡 Partial · ❌ Gap · ❔ Unverified

## Summary

| # | Area | Status | One-line finding |
|---|---|---|---|
| 1 | Segmentation between internal VLANs | ❌ | Internal → Internal is Allow All |
| 2 | Students separated from staff | ❌ | Both SSIDs land on VLAN 100 |
| 3 | IoT devices isolated | ❌ | NWA-Devices lands on the Servers VLAN |
| 4 | Management plane protected | 🟡 | Dedicated VLAN exists but is reachable from every internal VLAN |
| 5 | Content / threat filtering (CIPA) | 🟡 | Filter appliance present; enforcement on every SSID not verified; gateway IPS off |
| 6 | Remote access | 🟡 | WireGuard (no MFA) open on WAN; VPN → everything is Allow All |
| 7 | Logging and monitoring | 🟡 | Uptime monitoring only; no syslog/SIEM retention |
| 8 | Admin accounts and MFA | ❔ | Console admin list and MFA not checked |
| 9 | Wireless security | ❔ | RADIUS exists; per-SSID WPA mode not recorded |
| 10 | Configuration backups | ❔ | Auto-backup and off-device copy not confirmed |
| 11 | Guest isolation | ✅ | Hotspot zone blocked from private ranges after portal auth |
| 12 | Asset inventory and documentation | ✅ | Files 01–06 |
| 13 | Firmware current | ✅ | Gateway, switches and APs up to date |
| 14 | Internet resilience | ✅ | Dual-WAN failover with SLA checks |

## Detailed findings

### 1. Flat internal network ❌ – highest priority

**Finding.** Eight networks sit in the Internal zone with Internal → Internal = Allow All and no custom block rules.

**Risk.** A compromised student Chromebook can reach servers, switch/AP/camera management, door-access panels and HVAC controllers. Lateral movement across a flat network is the usual way ransomware spreads through a school.

**References.** CIS 12.2 (IG2), 13.4 (IG2), 3.12 (IG2), 4.2 (IG1) · NIST CSF PR.IR-01 · CISA CPG: network segmentation · K12 SIX: network segmentation.

**Fix – target zone layout**

| Zone | Networks | Allowed to |
|---|---|---|
| Users | Students, Staff (after split) | Internet; Servers only on required ports (AD, DNS, print, RADIUS) |
| Servers | Servers | Internet; other zones as needed |
| Management | Management, Default (legacy) | Reachable only from IT workstation, Servers, VPN admins |
| Facilities | Physical Security, Building Automation | Internet/vendor cloud only; reachable from IT only |
| Voice | Voice | SIP provider / call server only |
| IoT | New IoT VLAN | Internet only, plus specific allows (mDNS proxy for casting) |

Build in a maintenance window: allow rules first, block rules second, then test from each SSID.

### 2. Students and staff share a VLAN ❌

**Finding.** NWA-Students and NWA-Staff both map to VLAN 100.
**Risk.** Students share a broadcast domain with staff devices that open student records; role-based network policy isn't possible.
**References.** CIS 3.12, 12.2 · NIST CSF PR.AA-05, PR.IR-01 · FERPA (reasonable methods to protect education records) · MN Stat. 13.32 (educational data).
**Fix.** New Staff VLAN, or one 802.1X SSID with RADIUS dynamic VLAN assignment; firewall Students → Staff.

### 3. IoT SSID on the server VLAN ❌

**Finding.** NWA-Devices (PSK) drops devices onto the Servers VLAN.
**Risk.** Anyone with the shared passphrase gets a foothold next to the hypervisor and RADIUS server.
**References.** CIS 12.2, 13.4 · NIST CSF PR.IR-01 · K12 SIX segmentation.
**Fix.** Dedicated IoT VLAN in an internet-only zone; rotate the PSK.

### 4. Management plane reachable 🟡

**Finding.** Management VLAN exists, but because of finding 1 any internal client can reach switch/AP/camera management. The gateway's LAN IP sits on the legacy default VLAN.
**References.** CIS 4.2, 4.6 (IG1), 12.3 (IG2) · NIST CSF PR.PS-01, PR.AA-05.
**Fix.** Restrict Management VLAN and gateway UI to IT sources; retire or lock down VLAN 1.

### 5. Content and threat filtering 🟡

**Finding.** Content-filter appliance present, but enforcement on every SSID isn't verified. Gateway IPS / threat signatures are off.
**References.** CIS 9.2 (IG1), 9.3 (IG2), 13.3 (IG2) · NIST CSF DE.CM-01 · K12 SIX: block malicious web content · **CIPA** (required for E-Rate internet/internal-connections discounts).
**Fix.** Test filtering from each SSID and document results (keeps CIPA evidence). Turn on IPS at least in detect mode.

### 6. Remote access 🟡

**Finding.** WireGuard on UDP 51820 open to the internet; VPN zone is Allow All to everything; peer list not reviewed.
**References.** CIS 6.4 (IG1), 13.5 (IG2) · NIST CSF PR.AA-03 · CISA CPG: MFA · K12 SIX: MFA.
**Fix.** Remove unused peers; restrict VPN → Internal to admin needs; use an MFA-backed method (Teleport/identity provider) for anything sensitive.

### 7. Logging and monitoring 🟡

**Finding.** External ICMP monitoring only; no syslog/SIEM forwarding.
**References.** CIS 8.2, 8.3 (IG1), 13.6 (IG2) · NIST CSF DE.CM-01, DE.AE-03 · CISA CPG: log collection · **MN Stat. 16E.36** (72-hour incident reporting – you can't report what you can't see).
**Fix.** Remote syslog to a collector; ≥ 90 days retention.

### 8. Admin accounts and MFA ❔

**Check.** Who can administer the site (including all MSP techs), MFA enforced, dormant accounts, break-glass account.
**References.** CIS 5.1, 5.3, 6.5 (IG1) · NIST CSF PR.AA-01/03 · CISA CPG: MFA · K12 SIX: MFA.

### 9. Wireless security ❔

**Check.** WPA mode per SSID, PMF, whether Staff uses RADIUS.
**Target.** Staff WPA2/WPA3-Enterprise; students Enterprise or per-device PSK; guest on portal (in place).
**References.** CIS 12.6 (IG2) · NIST CSF PR.AA-03.

### 10. Configuration backups ❔

**Check.** Auto-backup on, retention count, off-device copy.
**References.** CIS 11.1–11.4 (IG1) · NIST CSF PR.DS-11, RC.RP · K12 SIX: backups.

### 11–14. Done well ✅

- Guest in a Hotspot zone with post-auth blocks on RFC 1918 and multicast
- Dual-WAN failover with SLA checks and a daily speed test
- Separate Management, Voice, Security and HVAC VLANs already exist – good groundwork for zoning
- RADIUS in place
- Firmware current (CIS 7.3/7.4, 12.1)
- Network documented (CIS 1.1, 12.4 · NIST CSF ID.AM-03)

### Minor

- Rename any AP that carries a staff name to room/location only.
- Decide the fate of the "legacy" default VLAN.
- Break the MDF switch daisy chain when hardware allows.

## Prioritized remediation plan

| # | Action | Effort | Impact | References |
|---|---|---|---|---|
| 1 | Restrict Management VLAN and gateway UI to IT sources | Low | High | CIS 4.2, 4.6, 12.3 |
| 2 | Move NWA-Devices to an internet-only IoT VLAN; rotate PSK | Low | High | CIS 12.2, 13.4 |
| 3 | Confirm MFA on every console admin; remove stale admins | Low | High | CIS 5.3, 6.5; CPG MFA |
| 4 | Test content filtering from every SSID; enable IPS (detect) | Low | High (CIPA) | CIS 9.2, 13.3; CIPA |
| 5 | Facilities zone for Security/HVAC/Voice, no inbound from users | Med | High | CIS 12.2, 13.4 |
| 6 | Split staff from students | Med | High | CIS 3.12; FERPA; MN 13.32 |
| 7 | Replace Internal "Allow All" with zone rules | Med–High | Very high | CIS 12.2, 13.4; CSF PR.IR-01 |
| 8 | Remote syslog + 90-day retention | Low | Med | CIS 8.2, 8.3; MN 16E.36 |
| 9 | WireGuard peer review; restrict VPN → Internal | Low | Med | CIS 6.4, 13.5 |
| 10 | Confirm auto-backup + off-device copy | Low | Med | CIS 11.1–11.4 |
| 11 | Record SSID security, DHCP scopes, port profiles | Low | Med | CIS 1.1, 12.4 |

## Next steps outside the network

- Complete the **K12 SIX District Self-Assessment** (CISA recommends it as a first step).
- Join **K12 SIX** and/or **MS-ISAC** for threat sharing.
- Make sure the school knows how to file a **Minnesota cyber-incident report** (MNIT/BCA, within 72 hours) – see the [compliance primer](../grc/01-compliance-primer.md).
- Compare this plan with the school's **cyber-insurance questionnaire**, which often sets the practical bar (MFA, EDR, backups, segmentation).
