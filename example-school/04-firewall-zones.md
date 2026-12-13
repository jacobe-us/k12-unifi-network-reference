# Firewall – Zone-Based Firewall

The site was auto-migrated from legacy rules to UniFi's Zone-Based Firewall. Around 85 policies appear in the zone view (mostly built-in), plus 3 NAT rules.

## Zones

| Zone | Members |
|---|---|
| Internal | Default (legacy), Content Filter, Voice, Building Automation, School, Servers, Management, Physical Security |
| External | Internet 1, Internet 2, WAN BACKUP |
| Gateway | The UDM itself |
| VPN | WireGuard Server 1 |
| Hotspot | Guest, WAN Failover |
| DMZ | (empty) |

## Zone matrix (source → destination)

| Source \ Dest | Internal | External | Gateway | VPN | Hotspot | DMZ |
|---|---|---|---|---|---|---|
| **Internal** | **Allow All** | Allow All | Allow All | Allow All | Allow All | Allow All |
| **External** | Allow Return | Allow Return | Allow Return | Allow Return | Allow Return | Allow Return |
| **Gateway** | Allow All | Allow All | – | Allow All | Allow All | Allow All |
| **VPN** | **Allow All** | Allow All | Allow All | Allow All | Allow All | Allow All |
| **Hotspot** | Allow Return | Allow All | Allow Return | Allow Return | Block All | Block All |
| **DMZ** | Allow Return | Allow All | Allow Return | Allow Return | Block All | Block All |

**Key point:** Internal → Internal is **Allow All**. Every internal VLAN – students, staff, servers, management, cameras, phones, HVAC – can reach every other one. This is the default after migration and is the single most important finding in the [gap assessment](07-gap-assessment.md).

## Custom policies

| Name | Action | Protocol | Source zone | Destination zone | Notes |
|---|---|---|---|---|---|
| Monitoring ICMP | Allow | ICMP | External | Gateway | Lets the MSP's external monitoring platform ping the gateway |

## Built-in policies (summary)

| Name | Action | Src → Dst | Detail |
|---|---|---|---|
| Allow DHCP / DNS / ICMP | Allow | Hotspot → Gateway | Guest basics |
| Allow Hotspot Portal (+ auth, redirects) | Allow | Hotspot → Gateway/External | Captive portal |
| Allow Public DNS | Allow | Hotspot → Multiple | |
| Allow Return Traffic | Allow | Multiple | Established / related |
| Allow WireGuard VPNs | Allow | External → Gateway | UDP 51820 |
| Allow mDNS | Allow | Multiple → Gateway | 5353 |
| IPv6 ND / RA / DHCPv6 | Allow | External → Gateway | |
| Block Blocked Clients | Block | Multiple → Gateway | A few blocked MACs |
| Block Invalid Traffic | Block | Multiple | |
| Block Unauthorized Traffic | Block | Hotspot → External | Before portal auth |
| Post-Authorization Restrictions | Block | Hotspot → Multiple | RFC 1918 + multicast |
| Zone-pair defaults | Allow/Block | Multiple | Per matrix above |

## Policy table counts

ACL 0 · DNS records 0 · Firewall ~85 · NAT 3 · Policy-based routes 0 · Port forwarding 0 · QoS 0 · Static routes 0
