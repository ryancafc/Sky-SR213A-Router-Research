#!/usr/bin/env bash
# Manual development-container preparation. No router operations.
set -euo pipefail
mode=${1:---check}
if [[ "$mode" != --check && "$mode" != --install ]]; then
    printf 'Usage: bash %s [--check|--install]\n' "$0" >&2
    exit 2
fi
if [[ -z ${CONTAINER_ID:-} ]]; then
    printf 'Run this inside the selected Distrobox container. No host install attempted.\n' >&2
    exit 2
fi
# shellcheck disable=SC1091
. /etc/os-release
if [[ ${ID:-} != ubuntu || ${VERSION_ID:-} != 24.04 ]]; then
    printf 'This package manifest is for Ubuntu 24.04 only. Existing container left unchanged.\n' >&2
    exit 2
fi
packages=(
    binwalk tshark tcpdump device-tree-compiler binutils gdb-multiarch
    gcc-arm-linux-gnueabihf gcc-aarch64-linux-gnu
    binutils-arm-linux-gnueabihf binutils-aarch64-linux-gnu
    libc6-dev-armhf-cross libc6-dev-arm64-cross
    qemu-system-arm qemu-user squashfs-tools mtd-utils miniupnpc
    python3 python3-venv python3-pip git build-essential cmake ninja-build
    pkg-config flex bison autoconf automake libtool ca-certificates curl
)
missing=()
for package in "${packages[@]}"; do
    status=$(dpkg-query -W -f='${Status}' "$package" 2>/dev/null || true)
    if [[ "$status" == 'install ok installed' ]]; then
        printf '%s: installed\n' "$package"
    else
        printf '%s: missing\n' "$package"
        missing+=("$package")
    fi
done
if [[ "$mode" == --check ]]; then
    printf 'Check complete; missing packages: %d. No installation performed.\n' "${#missing[@]}"
    exit 0
fi
if (( ${#missing[@]} == 0 )); then
    printf 'All listed packages are already installed.\n'
    exit 0
fi
sudo apt-get update
sudo env DEBIAN_FRONTEND=noninteractive apt-get install --no-install-recommends "${missing[@]}"
