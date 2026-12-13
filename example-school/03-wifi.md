# WiFi

All SSIDs broadcast from all APs.

| SSID | Network (VLAN) | Bands | Typical clients |
|---|---|---|---|
| NWA-Students | School (100) | 2.4 / 5 GHz | ~30–300 (Chromebooks) |
| NWA-Staff | School (100) | 2.4 / 5 / 6 GHz | ~15–60 |
| NWA-Devices | **Servers (110)** | 2.4 / 5 GHz | A few (smart displays, casting, misc. "gadgets") |
| NWA-Guest | Guest (200) | 2.4 GHz | Visitors, captive portal |

Notes:

- Students and staff share VLAN 100. Any separation between them depends on SSID settings or the content filter, not on the network.
- NWA-Devices drops IoT-type devices onto the server VLAN. UniFi recommends a dedicated network for IoT devices.
- Guest is 2.4 GHz only.
- Security mode, passphrases and per-SSID options are not recorded yet (see README to-do).

## Radio / channel plan

- WiFi Doctor default speeds: Conservative
- Channel plans defined for 2.4, 5 and 6 GHz; exclusions set on the WiFi page (not recorded)
