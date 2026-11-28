# OpenWrt versus RDK-B for RoomHub OS

**Recommendation for SR213A research:** prioritize an RDK-B integration built from legally obtainable, release-matched platform components **if a complete suitable BSP is obtained**. The current evidence places the family close to an existing RDK/DHD stack, so preserving that integration is the more credible route to investigate. This is a medium-confidence engineering judgment, not a claim that such a build is currently possible. [S01–S13, S35](../evidence/SOURCES.md).

**Recommendation for independent feature development:** use OpenWrt on hardware with established support to prototype the RoomHub dashboard, routed wireless WAN and reconnection. This can progress while SR213A evidence is missing. It does not provide support for the Sky board. [S20, S24–S26; high software-development feasibility, target applicability unknown.](../evidence/SOURCES.md)

## Comparison

| Criterion | A. OpenWrt foundation | B. RDK-B with legally available platform components | Evidence / confidence |
|---|---|---|---|
| CPU/board bring-up | Generic ARM64 support helps, but no target board profile or complete datapath was established | Existing family association helps only if exact SoC/OEM layers and early boot dependencies are available | S01, S12, S15–S20; high evidence gap |
| Wi-Fi driver compatibility | DHD profile does not imply in-tree brcmfmac support; substantial SDK/driver port or alternative driver evidence needed | Better opportunity to retain matching DHD/HAL/hostap integration; still missing exact radio and matching release inputs | S02–S05, S21, S37, S39; medium comparative judgment |
| Ethernet | Need confirmed MAC/switch/PHY driver, topology and board initialization | Could retain vendor datapath if legally available and compatible; no complete matching implementation obtained | S12, S14–S16; medium opportunity, unknown target support |
| Hardware acceleration | No usable target OpenWrt offload path demonstrated | Matching vendor stack may preserve acceleration, but public middleware and the no-op Wi-Fi hook do not supply it | S03, S14; medium opportunity, unknown operation |
| Wireless WAN | Clear station/netifd/firewall configuration model once hardware works | Reference station/extender code exists, but standalone WAN and controller policy need explicit integration | S04–S10, S24–S26, S41; high architectural distinction |
| Development complexity | Smaller gateway-focused integration on supported hardware; for this target the kernel/driver work dominates | Larger Yocto/RDK integration and service graph; potentially less silicon-driver replacement when a complete matching BSP exists | S11–S12, S20, S30; medium reasoned judgment |
| Licensing / availability | Project COPYING declares GPL-2.0-only plus other component licenses; radio firmware and vendor code need separate checks | Inspected OneWifi/HAL repositories contain Apache-2.0 license text; kernel, hostap, SDK, firmware and any operator components retain their own terms | S13, S27–S29, S37; high declared-license observations, component permissions unresolved |
| Network performance | No reliable target rate estimate without drivers and measurements; software NAT is not vendor offload | No reliable target rate estimate; retaining vendor acceleration is a possibility, not a benchmark | S03, S14, S26; high evidence boundary |
| Dashboard | RoomHub web interface can use a narrow, authenticated configuration API | RoomHub interface can wrap a deliberate subset of RDK management APIs; cloud/operator dependencies must be identified | S11–S12, S24–S26; medium design assessment |
| Maintainability | Potentially simpler upstream update path if hardware drivers become supported; out-of-tree DHD can reverse that advantage | Requires pinned manifest/layers, vendor security updates, driver/firmware version coordination and local service ownership | S11–S13, S20–S21; medium architectural judgment |
| Boot/recovery | Unknown accepted image/signature policy and recovery still block deployment | Same independent boot/recovery blocker; matching middleware does not grant signing keys or image acceptance | S00, S18–S19, S35; high unresolved gate |

## Availability and licensing boundaries

Publicly visible reference code is useful for research and development under its applicable terms. It is not permission to redistribute every production dependency. The inspected license files identify individual repositories; they do not grant rights to Sky firmware images, cloud credentials, radio calibration, proprietary SDK objects or restricted collaboration artifacts. Build and redistribution permissions must be recorded per component before an image is distributed. No legal entitlement to any missing component is assumed. [S13, S27–S29, S35; high documented/source boundary, actual missing-component rights unknown.](../evidence/SOURCES.md)

The generic public ARM RDK layer deliberately relies on compatible platform firmware and upstream sources. It can support reference work, but it is not evidence that a complete BCM63158/SR213A BSP is publicly available. Likewise, retaining RDK does not remove the need to establish local management, provisioning, boot acceptance and a supported recovery route. [S12–S13, S18–S19, S30; high reference conditions.](../evidence/SOURCES.md)

## Decision gates

1. Obtain an exact board/release manifest and account for every required source, library and firmware artifact. If essential pieces are unavailable under usable terms, the vendor-stack path is blocked. [S12–S13, S35; high requirement.]
2. Confirm radios, Ethernet, storage and image format independently of the middleware choice. Public reference names and nominal SoC specifications are insufficient. [S00–S05, S15–S20; high requirement.]
3. Compare reproducible **offline builds** only after those inputs exist. Neither a full RDK-B image nor a native OpenWrt SR213A image was built in this investigation. [S34–S35; high observed limit.]
4. Keep any future device test behind an applicable recovery/authorization gate. This research did not authorize or perform boot changes, flashing, resets or configuration changes. [S00; high scope.]

Do not fund a large native OpenWrt port solely on the BCM63158 CPU match, and do not assume rebuilding RDK from public middleware recreates Sky's firmware. The immediate productive work is the evidence response/BSP audit and a portable RoomHub management/network prototype. This is the report's reasoned recommendation, conditional on the evidence above.
