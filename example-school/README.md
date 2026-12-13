# Northwind Academy – UniFi Network Documentation (fictional example)

> **Fictional.** Northwind Academy is an invented K-8 charter school used to show what a complete, read-only network snapshot looks like. Values are made up; the structure and findings mirror a real assessment. See [../SANITIZATION.md](../SANITIZATION.md).

Read-only snapshot of the UniFi Network configuration, taken from the UniFi Site Manager console. Nothing was changed while documenting.

| Item | Value |
|---|---|
| School type | K-8 public charter, one building, ~400 students |
| Snapshot date | YYYY-MM-DD |
| Gateway | UDM Pro Max, LAN IP `192.168.1.1` |
| UniFi Network / UniFi OS | 11.x / 6.x |
| Firewall model | Zone-Based Firewall (site auto-migrated from legacy rules) |
| UniFi network devices | 2 gateways · 7 switches · 28 access points |
| Other UniFi devices | ~50 Protect cameras / NVR (not listed) |
| Documented by | IT field technician, managed service provider |

## Contents

1. [Internet / WAN](01-internet-wan.md)
2. [Networks / VLANs, switching and RADIUS](02-networks-vlans.md)
3. [WiFi (SSIDs)](03-wifi.md)
4. [Firewall zones and policies](04-firewall-zones.md)
5. [Routing and VPN](05-routing-vpn.md)
6. [Device inventory](06-devices.md)
7. [Gap assessment](07-gap-assessment.md)

## What is deliberately NOT recorded

- Wi-Fi passphrases, RADIUS shared secrets, WireGuard keys and peer configs
- Admin usernames, API tokens, UniFi site IDs / console URLs
- Client MAC addresses and client names
- Serial numbers and license keys

Secrets belong in the password manager, not in Git.

## Known gaps / to-do (typical for a first pass)

These live inside each item's edit panel and were not captured in a read-only pass:

- [ ] Per-SSID security mode (WPA2/WPA3, Enterprise vs PSK), PMF, band steering, hidden/visible
- [ ] Per-VLAN DHCP ranges, lease times, DNS servers, DHCP options
- [ ] Switch port profiles and per-port VLAN assignments
- [ ] NAT rule details and hotspot post-authorization subnets
- [ ] On/off state of IGMP snooping, mDNS proxy, rogue-DHCP detection, 802.1X control, L3 isolation

## Updating

When something changes in the console, update the matching file and commit with a message that says what changed and why, for example `wifi: move NWA-Devices to IoT VLAN`.
