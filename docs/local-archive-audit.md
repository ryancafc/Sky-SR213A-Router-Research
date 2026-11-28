# Investigation 006 — bounded local archive audit

Date: 28 November 2026. No router connection, reset, bootloader interaction, source-member execution or firmware flash was performed. All new files are beneath this investigation's archive-audit directory. Existing RoomHub OS versions and original source archives remain untouched.

The archives **do contain previously unreported compiled binaries**, but the inspected examples are upstream test fixtures and build-support components. No compiled Sky SR213/SR213A firmware image, Sky root filesystem, board DTB or complete release-matched BSP was established.

The corrected recursive scan inspected 950,064 regular-member occurrences, including nested compressed content, across 1,785 distinct nested containers. Identical compressed containers were reused 938 times instead of recursively rescanned. The 5,812,310,087-byte aggregate counts compressed member bytes and expanded descendants, rather than unique leaf source bytes. The scan found 485 magic-hit occurrences, representing 426 unique SHA-256-addressed candidates: 408 ELF-prefix candidates, 10 Unix ar archives, six DOS/PE-prefix candidates, one UBI image and one UBIFS image. Prefix candidates include malformed test data and do not all represent valid executables.

Of those 426 unique candidates, 418 occur in upstream tests/testsuite/testdata, six are LZO prebuilt i386 assembly objects, one is Dibbler's Windows bison++ parser-generator tool, and one is a logrotate test configuration containing an ELF-like prefix rather than a valid ELF executable. Even an AArch64 executable or `.ko` is not automatically a target firmware component.

## Representative evidence

| Member chain (inside an original archive) | SHA-256 | Observation and scope |
|---|---|---|
| elfutils-0.186 source → tests/testfileaarch64.bz2 → decompressed | `9ca941829b9b1d7a6ca79796d979bacf5f440e562bef838e564a77063247420b` | 10,032 bytes; readelf confirms ELF64 little-endian AArch64 EXEC. Upstream parser test fixture. |
| elfutils-0.186 source → tests/hello_aarch64.ko.bz2 → decompressed | `e8cf44e89b972016a9c4064f492a0d6a4a682eb36c6eefdda66da96549d0c061` | 43,480 bytes; readelf confirms ELF64 AArch64 REL. Strings exposes Fedora-era 3.12 module vermagic, not a Sky kernel identification. |
| util-linux-2.37.4 source → tests/ts/blkid/images-fs/ubi.img.xz → decompressed | `a1a97a4116439e901b429cf3e016db1a3df10e80e0b0104ead74453f4e36c33a` | 1,482,752 bytes; file identifies UBI version 1. Header VID offset 2048 and data offset 4096. Filesystem probing fixture, not Sky flash geometry. |
| util-linux-2.37.4 source → tests/ts/blkid/images-fs/ubifs.img.xz → decompressed | `77d524be5a00f29314122ae698cb6d9fda96275aa831c005f82a2be7275ed2a0` | 1,703,936 bytes; Binwalk identifies UBIFS at offset zero. No target filesystem structure obtained. |
| Dibbler source → Port-win32/bison++.exe | `748fff33c6f8914b2be64833eac64371d2d60c0ff24f1cb75221bdce0b4cc767` | 110,592 bytes; objdump identifies PE i386. Host-side Windows build-support tool. |

Full exact original-archive/member chains, original hashes, sizes, coverage limits, representative tool outcomes and local audit hashes are in [sanitized audit metadata](../evidence/archive-audit-006.json). This is the compact metadata file suitable for sanitized publication. Raw member bytes, tool logs, full inventories and source archives must remain local.

## Board-specific evidence

Recursive filename inspection found no `boardparms` filename, no SR213/HUB6/Sky-prefixed board DTS/DTB filename and no `.config` filename within scanned coverage. There are 141 generic Broadcom DTS/DTSI filename matches inside the upstream Linux 4.19 source carried by `linux-libc-headers`; these are not a Sky vendor BSP or installed production kernel configuration. The archive filenames are development releases and differ from the previously reported `SR213_8.6p4s1_PROD_sey` target release.

This is a member-name/header audit rather than a global text search for all chip identifiers. Prior recipe/selected-source analysis remains relevant; neither compiler architecture namespaces nor generic kernel source prove the running processor, wireless part, release build flags or board parameter selection.

## Tool use and limitations

Readelf, objdump and strings were run on representative compiled AArch64 fixtures. The host objdump recognized `elf64-little` but reported architecture UNKNOWN, so it did not provide AArch64 instruction disassembly. Binwalk was run on UBI and UBIFS fixtures; it identified UBIFS, while its UBI run returned success without a signature result. `file` and direct header-field inspection corroborated the UBI format. The host UBI Reader entrypoint failed with `ModuleNotFoundError: ubireader`; this is a host Python environment failure, not evidence of corrupted firmware. No successful UBI Reader filesystem decode is claimed.

Ghidra was not run because no target binary was acquired. DTC was not run because no target DTB was identified. SquashFS Tools were not run because no start-magic SquashFS candidate was identified. No claim is made that these tools analyzed a production Sky image. A legitimate target image would still require the full offline tool workflow requested by the user.

The read-only scan uses a 256 MiB member limit, 12 GiB aggregate byte budget, depth six and two million member budget; no global budget/depth limit was reached. Its 111 explicit coverage notes comprise 90 parser errors, 10 unparsed name/header container candidates, two encrypted ZIP members, five ZIP members declaring five-billion-byte expansion and four oversized sparse tar members. Many failures are intentionally malformed upstream archive/parser test fixtures. They are retained as limitations rather than silently ignored. Nonregular archive entries were counted and skipped; no symlink was followed or archive path extracted. Unsupported formats, encrypted/skipped content and arbitrary firmware signatures at interior offsets remain outside the negative search claim.

An initial scan stopped the first root at an uncaught malformed gzip test fixture. That first pass is retained locally under `archive-audit/results`; a corrected exception handler was used for the accepted scan under `archive-audit/validated-results`. No root scan stopped in the corrected run. The reproducible script is `archive-audit/audit_archives.py`; run it with explicit `--firmware-dir` and new `--output` paths. It never executes archive members.

All three original SHA-256 values matched before and after the accepted scan and match the prior Investigation 003 input ledger. Hash matching preserves byte identity but does not establish original publisher authentication, redistribution permission or release correspondence.

Source record: [S43](../evidence/SOURCES.md). The full inventory, exact scan script and validation logs are retained in the local research archive; their hashes are recorded in the sanitized metadata.
