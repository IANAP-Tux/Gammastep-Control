# Building Gammastep Control

## Introduction

Gammastep Control can be built directly from the
published source code and Debian packaging files.

Users are not required to use the prebuilt installer
provided with the GitHub release.

This document describes both automated and manual
methods of building version 1.0.1.

## Build Requirements

The following tools are required:

- Bash
- GNU Coreutils
- gzip
- dpkg-deb

Optional verification tools:

- Lintian
- GNU Diffutils
- GNU Tar

These tools are commonly available on Debian-based
Linux distributions.

On Linux Mint, Ubuntu or Debian, missing build tools
can be installed using:

```bash
sudo apt install bash coreutils gzip dpkg
```

Optional verification tools can be installed using:

```bash
sudo apt install lintian diffutils tar
```

Administrative privileges are required to install
missing system packages, but not to build Gammastep
Control itself.

## Method 1: Automated Build

Open a Terminal in the downloaded source directory.

Run:

```bash
bash build-deb.sh
```

The script creates a separate build directory
containing the Debian package structure, installer
and SHA-256 checksum.

The resulting installer is:

```text
build/gammastep-control_1.0.1_all.deb
```

The accompanying checksum file is:

```text
build/SHA256SUMS
```

The build script does not require administrative
privileges or network access when the necessary
build tools are already installed.

It does not install the application, modify personal
preferences or download additional software.

If the build directory already exists, the script
refuses to overwrite it. Move the existing build
directory elsewhere before attempting another build.

## Method 2: Manual Build

The following procedure builds the Debian package
without using the automated build script.

Open a Terminal in the downloaded source directory.

Start a separate Bash session without loading
personal shell startup configuration files:

```bash
bash --noprofile --norc
```

Your Terminal prompt may change to something
similar to `bash-5.2$`. This is normal.

Verify your current working directory:

```bash
pwd
ls -l gammastep_control.py
```

Ensure you are in the downloaded source directory
and that the Python source file is present.

If necessary, navigate to the correct source
directory before continuing.

Configure Bash to stop if a command fails:

```bash
set -euo pipefail
```

Define the package directory:

```bash
PKG="manual-build/gammastep-control_1.0.1_all"
```

Create a new build directory:

```bash
mkdir -m 755 manual-build
```

This command fails if the directory already exists,
protecting any previous manual build.

Create the package directory structure:

```bash
install -d -m 755 \
    "$PKG/DEBIAN" \
    "$PKG/usr/bin" \
    "$PKG/usr/share/applications" \
    "$PKG/usr/share/icons/hicolor/scalable/apps" \
    "$PKG/usr/share/doc/gammastep-control" \
    "$PKG/usr/share/man/man1"
```

Install the application executable:

```bash
install -m 755 gammastep_control.py \
    "$PKG/usr/bin/gammastep-control"
```

Install the Debian package metadata:

```bash
install -m 644 packaging/control \
    "$PKG/DEBIAN/control"
```

Install the desktop launcher:

```bash
install -m 644 packaging/gammastep-control.desktop \
    "$PKG/usr/share/applications/"
```

Install the application icon:

```bash
install -m 644 packaging/gammastep-control.svg \
    "$PKG/usr/share/icons/hicolor/scalable/apps/"
```

Install the copyright documentation:

```bash
install -m 644 packaging/copyright \
    "$PKG/usr/share/doc/gammastep-control/copyright"
```

Compress the Debian changelog:

```bash
gzip -n -9 -c packaging/changelog \
    > "$PKG/usr/share/doc/gammastep-control/changelog.gz"
```

Compress the manual page:

```bash
gzip -n -9 -c packaging/gammastep-control.1 \
    > "$PKG/usr/share/man/man1/gammastep-control.1.gz"
```

Set the documentation permissions:

```bash
chmod 644 \
    "$PKG/usr/share/doc/gammastep-control/changelog.gz" \
    "$PKG/usr/share/man/man1/gammastep-control.1.gz"
```

Build the Debian installer:

```bash
dpkg-deb --build --root-owner-group "$PKG"
```

Generate and verify its checksum:

```bash
(
    cd manual-build
    sha256sum gammastep-control_1.0.1_all.deb > SHA256SUMS
    sha256sum -c SHA256SUMS
)
```

Exit the separate Bash session:

```bash
exit
```

The manually built installer is located in:

```text
manual-build/gammastep-control_1.0.1_all.deb
```

## Verifying the Installer

For an automated build, run:

```bash
(cd build && sha256sum -c SHA256SUMS)
```

For a manual build, run:

```bash
(cd manual-build && sha256sum -c SHA256SUMS)
```

The expected result is:

```text
gammastep-control_1.0.1_all.deb: OK
```

A matching checksum confirms that the installer
matches the corresponding checksum file. It does
not independently establish the authenticity or
security of the software.

## Inspecting the Debian Package

The following examples use the automated build.

Display package metadata:

```bash
dpkg-deb --info build/gammastep-control_1.0.1_all.deb
```

Display package contents and permissions:

```bash
dpkg-deb --contents build/gammastep-control_1.0.1_all.deb
```

Check the package using Lintian:

```bash
lintian build/gammastep-control_1.0.1_all.deb
```

Compare the packaged executable with the source:

```bash
(
    set -o pipefail
    dpkg-deb --fsys-tarfile \
        build/gammastep-control_1.0.1_all.deb |
        tar -xOf - ./usr/bin/gammastep-control |
        cmp - gammastep_control.py
) && echo "Source verification: PASS"
```

## Installing the Built Package

For an automated build:

```bash
sudo apt install ./build/gammastep-control_1.0.1_all.deb
```

For a manual build:

```bash
sudo apt install ./manual-build/gammastep-control_1.0.1_all.deb
```

APT will resolve the application's required
dependencies when they are available.

Administrative privileges are required for package
installation, but not for running the application.

## Build Verification Results

Both the automated and manual build procedures
were tested on Linux Mint 22 MATE on
December 7, 2026.

The following checks passed for both build methods:

- Independent package construction.
- SHA-256 checksum verification.
- Lintian inspection with zero errors or warnings.
- Package file permissions and ownership.
- Package metadata comparison.
- Comparison of all six packaged files against
  the original tested installer.

Additional automated build checks passed:

- Bash syntax validation.
- Protection against overwriting an existing build.
- Installer integrity following a rejected build.

The manual build instructions were refined during
testing to prevent personal Bash startup settings
from interfering with the working directory.

All six packaged files from both build methods
had matching SHA-256 checksums when compared
with the original tested Debian installer.

## Reproducibility and Limitations

Both independently built packages contained
identical file contents and package metadata
when compared with the original tested installer.

However, complete Debian archive checksums may
differ because of build timestamps, compression
tools or other environmental differences.

Byte-for-byte reproducibility of the entire Debian
archive has not been established.

Both independently built packages were inspected
but were not separately installed and functionally
tested.

The original release installer was successfully
installed and functionally tested on all three
Linux Mint 22 MATE test computers.

## License

Gammastep Control and its build script are
distributed under the GNU General Public License,
version 3 or any later version.

See [LICENSE](LICENSE) for the full license text.
