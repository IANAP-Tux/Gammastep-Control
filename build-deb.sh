#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
#
# Gammastep Control - Build Script Launcher
#
# Preserve the original build command introduced in
# version 1.0.1 while keeping the complete package
# building procedure in the packaging directory.

set -euo pipefail

# Locate the repository directory independently of
# the current Terminal working directory.
SOURCE_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"

# Identify the main Debian package building script.
BUILD_SCRIPT="$SOURCE_DIR/packaging/build-deb.sh"

# Confirm that the main build script is available.
if [[ ! -f "$BUILD_SCRIPT" || ! -r "$BUILD_SCRIPT" ]]; then
    echo "Cannot locate or read the package building script." >&2
    exit 1
fi

# Transfer execution to the main build script.
# Its exit status is returned directly to the caller.
exec bash "$BUILD_SCRIPT" "$@"
