# Building the Gammastep Control Debian Package

## Introduction

Gammastep Control includes an automated build script
that allows users and developers to create their own
Debian installer directly from the repository source files.

The build process does not require administrator privileges
and does not install or execute Gammastep Control.

The build script is extensively commented to help readers
understand the individual steps involved in creating a
Debian package.

## Build Environment

The automated build procedure was developed and tested
on Linux Mint 22 MATE.

Other Debian-based Linux distributions may also be
compatible but have not been formally tested.

## Required Build Tools

The build script uses the following standard Linux tools.

| Tool | Purpose |
| --- | --- |
| bash | Execute the build script. |
| awk | Read package information. |
| chmod | Set file permissions. |
| dirname | Determine directory locations. |
| dpkg-deb | Build and inspect Debian packages. |
| gzip | Compress and verify documentation. |
| install | Create directories and copy files with specified permissions. |
| ln | Protect the completed installer against accidental replacement. |
| mkdir | Create directories. |
| mktemp | Create a unique temporary build directory. |
| rm | Remove temporary build files. |
| sha256sum | Calculate the installer checksum. |

The script checks for all required external commands
before beginning the build process.

## Building the Installer

### Step 1 - Obtain the Source Files

Download the complete repository source code from GitHub
and extract it into a directory of your choice.

Alternatively, clone the repository using Git.

Preserve the original directory structure. The build
script uses files from both the main repository directory
and the packaging directory.

### Step 2 - Open Terminal

Open the extracted repository directory in your file
manager.

Right-click an empty area and select Open in Terminal,
if available.

Confirm that you are in the correct directory by running:

```bash
pwd
ls
```

You should see `gammastep_control.py`, the `packaging`
directory and the project documentation.

### Step 3 - Run the Build Script

```bash
bash packaging/build-deb.sh
```

Do not use `sudo`. The script refuses to run with
administrator privileges.

The build script automatically performs the following
operations:

1. Checks for required build tools.
2. Verifies that required source files are available.
3. Reads the package name, version and architecture.
4. Creates a temporary working directory.
5. Constructs the Debian package directory structure.
6. Copies application files and assigns permissions.
7. Compresses and verifies the documentation.
8. Builds the Debian installer.
9. Checks that the package information and contents are readable.
10. Reports the completed installer's SHA-256 checksum.
11. Removes temporary build files.

### Step 4 - Locate the Completed Installer

The finished installer is placed in a directory named
`build` within the main repository directory.

For version 1.1.0, the resulting file is:

```text
build/gammastep-control_1.1.0_all.deb
```

The build script will display the complete installer
location when it finishes successfully.

Building the installer does not install the application
or change your display settings.

## Rebuilding an Installer

The build script includes protection against accidentally
overwriting an existing installer.

If an installer with the expected filename already exists,
the script stops and displays an explanatory message.

The existing installer remains unchanged.

To build another copy, move or rename the existing
installer before running the build script again.

For example, using your file manager, rename:

`gammastep-control_1.1.0_all.deb`

to:

`gammastep-control_1.1.0_first-build.deb`

Then repeat the build procedure.

## Understanding SHA-256 Checksums

A SHA-256 checksum represents the contents of a file
as a sequence of 64 hexadecimal characters.

Even a small change to a file will normally produce
a substantially different checksum.

### Why Might Two Installers Have Different Checksums?

Two independently built Debian installers can contain
identical application files while producing different
installer checksums.

Several factors can influence the resulting archive:

- File and directory timestamps.
- Archive metadata.
- Compression settings.
- Versions of the package-building tools.

### An Example from This Project

During development of version 1.1.0, the original
installer and an independently automated build were
compared.

| Property | Original Installer | Automated Build |
| --- | ---: | ---: |
| Installer size | 14,450 bytes | 14,378 bytes |
| Extracted files | 7 | 7 |

The installer checksums differed.

However, independent comparison confirmed that all seven
extracted files were byte-for-byte identical.

The packaged application files also had matching
permissions, ownership, sizes and installation paths.

The archive timestamps differed.

This demonstrates the distinction between comparing
complete package archives and comparing the individual
files contained within them.

### Verifying an Official Download

When verifying an installer downloaded from the official
project release, its checksum must match the published
checksum exactly.

A checksum difference in a locally rebuilt package does
not justify accepting a checksum mismatch in an official
download.

## Comparing Two Debian Installers

The following exercise demonstrates how to compare an
officially released installer with a locally built copy.

Neither installer needs to be installed.

Begin in the main repository directory with the official
version 1.1.0 installer saved in your Downloads directory
and your locally built installer in the build directory.

Use the same Terminal session throughout this exercise.

### Create a Temporary Comparison Directory

```bash
COMPARE_DIR=$(mktemp -d)
echo "$COMPARE_DIR"
```

### Extract the Official Installer

```bash
dpkg-deb --raw-extract \
    ~/Downloads/gammastep-control_1.1.0_all.deb \
    "$COMPARE_DIR/official"
```

### Extract the Locally Built Installer

```bash
dpkg-deb --raw-extract \
    build/gammastep-control_1.1.0_all.deb \
    "$COMPARE_DIR/local"
```

Confirm that both extraction commands completed without
errors before continuing.

### Compare the Extracted Files

```bash
diff -qr "$COMPARE_DIR/official" "$COMPARE_DIR/local"
echo "Exit status: $?"
```

The Linux `diff` command compares the extracted directory
structures and file contents.

| Exit Status | Meaning |
| --- | --- |
| 0 | No differences detected. |
| 1 | Differences detected. |
| 2 | A comparison error occurred. |

An exit status of 0 with no differences reported indicates
that the extracted file contents match.

This comparison includes the Debian package control file.

File ownership, permissions and timestamps require
separate examination.

### Examine Package Metadata

```bash
dpkg-deb --contents ~/Downloads/gammastep-control_1.1.0_all.deb
```

```bash
dpkg-deb --contents build/gammastep-control_1.1.0_all.deb
```

Compare the displayed permissions, ownership, file sizes,
timestamps and installation paths.

### Cleanup

Display the temporary directory location again.

```bash
echo "$COMPARE_DIR"
```

After completing your inspection, use your file manager
to remove only the temporary comparison directory
created during this exercise.

These comparisons help establish whether the packaged
files match. They do not independently establish the
security or trustworthiness of the software.

## Checking Package Quality with Lintian

Lintian is a Debian package analysis utility that helps
identify packaging errors, warnings and potential
violations of Debian packaging conventions.

Using Lintian is optional but recommended for developers
preparing packages for distribution.

### Installing Lintian

On compatible Debian-based systems, run:

```bash
sudo apt install lintian
```

### Checking the Locally Built Installer

From the main repository directory, run:

```bash
lintian build/gammastep-control_1.1.0_all.deb
echo "Exit status: $?"
```

Review any messages produced by Lintian.

An exit status of 0 indicates that Lintian completed
without findings that triggered its configured failure
criteria. Warnings may still require attention.

### Project Testing Results

During development of Gammastep Control 1.1.0, the
automatically built Debian installer was checked using
Lintian on Linux Mint 22 MATE.

- No errors were reported.
- No warnings were reported.
- Exit status was 0.

Results may vary with different versions of Lintian
and changes in Debian packaging conventions.

Lintian provides an additional quality check. Successful
completion does not guarantee application functionality,
security or compatibility with every Linux distribution.

## Further Reading

- [Project Overview](../README.md)
- [Development Guide](../DEVELOPMENT.md)
- [User Guide](../USER-GUIDE.md)
- [Testing Report](../TESTING.md)
- [Version History](../CHANGELOG.md)
- [License](../LICENSE)
