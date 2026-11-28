# SR213A hardware specification

This table preserves Investigation 003's evidence boundaries. Investigation 004 supplies a deeper platform and station-code analysis, not a new physical hardware probe. Source IDs resolve in the [inventory](../evidence/SOURCES.md).

| Area | Finding | Evidence | Confidence / limit |
|---|---|---|---|
| Model / revision | Reported SR213A-02-UK-WHT, HUB6 v2; HOMEHUB6 product family | S00 | High for reported/captured labels; no PCB or silicon identity acquired |
| Running image label | `SR213_8.6p4s1_PROD_sey` | S00 | High for captured display; no target image hash |
| SoC | **BCM63158 candidate**, from SR213-derived build flags | S01 | Medium for exact HUB6 v2; helper also defines other products |
| CPU | ARM64 strongly indicated by archive namespaces. Four Brahma-B53 cores if the SoC candidate is confirmed | S15, S35 | High reference description; medium target inference |
| CPU clock | Reported 1600 MHz; exact clock, silicon revision and operating points unverified | S00 | Reported value only; see platform clock distinctions |
| RAM | Reported 978 MB. Approximately 1 GiB installed is a hypothesis | S00 | High reported reading; low physical-capacity inference |
| 2.4 GHz radio | Broadcom DHD reference stack; `wl0` family. BCM43684 is a companion candidate | S02, S38 | High mapping; low exact chip assignment |
| 5 GHz radio | Broadcom DHD reference stack; `wl1` family. Exact chip/revision unresolved | S02, S38 | High mapping; low candidate assignment |
| Ethernet | Four-port Ethernet and Ethernet-WAN feature flags; actual MAC/switch/PHY IDs and wiring unknown | S01, S14 | High source flags; unknown target topology/driver |
| Storage | UI label 7456 MB. Approximately 8 GB eMMC remains a candidate | S00, S35 | Low medium/capacity inference; label units and geometry not established |
| Partitions | No target partition names, offsets or sizes verified | S35 | Unknown; generic MMC/UBI code is not a partition map |
| Bootloader | BOOT label `HUB6-2.7.0`; XBOOT-related build flags. Complete chain/family unknown | S00, S01 | High labels/flags; unknown CFE/U-Boot/signing policy |
| Recovery | No applicable firmware-restoration procedure established | S35 | Unknown; ordinary maintenance/reset documentation is insufficient |
| Kernel | Linux 4.19 family referenced by nonmatching source-package recipes; exact running patch level unknown | S35 | High source references; medium target family inference |
| Wi-Fi station operation | Reference code maps both station VAPs and implements connection requests | S02–S08 | High source evidence; actual firmware, configuration and interoperability unverified |

No device serials, MAC addresses, local network topology, public IPs or router passwords are published here. Model names and firmware release labels are product metadata, not unique device identifiers.

## Required confirmation

A matching board DTS/DTB or boardparms, kernel configuration, driver/firmware manifest, storage descriptors and image specification would resolve most hardware uncertainties. Chip revisions and radio firmware/calibration requirements must be recorded separately for each band. A generic BCM963158 reference board must not supply assumed Sky RAM size, flash layout or port wiring. [S12, S15–S19, S35; confidence: high engineering requirement, target evidence missing.](../evidence/SOURCES.md)
