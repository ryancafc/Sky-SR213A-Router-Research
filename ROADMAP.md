# Research roadmap

This roadmap is conditional and ordered by evidence dependencies. It does not authorize changes to the household router. Sources and confidence are in [the evidence inventory](evidence/SOURCES.md).

| Stage | Concrete work | Exit evidence | Current status |
|---|---|---|---|
| 0 — Record and review | Preserve original research; publish sanitized 003–006 findings through review | Validated docs/metadata, no forbidden payloads, review PR | Validated documentation and metadata through existing review PR; S35–S36, S42–S51 |
| 1 — Match the board/release | Inspect any existing Sky source-enquiry response and legitimate board/BSP materials; do not send duplicate enquiries | Exact revision, SoC/radios, DTS/boardparms, kernel config and release manifest | Missing target artifacts; official certification narrows SR213 radio configuration; S00–S01, S12–S13, S43–S49 |
| 2 — Audit dependencies | Inventory drivers, vendor libraries, firmware, calibration ownership, image tools and component licenses | Reproducible obtainable dependency manifest with clear build/distribution scope | Incomplete; S03, S12–S13, S21, S27–S30 |
| 3 — Reproduce offline | Build only an appropriate development/reference target first; compare native target build options once inputs match | Versioned reproducible builds and logs; clearly labeled reference artifacts | No native target build attempted; S15–S20, S30 |
| 4 — Develop portable RoomHub features | Dashboard/API, explicit WAN/LAN ownership, DHCP/NAT and reconnect logic on supported development hardware | Functional software tests on that hardware, without transferring compatibility claims | Recommended available work; S22–S26 |
| 5 — Resolve boot/recovery | Obtain vendor documentation of accepted image/trust policy and firmware recovery | Reviewed boot/recovery evidence for exact board | Independent blocker for either OS; S00, S18–S19, S35 |
| 6 — Separately authorized hardware tests | Only on a suitable authorized setup: association, security, AP/STA, WAN, forwarding and recovery behavior | Measured, reproducible target results and limitations | Outside current read-only scope; S00 |
| 7 — Maintain and distribute | Reproducible updates, security maintenance, license/source notices and supported recovery | All required rights and operational gates met | Not ready; S12–S13, S27–S29 |

**Foundation decision:** pursue matching RDK-B/vendor integration as the preferred SR213A research branch if its dependencies are obtainable under suitable terms. Keep an OpenWrt-supported-hardware prototype as the independent product-development path. Re-evaluate if driver support or dependency availability changes. This is a medium-confidence engineering recommendation, not a supported-device announcement. [Comparison](docs/openwrt-vs-rdkb.md).

Investigation 006 prioritizes a lawful compiled image and matching production manifest, plus the model-linked Element technical-file/photo annex identified in [the evidence requirements](docs/investigations/006.md#evidence-needed-next). Existing network discovery is complete for this phase and should not be repeated without a new evidence question.
