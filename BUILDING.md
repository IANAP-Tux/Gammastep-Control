# Building Gammastep Control

## Introduction

Gammastep Control can be built directly from the
published Python source code and Debian packaging files.

This guide describes two methods of building version 1.1.0.

- **Automated building** provides a convenient way to
  create a Debian installer using a single command.
- **Manual building** allows readers to examine and
  understand each individual step of the packaging process.

Both methods are provided to encourage independent
verification, experimentation and learning.

Readers interested in the automated build script,
package comparison, checksum verification and package
quality testing are encouraged to consult the
[Debian Packaging Guide](packaging/README.md).

## Build Requirements

The following tools are required for the automated build:

- Bash
- GNU Coreutils
- awk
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
sudo apt install bash coreutils mawk gzip dpkg
```

Optional verification tools can be installed using:

```bash
sudo apt install lintian diffutils tar
```

Administrator privileges are required to install
missing system packages.

Once the required tools are installed, building
Gammastep Control requires neither administrator
privileges nor an internet connection.

The build process does not require an active X11
desktop session or an attached display.

## Method 1: Automated Build

Open Terminal in the main repository directory.

Run the following command:

```bash
bash build-deb.sh
```

This command remains compatible with the original
version 1.0.1 building procedure.

The script forwards execution to the main automated
builder located in the packaging directory.

Alternatively, the main builder can be invoked directly.

```bash
bash packaging/build-deb.sh
```

Both commands use the same package-building procedure.
Choose either command. Running both is unnecessary.

### What the Build Script Does

The automated builder:

1. Checks for required tools and source files.
2. Reads package information from the Debian control file.
3. Creates a temporary working directory.
4. Constructs the required package directory structure.
5. Copies files and assigns appropriate permissions.
6. Compresses and verifies the documentation.
7. Builds and inspects the Debian installer.
8. Displays the installer location and SHA-256 checksum.
9. Automatically removes temporary build files.

### Completed Installer

A successful build produces the following installer:

```text
build/gammastep-control_1.1.0_all.deb
```

The SHA-256 checksum is displayed in Terminal.
A separate checksum file is not automatically created.

### Overwrite Protection

The script refuses to overwrite an existing installer
with the same filename.

To build another copy, move or rename the existing
installer before repeating the procedure.

### Additional Information

The build script does not install the application,
modify personal preferences, adjust the display or
download additional software.

Do not run the build script with sudo.

For a more detailed explanation of the automated
building procedure, see the
[Debian Packaging Guide](packaging/README.md).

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
PKG="manual-build/gammastep-control_1.1.0_all"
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
    sha256sum gammastep-control_1.1.0_all.deb > SHA256SUMS
    sha256sum -c SHA256SUMS
)
```

Exit the separate Bash session:

```bash
exit
```

The manually built installer is located in:

```text
manual-build/gammastep-control_1.1.0_all.deb
```

## Verifying the Installer

### Automated Build

The automated build script displays the installer's
SHA-256 checksum when the build completes successfully.

To calculate the checksum again, run the following
command from the main repository directory:

```bash
sha256sum build/gammastep-control_1.1.0_all.deb
```

Compare the result with the checksum displayed when
the installer was originally built.

The two checksums should match exactly.

### Manual Build

The manual building procedure creates a separate
SHA256SUMS file in the manual-build directory.

To verify the installer against that file, run:

```bash
(cd manual-build && sha256sum -c SHA256SUMS)
```

The expected result is:

```text
gammastep-control_1.1.0_all.deb: OK
```

### Understanding the Results

A matching checksum confirms that the installer
matches the corresponding recorded checksum.

It does not independently establish the authenticity
or security of the software.

Independently built installers may have different
checksums even when their packaged application files
are identical.

Archive timestamps, compression settings and
package-building tools can influence the resulting
installer checksum.

For instructions on comparing the actual contents
of two Debian installers, see the
[Debian Packaging Guide](packaging/README.md).

## Inspecting the Debian Package

The following examples use the automated build.

Display package metadata:

