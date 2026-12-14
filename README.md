# Gammastep Control

A lightweight graphical utility for adjusting screen color
temperature and brightness on Linux systems running X11.

Gammastep Control provides a simple, intuitive interface for
Gammastep, allowing users to adjust their display for comfortable
viewing throughout the day and night.

Adjust color temperature and brightness independently, select
convenient presets, and choose an interface size that suits
your display and personal preferences.

Your preferences are automatically saved and restored
whenever you open the application.

**New in version 1.1.0** — Restore your preferred screen
color temperature and brightness automatically when you
log in to your desktop.

Simply check **Restore settings at login** and enjoy your
preferred display settings every time you log in, without
opening Gammastep Control or leaving a background application
running.

Developed and tested on Linux Mint 22 MATE.

Gammastep Control is free and open-source software, released
under the GNU General Public License, version 3 or later.

**Interested in learning Python?**

Gammastep Control also provides an opportunity to explore
how a working Linux desktop application is created.

Our [Development Guide](DEVELOPMENT.md) includes a guided
source code tour, practical programming examples and ten
exercises ranging from beginner to advanced.

[Learn more about learning Python with Gammastep Control](#learning-python-with-gammastep-control)

## Screenshots

Gammastep Control provides a clean, uncluttered interface
with three selectable interface sizes: Normal, Large,
and Extra Large.

The adjustable interface accommodates different display
resolutions and individual readability preferences.

| Normal | Large | Extra Large |
| :---: | :---: | :---: |
| <img src="images/gammastep-normal.png" width="175" alt="Normal interface"> | <img src="images/gammastep-large.png" width="264" alt="Large interface"> | <img src="images/gammastep-extra-large.png" width="353" alt="Extra Large interface"> |
| Daytime | Evening | Night |

## Features

- Adjustable screen color temperature from 2500K to 6500K
  in 100K increments.
- Adjustable screen brightness from 30% to 100%
  in 5% increments.
- Independent temperature and brightness controls.
- Three convenient display presets:
  - Daytime: Normal color and 100% brightness.
  - Evening: 4500K.
  - Night: 3000K.
- Three selectable interface sizes:
  - Normal
  - Large
  - Extra Large
- Scalable checkbox for improved visibility and accessibility.
- Automatic saving of personal display and interface preferences.
- Restoration of saved display settings when opening the application.
- Optional automatic restoration at desktop login.
- Silent restoration without opening a graphical window.
- Command-line restoration using `gammastep-control --restore`.
- Startup file safeguards to protect unrelated entries.
- Separate display adjustment and preference saving
  status notifications.
- Error detection and recovery of the last successfully
  applied control settings.
- Local operation without requiring an internet connection.
- No telemetry, advertising, or user tracking.
- Lightweight Python and Tkinter graphical interface.
- Convenient installation using a Debian (.deb) package.

## System Requirements

Gammastep Control is designed for Linux desktop systems
running the X11 (Xorg) display server.

### Required Software

- Python 3.10 or later
- Tkinter (python3-tk)
- Gammastep
- X11 with RandR support

When installing the Debian package using APT, the required
package dependencies are installed automatically if they
are not already present and are available from the
configured software repositories.

### Tested Environment

Development and testing have been conducted on Linux
Mint 22 MATE using the following computers:

- AMD Ryzen-based Mini-PC
- Star Labs StarBook laptop
- Lenovo ThinkPad T14 Gen 4 laptop

Other Linux distributions running X11 may also be
compatible, but have not been formally tested.

### Wayland Compatibility

Gammastep Control uses the RandR display adjustment method
and is intended for X11 sessions.

Native Wayland operation is not supported by this
application.

## Installation

### Download the Debian Package

Download the following file from the Releases section
of this project's GitHub repository.

`gammastep-control_1.1.0_all.deb`

### Verify the Download (Optional)

You can verify that your downloaded installer matches
the published release by checking its SHA-256 checksum.

Open Terminal and run:

```bash
sha256sum ~/Downloads/gammastep-control_1.1.0_all.deb
```

The expected SHA-256 checksum for version 1.1.0 is:

```text
167124e2a893104cd032c32a6b60cca703d5712f90e909f509486c87b0379382
```

The entire checksum should match exactly.

If the checksums differ, do not install the package.
Download it again from the official project release page
and repeat the verification.

### Install Using the Graphical Interface

On Linux Mint:

1. Open your Downloads folder.
2. Double-click the downloaded `.deb` file.
3. Select Install Package or the available upgrade option.
4. Enter your password when prompted.
5. Allow the installation to finish.

### Install Using Terminal

If the installer is in your Downloads folder, run:

```bash
sudo apt install ~/Downloads/gammastep-control_1.1.0_all.deb
```

APT will install any missing dependencies that are
available from your configured software repositories.

### Upgrading from Version 1.0.1

There is no need to uninstall the previous version.

Install the new Debian package using either method above.
Your existing color temperature, brightness and interface
size preferences are preserved during the upgrade.

Automatic restoration at login is optional and must be
enabled through the new checkbox.

### Launch the Application

Open Gammastep Control from your desktop application
menu under Utilities.

Alternatively, open Terminal and run:

```bash
gammastep-control
```

Administrator privileges are not required to run the
application.

### Restore Settings at Login

Gammastep Control can automatically restore your preferred
screen color temperature and brightness whenever you log
in to your desktop.

To enable this feature:

1. Open Gammastep Control.
2. Adjust the temperature and brightness to your liking.
3. Check **Restore settings at login**.
4. Confirm that the green checkmark appears.
5. Close the application.

Your preferred display settings will be applied
automatically the next time you log in.

No application window opens during automatic restoration,
and no continuously running background process is required.

To disable this feature, simply uncheck
**Restore settings at login**.

Your saved preferences will be retained and applied
whenever you manually open Gammastep Control.

### Silent Command-Line Restoration

Advanced users can apply their saved display settings
without opening the graphical interface by running:

```bash
gammastep-control --restore
```

The command returns an exit status of 0 upon success
or 1 if a handled restoration error occurs.

### Linux Manual Page

Gammastep Control includes a Linux manual page that
can be accessed directly from Terminal.

```bash
man gammastep-control
```

Use the arrow keys to scroll through the documentation.
Press **Q** to return to Terminal.

### Uninstall the Application

Before uninstalling Gammastep Control, open the application
and uncheck **Restore settings at login** if enabled.

This removes the automatic startup entry associated with
your user account.

If multiple users have enabled automatic restoration,
each user should disable it before the application is removed.

To uninstall the application, run:

```bash
sudo apt remove gammastep-control
```

Your personal preferences are retained in the following file:

`~/.config/gammastep-control/settings.json`

This allows your previous preferences to be restored if
you reinstall the application later.

## Documentation

- [User Guide](USER-GUIDE.md)
- [Development Guide](DEVELOPMENT.md)

## Upstream Acknowledgment

Gammastep Control is an independent graphical frontend
for Gammastep. It is not affiliated with or endorsed
by the Gammastep project.

Gammastep is a separate open-source application
distributed primarily under the GNU General Public
License, version 3 or later.

We gratefully acknowledge Jon Lund Steffensen and
the many developers and contributors whose work
makes Gammastep possible.

Gammastep Control does not incorporate, modify, or
distribute the original Gammastep source code or
executable. It communicates with the independently
installed application through its command-line
interface.

Original Gammastep project:

https://gitlab.com/chinstrap/gammastep

## AI Development Disclosure

Gammastep Control was conceived, directed, tested,
and maintained by Tom Kohler, with source code and
technical documentation generated primarily through
collaboration with OpenAI's ChatGPT.

The application was developed through an iterative
process of human-directed design, implementation,
testing, refinement, and documentation.

The complete source code is provided to encourage
transparency, independent inspection, community
feedback, and further development.

The project's license applies to the extent that
copyright and other applicable rights exist.

## Open-Source Philosophy

Gammastep Control was created as a contribution
to the Linux community.

We encourage everyone to use, study, modify, improve,
and share our software. We welcome the incorporation
of our code into other compatible open-source projects.

Our intention is that the freedoms we provide to
others are preserved for future users and developers,
and that the contributions of those who helped create
the software are acknowledged.

We believe that openly sharing knowledge and software
benefits the entire community.

## Learning Python with Gammastep Control

Have you ever wondered how a graphical desktop
application is created?

Gammastep Control offers an opportunity to explore
Python programming through a complete, working
Linux desktop application.

The [Development Guide](DEVELOPMENT.md) includes:

- A guided tour of the Python source code.
- A reference covering all 22 application functions.
- A flowchart illustrating how the application responds
  to user interaction.
- Practical Python programming examples.
- Explanations of error handling and recovery.
- Techniques for safely experimenting with source code.
- Ten programming exercises ranging from beginner
  to advanced.
- An introduction to Debian package creation.

The source code contains extensive comments and
explanations of important programming decisions.

You do not need to understand the entire application
to begin exploring it. Start with a feature that
interests you and discover how it works.

Readers are encouraged to study, experiment, modify
and improve the application, or perhaps take their
first steps toward creating a program of their own.

## A Personal Note from the Creator

<img src="images/Tom-and-Tux.jpeg" alt="Tom hugging Tux, the Linux penguin" width="250">

I love Linux — and as you can probably tell from
the picture, I make no attempt to hide it!

Gammastep Control began with a simple desire to make
my own Linux experience a little more enjoyable.
What started as a personal utility became an
opportunity to learn, explore software development,
and contribute something useful to the Linux community.

**I am not a programmer.** I am simply a Linux
enthusiast who had an idea and wanted to see
if it could become a reality.

Through collaboration with ChatGPT, I discovered
that creating software could be an incredibly
rewarding experience.

I offer this application freely in the hope that
others will find it useful, learn from it, improve it,
or perhaps be inspired to create something of their own.

The Linux community has given me so much.
This is my small way of giving something back.

— Tom Kohler

## Project Status and Future Development

Gammastep Control was originally developed to fulfill a
personal need and has grown through everyday use, testing,
and practical experience.

My intention is to make this utility freely available to
the Linux community while continuing to explore other
software projects.

Although I welcome feedback, suggestions, and reports
of problems, I make no commitment to ongoing maintenance,
future releases, or individual technical support.

Further improvements may be introduced as needs arise
and time permits.

The complete source code is available under the GNU General
Public License, version 3 or later, allowing others to
continue developing, improving, or adapting the application.

It is my hope that, should others see potential beyond
its current capabilities, they will feel encouraged to
carry the project forward.

## License

Gammastep Control is free and open-source software
released under the GNU General Public License,
version 3 or later (GPL-3.0-or-later).

See the [LICENSE](LICENSE) file for the complete
license text.
