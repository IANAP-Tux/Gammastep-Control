#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
#
# Gammastep Control - Debian Package Builder
#
# Build a Debian installer from the repository source files.
# Administrator privileges are not required.
#
# Conceived, directed and tested by Tom Kohler.
# Developed with assistance from OpenAI's ChatGPT.

# Stop when a command fails, an undefined variable is used,
# or any command in a pipeline fails.
set -euo pipefail

# Establish predictable permissions for newly created files.
umask 022

# Confirm that all required external commands are available
# before attempting to prepare or build the package.
required_tools=(
    awk
    chmod
    dirname
    dpkg-deb
    gzip
    install
    ln
    mkdir
    mktemp
    rm
    sha256sum
)

for tool in "${required_tools[@]}"; do
    if ! command -v "$tool" >/dev/null 2>&1; then
        echo "Required build tool not found: $tool" >&2
        exit 1
    fi
done

# Determine the location of this script independently of
# the directory from which the user launched it.
PACKAGING_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
SOURCE_DIR="$(dirname -- "$PACKAGING_DIR")"

# Identify the application source and package metadata.
SOURCE_FILE="$SOURCE_DIR/gammastep_control.py"
CONTROL_FILE="$PACKAGING_DIR/control"

# Prevent accidental execution with administrator privileges.
if [[ $EUID -eq 0 ]]; then
    echo "Please run this build script without sudo." >&2
    exit 1
fi

# Confirm that all required application and packaging
# files exist and can be read before beginning the build.
required_files=(
    "$SOURCE_FILE"
    "$CONTROL_FILE"
    "$PACKAGING_DIR/gammastep-control.desktop"
    "$PACKAGING_DIR/gammastep-control.svg"
    "$PACKAGING_DIR/gammastep-control.1"
    "$PACKAGING_DIR/changelog"
    "$PACKAGING_DIR/copyright"
)

for file in "${required_files[@]}"; do
    if [[ ! -f "$file" || ! -r "$file" ]]; then
        echo "Missing or unreadable file: $file" >&2
        exit 1
    fi
done

# Read package information directly from the control file.
# This avoids maintaining duplicate version information.
PACKAGE_NAME="$(awk '$1 == "Package:" {print $2}' "$CONTROL_FILE")"
VERSION="$(awk '$1 == "Version:" {print $2}' "$CONTROL_FILE")"
ARCHITECTURE="$(awk '$1 == "Architecture:" {print $2}' "$CONTROL_FILE")"

# Confirm that the package information is suitable for
# constructing the expected installer filename.
if [[ "$PACKAGE_NAME" != "gammastep-control" ||
      "$ARCHITECTURE" != "all" ||
      ! "$VERSION" =~ ^[0-9]+(\.[0-9]+)+$ ]]; then
    echo "Invalid or unsupported package information." >&2
    exit 1
fi

# Construct the installer filename from the package metadata.
PACKAGE_FILE="${PACKAGE_NAME}_${VERSION}_${ARCHITECTURE}.deb"

echo "Package: $PACKAGE_NAME"
echo "Version: $VERSION"
echo "Architecture: $ARCHITECTURE"
echo "Installer: $PACKAGE_FILE"

# Keep generated installers separate from the source files
# and packaging instructions.
OUTPUT_DIR="$SOURCE_DIR/build"
OUTPUT_FILE="$OUTPUT_DIR/$PACKAGE_FILE"

mkdir -p -- "$OUTPUT_DIR"

# Refuse to overwrite an existing installer.
if [[ -e "$OUTPUT_FILE" || -L "$OUTPUT_FILE" ]]; then
    echo "Installer already exists: $OUTPUT_FILE" >&2
    echo "Move or rename it before rebuilding." >&2
    exit 1
fi

# Create a unique temporary working directory inside the
# output directory, keeping all build files together.
BUILD_DIR="$(mktemp -d "$OUTPUT_DIR/.build-XXXXXXXX")"

# Remove only the temporary directory created by this script.
# The original source files and finished installer are retained.
cleanup() {
    rm -rf -- "$BUILD_DIR"
}

# Run the cleanup function whenever the script exits.
trap cleanup EXIT

