# Research activity log

Date: 2026-11-28. High confidence refers to directly observed actions/source text within the stated scope; target applicability and comparative judgments are separately qualified. Sources: [SOURCES.md](evidence/SOURCES.md).

## Investigation 003 carried forward

The prior archive, source, tool and preservation results are summarized in [Investigation 003](docs/investigations/003.md). The full local archive analysis was not repeated. No raw dashboard/configuration/source-archive bundle is copied into this repository. S35; high bounded provenance.

## Investigation 004

1. Read the existing Investigation 003 hardware, compatibility and next-evidence reports and retained earlier research boundaries. Confirmed that local project paths resolve to the existing RoomHub files. No existing OS version was edited. S00, S35; high.
2. Inspected the specified public GitHub repository. At the recorded baseline it contained only a README title. Retained commit and tree metadata before preparing proposed changes; found no repository-specific instruction file in that tree. S36; high.
3. Read current process restriction metadata and attempted zero-packet IPv4 UDP socket creation. Observed active seccomp, NoNewPrivs, zero effective capabilities, restricted UID mapping, no visible routes and socket `EPERM`. Did not attempt namespace/privilege bypass or repair Podman state outside the workspace. S34; high observations, exact implementation unknown.
4. Rechecked installed Ghidra/Wireshark Flatpak metadata, project-local DTC/Tshark execution, GDB architecture selection, QEMU userspace version and missing checked commands. Corrected an unsupported Flatpak info option by using normal `flatpak info`; no installation was triggered. S34–S35; high checks.
5. Retrieved pinned official RDK HAL and OneWifi trees/source. Reused prior HUB6 mapping and Broadcom platform files, then inspected station setup, security, nl80211 connection/events and mesh services. Kept source snapshots as working analysis inputs rather than public raw payloads. S02–S10, S37, S41; high static observations.
6. Identified MLO compilation guards around explicit apsta enablement, configurable four-address station behavior, separate emulator/Banana-Pi authentication paths, role-dependent mesh DHCP/retry behavior, a station-manager skeleton and a no-op offload hook. Recorded unknown target flags/runtime behavior instead of assuming those features work. S03–S10; high source findings.
7. Inspected candidate platform clock/controller descriptions, pinned Linux/U-Boot references, manufacturer platform/radio announcements and scoped upstream support searches. Distinguished reference NAND, peripheral clocks and B53 CPU naming from unverified target storage/switch identity. S14–S23, S38–S40; high reference observations, target match conditional.
8. Read official RDK porting/access guidance, generic ARM layer requirements and repository license files. No complete matching Sky BSP, target firmware manifest or redistribution entitlement was established. Narrow read-only searches for an existing matching source-enquiry reply recovered no relevant result; no email was sent, and no global mailbox-status claim is made. S00, S11–S13, S27–S30, S35; high bounded research status.
9. Prepared a conditional RDK-B integration recommendation and a supported-hardware OpenWrt prototype path. Documented all unverified hardware, driver, WAN, performance, boot and recovery gates. No native target firmware build or hardware test was performed. S00–S41; medium engineering recommendation, high scope.
10. Added exact manual normal-terminal inspection, existing-container checks and Ubuntu 24.04 missing-package preparation commands. The install helper first checks package state and refuses host/nonmatching-distribution installation. Those host/container installs were not run by this session. S31–S35; high preparation status.
11. Rechecked the three archive inputs and 104 pre-existing OS files from the prior preservation baseline. All checked bytes remain unchanged; other build trees were not byte-hashed. Published only sanitized counts and source-archive metadata. S35; high within scope.
12. Prepared the hardware/platform/DHD/WAN reports, foundation comparison, source inventory, compatibility matrix, persistent checklist, roadmap, changelog and publication review. Validation records document local-link/source-ID/script-syntax/privacy checks. GitHub branch/PR operations were performed after those checks.
13. Created the research branch and [draft PR #1](https://github.com/ryancafc/Sky-SR213A-Router-Research/pull/1). Inspected the accepted PR diff and 27-file change list; all 27 remote Git blob hashes matched the reviewed local files at the initial research commit. Added this completion record afterward; no merge or default-branch update was performed.

## Operational boundary

No router packet was sent, no authentication attempted, no router service setting changed, no firmware flashed, and no reset or bootloader action performed. Source review and an IPv4 socket-capability check cannot establish a runtime networking or hardware result. Documentation publication is limited to the explicitly requested repository review workflow; no merge or reviewer notification is part of this task.
