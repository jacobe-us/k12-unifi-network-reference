# Sanitization notes

This repo is derived from a real network assessment. Before it was made public, everything that could identify the school, its people or its security layout was removed or replaced.

## What was changed

| Category | Treatment |
|---|---|
| School, district, MSP names | Replaced with fictional names ("Northwind Academy") |
| Public IPs / WAN blocks | Replaced with RFC 5737 documentation ranges (`203.0.113.0/24`, `198.51.100.0/24`) |
| Internal subnets and VLAN IDs | Renumbered into a new fictional plan; the *pattern* of the original (what shared a VLAN with what) is kept because it drives the findings |
| ISP and vendor product names | Generalized (for example "Primary ISP", "cloud content filter") |
| SSIDs | Renamed |
| Device names and IPs | Renamed; AP names use room/location only |
| Staff and teacher names | Removed entirely |
| Device and client counts | Rounded or changed |
| Software versions | Generalized to major version |
| Room numbers, building areas | Invented |
| Secrets (PSKs, RADIUS secrets, VPN keys, MACs) | Never recorded in the first place |

## Checklist for sanitizing your own docs before publishing

- [ ] Search for the school/district name, abbreviations, mascot, city and street names
- [ ] Search for staff, student and vendor-contact names (AP and switch names are a common leak)
- [ ] Replace public IPs and ASN/ISP identifiers
- [ ] Renumber internal subnets and VLAN IDs
- [ ] Remove MAC addresses, serial numbers, license keys and console URLs/site IDs
- [ ] Remove passwords, PSKs, RADIUS shared secrets, VPN keys, API tokens, SNMP communities
- [ ] Round or change device and client counts
- [ ] Check screenshots and diagrams (EXIF, visible tabs, browser URLs)
- [ ] Check git history – sanitize *before* the first commit to a public repo, not after
- [ ] Have a second person review before switching the repo to public
