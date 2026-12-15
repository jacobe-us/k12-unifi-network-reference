# K-12 UniFi Network Reference & School GRC Toolkit

A sanitized, real-world-based reference for documenting and assessing a **K-12 school network built on UniFi** (UDM-class gateway, zone-based firewall), plus a **governance, risk and compliance (GRC) toolkit** that maps network controls to the frameworks and laws U.S. schools actually answer to.

Everything about the example school is **fictional**. The structure, the kinds of settings recorded and the kinds of findings are taken from a real assessment of a small K-8 charter school; all names, addresses, IPs, SSIDs, device names and counts have been changed. See [SANITIZATION.md](SANITIZATION.md).

## Follow one change from finding to verification

Start with the [logical topology](example-school/topology.md). Follow the shared student and staff network into the [gap assessment](example-school/07-gap-assessment.md), then use the [change worksheet](grc/change-workbook.md) to plan a pilot and record the outcome. Keep completed worksheets private.

For managed iPads, pair the network checks with the [Mosyle network and filtering baseline](https://github.com/jacobe-us/k12-mosyle-ipad-baseline/blob/main/docs/network-and-filtering.md).

## Who this is for

- School IT staff and MSP technicians who inherit a UniFi network and need to document it
- Tech directors preparing for a cyber-insurance renewal, a board report or a K12 SIX / CISA self-assessment
- Anyone who wants a worked example of turning a firewall config into a prioritized, framework-referenced remediation plan

## Contents

### Part 1 – Worked example: "Northwind Academy" (fictional K-8)

| # | File | What it shows |
|---|---|---|
| – | [example-school/README.md](example-school/README.md) | Site summary and what is intentionally not recorded |
| 1 | [01-internet-wan.md](example-school/01-internet-wan.md) | Dual-WAN failover, gateway port map |
| 2 | [02-networks-vlans.md](example-school/02-networks-vlans.md) | VLAN / subnet table, RADIUS |
| 3 | [03-wifi.md](example-school/03-wifi.md) | SSID → VLAN mapping |
| 4 | [04-firewall-zones.md](example-school/04-firewall-zones.md) | Zone membership, zone matrix, built-in policies |
| 5 | [05-routing-vpn.md](example-school/05-routing-vpn.md) | Routing table, WireGuard / Teleport |
| 6 | [06-devices.md](example-school/06-devices.md) | Gateways, switch topology, AP inventory |
| 7 | [07-gap-assessment.md](example-school/07-gap-assessment.md) | Findings scored against CIS Controls v8.1, K12 SIX, CISA CPGs, NIST CSF 2.0, FERPA, CIPA |

### Part 2 – School GRC toolkit

| File | Use it to |
|---|---|
| [grc/01-compliance-primer.md](grc/01-compliance-primer.md) | Understand which laws, programs and frameworks apply to a U.S. (and Minnesota) school and what each one actually asks of IT |
| [grc/02-framework-crosswalk.md](grc/02-framework-crosswalk.md) | Map each network/IT control to CIS v8.1, NIST CSF 2.0, CISA CPGs, K12 SIX, and the legal driver |
| [grc/03-self-assessment.md](grc/03-self-assessment.md) | Score your own school (blank checklist, evidence column, remediation plan template) |

## How to use this for your own school

1. Copy `example-school/` and replace the values with your site's (keep the private copy private – see below).
2. Fill in [grc/03-self-assessment.md](grc/03-self-assessment.md) from that documentation.
3. Use [grc/02-framework-crosswalk.md](grc/02-framework-crosswalk.md) to cite the right control for each gap.
4. Turn the gaps into a remediation plan ordered by effort × impact, like section "Prioritized remediation plan" in the worked example.

> **Your real documentation is security-sensitive.** A real network map tells an attacker where the servers, cameras and management interfaces are. Keep it in a private repo or document store with limited access, and never commit passwords, PSKs, RADIUS secrets, VPN keys, API tokens or client MAC addresses.

## Accuracy notes

- Control IDs (CIS v8.1 safeguards, NIST CSF 2.0 subcategories) are given as a convenience. Check them against the official documents before quoting them in a formal report.
- K12 SIX and CISA CPG numbering changes between editions (K12 SIX updates yearly; CISA released CPG 2.0 in December 2025), so this repo references them **by protection/goal name**.
- The legal summaries are plain-English orientation for IT staff, **not legal advice**. Confirm obligations with your school's attorney, data-practices compliance official, or E-Rate consultant.
- Snapshot of law and guidance: December 2026.

## License

Documentation is licensed under [CC BY 4.0](LICENSE). Use it, adapt it, share it – just give credit.

## Author

Jacob Engel – IT Field Technician (Systems & Network Administration), K-12 managed services.
