# Gammastep Control 1.1.0

Gammastep Control is a free, open-source graphical interface
for adjusting screen color temperature and brightness on
Linux X11 desktops.

## What's New

Would you like your computer screen to look the same
tomorrow morning as it did when you shut down tonight?

Version 1.1.0 introduces optional automatic restoration
of your preferred display settings at desktop login.

Simply check **Restore settings at login**.

Your saved color temperature and brightness will be
applied automatically whenever you log in, without
opening an application window or requiring a continuously
running background process.

## Improvements

- Optional automatic restoration at desktop login.
- Scalable checkbox and checkmark for improved accessibility.
- Independent startup preferences for each user account.
- Silent command-line restoration using `--restore`.
- Additional startup file protection.
- Improved validation of saved display preferences.
- Expanded error handling and reliability testing.
- Updated Linux manual page and documentation.

## Upgrading from Version 1.0.1

There is no need to uninstall the previous version.

Install the new Debian package using the instructions
below. Your existing color temperature, brightness and
interface size preferences will be preserved.

Automatic restoration at login is optional and must
be enabled through the new checkbox.

## Learning Python with Gammastep Control

The Development Guide has been substantially expanded
for readers interested in learning how a working Python
desktop application is constructed.

Educational resources include:

- A guided tour of the application source code.
- A reference covering all 22 application functions.
- An application flowchart.
- Practical Python programming examples.
- Ten exercises ranging from beginner to advanced.
- Guidance for safe, isolated experimentation.
- An introduction to Debian package creation.
- Instructions for comparing the published source
  code with the packaged application.

Readers are encouraged to explore, experiment, learn
and develop applications of their own.

## Downloads

- **gammastep-control_1.1.0_all.deb** — Debian installer.
- **gammastep_control.py** — Complete Python source code.
- **SHA256SUMS** — Download integrity verification.

## Verify the Installer

Open Terminal and run:

```bash
sha256sum ~/Downloads/gammastep-control_1.1.0_all.deb
```

The expected SHA-256 checksum is:

```text
167124e2a893104cd032c32a6b60cca703d5712f90e909f509486c87b0379382
```

The entire checksum should match exactly.

If the checksums differ, do not install the package.

## Installation

On Linux Mint, double-click the downloaded Debian
package and follow the installation instructions.

Alternatively, open Terminal and run:

```bash
sudo apt install ~/Downloads/gammastep-control_1.1.0_all.deb
```

After installation, open Gammastep Control from your
desktop application menu under Utilities.

## Testing and Transparency

Version 1.1.0 was tested on three computers running
Linux Mint 22 MATE with X11.

- AMD Ryzen-based Mini-PC.
- Star Labs StarBook laptop with a 4K display.
- Lenovo ThinkPad T14 Gen 4 laptop.

The testing report records 78 passing checks,
zero failed checks and zero pending checks.

Testing included:

- Direct upgrades from version 1.0.1.
- Preservation of existing personal preferences.
- Automatic display restoration at desktop login.
- Interface scaling and accessibility.
- Startup file protection.
- Missing, damaged and invalid configuration files.
- Simulated external command failures and timeouts.
- First-time user operation.
- Application removal and reinstallation.
- Installer and executable integrity verification.

The packaged Python application was verified to be
identical to the reviewed source code.

The complete testing report is available in TESTING.md,
including testing methods, observations and limitations.

These tests do not constitute an independent professional
security audit or guarantee that the software is free
of defects.

## Compatibility

Gammastep Control requires:

- Python 3.10 or later.
- Tkinter.
- Gammastep.
- An X11 desktop session with RandR support.

Native Wayland sessions are not supported.

Other Linux distributions and desktop environments
have not been formally tested.

## License

GNU General Public License, version 3 or later
(GPL-3.0-or-later).

## Acknowledgments

Gammastep Control is an independent graphical interface
for Gammastep.

We gratefully acknowledge Jon Lund Steffensen and the
many developers and contributors whose work makes
Gammastep possible.

Conceived, directed and tested by Tom Kohler,
with development assistance from OpenAI's ChatGPT.

Offered freely to the Linux community.
