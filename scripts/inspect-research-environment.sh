#!/usr/bin/env bash
# Read-only tool/environment inspection. Sends no network packets.
set -u
python3 - <<'PY'
from pathlib import Path
import platform, socket, sys
try:
    release = platform.freedesktop_os_release()
    print('OS:', release.get('ID'), release.get('VERSION_ID'))
except OSError:
    print('OS: unavailable')
print('Python:', '.'.join(map(str, sys.version_info[:3])))
try:
    status = Path('/proc/self/status').read_text().splitlines()
    for line in status:
        if line.startswith(('NoNewPrivs:', 'Seccomp:', 'Seccomp_filters:', 'CapEff:')):
            print(line)
except OSError as error:
    print('Process restriction summary unavailable:', type(error).__name__)
try:
    connection = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    connection.close()
    print('IPv4 socket creation: available; no connect or send performed')
except OSError as error:
    print('IPv4 socket creation: denied/unavailable, errno', error.errno)
PY
for tool in ghidra ghidraRun binwalk wireshark tshark tcpdump dtc readelf objdump \
    gdb gdb-multiarch arm-linux-gnueabihf-gcc aarch64-linux-gnu-gcc \
    qemu-aarch64-static qemu-system-aarch64 qemu-system-arm \
    unsquashfs ubireader_display_info mtdinfo ubinfo upnpc python3 git gcc make cmake ninja; do
    if command -v "$tool" >/dev/null 2>&1; then
        tool_path=$(command -v "$tool")
        printf '%s: found' "$tool"
        if [ -f "$tool_path" ] && head -c 4096 "$tool_path" 2>/dev/null | grep -q '# distrobox_binary'; then
            printf ' (container-export wrapper; inspect its container before executing)'
        fi
        printf '\n'
    else
        printf '%s: not on PATH\n' "$tool"
    fi
done
if command -v flatpak >/dev/null 2>&1; then
    for app in org.ghidra_sre.Ghidra org.wireshark.Wireshark; do
        if flatpak info "$app" >/dev/null 2>&1; then
            printf '%s: installed Flatpak\n' "$app"
        else
            printf '%s: not verified\n' "$app"
        fi
    done
fi
