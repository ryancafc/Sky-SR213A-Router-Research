# SR213A hardware specification

This table preserves Investigation 003's evidence boundaries. Investigation 006 adds official certificate, declaration and archive evidence without a physical hardware probe. Source IDs resolve in the [inventory](../evidence/SOURCES.md).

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

## Investigation 006 certificate and variant evidence

Official SR213 certificate WFA121352 records 4 Tx/4 Rx on each band, 160 MHz 5 GHz, Linux 4.19.235 and component firmware 1725.27701. It names SR213 and a 2023 certified configuration; these are not the installed SR213A kernel or chip identifiers. BCM43684 remains a plausible companion candidate. No per-band assignment, chip revision or firmware filename was recovered. [S38, S40, S47, S49](../evidence/SOURCES.md).

Official UK/EU SR213A declarations provide Element certificate identifiers EMA23RER0147 V1 and EMA23RERNI0152 V1; no PCB photos or component markings were recovered. Sky distinguishes the rear USB-C port on SR213 from its absence on SR213A. Model equivalence and unchanged silicon cannot be assumed. [Regulatory report](regulatory-and-wireless-evidence.md), S48.

The deeper source-archive audit found upstream compiled/parser/filesystem fixtures, including AArch64 ELF, but established no production kernel or board binary. [Investigation 006](investigations/006.md), S43.
