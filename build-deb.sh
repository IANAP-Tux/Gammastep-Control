#!/bin/bash
# SPDX-License-Identifier: GPL-3.0-or-later
#
# Gammastep Control — Debian package build script
#
# Builds the Debian installer from the published source files.
# No administrative privileges or network access are required
# when the necessary build tools are already installed.

set -euo pipefail

# Locate the source directory, regardless of where
# the script is launched from.
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"

# Define the package name and version.
PACKAGE="gammastep-control"
VERSION="1.0.1"
ARCH="all"
PACKAGE_DIR="${PACKAGE}_${VERSION}_${ARCH}"

# Use a separate build directory to protect the source files.
BUILD_DIR="build"
PKG="$BUILD_DIR/$PACKAGE_DIR"

# Refuse to overwrite an existing build.
if [ -e "$BUILD_DIR" ] || [ -L "$BUILD_DIR" ]; then
    echo "Error: The build directory already exists."
    echo "Move it elsewhere before building again."
    exit 1
fi

# Create the Debian package directory structure.
install -d -m 755 \
    "$PKG/DEBIAN" \
    "$PKG/usr/bin" \
    "$PKG/usr/share/applications" \
    "$PKG/usr/share/icons/hicolor/scalable/apps" \
    "$PKG/usr/share/doc/$PACKAGE" \
    "$PKG/usr/share/man/man1"

# Install the application executable.
install -m 755 gammastep_control.py \
    "$PKG/usr/bin/$PACKAGE"

# Install package metadata.
install -m 644 packaging/control \
    "$PKG/DEBIAN/control"

# Install the desktop launcher and application icon.
install -m 644 packaging/gammastep-control.desktop \
    "$PKG/usr/share/applications/"

install -m 644 packaging/gammastep-control.svg \
    "$PKG/usr/share/icons/hicolor/scalable/apps/"

# Install copyright and licensing information.
install -m 644 packaging/copyright \
    "$PKG/usr/share/doc/$PACKAGE/copyright"

# Compress the Debian changelog and manual page.
# The -n option omits original filenames and timestamps.
gzip -n -9 -c packaging/changelog \
    > "$PKG/usr/share/doc/$PACKAGE/changelog.gz"

gzip -n -9 -c packaging/gammastep-control.1 \
    > "$PKG/usr/share/man/man1/$PACKAGE.1.gz"

chmod 644 \
    "$PKG/usr/share/doc/$PACKAGE/changelog.gz" \
    "$PKG/usr/share/man/man1/$PACKAGE.1.gz"

# Build the Debian installer with root ownership
# recorded inside the package, without using sudo.
dpkg-deb --build --root-owner-group "$PKG"

# Generate and verify the installer checksum.
(
    cd "$BUILD_DIR"
    sha256sum "$PACKAGE_DIR.deb" > SHA256SUMS
    sha256sum -c SHA256SUMS
)

echo
echo "Build completed successfully."
echo "Installer: $BUILD_DIR/$PACKAGE_DIR.deb"
echo "Checksum:  $BUILD_DIR/SHA256SUMS"
