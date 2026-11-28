# Investigation 006 — Regulatory and wireless evidence

Research date: 2026-11-28. This is original analysis for integration into the sanitized public research report. Downloaded PDFs, HTML, extracted text and previews stay local in `regulatory-inputs/`; publish only this analysis, source URLs and selected provenance metadata. No physical-router access or network discovery was performed.

## Findings

**New authoritative SR213 evidence:** Wi-Fi Alliance certificate **WFA121352**, variant **116497**, certifies **4 transmit / 4 receive chains on both 2.4 GHz and 5 GHz**. Page 2 lists **Linux 4.19.235**, **Wi-Fi component firmware 1725.27701**, and 160 MHz channel width in 5 GHz. Page 1 identifies Sky CP Ltd., Sky SR213, model/variant SR213, and certification date **30 March 2023**. This is a tested SR213 reference configuration, not proof of the installed SR213A kernel, wireless chip IDs, chip revisions, calibration or firmware release. [Official certificate](https://api.cert.wi-fi.org/api/certificate/download/public?variantId=116497).

**Exact chipset remains unresolved.** BCM43684 remains the strongest named companion candidate because Broadcom explicitly paired it with BCM63158 in its platform announcement (existing S38), and Broadcom's own radio announcement describes four streams and 160 MHz support. That is consistency evidence, not a Sky bill of materials or a per-band assignment. [Broadcom platform announcement](https://www.globenewswire.com/news-release/2017/10/24/1152624/19933/en/update-broadcom-drives-service-provider-cpe-sku-consolidation-on-world-s-highest-performance-cpe-soc.html), [Broadcom radio announcement](https://investors.broadcom.com/news-releases/news-release-details/broadcom-announces-availability-industrys-first-complete).

BCM6710 is a three-stream part according to its [manufacturer product page](https://www.broadcom.com/products/wireless/wireless-lan-infrastructure/bcm6710); it cannot alone supply the certified SR213 four-chain configuration on either band. This narrows a generic candidate list but does not exclude an SR213A board change. BCM6715 is another four-stream/160 MHz-capable part in Broadcom's [public catalog](https://www.broadcom.com/products/wireless/wireless-lan-infrastructure/bcm6715); no target-specific evidence connects it to Sky, so it must not be promoted to an identified target component. DHD names, 802.11ax certification and advertised capabilities do not distinguish silicon reliably.

## Regulatory documents recovered

Official Sky declarations for **both UK SR213 and SR213A** are publicly downloadable. The UK and EU/Northern Ireland documents list UK DS1, FH1 and VP1 product variants separately. UK SR213A includes power supply **SPA360-21-G-SKY-gry**; its UK declaration is dated **7 July 2025** and EU/Northern Ireland declaration **1 August 2025**. Both name Element Materials Technology Warwick, **0891**, with UKCA certificate **EMA23RER0147 V1** and UKNI certificate **EMA23RERNI0152 V1**, respectively. These are useful exact report identifiers for a legitimate documentation enquiry; the declarations do not include the underlying test reports, PCB photographs, chip identifiers or board-revision mapping.

| Primary document | Locator / scope |
|---|---|
| [UK SR213A declaration PDF](https://static.skyassets.com/contentstack/assets/blt7f2b03fd02c7fe60/blta539abba5bba5d3d/68cbbf03d76e444a9db70487/download?disposition=inline) | One-page declaration; model variants, PSU, Element body and UKCA certificate |
| [EU/NI SR213A declaration PDF](https://static.skyassets.com/contentstack/assets/blt7f2b03fd02c7fe60/blt7d94364a226ce9c2/68cbbf11769cd5c2841c7280/download?disposition=inline) | One-page declaration; UKNI certificate and declaration date |
| [UK SR213 declaration PDF](https://static.skyassets.com/contentstack/assets/blt7f2b03fd02c7fe60/blt360913d1265aa2d1/68cbbf03c8e56f8829f99540/download?disposition=inline) | Separate SR213 document; not an SR213A BOM |
| [EU/NI SR213 declaration PDF](https://static.skyassets.com/contentstack/assets/blt7f2b03fd02c7fe60/blt43c9fca6d09d3a6d/68cbbf11d8b5b39edd6d4122/download?disposition=inline) | Separate SR213 document |
| [Official UK declaration index](https://www.sky.com/help/articles/declaration-of-conformity-max-hub-uk) | Sky distinguishes SR213 by rear USB-C; SR213A lacks that port |
| [Official EU/NI index](https://www.sky.com/help/articles/declaration-of-conformity-max-hub-eu) | Alternate jurisdiction documents |
| [Official Italian safety/conformity page](https://assistenza.sky.it/sky-wifi-fibra/sky-hub/guida-conformita-sicurezza-sky-wifi-hub) | Separate Italian SR213/SR213A product documents and radio bands; no UK board equivalence established |

The official Italian PDF download links are preserved exactly in the local download manifest. Text extraction plus visual inspection of both SR213A Italian PDF spreads and the UK SR213A declaration found consumer safety/regulatory text, logos and signature; no PCB photographs. Other downloaded declaration text was inspected for chip and board identifiers. No authoritative SR213/SR213A internal-photo exhibit or component-marking record was recovered in this pass.

## Provenance

All eight PDF downloads returned HTTP 200 and were hashed immediately after acquisition; [published provenance metadata](../evidence/artifact-provenance-006.json) records source URLs, byte sizes, timestamps and SHA-256. Wi-Fi Alliance embeds the download time, so a later download can legitimately have a different SHA-256. Hashes identify these exact bytes and do not imply release matching.

| Local research input | Bytes | SHA-256 |
|---|---:|---|
| wfa121352-sr213.pdf | 79938 | `56e00ed866089d1f460311fd0fa9f0efe54d264d4433dd2123a29052dde32a87` |
| sky-uk-sr213-declaration.pdf | 364005 | `078f05aa3738395f2c4352baadf443d68b3861212f69158c249abc799740c1a0` |
| sky-uk-sr213a-declaration.pdf | 343278 | `e88e160a0d1bd93738af9eb0e2b1e25a00019ec4118c5c3c64fa476ceea6025d` |
| sky-eu-sr213-declaration.pdf | 373765 | `e6e5718182771e6fd69fc9e52eef4b669cf2ac887ac1b4a2ddf2cf14b7b19ff6` |
| sky-eu-sr213a-declaration.pdf | 388966 | `f67a5415d9529868898fb43f7df1b0abf0dd615fe4753ebbab58bdbc7b21976b` |
| sky-it-sr213.pdf | 5458485 | `67f868f583e600878546e44d1d81180de771e8e5e05202fc76f2d9c2ae768194` |
| sky-it-sr213a.pdf | 5253466 | `a67587bdaded39d33243af341ab86c42c828a9de19f708a902212a5d05be34c4` |
| sky-uk-sr213-2023.pdf | 116494 | `b791908f6a3a59c994600801b9b32b29d2aef7b1551f35911efd2acb2f1acafc` |

The last historical UK PDF was located through a third-party index, then downloaded from Sky's official asset domain. The current UK/EU PDF links were obtained from Sky's own declaration pages; the Italian PDFs from Sky Italia's declaration index. Device.report is a useful discovery lead for WFA121352 and reports a later 2025-09-04 certification/Linux 4.19.275 record, but that later record was not independently recovered from a primary certificate in this pass and is **not adopted as a verified target fact**.

## Search boundary and unresolved evidence

Web searches combined SR213/SR213A with FCC, internal photographs, PCB, Broadcom and specific candidate chips; exact Element certificate numbers were searched. Sky's UK/EU declarations, Sky Italia conformity pages, the primary WFA certificate and manufacturer radio pages were inspected. No matching FCC ID was established. Failure to find an indexed FCC exhibit does not prove none exists, that a report is confidential, or that this UK product needs a US filing. Same-looking foreign gateways and older Sky hubs are not target evidence.

Required next evidence is a legitimately supplied **complete Element report/technical-file photo annex** referencing the exact model and PCB revision; an SR213A-specific certification record with hardware details; or a matching firmware/BSP manifest exposing PCI vendor/device IDs and radio revision/firmware filenames. A public regulatory label or an official variant-equivalence statement is needed before mapping any alternate OEM/FCC model to the UK SR213A. Per-band chip revisions and calibration dependencies remain unknown. No UART pinout, voltage, enabled console, factory bootloader identity or recovery capability is established by these regulatory documents.

Source records and confidence: [S38, S40, S47–S49](../evidence/SOURCES.md). Raw downloaded bodies remain local research inputs.
