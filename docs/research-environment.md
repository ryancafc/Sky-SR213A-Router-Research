# Execution environment and manual tool preparation

## Investigation 006 status

The researcher reports the Ubuntu 24.04 research environment is operational. The completed network results are carried forward in [Investigation 005](investigations/005.md), S42. They were accepted without repeating discovery tests. The restrictions and installation instructions below describe the earlier Investigation 004 session; they are historical observations and do not override the newer operational report. Tool-specific analysis in Investigation 006 is documented separately, without assuming every previously installed wrapper works.

## Historical Investigation 004 session

**The Investigation 004 session had Bazzite filesystem access through a restricted execution environment, not an unrestricted host terminal.** The observed restrictions do not establish that the physical host, Podman installation or router networking is broken. No separately exposed host-terminal or desktop-control capability was available to this chat. [S34; high observation, exact sandbox implementation/location not established.](../evidence/SOURCES.md)

## What was verified

| Observation | Meaning | Confidence |
|---|---|---|
| Bazzite files and existing RoomHub project are readable; new research files can be written | Real project contents are accessible within the allowed workspace | High observed; access is not unrestricted host control |
| Active seccomp filter, NoNewPrivs and zero effective capabilities; restricted UID mapping | Process runs under explicit restrictions | High observed; does not identify the precise product providing them |
| IPv4 UDP socket creation fails with `EPERM`, before any send | Local-router probing cannot run here | High observed; no conclusion about router service availability |
| Visible route table has no route entries | This network view is unsuitable for discovery | High observed; not the unrestricted host route table |
| Prior Podman invocation failed writing its runtime directory outside writable scope | Container inspection was blocked by this execution boundary | High retained result; actual container inventory unknown |
| Connected public-source and GitHub retrieval work | Public research and repository documentation can proceed | High observed; independent of shell network access |

Source: [sanitized environment observations](../evidence/environment-summary.json), S34. No raw process arguments, environment variables, hostnames, user paths or namespace inode identifiers are published.

An execution tool's PTY option would still run inside its assigned boundary; it would not prove access to the normal desktop terminal. No alternate executor, namespace escape, privilege override, seccomp change or Podman-state repair was attempted. [S34; high scope observation.]

## Existing installations

| Tool | Current result |
|---|---|
| Ghidra | Flatpak installed, 12.1.3; retained bundled-Java check. GUI/decompiler session not launched |
| Wireshark / Tshark | Wireshark Flatpak installed, 4.6.10. Investigation 003's project-local Tshark wrapper still executes |
| DTC / fdtget | Investigation 003 local build, DTC 1.6.1, retained source verification and successful version/readback checks |
| GDB | Native GDB accepts both ARM and AArch64 architecture selection; separate `gdb-multiarch` executable unnecessary for that capability |
| QEMU | AArch64 userspace static emulator 11.1.3 executes; ARM/AArch64 system emulators not on checked PATH |
| Native development tools | Prior native GCC, build dependencies, Python, Git, binutils, tcpdump and SquashFS checks retained |
| Binwalk / original Tshark exports | Existing wrappers target `roomhub-re`; accessing that container is blocked here |
| UBI Reader | Prior Python 3.12 package tree is reached through a Python 3.15 interpreter and fails import; no incompatible PYTHONPATH workaround applied |
| Missing checked commands | ARM/ARM64 GCC cross-compilers, system QEMU, `mtdinfo`, `ubinfo`, `upnpc` |

Confidence: high for the specific current or explicitly retained checks; no claim about tools inside inaccessible containers. S34–S35. A failed attempt to use an unsupported Flatpak info option was corrected by reading ordinary `flatpak info`; installed versions above come from the successful check.

## Commands for the normal Bazzite desktop terminal

These commands are for a terminal opened normally by the user on Bazzite. They do not relax this chat's execution restrictions and do not contact or change the router. Start with inspection:

