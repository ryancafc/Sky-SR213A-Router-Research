# Persistent research checklist

Updated 2026-11-28. Checked items represent completed research, not working router capabilities. Sources and confidence are scoped in [evidence/SOURCES.md](evidence/SOURCES.md).

## Completed

- [x] Reuse Investigation 003 archive analysis, reference mappings and tool verification without repeating the full scans. S35; high.
- [x] Inspect repository structure and existing contents before preparing changes. S36; high.
- [x] Separate BCM63158 platform facts from reported SR213A hardware labels. S00–S01, S14–S19; high reference / medium board association.
- [x] Trace DHD profile, exact reference interfaces, AP/station roles and connection path. S02–S07; high static.
- [x] Inspect concurrency guards, optional four-address/Multi-AP behavior and authentication dependencies. S03–S05; high static / unknown runtime.
- [x] Trace mesh retry and IP-status handling and distinguish the station-manager skeleton. S07–S10, S41; high static.
- [x] Investigate ordinary third-party AP and routed wireless WAN requirements. S04–S05, S08, S22; medium feasibility / unknown interoperability.
- [x] Compare OpenWrt and RDK-B with conditional recommendation and per-component availability/licensing gates. S11–S13, S20–S30; medium engineering judgment.
- [x] Diagnose the exposed execution boundary without bypass attempts. S34; high observed.
- [x] Verify existing tools and provide exact manual commands for blocked host/container work. S31–S35; high limited checks.
- [x] Prepare hardware/platform/DHD/WAN reports, comparison, evidence inventory, matrix, activity log, roadmap and changelog.
- [x] Complete publication/link/source-ID/privacy checks and bounded static-source checks.
- [x] Open [draft PR #1](https://github.com/ryancafc/Sky-SR213A-Router-Research/pull/1), inspect its diff/file list and verify all 27 remote Git blob hashes against reviewed local files.

## Unresolved evidence gates

- [ ] Exact SR213A HUB6 v2 silicon/board identity and four-core operating state. S00–S01, S15.
- [ ] Reconcile reported 1600 MHz with nominal platform description using matching target data. S00, S38.
- [ ] Identify each radio chip/revision, bus IDs, firmware filenames and calibration requirements. S02–S05, S21.
- [ ] Confirm Ethernet MAC/switch/PHY topology and matching driver/datapath. S14–S16.
- [ ] Confirm storage type/controller/capacity, partitions and factory-data ownership. S00, S15–S18, S35.
- [ ] Obtain exact production release manifest, kernel/config, BSP and all obtainable dependencies. S12–S13, S35.
- [ ] Establish permitted image format, trust/signing policy and official firmware recovery. S00, S18–S19, S35.
- [ ] Verify three-address station association/security with a standard third-party AP. S04–S05, S22.
- [ ] Verify AP/STA combinations, channel behavior, reconnection, DHCP/NAT and actual forwarding performance. S03–S08, S23–S26.
- [ ] Verify acceleration on the actual forwarding path independently of successful API return codes. S03, S14.
- [x] Record the researcher-verified operational Ubuntu 24.04 environment and completed network discovery outcomes without repeating them. S42. Individual tool validation remains scoped.
- [ ] Record component-specific source/build/redistribution permissions before distributing any image. S13, S27–S29.

## Safety boundary

No flashing, boot changes, resets, configuration changes, authentication bypass or exploits are authorized by this checklist. Future runtime gates require a separately authorized suitable test setup and an applicable recovery plan. Unresolved items are evidence blockers, not invented results.

## Investigation 006 completed permitted research

- [x] Inspect legitimate public firmware/source listings and record the bounded no-target-image result. S44–S45.
- [x] Trace explicit SR213 public update branches to product HAL boundaries without querying update services. S46.
- [x] Recover primary Wi-Fi certificate and model-specific UK/EU declarations with hashes. S47–S48.
- [x] Narrow radio candidates without assigning exact SR213A silicon. S38, S40, S47, S49.
- [x] Investigate matching BSP/board/UART/boot/recovery documentation and retain unresolved target gaps. S50–S51.
- [x] Audit nested source archives for compiled binaries and validate representative fixtures. S43.
- [ ] Obtain a legitimate compiled target image and perform the full applicable offline firmware tool suite.
- [ ] Obtain matching Element technical-file/photo annex and exact per-band chip/revision evidence. S48.
