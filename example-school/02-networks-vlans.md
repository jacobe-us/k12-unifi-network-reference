# Networks / VLANs

All networks are routed by the UDM. No IPv6 prefixes are assigned on LAN networks.

| Name | VLAN | Subnet | DHCP | Firewall zone | Purpose |
|---|---|---|---|---|---|
| Default (legacy) | 1 | `192.168.1.0/24` | Server | Internal | Native/default network; gateway LAN IP `192.168.1.1` |
| Content Filter | 5 | `10.20.5.0/24` | Server | Internal | Cloud content-filter appliance |
| WAN Failover | 6 | `192.168.6.0/24` | None | Hotspot | Failover hand-off segment |
| Voice | 30 | `10.20.30.0/24` | Server | Internal | VoIP desk phones |
| Building Automation | 40 | `10.20.40.0/29` | Server | Internal | HVAC controllers |
| School | 100 | `10.20.100.0/23` | Server | Internal | **Students and staff** (both SSIDs) |
| Servers | 110 | `10.20.110.0/24` | Server | Internal | Hypervisor, VMs, RADIUS `10.20.110.10` |
| Management | 120 | `10.20.120.0/24` | Server | Internal | Switch, AP and camera management |
| Physical Security | 130 | `10.20.130.0/24` | Server | Internal | Access control / alarm panels |
| Guest | 200 | `10.20.200.0/24` | Server | Hotspot | Guest Wi-Fi with captive portal |

## Global switch settings (Networks page)

- Spanning Tree: STP / RSTP / Disabled – *selection not yet recorded*
- Also present: Rogue DHCP Server Detection, Jumbo Frames, 802.1X Control, IGMP Snooping, L3 Network Isolation (ACL), Device Isolation (ACL), Gateway mDNS Proxy – *states not yet recorded*

## RADIUS

| Name | Authentication | Accounting |
|---|---|---|
| School RADIUS (NPS) | `10.20.110.10:1812` | `10.20.110.10:1813` |
| UniFi Integrated | UDM:1812 | UDM:1813 |

Shared secrets are not stored here.