```bash
cd "$HOME/RoomHub/Research/Publication/Sky-SR213A-Router-Research"
bash scripts/inspect-research-environment.sh
podman ps -a --format '{{.Names}} {{.Status}}'
distrobox list
```

If `roomhub-dev` or `roomhub-re` is listed, inspect that existing container first. Substitute the verified name:

```bash
distrobox enter --name roomhub-dev -- cat /etc/os-release
distrobox enter --name roomhub-dev -- bash "$HOME/RoomHub/Research/Publication/Sky-SR213A-Router-Research/scripts/inspect-research-environment.sh"
```

Do not run an enter command for an unlisted name: Distrobox can offer to create a missing container. Do not delete runtime files or reset container storage based on the earlier sandbox error. [S31, S34; high documented/observed boundary.]

### Missing tools in an Ubuntu 24.04 development container

The supplied helper is deliberately restricted to Ubuntu 24.04 **inside a container**. It checks installed Debian packages before adding missing ones. If an existing compatible container already provides the tools, use it. For a new dedicated container only when needed:

```bash
distrobox create --name roomhub-research-u2404 --image docker.io/library/ubuntu:24.04
distrobox enter --name roomhub-research-u2404
```

Then run **inside that container**:

```bash
cd "$HOME/RoomHub/Research/Publication/Sky-SR213A-Router-Research"
bash scripts/prepare-ubuntu-research-tools.sh --check
bash scripts/prepare-ubuntu-research-tools.sh --install
```

The helper installs missing trusted-distribution tools rather than layering packages onto Bazzite: Binwalk, Tshark/TCPDump, DTC, binutils, GDB Multiarch, ARM/ARM64 cross-compilers, system/user QEMU, SquashFS, MTD Utils, MiniUPnPc and build/Python dependencies. Existing Ghidra/Wireshark Flatpaks are not reinstalled. Package versions come from the container's configured Ubuntu repositories; Binwalk and MiniUPnPc are in Ubuntu's universe component. If the helper reports a missing repository/package, keep that explicit error rather than substituting an unreviewed download. [S31–S33; high command/catalog basis, not executed here.]

### UBI Reader in a new matching Python environment

Still inside the Ubuntu container:

```bash
ROOMHUB_UBI_ENV="$HOME/RoomHub/Research/Toolchain/ubi-reader-u2404"
if [ -e "$ROOMHUB_UBI_ENV" ]; then
    "$ROOMHUB_UBI_ENV/bin/ubireader_display_info" --help
else
    python3 -m venv "$ROOMHUB_UBI_ENV"
    "$ROOMHUB_UBI_ENV/bin/python" -m pip install --index-url https://pypi.org/simple ubi-reader
    "$ROOMHUB_UBI_ENV/bin/ubireader_display_info" --help
fi
```

This leaves the old pipx environment intact. If the selected new path already exists but is broken, stop at the error and choose another fresh path rather than overwriting it. Publisher documentation supports installation with pip; the dedicated environment avoids interpreter/site-package mismatch. [S33–S35; high rationale, repair not executed here.]

### Verify the tools

```bash
aarch64-linux-gnu-gcc -dumpmachine
arm-linux-gnueabihf-gcc -dumpmachine
gdb-multiarch --batch -ex 'set architecture aarch64' -ex 'set architecture arm'
qemu-system-aarch64 --version
qemu-system-arm --version
dtc -v
binwalk --help
tshark --version
mtdinfo --version
ubinfo --version
upnpc -h
```

No image is booted, flashed or extracted by these checks, and `upnpc -h` requests help only. Do not run flash-writing MTD utilities merely because the package is installed. Tool availability does not establish SR213A firmware compatibility. Share only a redacted status summary; keep raw router exports and personal identifiers out of the public repository. [S00, S31–S35; high scope.]

If IPv4 creation works in the normal terminal but fails in this chat, that supports the isolation diagnosis. If Podman also fails in the normal terminal, its host-side problem needs separate evidence; the sandbox error alone cannot identify a repair. No policy change or bypass is prescribed here. [S34; high diagnostic distinction.]
