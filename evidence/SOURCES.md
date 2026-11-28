# Evidence inventory

All findings distinguish reference-platform source from this particular SR213A. High means directly observed text or behavior in the stated scope; medium means a supported association; low means a candidate; unknown means no verification. Source URLs are primary publisher/source-repository references unless expressly marked as reported local observations.

## S00

**Sanitized target observations carried from Investigation 003**

- Revision: Investigation 003, 2026-11-28
- Locator: Reported model/revision/version and numeric UI labels only
- Confidence: high for reported/captured labels; physical components unverified
- Scope: SR213A label observations; no unique identifiers published

## S01

**SR213-derived VLAN manager coverage configuration** — [source](https://github.com/rdkcentral/vlan-manager/blob/b5909a1838c5de13c86dee07fd9178a21a672fbf/cov_docker_script/configure_options.conf)

- Revision: b5909a1838c5de13c86dee07fd9178a21a672fbf
- Locator: 1-3, 28-45, Ethernet feature defines
- Confidence: high source observation; medium exact-board association
- Scope: Helper says flags derive from SR213 compile log; mixed product flags; not release manifest

## S02

**RDK HAL HUB6 mapping and driver profile** — [source](https://github.com/rdkcentral/rdk-wifi-hal/blob/626b49870bc94512763475d195d730821c641918/src/wifi_hal_nl80211_utils.c)

- Revision: 626b49870bc94512763475d195d730821c641918
- Locator: 341-350, 429-432, 998-1001
- Confidence: high source observation; unknown runtime activation
- Scope: Eight mapped VAPs, DHD profile, two reference radios

## S03

**Broadcom platform implementation** — [source](https://github.com/rdkcentral/rdk-wifi-hal/blob/626b49870bc94512763475d195d730821c641918/platform/broadcom/platform.c)

- Revision: 626b49870bc94512763475d195d730821c641918
- Locator: 81-84; 477-1017; 1042-1053; 2545-2558; 2755-2811; 2842-2886; 3466-3469
- Confidence: high static source observation; target build unknown
- Scope: MLO-only apsta enable; station settings; SR213 hook; offload hook is no-op

## S04

**HAL station creation, connect selection and four-address configuration** — [source](https://github.com/rdkcentral/rdk-wifi-hal/blob/626b49870bc94512763475d195d730821c641918/src/wifi_hal.c)

- Revision: 626b49870bc94512763475d195d730821c641918
- Locator: 1159-1211; 1344-1395; 1634-1643; 1808-1850; 1921-1929
- Confidence: high source observation; untested on target
- Scope: Scan/explicit AP selection; station validation; four-address setting; supplicant initialization has build guards

## S05

**HAL nl80211 station and security path** — [source](https://github.com/rdkcentral/rdk-wifi-hal/blob/626b49870bc94512763475d195d730821c641918/src/wifi_hal_nl80211.c)

- Revision: 626b49870bc94512763475d195d730821c641918
- Locator: 10264-10338; 11615-11633; 11635-12536; specifically 12346-12532
- Confidence: high source observation; driver/firmware behavior unverified
- Scope: Set station iftype/optional 4ADDR; separate emulator/Banana Pi branch; regular NL80211_CMD_CONNECT; optional Multi-AP IE

## S06

**HAL connection event processing** — [source](https://github.com/rdkcentral/rdk-wifi-hal/blob/626b49870bc94512763475d195d730821c641918/src/wifi_hal_nl80211_events.c)

- Revision: 626b49870bc94512763475d195d730821c641918
- Locator: Connection-status callbacks around 692-699 and 896-907; command dispatch 1894-1905
- Confidence: high source observation; no event captured from router
- Scope: Event callback architecture only

## S07

**OneWifi VAP service routing** — [source](https://github.com/rdkcentral/OneWifi/blob/ba6172ccf2307e436d975d2339b938c99182c72d/source/core/services/vap_svc.c)

- Revision: ba6172ccf2307e436d975d2339b938c99182c72d
- Locator: 349-375; 283-299
- Confidence: high source observation; running service selection unverified
- Scope: mesh_sta names select extender service; mesh_backhaul names select gateway service

## S08

**OneWifi mesh extender connection state machine** — [source](https://github.com/rdkcentral/OneWifi/blob/ba6172ccf2307e436d975d2339b938c99182c72d/source/core/services/vap_svc_mesh_ext.c)

- Revision: ba6172ccf2307e436d975d2339b938c99182c72d
- Locator: 413-471; 692-785; 1218-1299; 1407-1456; 1947-1960; 2161-2335
- Confidence: high source observation; no end-to-end target validation
- Scope: AP candidates, connection/retry, IP-status checks; mesh DHCP ownership; some checks excluded in Multi-AP modes

## S09

**OneWifi mesh gateway VAP service** — [source](https://github.com/rdkcentral/OneWifi/blob/ba6172ccf2307e436d975d2339b938c99182c72d/source/core/services/vap_svc_mesh_gw.c)

- Revision: ba6172ccf2307e436d975d2339b938c99182c72d
- Locator: 28-41; 62-84
- Confidence: high source observation
- Scope: Gateway backhaul AP VAP management; not the same function as extender uplink

## S10

**OneWifi station-manager app skeleton** — [source](https://github.com/rdkcentral/OneWifi/blob/ba6172ccf2307e436d975d2339b938c99182c72d/source/apps/sta_mgr/wifi_sta_mgr.c)

- Revision: ba6172ccf2307e436d975d2339b938c99182c72d
- Locator: 32-49
- Confidence: high source observation
- Scope: Event/deinit routines return success without implementing reconnect; init calls app_init

## S11

**OneWifi porting guide** — [source](https://wiki.rdkcentral.com/spaces/RDK/pages/288003769/Porting%2BGuide%2B-%2BOneWifi)

- Revision: retrieved 2026-11-28; dated 2025-03-26 WIP document
- Locator: Architecture, operational modes, platform layers and build-flag caveats
- Confidence: high for reference guidance; historical platform notes are not current SR213A facts
- Scope: RDK middleware/SoC integration boundaries

## S12

**RDK-B SoC porting guide** — [source](https://wiki.rdkcentral.com/spaces/RDK/pages/182751027/RDK-B%2B-SoC%2BPorting%2BGuide)

- Revision: retrieved 2026-11-28; dated 2022-06-28
- Locator: Steps 1-6 and platform HAL descriptions
- Confidence: high for architectural preconditions; old version suggestions not adopted
- Scope: Working Linux/drivers, compatible build flags and SoC/OEM layers required

## S13

**RDK guidance for SoC vendors** — [source](https://wiki.rdkcentral.com/spaces/RDK/pages/175118709/For%2BSoc%2BVendors%2BRDK-B)

- Revision: retrieved 2026-11-28; dated 2025-07-08
- Locator: Licensing, device manifests, SoC SDK artifacts and restricted collaboration
- Confidence: high for documented access/dependency boundary
- Scope: Does not establish that this project has rights to any restricted Broadcom/Sky component

## S14

**Broadcom BCM63158 product description** — [source](https://www.broadcom.com/products/broadband/xdsl/bcm63158)

- Revision: retrieved 2026-11-28
- Locator: Overview and packet offload features
- Confidence: high platform specification; unknown SR213A implementation
- Scope: Ethernet interface resources, packet-processing engine and storage-connectivity examples; not board BOM

## S15

**Linux BCM63158 SoC device tree** — [source](https://github.com/torvalds/linux/blob/7cd8495c0f16275c4f9abe1cef09a7b5fcd6d046/arch/arm64/boot/dts/broadcom/bcmbca/bcm63158.dtsi)

- Revision: 7cd8495c0f16275c4f9abe1cef09a7b5fcd6d046
- Locator: cpus, clocks, psci, GPIO, SPI, NAND and serial nodes
- Confidence: high reference support; target identity conditional
- Scope: B0 and later SoC revision; four B53 CPUs; no board-specific SR213A data

## S16

**Linux BCM963158 reference-board DTS** — [source](https://github.com/torvalds/linux/blob/7cd8495c0f16275c4f9abe1cef09a7b5fcd6d046/arch/arm64/boot/dts/broadcom/bcmbca/bcm963158.dts)

- Revision: 7cd8495c0f16275c4f9abe1cef09a7b5fcd6d046
- Locator: Board model, memory, UART/SPI/NAND enablement
- Confidence: high reference observation; not Sky hardware specification
- Scope: Reference memory and NAND settings must not be transplanted

## S17

**Linux Broadcom BCA board bindings** — [source](https://github.com/torvalds/linux/blob/7cd8495c0f16275c4f9abe1cef09a7b5fcd6d046/Documentation/devicetree/bindings/arm/bcm/brcm%2Cbcmbca.yaml)

- Revision: 7cd8495c0f16275c4f9abe1cef09a7b5fcd6d046
- Locator: BCM63158 compatible schema
- Confidence: high reference observation
- Scope: Reference-board binding does not establish a Sky DTS

## S18

**U-Boot BCM963158 reference defconfig** — [source](https://github.com/u-boot/u-boot/blob/40bafcab3bea0511eb3925da2f0fdc1df9758e3d/configs/bcm963158_defconfig)

- Revision: 40bafcab3bea0511eb3925da2f0fdc1df9758e3d
- Locator: Entire 748-byte reference configuration
- Confidence: high reference observation; target bootloader unknown
- Scope: Reference NAND and 50 MHz counter setting; not CPU clock or target boot acceptance

## S19

**U-Boot BCM63158 Kconfig** — [source](https://github.com/u-boot/u-boot/blob/40bafcab3bea0511eb3925da2f0fdc1df9758e3d/arch/arm/mach-bcmbca/bcm63158/Kconfig)

- Revision: 40bafcab3bea0511eb3925da2f0fdc1df9758e3d
- Locator: Reference target and SYS_SOC
- Confidence: high reference observation
- Scope: Generic bootloader support does not prove factory CFE/U-Boot identity

## S20

**OpenWrt repository snapshot and image definitions retained from Investigation 003** — [source](https://github.com/openwrt/openwrt/tree/ec619a6d71c40631d873337fdb6bb994423e033e/target/linux)

- Revision: ec619a6d71c40631d873337fdb6bb994423e033e
- Locator: Recursive 13,242-entry listing; target/linux/bcm4908/Makefile and image/Makefile
- Confidence: high within inspected snapshot; no universal absence claim
- Scope: No SR213A profile established; bcm4908 target is not automatically BCM63158 board support

## S21

**Linux Wireless Broadcom driver/firmware documentation** — [source](https://wireless.docs.kernel.org/en/latest/en/users/drivers/brcm80211.html)

- Revision: retained from Investigation 003, 2026-11-28
- Locator: Driver types, chip support and firmware/NVRAM requirements
- Confidence: high general driver requirements; unidentified target chips unknown
- Scope: DHD profile does not imply brcmfmac or b43 compatibility

## S22

**Linux Wireless iw documentation** — [source](https://wireless.docs.kernel.org/en/latest/en/users/documentation/iw.html)

- Revision: retrieved 2026-11-28
- Locator: Four-address AP/client section
- Confidence: high general principle; DHD/SR213A capability unknown
- Scope: Transparent bridging needs support at both ends; routed WAN is separate

## S23

**Linux Wireless virtual-interface documentation** — [source](https://wireless.docs.kernel.org/en/latest/en/users/documentation/iw/vif.html)

- Revision: retrieved 2026-11-28
- Locator: Virtual interfaces and driver support
- Confidence: high general interface principle; not DHD capability proof
- Scope: Virtual interface names do not prove usable combinations

## S24

**OpenWrt station configuration implementation** — [source](https://github.com/openwrt/openwrt/blob/ec619a6d71c40631d873337fdb6bb994423e033e/package/network/config/wifi-scripts/files/lib/netifd/wireless/mac80211.sh)

- Revision: ec619a6d71c40631d873337fdb6bb994423e033e
- Locator: Station/supplicant setup
- Confidence: high software facility; target drivers unverified
- Scope: General OpenWrt facilities only

## S25

**OpenWrt DHCP/DNS package** — [source](https://github.com/openwrt/openwrt/blob/ec619a6d71c40631d873337fdb6bb994423e033e/package/network/services/dnsmasq/Makefile)

- Revision: ec619a6d71c40631d873337fdb6bb994423e033e
- Locator: Package definitions
- Confidence: high software facility
- Scope: Not a target runtime test

## S26

**OpenWrt firewall4 masquerade template** — [source](https://github.com/openwrt/firewall4/blob/master/root/usr/share/firewall4/templates/zone-masq.uc)

- Revision: saved from Investigation 003, retrieved 2026-11-28; mutable URL
- Locator: Masquerade rule template
- Confidence: high software facility
- Scope: Software NAT is distinct from hardware offload

## S27

**rdk-wifi-hal license file** — [source](https://github.com/rdkcentral/rdk-wifi-hal/blob/626b49870bc94512763475d195d730821c641918/LICENSE)

- Revision: 626b49870bc94512763475d195d730821c641918
- Locator: Apache-2.0 license text plus file-level notices
- Confidence: high for this repository file; no blanket BSP license
- Scope: Dependency/component rights need separate verification

## S28

**OneWifi license file** — [source](https://github.com/rdkcentral/OneWifi/blob/ba6172ccf2307e436d975d2339b938c99182c72d/LICENSE)

- Revision: ba6172ccf2307e436d975d2339b938c99182c72d
- Locator: Apache-2.0 license text plus file-level notices
- Confidence: high for this repository file
- Scope: Not a license to Sky cloud services or vendor firmware

## S29

**OpenWrt COPYING** — [source](https://github.com/openwrt/openwrt/blob/ec619a6d71c40631d873337fdb6bb994423e033e/COPYING)

- Revision: ec619a6d71c40631d873337fdb6bb994423e033e
- Locator: GPL-2.0-only project terms and other-license notice
- Confidence: high declared terms; dependency-specific assessment needed
- Scope: No claim that all image components share one license

## S30

**Public RDK generic Arm reference layer** — [source](https://github.com/rdkcentral/meta-rdk-bsp-arm/blob/0bd0b93789f035b04444321253f73d4b7020f959/README.md)

- Revision: 0bd0b93789f035b04444321253f73d4b7020f959
- Locator: Purpose, SystemReady/EFI requirements and platform defaults
- Confidence: high reference project description; target EFI support unverified
- Scope: Public generic ARM RDK image is not a Sky-specific BSP

## S31

**Distrobox create command reference** — [source](https://distrobox.it/usage/distrobox-create/)

- Revision: retrieved 2026-11-28
- Locator: --name and --image options
- Confidence: high documented syntax; commands not run on unrestricted host
- Scope: Manual development-container workflow only

## S32

**Ubuntu Noble package catalog** — [source](https://packages.ubuntu.com/noble/)

- Revision: retrieved 2026-11-28
- Locator: gcc-aarch64-linux-gnu, binwalk, mtd-utils and miniupnpc package pages
- Confidence: high for verified package pages; apt availability checked during manual install
- Scope: Ubuntu 24.04 commands only; do not assume existing container distribution

## S33

**UBI Reader publisher documentation** — [source](https://pypi.org/project/ubi-reader/)

- Revision: retrieved 2026-11-28
- Locator: Installation and Python requirements
- Confidence: high publisher instructions; local repaired environment not installed
- Scope: Fresh virtual environment avoids cross-version site-packages reuse

## S34

**Sanitized current execution-environment observations**

- Revision: Investigation 004, 2026-11-28
- Locator: evidence/environment-summary.json
- Confidence: high observed restrictions; exact sandbox product/location unproven
- Scope: Seccomp filter active, NoNewPrivs, no effective caps, one-entry UID map, IPv4 socket EPERM, no route entries

## S35

**Investigation 003 archived-source analysis and preservation results**

- Revision: Investigation 003, 2026-11-28
- Locator: evidence/prior-research-summary.json and docs/investigations/003.md
- Confidence: high bounded offline scan results; archives not exact firmware match
- Scope: 340 recipes, 92 selected source members, 104 OS files, three source archives; raw artifacts excluded

## S36

**Repository baseline inspection** — [source](https://github.com/ryancafc/Sky-SR213A-Router-Research)

- Revision: 3599534f3d3a3471dedc7a7d2782b916de1c6d17
- Locator: main contained only a README title at inspection
- Confidence: high observed baseline
- Scope: Documentation proposal only; no existing implementation replaced

## S37

**HAL build linkage** — [source](https://github.com/rdkcentral/rdk-wifi-hal/blob/626b49870bc94512763475d195d730821c641918/src/Makefile.am)

- Revision: 626b49870bc94512763475d195d730821c641918
- Locator: 48-55; 137-140
- Confidence: high reference build dependency
- Scope: libhostap/libnl/crypto and Broadcom platform selection; not a complete target SDK

## S38

**Broadcom's BCM63158 announcement** — [source](https://www.globenewswire.com/news-release/2017/10/24/1152624/19933/en/update-broadcom-drives-service-provider-cpe-sku-consolidation-on-world-s-highest-performance-cpe-soc.html)

- Revision: 2017-10-24 manufacturer announcement, retrieved 2026-11-28
- Locator: CPU and BCM43684 pairing paragraph
- Confidence: high manufacturer platform description; target pairing low confidence
- Scope: Nominal clock and companion-radio example only

## S39

**Scoped BCM43684 driver/package searches**

- Revision: 2026-11-28
- Locator: evidence/search-summary.json
- Confidence: high returned results; indexed absence is not proof of global absence
- Scope: No 43684 match returned in selected upstream Broadcom driver directory or OpenWrt repo

## S40

**Broadcom 802.11ax product announcement** — [source](https://investors.broadcom.com/news-releases/news-release-details/broadcom-announces-availability-industrys-first-complete)

- Revision: 2017-08-15 announcement, retrieved 2026-11-28
- Locator: BCM43684 residential-radio description
- Confidence: high generic radio specification; low assignment to this board
- Scope: Reference candidate context, not Sky chip identification

## S41

**OneWifi station-activation policy** — [source](https://github.com/rdkcentral/OneWifi/blob/ba6172ccf2307e436d975d2339b938c99182c72d/source/core/wifi_ctrl.c)

- Revision: ba6172ccf2307e436d975d2339b938c99182c72d
- Locator: 240-320; gateway/extender service switching around 800-910
- Confidence: high reference policy; actual target role/configuration unknown
- Scope: Wireless station use depends on role, Ethernet backhaul and platform flags

## Reproducibility and limits

The source-code revisions are public reference snapshots, not the installed Sky release manifest. Investigation 004 reused the Investigation 003 results; Investigation 006 adds a separately bounded recursive archive audit (S43). Negative search results are scoped, not global absence claims. Git identifiers and publication-file hashes establish identity, not publisher rights or hardware compatibility. Full vendor/firmware/source archives and raw dashboard captures remain outside this repository.


## S42

**Investigation 005 operational results supplied for Investigation 006**

- Revision: 2026-11-28
- Locator: [sanitized carry-forward](../docs/investigations/005.md)
- Confidence: high as supplied verified results; no tests repeated
- Scope: Operational Ubuntu 24.04 environment and specified network outcomes/capture counts; no additional hardware identifiers

## S43

**Investigation 006 recursive local source-archive audit**

- Revision: Retrieved/recorded 2026-11-28
- Locator: evidence/archive-audit-006.json
- Confidence: high for inspected bytes and validated fixture formats; bounded coverage
- Scope: Three nonmatching DEV source archives; compiled fixtures do not identify the production router

## S44

**Sky automatic maintenance documentation and linked Max Hub illustration** — [source](https://www.sky.com/help/articles/automatic-software-updates-for-sky-routers)

- Revision: Retrieved/recorded 2026-11-28
- Locator: Embedded public article data, Max Hub version and popup asset
- Confidence: high publisher text and downloaded asset bytes
- Scope: Automatic updates and version 8.6p4s1; linked JPEG is not firmware

## S45

**Official Sky source-software indexes and download listings** — [source](https://www.sky.com/opensourcesoftware)

- Revision: Retrieved/recorded 2026-11-28
- Locator: SkyHub, SkyBroadbandHub, SkyQHub, Router and SkyConnectivity listings
- Confidence: high for inspected listings; bounded negative search
- Scope: Source-obtainment documentation and older model kits; no legitimate SR213/SR213A compiled image established

## S46

**RDK XConf client SR213 update integration** — [source](https://github.com/rdkcentral/xconf-client/blob/8772b057dbe544b8f19ce9e2d7ffe939fea110a8/scripts/xb6_firmwareDwnld.sh)

- Revision: 8772b057dbe544b8f19ce9e2d7ffe939fea110a8
- Locator: Script lines 65-73, 122-168, 416-434, 638-717, 1600-1608, 1685-1688; source/cm_http_dl.c and source/Makefile.am
- Confidence: high static source observation; installed release correspondence unknown
- Scope: SR213 mTLS helper, XConf metadata and vendor HAL handoff; no service queried or updater executed

## S47

**Official Wi-Fi Alliance SR213 certificate WFA121352** — [source](https://api.cert.wi-fi.org/api/certificate/download/public?variantId=116497)

- Revision: Certification 2023-03-30; retrieved 2026-11-28
- Locator: Pages 1-2; variant 116497
- Confidence: high for certified SR213 configuration; SR213A applicability unknown
- Scope: 4 Tx/4 Rx each band, 5 GHz 160 MHz, Linux 4.19.235, component firmware 1725.27701; no silicon identifiers

## S48

**Official Sky UK and EU/NI SR213/SR213A declarations** — [source](https://www.sky.com/help/articles/declaration-of-conformity-max-hub-uk)

- Revision: Retrieved/recorded 2026-11-28
- Locator: Model-specific PDFs linked from the official indexes; exact PDF URLs/hashes in artifact-provenance-006.json
- Confidence: high manufacturer declarations; underlying technical-file contents unknown
- Scope: SR213A model variants, dated declarations and Element certificates; no PCB photo or chip ID recovered

## S49

**Broadcom BCM6710 and BCM6715 manufacturer descriptions** — [source](https://www.broadcom.com/products/wireless/wireless-lan-infrastructure/bcm6710)

- Revision: Retrieved/recorded 2026-11-28
- Locator: Stream counts and 160 MHz features
- Confidence: high catalog descriptions; no target assignment
- Scope: Candidate consistency checks only; three-stream BCM6710 alone cannot supply certified SR213 4x4 on a band

## S50

**Broadcom-authored upstream BCM63158 U-Boot support** — [source](https://github.com/u-boot/u-boot/commit/61546e7cda036a57e8af9524203d42746ab87cef)

- Revision: 61546e7cda036a57e8af9524203d42746ab87cef; authored 2022-08-22
- Locator: Commit description and reference platform support
- Confidence: high reference support; Sky bootloader identity unknown
- Scope: CPU/memory/PL011 and reference console/loading description; no Sky recovery procedure

## S51

**Investigation 006 bounded board/BSP searches and reference provenance**

- Revision: Retrieved/recorded 2026-11-28
- Locator: evidence/bsp-searches-006.json and artifact-provenance-006.json
- Confidence: high returned scope; negative results are not global absence
- Scope: SR213/SR213A, boardparms, DTS/DTSI and XBOOT; middleware hits do not provide release-matched board support
