# Wireless WAN feasibility

**Feasible as a software architecture; unverified on the physical SR213A.** The source trace establishes an association path and mesh retry machinery, not a complete wireless WAN product. [S02–S10; confidence: high source trace, medium architectural possibility, unknown target operation.](../evidence/SOURCES.md)

## Three distinct use cases

| Use case | Meaning | Current assessment |
|---|---|---|
| Ordinary infrastructure client | The hub's station joins an upstream AP as a Wi-Fi client | Reference connection code supports the design; exact driver/firmware/security interoperability remains unknown. S04–S05 |
| Routed wireless WAN | That station is a WAN interface, with a DHCP client, routing/firewall/NAT and a distinct LAN subnet | Additional WAN-manager integration required; no successful target implementation or test. S08, S24–S26 |
| Transparent mesh/backhaul bridge | Multiple downstream client MACs are carried across the wireless link using suitable four-address/Multi-AP/tunnel behavior | Different from ordinary client mode; peer-side support and controller/bridge integration required. S05, S08, S22 |

Confidence: high for these architectural distinctions; all target runtime results are unknown. Station interface creation is only the start of the first use case.

## Third-party AP compatibility

The inspected `wifi_hal_connect()` and normal nl80211 path select an SSID/BSSID and frequency and configure standard security parameters. No Sky-only AP-vendor allowlist was identified in those particular functions. This is a **bounded source observation**, not proof that the full firmware has no operator, mesh or provisioning restrictions. [S04–S05; high observation, unknown full-product policy.](../evidence/SOURCES.md)

An ordinary AP is a plausible upstream for a **three-address routed client**, conditional on matching station driver/firmware support, configured SSID and valid credentials, compatible authentication/ciphers/PMF, regulatory/channel availability and gateway policy. WPA2-Personal with AES would be a reasonable first interoperability case in a future authorized test; WPA3, enterprise modes and every optional security combination require separate verification. The code's security enum coverage does not establish a completed handshake for each mode. [S03–S05, S21–S22; medium feasibility inference, no target tests.](../evidence/SOURCES.md)

For bridge-style use, Linux Wireless documents that both endpoints must support compatible four-address operation. The HAL reads `sta_4addr_mode_enabled` from an EasyMesh configuration file and conditionally supplies `NL80211_ATTR_4ADDR`. Actual Sky configuration values were not read. An ordinary AP supporting normal clients should not be assumed to accept the mesh bridging mode. [S04 lines 1393–1395; S05 lines 10318–10332; S22; high source/principle confidence, actual settings unknown.](../evidence/SOURCES.md)

## Missing end-to-end integration

| Gate | Required behavior | Evidence and present limit |
|---|---|---|
| Radio readiness | Correct chip/revision, bus driver, DHD build, firmware and calibration | S02–S03, S21, S37; unresolved |
| Station setup | Correct VAP mapping, enable state and security configuration | S03–S05; implemented in reference code, not applied to router |
| Association and authentication | Scan/target selection, association, EAPOL/key exchange, valid connection events | S04–S06; source paths exist, no captured target result |
| WAN address | DHCP lease, routes and DNS on the intended WAN interface | S08; mesh IP-status checks do not by themselves implement standalone WAN ownership |
| LAN forwarding | Distinct LAN addressing, DHCP server, forwarding and firewall/NAT rules | S24–S26; ordinary software facilities, target integration unverified |
| Reconnection | AP loss/return, failed authentication, DHCP failure, renewals and radio/channel changes | S08; retry logic exists with role-specific exclusions; reliability untested |
| AP plus WAN | Supported radio combinations and firmware mode; channel behavior verified | S03, S23; explicit shared apsta branch is MLO-guarded, HUB6 behavior unknown |
| Performance | Sustained forwarding and correct offload counters for the chosen path | S03, S14; no benchmark or acceleration integration verified |

## Proposed architecture for development

Prefer a station-facing routed WAN and a separate LAN bridge with explicit firewall and DHCP ownership. Avoid making ordinary third-party AP compatibility depend on transparent mesh bridging. If supported, putting WAN and LAN AP on different radios can reduce dependence on same-radio concurrency; it still requires working drivers and measured behavior. This is a **design recommendation**, not a configuration applied to the router. [S22–S26; high general design confidence, conditional target feasibility.](../evidence/SOURCES.md)

With RDK-B, adapt the device-mode policy and WAN-management integration instead of treating the extender service as a drop-in WAN manager. With OpenWrt, use its station/network/firewall machinery only after the underlying radio and Ethernet drivers are established. Do not run competing DHCP clients or let mesh policy unexpectedly own the WAN link. [S07–S08, S24–S26, S41; high source-grounded integration requirement.](../evidence/SOURCES.md)

## Future validation scope

No test is authorized here that changes household-router configuration. A later separately authorized setup would need association/security cases, WAN address/renewal, internet and LAN forwarding, AP loss/return, simultaneous AP/STA, regulatory behavior and forwarding performance. Suitable development hardware or a documented isolated test device is required before those runtime claims can change to verified. [S00, S34; high authorization boundary.](../evidence/SOURCES.md)
