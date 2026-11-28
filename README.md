# Sky SR213A Router Research — RoomHub OS

Evidence-led, read-only investigation of whether RoomHub OS can run natively on the Sky Max Hub SR213A. Research date: **28 November 2026**.

**Current decision:** no buildable, accepted or operational SR213A replacement image has been established. BCM63158 is the strongest SoC candidate. Public HUB6 code contains real station-connection paths, but working wireless WAN and simultaneous AP/STA operation on the target remain unverified. [S00–S05](evidence/SOURCES.md), confidence: medium board association, high source observations, unknown runtime compatibility.

For the specific Sky hardware, **RDK-B with a legally obtainable, release-matched vendor BSP is the preferred integration research path**. That is conditional: no complete matching BSP or firmware redistribution permission has been established. OpenWrt remains a practical foundation for developing RoomHub features on separately supported hardware. Neither choice resolves the unknown boot/recovery policy. [Reasoned comparison](docs/openwrt-vs-rdkb.md).

| Document | Purpose |
|---|---|
| [Hardware specification](docs/hardware-specification.md) | Reported SR213A facts versus candidate parts |
| [BCM63158 platform](docs/bcm63158-platform.md) | CPU, clocks, Linux/U-Boot, storage, Ethernet and offload |
| [Broadcom DHD architecture](docs/broadcom-dhd-architecture.md) | Reference profile, exact interface map and source trace |
| [Wireless WAN feasibility](docs/wireless-wan-feasibility.md) | Standard AP interoperability, routed WAN and mesh boundaries |
| [OpenWrt versus RDK-B](docs/openwrt-vs-rdkb.md) | Conditional architecture recommendation |
| [Execution environment](docs/research-environment.md) | Verified restrictions and manual desktop commands |
| [Compatibility matrix](docs/compatibility-matrix.md) | What is available, conditional or unknown |
| [Investigation 003](docs/investigations/003.md) | Sanitized carry-forward of completed work |
| [Investigation 004](docs/investigations/004.md) | New findings and objective completion |
| [Evidence inventory](evidence/SOURCES.md) | Primary sources, revisions, locators, scope and confidence |
| [Research checklist](RESEARCH_CHECKLIST.md) | Completed research and unresolved evidence gates |
| [Roadmap](ROADMAP.md) | Evidence-driven next steps |
| [Activity log](ACTIVITY_LOG.md) / [Changelog](CHANGELOG.md) | Work performed and documentation changes |

## Scope and publication

Research does not authorize flashing, resets, configuration changes, authentication bypass or exploitation. No router packets were sent during Investigations 003 or 004. Existing RoomHub OS versions and original research inputs are preserved. This repository publishes original analysis and sanitized metadata; it excludes raw router configurations, dashboard captures, credentials, unique device identifiers, firmware binaries and vendor source archives. [Publication review](docs/publication-review.md).

Confidence is always scoped. A verified reference-code branch is not a verified specification or successful test of a production router. Git references identify inspected public sources; they do not establish release correspondence or redistribution permission for other components.