```bash
dpkg-deb --info build/gammastep-control_1.1.0_all.deb
```

Display package contents and permissions:

```bash
dpkg-deb --contents build/gammastep-control_1.1.0_all.deb
```

Check the package using Lintian:

```bash
lintian build/gammastep-control_1.1.0_all.deb
```

Compare the packaged executable with the source:

```bash
(
    set -o pipefail
    dpkg-deb --fsys-tarfile \
        build/gammastep-control_1.1.0_all.deb |
        tar -xOf - ./usr/bin/gammastep-control |
        cmp - gammastep_control.py
) && echo "Source verification: PASS"
```

## Installing the Built Package

For an automated build:

```bash
sudo apt install ./build/gammastep-control_1.1.0_all.deb
```

For a manual build:

```bash
sudo apt install ./manual-build/gammastep-control_1.1.0_all.deb
```

APT will resolve the application's required
dependencies when they are available.

Administrative privileges are required for package
installation, but not for running the application.

## Build Verification Results

Both the automated and manual build procedures for
Gammastep Control 1.1.0 were successfully tested on
December 14, 2026, using Linux Mint 22 MATE.

Testing was performed using the prepared publication
source code and Debian packaging files.

### Independent Build Testing

| Test | Automated Build | Manual Build |
| --- | --- | --- |
| Package construction | PASS | PASS |
| SHA-256 checksum generation | PASS | PASS |
| Python source integrity | PASS | PASS |
| Package control information | PASS | PASS |
| Application file permissions | PASS | PASS |
| Application file ownership | PASS | PASS |
| Installation paths | PASS | PASS |
| Extracted file contents | PASS | PASS |
| Lintian inspection | PASS | PASS |

Lintian reported zero errors and zero warnings for
both independently built installers.

All seven extracted files, including the Debian
control file, were byte-for-byte identical to their
counterparts in the original tested release installer.

### Additional Automated Build Testing

The following checks were also completed successfully:

- Bash syntax validation.
- Execution from outside the repository directory.
- Compatibility with the original build command.
- Automatic temporary directory cleanup.
- Protection against overwriting an existing installer.
- Preservation of installer integrity following a
  rejected overwrite attempt.

### Manual Build Testing

The manual building instructions were followed in
an isolated working directory using a clean Bash
session.

The resulting installer passed checksum verification,
package inspection and direct comparison of its
Python executable with the repository source code.

## Reproducibility and Limitations

The automated and manual building procedures successfully
produced Debian installers containing the same application
files and package control information as the original
tested release installer.

### Package Contents and Archive Checksums

All seven extracted files were verified to be
byte-for-byte identical across the three installers.

However, the complete Debian archives produced different
SHA-256 checksums.

During automated build testing, the following differences
were observed:

| Property | Original Installer | Automated Build |
| --- | ---: | ---: |
| Installer size | 14,450 bytes | 14,378 bytes |
| Extracted files | 7 | 7 |
| Extracted file contents | Identical | Identical |
| File and directory timestamps | Nov 27 – Dec 12, 2026 | Dec 14, 2026 |

The original installer contained file and directory
timestamps from several stages of development.

The automated builder created new files and directories
during package construction, resulting in different
timestamps.

Archive timestamps, compression settings and differences
in build environments can affect the resulting package
size and checksum.

Byte-for-byte reproducibility of the complete Debian
archive has not been established.

### Testing Limitations

The independently built automated and manual packages
were inspected and compared with the original release
installer.

They were not separately installed and functionally
tested.

The original release installer was successfully
installed and functionally tested on three computers
running Linux Mint 22 MATE with X11.

Testing on other Linux distributions, desktop environments
and package-building tool versions was outside the
scope of this release.

For additional information about application testing,
see the [Testing Report](TESTING.md).

For practical examples of independent package inspection
and comparison, see the
[Debian Packaging Guide](packaging/README.md).

## License

Gammastep Control and its build script are
distributed under the GNU General Public License,
version 3 or any later version.

See [LICENSE](LICENSE) for the full license text.