# Convert common interruption signals into controlled exits.
trap 'exit 129' HUP
trap 'exit 130' INT
trap 'exit 143' TERM

# The package root represents the filesystem layout that
# will be installed on the destination computer.
PACKAGE_ROOT="$BUILD_DIR/package"

mkdir -m 0755 -- "$PACKAGE_ROOT"

echo "Temporary build directory created."

# Create the directory structure required by the package.
# All directories must be accessible to ordinary users.
install -d -m 0755 \
    "$PACKAGE_ROOT/DEBIAN" \
    "$PACKAGE_ROOT/usr/bin" \
    "$PACKAGE_ROOT/usr/share/applications" \
    "$PACKAGE_ROOT/usr/share/icons/hicolor/scalable/apps" \
    "$PACKAGE_ROOT/usr/share/doc/$PACKAGE_NAME" \
    "$PACKAGE_ROOT/usr/share/man/man1"

# Copy the Debian package metadata.
install -m 0644 "$CONTROL_FILE" \
    "$PACKAGE_ROOT/DEBIAN/control"

# Install the Python application with executable permissions.
install -m 0755 "$SOURCE_FILE" \
    "$PACKAGE_ROOT/usr/bin/$PACKAGE_NAME"

# Install the desktop application menu launcher.
install -m 0644 "$PACKAGING_DIR/gammastep-control.desktop" \
    "$PACKAGE_ROOT/usr/share/applications/gammastep-control.desktop"

# Install the scalable application icon.
install -m 0644 "$PACKAGING_DIR/gammastep-control.svg" \
    "$PACKAGE_ROOT/usr/share/icons/hicolor/scalable/apps/gammastep-control.svg"

# Install the copyright and licensing information.
install -m 0644 "$PACKAGING_DIR/copyright" \
    "$PACKAGE_ROOT/usr/share/doc/$PACKAGE_NAME/copyright"

echo "Application files and package directories prepared."

# Compress the Debian changelog and Linux manual page.
# Preserve the original readable documentation files.
# Omitting filenames and timestamps from gzip headers
# helps produce consistent compressed documentation.
CHANGELOG_FILE="$PACKAGE_ROOT/usr/share/doc/$PACKAGE_NAME/changelog.gz"
MANUAL_FILE="$PACKAGE_ROOT/usr/share/man/man1/$PACKAGE_NAME.1.gz"

gzip -9 -n -c "$PACKAGING_DIR/changelog" > "$CHANGELOG_FILE"

gzip -9 -n -c "$PACKAGING_DIR/gammastep-control.1" > "$MANUAL_FILE"

# Ensure that all users can read the documentation.
chmod 0644 "$CHANGELOG_FILE" "$MANUAL_FILE"

# Verify the integrity of both compressed files.
gzip -t "$CHANGELOG_FILE" "$MANUAL_FILE"

echo "Documentation compressed and verified."

# Build the Debian installer inside the temporary directory.
# Assign root ownership to packaged files without requiring
# the developer to run the build script as root.
TEMP_PACKAGE="$BUILD_DIR/$PACKAGE_FILE"

dpkg-deb --root-owner-group --build \
    "$PACKAGE_ROOT" "$TEMP_PACKAGE"

# Confirm that the newly created installer is readable
# and contains accessible package information and files.
dpkg-deb --info "$TEMP_PACKAGE" > /dev/null
dpkg-deb --contents "$TEMP_PACKAGE" > /dev/null

# Ensure that the completed installer is readable by others.
chmod 0644 "$TEMP_PACKAGE"

# Create the final installer without overwriting an existing
# destination, even if another file appeared during the build.
#
# Both locations are on the same filesystem because the
# temporary directory was created inside the output directory.
#
# Automatic cleanup removes the temporary filename while
# retaining the completed installer through its hard link.
ln -T -- "$TEMP_PACKAGE" "$OUTPUT_FILE"

# Report the completed build and its SHA-256 checksum.
echo
echo "Debian package built successfully."
echo "Installer: $OUTPUT_FILE"
echo
echo "SHA-256 checksum:"
sha256sum "$OUTPUT_FILE"
