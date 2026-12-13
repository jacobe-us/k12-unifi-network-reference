# Routing and VPN

## Routing table

No BGP or OSPF. One static default route, one DHCP-learned backup default, the rest connected.

| Destination | Next hop | Interface | Type | Metric | Notes |
|---|---|---|---|---|---|
| `0.0.0.0/0` | `203.0.113.14` | Internet 1 | Static | 1 | Primary default |
| `0.0.0.0/0` | `198.51.100.1` | WAN BACKUP | DHCP | 200 | Failover default |
| `203.0.113.0/28` | – | Internet 1 | Connected | | Public block |
| `10.20.x.0/…` (8 networks) | – | LAN VLANs | Connected | | See [02-networks-vlans.md](02-networks-vlans.md) |
| `192.168.1.0/24`, `192.168.6.0/24` | – | Default, WAN Failover | Connected | | |
| `169.254.x.0/24` | – | – | Connected | | Internal link to second gateway |
| VPN subnets | – | WireGuard | Connected | | IPv4 + IPv6 |

## VPN

| Name | Type | Subnet |
|---|---|---|
| WireGuard Server 1 | WireGuard (UDP 51820, open on WAN) | `10.20.250.0/24` (+ ULA IPv6 /64) |
| Teleport | UniFi Teleport | `10.20.251.0/24` |

- No site-to-site VPNs or VPN clients.
- WireGuard peers and keys are not recorded here. **Peer list should be reviewed** – see gap assessment.
