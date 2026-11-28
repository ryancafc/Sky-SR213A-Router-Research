# Changelog

## Investigation 004 — 2026-11-28

- Added a sanitized public account of Investigations 003 and 004 with source revisions, confidence and evidence boundaries.
- Distinguished candidate BCM63158 CPU/peripheral clocks, reference Linux/U-Boot/NAND support and unverified board datapath/storage/boot details.
- Traced HUB6 station creation/connection, security, events, mesh retry and DHCP-status behavior.
- Documented MLO-guarded apsta initialization, configurable four-address behavior, the station-manager skeleton and no-op offload hook.
- Compared OpenWrt and RDK-B and recorded a conditional architecture recommendation.
- Diagnosed current execution restrictions and supplied manual inspection/container-tool commands.
- Added hardware and compatibility reports, roadmap, checklist, activity log and publication validation.
- Prepared documentation for a GitHub review PR; no router image, raw configuration, credential or unique device identifier is part of this change.

## Investigation 003 — 2026-11-28 (retained research)

- Established BCM63158 as the strongest SoC candidate and identified official HUB6 DHD/station mappings.
- Inspected 340 nested recipes and 92 selected source members; hashed three source archives.
- Verified/build-tested DTC 1.6.1 and exposed existing Flatpak Tshark locally.
- Recorded unresolved native porting, firmware and execution-environment blockers.
- Preserved existing OS versions; 104 non-build OS files and three archive inputs checked unchanged.

Details and confidence: [Investigation 003](docs/investigations/003.md), [Investigation 004](docs/investigations/004.md), [sources](evidence/SOURCES.md).
