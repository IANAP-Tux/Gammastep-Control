# Gammastep Control — Changelog

## Version 1.1.0

### New Features

- Added optional automatic restoration of display settings at login.
- Added the Restore settings at login checkbox.
- Added silent command-line restoration using `--restore`.
- Added independent automatic startup preferences for each user.

### Accessibility and Usability

- Added a scalable checkbox indicator and checkmark.
- Improved visibility across all three interface sizes.
- Added automatic startup status notifications.
- Preserved existing display preferences during upgrades.

### Security and Reliability

- Added strict preference validation during silent restoration.
- Added startup entry identification and verification.
- Added safeguards against unintended startup file replacement
  and deletion.
- Added symbolic link protection for startup entries.
- Improved handling of missing and damaged configuration files
  during automatic restoration.
- Added meaningful exit codes for silent restoration.

### Documentation and Educational Resources

- Expanded source code comments and docstrings.
- Updated the README and User Guide.
- Expanded the Development Guide into a Python learning resource.
- Added an application flowchart and complete function reference.
- Added ten programming exercises of increasing difficulty.
- Added guidance for isolated development and testing.
- Added instructions for independently comparing published
  source code with the packaged executable.
- Added an introduction to Debian package creation.

### Packaging and Compatibility

- Updated the Debian package and Linux manual page.
- Established Python 3.10 as the minimum supported version.
- Retained compatibility with version 1.0.1 display preferences.
- Supported direct upgrades without uninstalling version 1.0.1.

## Version 1.0.1

### Security and Reliability

- Validated saved preference values.
- Established an explicit Gammastep executable path.
- Improved command execution and error handling.
- Added command execution timeout protection.
- Added recovery of controls after display failures.
- Improved configuration file saving and reliability.
- Added display and preference status notifications.
- Suppressed repeated identical error dialogs.
- Improved startup preference restoration.

### Documentation and Packaging

- Added comprehensive source comments and docstrings.
- Adopted the GPL-3.0-or-later license.
- Added copyright and upstream acknowledgment.
- Prepared README, User Guide and Development Guide.
- Added application screenshots.
- Added AI development disclosure.
- Improved Debian package documentation.

## Version 1.0.0

### Initial Version

- Adjustable color temperature from 2500K to 6500K.
- Adjustable brightness from 30% to 100%.
- Daytime, Evening and Night presets.
- Normal, Large and Extra Large interface sizes.
- Automatic saving and restoration of preferences.
- Desktop menu launcher and application icon.
- Debian package with automatic dependency installation.
