# Internet / WAN

## WAN connections

| ISP | Name | Interface | Gateway port | IPv4 | Role | Notes |
|---|---|---|---|---|---|---|
| Primary ISP (business fiber/cable) | Internet 1 | WAN1 | Port 9 (GbE) | `203.0.113.2` (static, `/28`) | Primary | Default gateway `203.0.113.14` |
| Secondary ISP (cable/cellular) | WAN BACKUP | WAN3 | Port 8 (GbE) | `198.51.100.47` (DHCP) | Failover | Next hop `198.51.100.1`, route metric 200 |

- **WAN mode:** Failover only (not load balancing)
- **SLA monitoring:** Auto on both WANs
- **Automatic speed test:** Daily, outside school hours
- An unused "Internet 2" interface also appears in the External zone (pre-provisioned).

## Gateway ports (UDM Pro Max)

| Port | Assignment | Speed | Connected to |
|---|---|---|---|
| 1–7 | Unassigned | Auto | – |
| 8 | WAN3 | GbE | Secondary ISP |
| 9 | WAN1 | GbE | Primary ISP |
| 10 | Unassigned | Auto | – |
| 11 | LAN uplink | SFP+ (running at GbE) | CORE-A port 20 |

> Observation: the LAN uplink negotiates at 1 GbE on an SFP+ port while the core runs 10 GbE. Worth checking the module/DAC.
