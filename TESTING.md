# Gammastep Control — Testing Report

## Version 1.0.1

Testing date: December 6, 2026

Testing performed by Tom Kohler, with guidance from ChatGPT.

## Test Environment

All three computers run Linux Mint 22 MATE using X11.

- Mini-PC
- Star Labs StarBook
- Lenovo ThinkPad T14 Gen 4

## Package Quality and Integrity

- Debian package successfully built.
- Lintian: zero errors and zero warnings.
- SHA-256 checksum generated and verified.
- Packaged executable matches the reviewed source code.
- Installed executables verified on all three computers.
- Desktop launcher successfully validated.
- Manual page successfully installed and tested.

## Upgrade Testing

All three computers were upgraded from version 1.0.0
to version 1.0.1 using the same verified Debian installer.

Existing preferences were backed up before installation
and compared afterward.

| Test | Mini-PC | StarBook | ThinkPad |
| --- | --- | --- | --- |
| Installer integrity | PASS | PASS | PASS |
| Package upgrade | PASS | PASS | PASS |
| Preference preservation | PASS | PASS | PASS |
| Application startup | PASS | PASS | PASS |
| Functional testing | PASS | PASS | PASS |
| Preference persistence | PASS | PASS | PASS |
| Installed manual page | PASS | PASS | PASS |
| Executable integrity | PASS | PASS | PASS |

## Functional Testing

Each of the following tests passed on all three computers:

1. Color temperature slider.
2. Brightness slider.
3. Daytime preset.
4. Evening preset.
5. Night preset.
6. Normal interface size.
7. Large interface size.
8. Extra Large interface size.
9. Display and preference status notifications.

Total functional tests: 27
Passed: 27
Failed: 0

## Preference Persistence

The following settings were selected on each computer:

- Color temperature: 4200K
- Brightness: 80%
- Interface size: Large

The application was closed and reopened.
All three settings were successfully restored
on every computer.

## Testing Observations

### APT Sandbox Notice

The StarBook and ThinkPad displayed an informational
notice because the restricted _apt account could not
access the installer in the user's Downloads directory.

APT accessed the local installer as root instead.
Both installations completed successfully.

### Manual Page Display

The ThinkPad initially displayed an abbreviated manual
page footer because of a narrow Terminal window.

Maximizing the Terminal resolved the issue.

### High-Resolution Display

All three interface sizes were successfully tested
on the StarBook's 4K display.

## Results

All upgrade and functional tests passed.
No application defects were identified during these tests.

## Uninstallation and Reinstallation Testing

Performed on the Mini-PC.

| Test | Result |
| --- | --- |
| Package removal | PASS |
| Preference retention | PASS |
| Application file removal | PASS |
| Package reinstallation | PASS |
| Preference preservation | PASS |
| Application operation | PASS |

## First-Time User Testing

Performed on the Mini-PC with the existing configuration
temporarily moved to a separate directory.

| Test | Result |
| --- | --- |
| Startup without existing preferences | PASS |
| Default color temperature of 4500K | PASS |
| Default brightness of 100% | PASS |
| Default Large interface size | PASS |
| Display and preference status notifications | PASS |
| Automatic configuration directory creation | PASS |
| Automatic settings file creation | PASS |
| Settings file permissions (600) | PASS |
| Original preference restoration | PASS |
| Application operation after restoration | PASS |
| Temporary test configuration cleanup | PASS |

All planned installation and functional tests passed.

Automatic dependency installation on a completely clean
Linux system was not tested with version 1.0.1.

## Testing Limitations

Testing was conducted on three computers running
Linux Mint 22 MATE with X11.

Other Linux distributions and desktop environments
have not been formally tested.

Native Wayland sessions are not supported.

These tests do not constitute an independent security
audit or guarantee that the software is free of defects.
