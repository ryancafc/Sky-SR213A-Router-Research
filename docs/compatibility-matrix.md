# Compatibility matrix

Status applies to a **native SR213A deployment**, not to an ordinary supported OpenWrt/RDK development board. Sources and scoped confidence are in the [evidence inventory](../evidence/SOURCES.md).

| Component / capability | Evidence | OpenWrt-based RoomHub | RDK-B-based RoomHub | Confidence / blocking dependency |
|---|---|---|---|---|
| CPU / generic kernel | BCM63158 candidate; public ARM64 reference DTSI | Partial reference starting point | Partial reference or vendor-kernel starting point | S01, S15; medium board match, high reference support |
| Exact board DTS/BSP | No matching Sky board artifact obtained | Missing | Missing | S12, S15–S20, S35; unknown exact board support |
| Boot/image acceptance | BOOT label and generic reference U-Boot exist | Unknown | Unknown | S00, S18–S19; no accepted image/signature specification |
| Recovery | No applicable firmware-restoration mechanism established | Unknown | Unknown | S35; independent gate for both |
| Ethernet / switch / PHY | Generic SoC resources, no target topology/driver verified | Unverified, potential major port | Could reuse a matching obtainable vendor implementation | S14–S16; medium comparative possibility, unknown runtime |
| Storage / partitions | Label and generic MMC/UBI code, reference NAND | Unverified | Unverified | S00, S15–S18, S35; no target medium/controller/map |
| Wi-Fi 2.4 GHz | DHD profile; `wl0`; chip candidate only | Driver/firmware compatibility unresolved | Matching DHD/HAL/firmware required | S02–S05, S21, S38–S40; low chip identity, unknown operation |
| Wi-Fi 5 GHz | DHD profile; `wl1`; chip candidate only | Same unresolved gate | Same exact-component gate | S02–S05, S21; unknown operation |
| Station association | Real SSID/BSSID and nl80211 paths | Standard userspace available after driver support | Existing reference path to integrate | S04–S06, S24; high source, untested target |
| Ordinary third-party AP | Standard connection fields; no allowlist found in inspected functions | Conditional | Conditional | S04–S05, S22; medium feasibility, no interoperability test |
| Same-radio AP + STA | Reference VAPs; explicit apsta enable is MLO-guarded | Unknown | Unknown | S02–S03, S23; high guard finding, unknown HUB6 settings |
| Mesh/backhaul | Distinct gateway/extender services, optional Multi-AP/4ADDR behavior | Requires deliberate compatible design | Existing policy components; actual production mode unknown | S05, S07–S09, S41; high reference source, unknown target |
| Routed wireless WAN | Separate association, DHCP, firewall/routing requirements | Software facilities available | WAN-owner/device-mode integration required | S08, S22, S24–S26; high architecture, untested target |
| DHCP / DNS / NAT | Standard software facilities | Available in userspace | Corresponding platform integration required | S08, S25–S26; high software feasibility, no target result |
| Automatic reconnect | Mesh-extender retries and IP checks, app skeleton distinction | General wireless/network services can support it | Reference retry service can be adapted | S08, S10, S24, S41; high source, reliability untested |
| Hardware acceleration | Generic SoC packet engine; Wi-Fi offload hook no-op | Not demonstrated | May be retained with matching vendor datapath | S03, S14; unknown integration/performance |
| Custom dashboard | Original RoomHub application/API design possible | Feasible once platform works | Feasible with constrained local management APIs | S11–S12, S24–S26; medium integration judgment |
| Legal availability | Public middleware licenses observed; missing vendor rights unspecified | Component audit required | Component/SDK/firmware audit required | S13, S27–S29; no blanket redistribution permission |
| Tool environment | Ubuntu 24.04 research environment reported operational; previous session restrictions historical | Offline research available; individual tools/artifacts assessed separately | Same | S42; supplied verified status; no new router tests |

No row marked conditional or unverified is a working-hardware claim. No router boot, flashing, throughput benchmark or wireless association was performed. The historical reference DTB used to validate DTC is not RoomHub firmware. [S00, S34–S35; high scope.]

Investigation 006 adds [official certification and update-source evidence](investigations/006.md), S43–S51. A public target firmware image, exact radio chip IDs, release-matched board BSP and target recovery remain unresolved. Upstream compiled test fixtures do not change native deployment status.
