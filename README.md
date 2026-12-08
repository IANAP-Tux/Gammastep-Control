# Gammastep Control

A lightweight graphical utility for adjusting screen color
temperature and brightness on Linux systems running X11.

Gammastep Control provides a simple, intuitive interface for
Gammastep, allowing users to adjust their display for comfortable
viewing throughout the day and night.

Adjust color temperature and brightness independently, select
convenient presets, and choose an interface size that suits
your display and personal preferences.

Your preferences are automatically saved and restored the
next time the application is launched.

Developed and tested on Linux Mint 22 MATE.

Gammastep Control is free and open-source software, released
under the GNU General Public License, version 3 or later.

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
- Automatic saving and restoration of user preferences.
- Automatic application of saved display settings at startup.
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

- Python 3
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

### Install the Debian Package

Download the Gammastep Control Debian package from the
Releases section of this project's GitHub repository.

Open a terminal in the directory containing the downloaded
package and run:

```bash
sudo apt install ./gammastep-control_1.0.1_all.deb
```

APT will install the required dependencies if they are
not already present and are available from the configured
software repositories.

### Launch the Application

After installation, Gammastep Control can be launched
from your desktop application menu under Utilities.

Alternatively, launch the application from a terminal:

```bash
gammastep-control
```

Administrator privileges are not required to run the
application.

### Uninstall the Application

To remove Gammastep Control, run:

```bash
sudo apt remove gammastep-control
```

Your personal preferences are retained in:

`~/.config/gammastep-control/settings.json`

This allows your preferences to be restored if you
reinstall the application later.


## Documentation

- [User Guide](USER-GUIDE.md)
- [Development Guide](DEVELOPMENT.md)
- [Debian Package Building Guide](BUILDING.md)
- [Testing Results](TESTING.md)
- [Version History](CHANGELOG.md)
- [Open-Source License](LICENSE)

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

Gammastep Control was developed to fulfill a specific
need and is considered feature-complete for its
intended purpose.

My intention is to make this utility freely available
to the Linux community and then move on to other
software projects.

Although I welcome feedback, suggestions, and reports
of problems, I make no commitment to ongoing
maintenance, future releases, or individual
technical support.

The complete source code is available under the
GNU General Public License, version 3 or later,
allowing others to continue developing, improving,
or adapting the application.

It is my hope that, should others see potential
beyond its current capabilities, they will feel
encouraged to carry the project forward.

## License

Gammastep Control is free and open-source software
released under the GNU General Public License,
version 3 or later (GPL-3.0-or-later).

See the [LICENSE](LICENSE) file for the complete
license text.
