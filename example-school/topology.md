# Northwind Academy network paths

This fictional diagram shows how four SSIDs map to routed networks. It omits switch ports, wired-only segments and WAN failover. Lines show membership and routing, not permission to connect.

```mermaid
flowchart TD
    S["NWA-Students"] --> A["School · VLAN 100"]
    T["NWA-Staff"] --> A
    D["NWA-Devices"] --> B["Servers · VLAN 110"]
    G["NWA-Guest"] --> C["Guest · VLAN 200"]
    A --> I["Internal zone"]
    B --> I
    M["Management · VLAN 120"] --> I
    C --> H["Hotspot zone"]
    I --> U["UDM"]
    H --> U
    U --> W["Internet uplinks"]
```

Compare the [SSID inventory](03-wifi.md), [VLAN table](02-networks-vlans.md) and [zone policies](04-firewall-zones.md) before using this example.

## What a reviewer should notice

Two SSIDs land on School. A change to routing between VLANs alone cannot separate two clients that communicate directly on the same subnet. Devices also share the server segment. Moving one display to a pilot network gives the team a way to test classroom casting before moving a building.

## Proposed access tests

These are acceptance criteria for a future pilot. The [assessment](07-gap-assessment.md) describes the starting configuration. Use designated test endpoints and record the effective policy and observed result separately.

| Source | Destination | Expected pilot result | Evidence |
|---|---|---|---|
| Student test device | Approved learning service | Sign-in and assignment load | Test account completes a sample task |
| Student test device | Staff-only test service | Denied | Policy log and a successful staff control test |
| Managed staff laptop | Assigned display | Discovery and casting work | Start and stop a presentation |
| Display | Unrelated server test service | Denied | Policy log and service health check |
| Guest after portal sign-in | Public site / private test service | Public loads, private denied | Record both results |
| Authorized admin workstation | Pilot management endpoint | Access retained | Second administrator confirms access |

A timeout alone is inconclusive. Verify the destination is available from an authorized client. Record an unverified result if the control test fails.

[Plan the pilot](../grc/change-workbook.md) · [Project overview](../README.md)
