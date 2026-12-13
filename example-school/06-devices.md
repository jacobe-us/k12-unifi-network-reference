# Device inventory (UniFi Network devices)

Management network: Management VLAN 120 (`10.20.120.0/24`). 37 network devices: 2 gateways, 7 switches, 28 APs. Protect cameras/NVR are inventoried separately.

## Gateways

| Name | IP | Uplink |
|---|---|---|
| NWA-UDM (UDM Pro Max) | `192.168.1.1` | Primary ISP (WAN1) |
| NWA-GW2 | `169.254.x.3` | Internal link to NWA-UDM |

## Switches and topology

| Name | IP | Uplink speed | Upstream |
|---|---|---|---|
| CORE-A | `10.20.120.2` | SFP+ (1 GbE) | UDM port 11 |
| CORE-B | `10.20.120.3` | SFP+ (10 GbE) | CORE-A port 25 |
| MDF-SW1 | `10.20.120.11` | 2.5 GbE | CORE-A port 24 |
| MDF-SW2 | `10.20.120.12` | SFP+ (10 GbE) | MDF-SW1 port 52 |
| MDF-SW3 | `10.20.120.13` | SFP+ (10 GbE) | MDF-SW2 port 52 |
| IDF1-SW1 | `10.20.120.21` | SFP+ (10 GbE) | CORE-B port 26 |
| IDF2-SW1 | `10.20.120.31` | SFP+ (10 GbE) | CORE-B port 28 |

```
UDM Pro Max (p11)
└── CORE-A
    ├── p25 → CORE-B
    │   ├── p26 → IDF1-SW1  → 7 APs (west wing, library, office, gym)
    │   ├── p28 → IDF2-SW1  → 8 APs (east wing)
    │   └── p1–p13 → 13 APs (2.5 GbE, main hallway classrooms)
    └── p24 → MDF-SW1
        └── p52 → MDF-SW2
            └── p52 → MDF-SW3   (servers, phones, cameras)
```

> Observation: MDF-SW1 → MDF-SW2 → MDF-SW3 is a daisy chain. A failure of MDF-SW1 takes down everything behind it.

## Access points

Naming convention: `AP-<room>-<location>` – **no staff names** (staff names go stale and leak identities).

| Name | IP | Uplink | Upstream |
|---|---|---|---|
| AP-100-ITROOM | `10.20.120.101` | 2.5 GbE | CORE-B p1 |
| AP-102-HALL | `10.20.120.102` | 2.5 GbE | CORE-B p2 |
| AP-104 … AP-128 (11 classrooms) | `10.20.120.103–113` | 2.5 GbE | CORE-B p3–p13 |
| AP-200-LIBRARY | `10.20.120.121` | GbE | IDF1-SW1 p1 |
| AP-204-RESOURCE | `10.20.120.122` | GbE | IDF1-SW1 p2 |
| AP-206-HEALTH | `10.20.120.123` | GbE | IDF1-SW1 p3 |
| AP-CAFETERIA | `10.20.120.124` | GbE | IDF1-SW1 p4 |
| AP-FRONTOFFICE | `10.20.120.125` | GbE | IDF1-SW1 p5 |
| AP-GYM-N, AP-GYM-STAGE | `10.20.120.126–127` | GbE | IDF1-SW1 p6–p7 |
| AP-300 … AP-314 (8 classrooms) | `10.20.120.131–138` | GbE / 2.5 GbE | IDF2-SW1 |
