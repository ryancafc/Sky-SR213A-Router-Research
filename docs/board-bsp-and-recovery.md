# Investigation 006 — BSP, board parameters and boot evidence

Date: 2026-11-28. Offline/public-source research only. No router access or hardware work.

## Result

No legally obtainable release-matched SR213A BSP, board parameter table, production DTS/DTB, kernel configuration or bootloader image was established in the inspected sources. The earlier captured production label is `SR213_8.6p4s1_PROD_sey`; the three existing source archives carry different DEV release labels. A similarly named SoC or middleware macro cannot close this release correspondence gap.

## Positive primary evidence

- The retained [RDK VLAN manager coverage configuration](https://github.com/rdkcentral/vlan-manager/blob/b5909a1838c5de13c86dee07fd9178a21a672fbf/cov_docker_script/configure_options.conf) says its flags derive from an SR213 Yocto compile log and includes `CHIP_63158`, `CONFIG_BCM963158`, `XBOOT_PLAT_PLATFORM_SHARMAN` and `XBOOT_SUPPORT_AVAILABLE`. It mixes multiple product flags. These are platform/boot integration leads, not a readback of the factory bootloader, an exact board identifier or proof of an accessible recovery console.
- The upstream [BCM63158 DTSI](https://github.com/torvalds/linux/blob/7cd8495c0f16275c4f9abe1cef09a7b5fcd6d046/arch/arm64/boot/dts/broadcom/bcmbca/bcm63158.dtsi) defines ARM PL011 UART peripherals at serial node offsets `0x12000`, `0x13000` and `0x14000`; the [BCM963158 reference DTS](https://github.com/torvalds/linux/blob/7cd8495c0f16275c4f9abe1cef09a7b5fcd6d046/arch/arm64/boot/dts/broadcom/bcmbca/bcm963158.dts) enables UART0 and sets `serial0:115200n8`. These are SoC/reference-board facts. They do not establish Sky connector location, wiring, voltage, baud rate, shell availability or whether access is enabled.
- The [Broadcom-authored upstream U-Boot support commit](https://github.com/u-boot/u-boot/commit/61546e7cda036a57e8af9524203d42746ab87cef) describes minimal BCM63158 support with CPU, memory and UART; its reference loading description does not document a Sky recovery route. The separately pinned [reference defconfig](https://github.com/u-boot/u-boot/blob/40bafcab3bea0511eb3925da2f0fdc1df9758e3d/configs/bcm963158_defconfig) includes NAND support and embeds a BCM963158 device tree. Neither source establishes the Sky factory loader as U-Boot or CFE, accepted image format or signature policy.
- Official [RDK SoC guidance](https://wiki.rdkcentral.com/spaces/RDK/pages/175118709/For%2BSoc%2BVendors%2BRDK-B) assigns SDK artifacts, device manifests and flashing/recovery instructions to the SoC integration process and describes access-controlled collaboration. The [porting guide](https://wiki.rdkcentral.com/spaces/RDK/pages/182751027/RDK-B%2B-SoC%2BPorting%2BGuide) requires working vendor Linux and peripheral drivers. This explains evidence/dependency requirements; it does not prove all Broadcom/Sky materials are private or grant access rights.

## Bounded searches

[Search metadata](../evidence/bsp-searches-006.json) records public GitHub queries for SR213/SR213A, boardparms, DTS/DTSI and XBOOT. SR213 in RDK Central returns middleware paths, including generic ARM layer patch context. No matching board definition was established. Some multiword connector searches returned unrelated substrings, so these results are not exhaustive absence evidence. Generic Broadcom board parameter files from unrelated products were excluded as target evidence.

Reference inputs, revisions, byte sizes and SHA-256 hashes are in [published provenance metadata](../evidence/artifact-provenance-006.json). Existing reference files were reused, not replaced. The earlier compiled upstream reference DTB remains a tool-validation artifact, not recovered Sky firmware.

## Unresolved requirements

Obtain an official production manifest matching model, board revision and software release; BSP/kernel source and config; the actual board DTS/DTB or vendor board table; storage/partition and factory calibration ownership; exact radio bus/device IDs and firmware/NVRAM files; bootloader identity/version; official image validation/trust policy and a documented recovery process. A public target-linked boot log, schematic or readable regulatory board photograph could resolve some identity questions without touching this unit. None was invented or inferred from a generic reference console.

Source records and confidence: [S01, S12–S19, S50–S51](../evidence/SOURCES.md). Raw downloaded bodies remain local research inputs.
