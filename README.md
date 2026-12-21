# K-12 UniFi Network Reference & School GRC Toolkit

If a school has separate staff and student Wi-Fi names, are the two groups actually on different networks?

In this example, both SSIDs put clients on VLAN 100. The displays are on the server VLAN. Those are two things I'd want to know before changing any firewall rules.

I based this on a K–8 network review. Northwind Academy is fictional. See [what I changed before publishing](SANITIZATION.md).

## Trace a connection

1. Pick a device and follow it from the [SSID](example-school/03-wifi.md) to the [VLAN and zone](example-school/topology.md).
2. Compare the [firewall settings](example-school/04-firewall-zones.md) with [Ubiquiti's zone guide](https://help.ui.com/hc/en-us/articles/115003173168-Zone-Based-Firewalls-in-UniFi). Check the direction of the connection. If both devices are on the same subnet, check whether the traffic even crosses the gateway.
3. Read the [gap assessment](example-school/07-gap-assessment.md). Use the [change worksheet](grc/change-workbook.md) to record what worked before the change, what you tested afterward and how you'd back it out.

For managed iPads, pair the network checks with the [Mosyle network and filtering baseline](https://github.com/jacobe-us/k12-mosyle-ipad-baseline/blob/main/docs/network-and-filtering.md).

## Who this is for

- School IT staff and MSP technicians who inherit a UniFi network and need to document it
- Tech directors preparing for a cyber-insurance renewal, a board report or a K12 SIX / CISA self-assessment
- Administrators who need to explain which changes should come first and why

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
| [grc/01-compliance-primer.md](grc/01-compliance-primer.md) | Understand which laws, programs and frameworks apply to a U.S. (and Minnesota) school and what IT may need to document |
| [grc/02-framework-crosswalk.md](grc/02-framework-crosswalk.md) | Map each network/IT control to CIS v8.1, NIST CSF 2.0, CISA CPGs, K12 SIX, and the legal driver |
| [grc/03-self-assessment.md](grc/03-self-assessment.md) | Score your own school (blank checklist, evidence column, remediation plan template) |

## How to use this for your own school

1. Copy `example-school/` and replace the values with your site's (keep the private copy private – see below).
2. Fill in [grc/03-self-assessment.md](grc/03-self-assessment.md) from that documentation.
3. Use [grc/02-framework-crosswalk.md](grc/02-framework-crosswalk.md) to cite the right control for each gap.
4. Turn the gaps into a remediation plan ordered by effort × impact, like section "Prioritized remediation plan" in the worked example.

> Keep your completed worksheets and network diagrams private. Leave passwords, PSKs, RADIUS secrets, VPN keys, API tokens and client MAC addresses out of Git.

## Accuracy notes

- Before citing a control in a report, verify the ID and wording against the edition you're using. Start with the [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework) for the CSF references and [CIS Controls v8.1](https://www.cisecurity.org/controls/v8-1) for the safeguards.
- I use protection and goal names for K12 SIX and CISA so you can look them up across editions.
- The legal summaries are plain-English orientation for IT staff, **not legal advice**. Confirm obligations with your school's attorney, data-practices compliance official, or E-Rate consultant.
- Snapshot of law and guidance: December 2026.

## License

Documentation is licensed under [CC BY 4.0](LICENSE). Use it, adapt it, share it – just give credit.

## Author

Jacob Engel – IT Field Technician (Systems & Network Administration), K-12 managed services.

## Can the teacher still cast?

Moving a display to a new VLAN can fix one problem and leave the teacher unable to cast. I’d move one spare display first and check it from both staff and student Wi-Fi.

[Try the sample checks](examples/README.md) with `python tools/check_example.py`. The data is fictional.
