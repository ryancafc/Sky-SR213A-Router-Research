# BCM63158 platform analysis

**Platform support and SR213A support are separate questions.** This document describes the candidate SoC and public reference implementations; it does not promote that candidate to a verified Sky board identification. [S01, S15–S19; confidence: high scope distinction.](../evidence/SOURCES.md)

## CPU and clocks

| Clock / CPU item | Public platform evidence | Applicability to SR213A |
|---|---|---|
| CPU architecture | Linux places this DTSI under ARM64; four CPU nodes use `brcm,brahma-b53`, with PSCI enablement and an ARMv8 timer | High reference confidence; conditional on exact silicon/revision match. S15 |
| Nominal CPU clock | Manufacturer announcement describes a 1.5 GHz multicore CPU | High platform description; the reported 1600 MHz target reading remains unresolved. S38, S00 |
| Peripheral clock | Fixed 200 MHz source in reference DTSI | High reference confidence; not a measured CPU clock. S15 |
| UART clock | Reference fixed-factor divide-by-four from peripheral clock, giving 50 MHz | High arithmetic/reference confidence; not a CPU operating point. S15 |
| High-speed SPI clock | Fixed 400 MHz reference PLL input | High reference confidence; not CPU frequency or demonstrated flash speed. S15 |
| U-Boot counter | Reference defconfig sets counter frequency to 50 MHz | High reference confidence; not CPU frequency. S18 |
| CPU operating-point range | No complete OPP/DVFS table established from inspected sources | Unknown; do not infer maximum clock or all supported frequencies from the nominal value. S15, S38 |

The inspected DTSI explicitly targets B0 and later silicon. Its interrupt controller, memory interface assumptions, PSCI firmware and enabled peripherals still require an exact board integration. A four-core reference description is not evidence that every core is enabled on this router. [S15; high reference observation, target state unknown.](../evidence/SOURCES.md)

## Kernel, device tree and boot software

| Layer | Established | Missing for native RoomHub |
|---|---|---|
| Linux SoC description | Public BCM63158 DTSI and BCM963158 reference DTS, captured at a pinned Linux revision | Sky-compatible string, memory reservations, board clocks/regulators/reset wiring and enabled controllers. S15–S17; high reference confidence |
| Peripheral nodes | GPIO, SPI, NAND, UART, interrupt/timer and related infrastructure are described | The inspected DTSI has no Ethernet, Wi-Fi, PCIe-host or eMMC-controller nodes. That is a file-content finding, not proof that no shared driver could support them. S15; high bounded observation |
| U-Boot | Public BCM963158 reference target and NAND-enabled defconfig | Factory boot-chain identity, DRAM/earlier-stage initialization, accepted image format and permitted handoff. S18–S19; high reference confidence, target unknown |
| Running vendor kernel | Prior GPL recipes reference a vendor Linux 4.19 build path | Exact kernel tree, patches, `.config`, modules and release manifest. S35; medium target association |

Generic U-Boot support does not prove that the router runs U-Boot, accepts an unsigned image or can recover one. The upstream reference board is not a replacement for Sky's board description. [S00, S15–S19; confidence: high boundary, target boot policy unknown.](../evidence/SOURCES.md)

## Ethernet, switching and acceleration

Broadcom describes selectable resources including five Gigabit PHYs, HSGMII and RGMII interfaces, alongside concurrent switching and packet offload. These are SoC capabilities; the actual populated ports and external components are board choices. [S14; high platform confidence, unknown board implementation.](../evidence/SOURCES.md)

The required evidence is the MAC/switch/PHY topology, MDIO identifiers, port-to-PHY mapping, driver bindings, resets/clocks and factory initialization. **Brahma-B53 CPU naming does not identify a Linux `b53` Ethernet switch.** A related `bcm4908` OpenWrt target also does not establish a matching BCM63158 Ethernet datapath. [S15, S20; high engineering distinction, actual switch unknown.](../evidence/SOURCES.md)

The manufacturer's packet-processing engine is a hardware capability, not a demonstrated OpenWrt offload driver. Vendor datapath/flow-cache/Runner or RDPA-family dependencies need a matching, obtainable BSP before assigning implementation details to this board. The examined Wi-Fi HAL's `platform_set_offload_mode()` is a no-op returning success; it cannot establish NAT acceleration, and it is not itself an Ethernet NAT driver. [S03, S14; high source/capability observations, target acceleration unknown.](../evidence/SOURCES.md)

No forwarding benchmark, packet-counter verification or offload test was performed. CPU clock, four cores, marketing PHY rates and an accelerated vendor product do not justify a native RoomHub Gigabit-NAT promise. [S00, S14–S15, S34; confidence: high evidence boundary.](../evidence/SOURCES.md)

## Storage controllers

The reference DTSI describes a Broadcom NAND controller with a `brcmnand-v7.1` compatible string and chip-select child; the reference board enables it, and U-Boot's example enables Broadcom raw-NAND support. These facts establish a public NAND-oriented reference path. They do not establish NAND on the Sky router. [S15–S18; high reference confidence, target medium unknown.](../evidence/SOURCES.md)

Manufacturer connectivity examples also include USB and SATA storage. The inspected reference tree does not provide a usable target eMMC configuration. The existing 7456 MB label, mmc-utils package and generic MMC crash-dump code leave eMMC plausible, but its host controller, physical capacity and partition layout remain unverified. [S14, S35, S00; low target inference.](../evidence/SOURCES.md)

## BSP availability and OpenWrt compatibility

A complete BSP means more than generic kernel sources: it needs SoC/OEM layers, compiler/ABI settings, board description, drivers, firmware, calibration handling and image packaging. Official RDK guidance explicitly starts from working Linux and peripheral drivers, then adds platform layers. Public middleware cannot fill missing silicon support. [S12–S13; high documented integration requirement.](../evidence/SOURCES.md)

Investigation 003 established no SR213A OpenWrt profile in its recorded snapshot and found only partial relevant reference support. Investigation 004 did not repeat that repository-wide scan; it traced the candidate platform more closely. No complete matching Broadcom/Sky BSP was located in the bounded material reviewed. This is an evidence blocker, not a declaration that a private, historic or separately licensed BSP cannot exist. [S20, S35; high scoped result, overall availability unknown.](../evidence/SOURCES.md)

The public RDK generic ARM layer targets compatible SystemReady/EFI platforms and upstream drivers. It is useful for reference development, but there is no established EFI firmware or complete driver set for this Sky board. A universal ARM image therefore cannot be treated as an SR213A image. [S30; high reference requirement, target compatibility unknown.](../evidence/SOURCES.md)
