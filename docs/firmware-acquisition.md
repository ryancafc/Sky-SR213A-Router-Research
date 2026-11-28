# Investigation 006 — Firmware distribution and public update evidence

Research date: 28 November 2026. This is a bounded public-source and offline-source investigation. No router was contacted, no update service was queried, no device identity was submitted, and no downloaded target code was executed. No legitimate compiled SR213/SR213A installation image was established in this search.

## Findings

1. **Official maintenance documentation is available.** Sky documents automatic background updates, normally overnight; My Sky shows the Max Hub version. Embedded article data currently lists **8.6p4s1**. [Sky maintenance article](https://www.sky.com/help/articles/automatic-software-updates-for-sky-routers).
2. **A misleading download lead was resolved by bytes.** The Max Hub popup URL linked beside that version returns HTTP 200, `image/jpeg`, 3,018 bytes, JPEG/JFIF magic. Its SHA-256 is `65b3f4d3446d612f16ab757d94429bad514cbbbb0a2054d26f1ac6f8a19df14a`. It is not a compiled router image. [Public asset](https://static.skyassets.com/contentstack/assets/blt7f2b03fd02c7fe60/bltb9efc9f44883d553/646caedabbf461fec92f3c31/download).
3. **The official OSS index does not establish an SR213 download.** Inspected index links provide older product source kits. [Sky OSS index](https://www.sky.com/opensourcesoftware).
4. **The Broadband Hub download is labeled SR203.** Its software-platform-kit link points to `bcm963xx_.L._consumer_release.tar.gz`; it does not establish SR213 firmware. [Official download page](https://www.sky.com/opensourcesoftware/SkyQ/SkyBroadbandHub/downloads.html).
5. **Other official listings are separate hardware.** Observed labels: SR101/SR102 on [Sky Hub downloads](https://www.sky.com/opensourcesoftware/SkyHub/downloads.html); ER110/ER115 on [Sky Q Hub downloads](https://www.sky.com/opensourcesoftware/SkyQ/SkyQHub/downloads.html); D-Link versions on [Router downloads](https://www.sky.com/opensourcesoftware/Router/downloads.html); SB601 on [Connectivity downloads](https://www.sky.com/opensourcesoftware/SkyConnectivity/downloads.html). These source-kit listings do not establish a compiled image for the target.
6. **A source-enquiry route remains documented.** The [Sky Hub OSS page](https://www.sky.com/opensourcesoftware/SkyHub/) links source-obtainment instructions and provides an enquiry address. No enquiry was sent.

The published version component agrees with the previously reported installed `SR213_8.6p4s1_PROD_sey` label. That agreement does not authenticate a downloadable full image, identify its BSP commit, establish SR213A equivalence, or validate release correspondence of the three pre-existing DEV source archives. Their publisher download provenance remains unrecovered by this pass.

## New exact-model source evidence

Official `rdkcentral/xconf-client`, pinned revision **8772b057dbe544b8f19ce9e2d7ffe939fea110a8**, contains explicit SR213 branches in a public updater script. This is stronger evidence of an intended product-family integration than generic RDK documentation, while remaining static reference-source evidence rather than proof of the installed Sky release.

| Source and locator | Observed behavior | Limit |
|---|---|---|
| [xb6_firmwareDwnld.sh](https://github.com/rdkcentral/xconf-client/blob/8772b057dbe544b8f19ce9e2d7ffe939fea110a8/scripts/xb6_firmwareDwnld.sh#L65), lines 65–73 | If `mtlsUtils.sh` exists, an explicit SR213 branch obtains download credentials through `getMtlsCreds` | Does not expose credentials; installed helper/version unknown |
| Same script, lines 122–159 | Selects Sky-specific XConf paths for `sky-uk`; can derive a base URL from a TR-181 parameter or use source defaults | Those endpoints were not queried; not a public-image directory |
| Same script, lines 165–168 and 416–434 | Sky comment/log describe mTLS-only intent; ordinary request path delegates to `exec_curl_mtls` and includes TLS configuration | Complete live enforcement and helper implementation were not verified |
| Same script, lines 638–674 | Constructs device-specific request fields including current image, model, partner, activation state, account and capability data | No real or invented device identity was submitted |
| Same script, lines 708–717 | Explicit SR213 response parsing path and download-protocol TR-181 setting | A code path does not establish current server response or enabled target flags |
| Same script, lines 1600–1608 | Explicit SR213 certificate-bearing URL setup for `XconfHttpDl` | No entitlement to obtain a matching image follows from knowing this path |
| Same script, lines 1685–1688 | Calls the local `XconfHttpDl` download operation | Never invoked in this investigation |
| [cm_http_dl.c](https://github.com/rdkcentral/xconf-client/blob/8772b057dbe544b8f19ce9e2d7ffe939fea110a8/source/cm_http_dl.c#L123), lines 123–128 and 283–287 | Delegates URL setup/download to `fwupgrade_hal_*` when `FEATURE_FWUPGRADE_MANAGER` is defined, otherwise `cm_hal_*` | Missing product implementation determines actual download/install policy |
| [source/Makefile.am](https://github.com/rdkcentral/xconf-client/blob/8772b057dbe544b8f19ce9e2d7ffe939fea110a8/source/Makefile.am#L20), lines 20–25 | Builds `XconfHttpDl` from `cm_http_dl.c` and links `cm_mgnt`, `sysevent`, `syscfg`, `fw_download_chk` | Does not supply the complete release-matched vendor dependency set |

Related official [provisioning-and-management source](https://github.com/rdkcentral/provisioning-and-management/blob/843add46e847d8dc22b670115f5f3511d7bd0fef/source-arm/TR-181/board_sbapi/cosa_deviceinfo_apis.c#L705), pinned **843add46e847d8dc22b670115f5f3511d7bd0fef**, maps `_SR213_PRODUCT_REQ_` to `HOMEHUB6` at lines 705–712. This identifies a source-family naming relationship; the branch does not itself identify the updater or physical board components.

No install script, HAL implementation, trust root, signature policy, rollback policy, flash layout, alternate-bank behavior or bootloader recovery mechanism for the installed SR213A release was verified from these files. Recovery-related names in a software updater are not proof of an accessible hardware recovery loader.

## Generic public RDK documentation

[RDK firmware upgrade guidance](https://developer.rdkcentral.com/documentation/documentation/device_management/xconf/firmware_upgrade/) describes a device-initiated XConf request, returned version/location/protocol metadata, download, device-specific integrity handling and an OEM flash utility. It prefers HTTPS and describes scheduling and decoupled reboot. Its example targets a generic broadband image, not Sky firmware.

[RDK-B device management](https://wiki.rdkcentral.com/spaces/RDK/pages/34046234/RDK-B%2BDevice%2BManagement) names `swupdate.service`, `swupdate_utility.sh` and `deviceInitiatedFWDnld.sh`. Its references to primary/disaster-recovery images describe framework scope, not a confirmed SR213 recovery procedure. [Sysint documentation](https://developer.rdkcentral.com/documentation/documentation/rdk_broadband_documentation/components/sysint-broadband/) describes platform properties and generic upgrade/flashing scripts, with platform overrides. These descriptions justify searching release-matched vendor integration; they do not authorize or establish compatibility of generic flash commands.

## Acquisition and provenance

All newly retrieved bodies are local working evidence under `firmware-distribution/`. [published provenance metadata](../evidence/artifact-provenance-006.json) records each explicit URL, final URL, UTC retrieval time, HTTP status, content type, size and SHA-256. Pinned GitHub source URLs are cross-discovered through the connected GitHub source-search/fetch tools; body snapshots were then obtained directly over HTTPS. No authentication material was needed for those public source files. The Sky page's rendered web-tool view omitted the full article text; its HTML contains ordinary public `window.__APOLLO_STATE__` JSON. That JSON was parsed as data without evaluating JavaScript. HTML and code snapshots are local only and are not proposed for wholesale publication.

The three existing local source archives were not redownloaded. Original archive filenames, hashes and uncertain acquisition provenance remain as previously recorded in Investigation 003. No newly acquired target firmware hash exists because no target installation image was acquired. Analysis tools requiring a target firmware filesystem or executable are therefore contingent; source code and a product JPEG must not be represented as completed firmware analysis.

## Search boundary and unresolved evidence

The [search log](../evidence/firmware-searches-006.json) records public exact-model/release queries, official Sky listing pages and scoped RDK source searches. General search returned community discussions, unrelated SR213 identifiers and public RDK source. The final exact-release and GitHub-target-image query group returned no results. No legitimate target image was established within this boundary; this is not proof that no public image exists anywhere.

No authenticated operator catalogue, customer-specific update response, CDN enumeration, guessed image filename, mTLS impersonation, credential extraction or signature circumvention was attempted. Official public update documentation is available; a public downloadable compiled SR213/SR213A image remains unresolved.

Required evidence to close the gap:

- A publisher-linked compiled image or explicit lawful provision by Sky/OEM, with model/region/revision/version manifest and redistribution terms.
- A release-matched manifest and vendor HAL/update implementation mapping the source branches to the installed PROD release.
- Publisher hashes/signature metadata and image/container format, plus board firmware/DTB/kernel configuration and wireless firmware identities.
- A separately documented recovery policy for the exact hardware revision; generic updater and reference-board recovery features are insufficient.


Source records and confidence: [S44–S46](../evidence/SOURCES.md). Raw downloaded bodies remain local research inputs.
