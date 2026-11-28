# Publication review

The target repository is public. This proposed change is a **documentation and research-helper publication**, not a firmware release.

## Included

| Material | Treatment |
|---|---|
| Investigations 003–006 | Original sanitized summaries, with verified/source/candidate distinctions |
| Hardware/platform/Wi-Fi/WAN analysis | Product-family metadata, generic platform facts and source-based reasoning; confidence and missing evidence retained |
| Evidence inventory | Public primary-source URLs, pinned revisions, locators, source scopes and original observations |
| Archive research | GPL source-archive filenames, sizes, hashes and scan counts only; no payloads |
| Environment diagnosis | Sanitized capability outcomes and installed-tool status; no usernames, hostnames, raw arguments or namespace IDs |
| Helper scripts | Read-only inspection and manually invoked Ubuntu-container tool preparation; no router operations |

## Excluded

- Raw router configurations, HTML/dashboard captures, browser session material and packet captures.
- Credentials, cookies, authentication tokens, device serials, actual MAC/BSSID values, public IPs and local network topology.
- Firmware binaries, flash dumps, calibration/NVRAM data, proprietary vendor libraries and downloaded GPL/source archives.
- Existing RoomHub OS images, source/build trees and unrelated research fixtures.
- Full copied upstream code trees or illustrative upstream configurations that contain example identifiers.

Product model/revision and release labels are retained because they identify the research target rather than an individual unit. Public source-code symbol names and generic interface names are retained for technical traceability.

## Validation and limits

The publication validator checks allowed file types, UTF-8 text, relative links/anchors, known source IDs, JSON structure, shell/Python syntax and common unique-identifier/token patterns. A separate manual content review checks that no raw router payload or dependency archive is included and that incomplete compatibility claims remain qualified. Results and file hashes are recorded in [publication-checks.json](../evidence/publication-checks.json). Bounded static-source assertions are recorded separately in [static-analysis-checks.json](../evidence/static-analysis-checks.json); these checks do not execute target code.

Automated pattern checks supplement the allowlisted, original-document workflow; they are not a proof that arbitrary files are safe to publish. No arbitrary project directory, ZIP or prior evidence directory is uploaded wholesale.

Original upstream components keep their own licenses. Linking public code and publishing original analysis does not establish permission to distribute missing firmware or vendor SDK components. See [foundation comparison](openwrt-vs-rdkb.md) and [source inventory](../evidence/SOURCES.md).

## Investigation 006 additions

Included: original firmware/update, regulatory/radio, board/recovery and archive-audit reports; a supplied-results Investigation 005 carry-forward; public source revisions, document/fixture hashes, exact product/regulatory identifiers, search boundaries, tool limitations and unresolved requirements. New archive data is compact sanitized metadata, including representative upstream member names and parser/skipping counts.

Excluded: all newly downloaded HTML/PDF/source/JPEG bodies; raw compiled candidates, full archive inventories, extracted strings and tool logs; any target image or firmware release payload. Public certification and Element identifiers identify products/documents rather than an individual router. The corrected scan's full logs and script are preserved locally, with hashes in publication metadata.
