# Gammastep Control — Testing Report

## Version 1.1.0

Testing period: December 11–14, 2026

Testing performed by Tom Kohler, with guidance from ChatGPT.

## Test Environment

All three computers run Linux Mint 22 MATE using X11.

| Computer | Hardware |
| --- | --- |
| Mini-PC | AMD Ryzen-based desktop computer |
| StarBook | Star Labs laptop with a 4K display |
| ThinkPad | Lenovo ThinkPad T14 Gen 4 |

Each computer was upgraded from Gammastep Control 1.0.1
to 1.1.0 using the same verified Debian installer.

## Package Quality and Integrity

- Debian package successfully built and inspected.
- Lintian reported no errors or warnings.
- Application desktop launcher passed validation.
- Automatic startup desktop entry passed validation.
- Installer SHA-256 checksum verified on all three computers.
- Packaged executable verified against the reviewed source code.
- Installed executable verified on all three computers.
- Package file ownership and permissions verified.
- Debian changelog successfully validated.
- Linux manual page installed and verified on all three computers.

## Installation and Functional Testing

| Test | Mini-PC | StarBook | ThinkPad |
| --- | --- | --- | --- |
| Upgrade from version 1.0.1 | PASS | PASS | PASS |
| Installed executable integrity | PASS | PASS | PASS |
| Existing preferences preserved | PASS | PASS | PASS |
| Independent slider operation | PASS | PASS | PASS |
| Daytime, Evening and Night presets | PASS | PASS | PASS |
| All three interface sizes | PASS | PASS | PASS |
| Scalable checkbox and checkmark | PASS | PASS | PASS |
| Preference persistence | PASS | PASS | PASS |
| Automatic restoration after restart | PASS | PASS | PASS |
| Installed manual page | PASS | PASS | PASS |

Total checks: 30
Passed: 30
Failed: 0

## Automatic Restoration Testing

Automatic restoration was enabled through the graphical
interface on each computer.

The following preferences were used during restart testing.

| Computer | Temperature | Brightness | Interface Size |
| --- | --- | --- | --- |
| Mini-PC | 4500K | 80% | Large |
| StarBook | 3000K | 80% | Extra Large |
| ThinkPad | 4200K | 80% | Large |

### Automatic Restoration Enabled

All three computers were restarted and their desktop
sessions opened without manually launching Gammastep Control.

The following behavior was observed:

- Saved display adjustments were visually restored.
- No graphical application window opened.
- No Terminal window appeared.
- No startup error messages were reported.
- Display adjustments remained in effect.

### Automatic Restoration Disabled

Additional testing was performed on the Mini-PC during
development with automatic restoration disabled.

After restarting and logging in:

- The display remained at normal color and brightness.
- Previously saved preferences were retained.
- Manually opening Gammastep Control restored the saved
  display adjustments.
- The automatic restoration checkbox remained unchecked.

### Verification Method

Display changes were evaluated visually and compared
with the saved configuration values.

No external colorimeter or independent brightness
measurement equipment was used.

## Security and Startup File Protection Testing

Testing was conducted on the Mini-PC using an isolated
development copy, temporary configuration directories
and simulated display commands.

This allowed potentially destructive failure conditions
to be examined without affecting personal preferences
or the active desktop startup configuration.

### Startup File Protection

| Test | Result |
| --- | --- |
| Owner-only startup file permissions (600) | PASS |
| Recognition of managed startup entries | PASS |
| Detection of unrelated startup entries | PASS |
| Prevention of unrelated file replacement | PASS |
| Prevention of unrelated file deletion | PASS |
| Symbolic link rejection | PASS |
| Symbolic link target preservation | PASS |
| Warning dialog and checkbox recovery | PASS |
| Recognition of original development entries | PASS |
| Creation of identified startup entries | PASS |
| Removal of identified startup entries | PASS |

### Defect Identified and Corrected During Development

Early testing identified a condition in which an unrelated
startup entry using the expected filename could be
incorrectly recognized as belonging to Gammastep Control.

Additional verification and identification safeguards
were introduced before release.

The affected tests were repeated successfully.

SHA-256 checksums were used to confirm that unrelated
file contents remained unchanged during protection tests.

### Concurrent File Modification

Additional experimental protection against concurrent
file replacement was evaluated during development.

The experimental implementation was excluded from
version 1.1.0 because it introduced additional recovery
complexity and potential interruption risks.

The released implementation includes file verification
and safeguards against unintended modification, but
complete protection against concurrent filesystem
changes is not guaranteed.

## Configuration and Execution Reliability Testing

These tests were conducted on the Mini-PC using an
isolated testing environment and a simulated Gammastep
executable that recorded requested display commands.

### Configuration File Validation

| Test | Result |
| --- | --- |
| Missing settings file rejected | PASS |
| Corrupted JSON rejected | PASS |
| Invalid temperature of 9000K rejected | PASS |
| Invalid brightness of 10% rejected | PASS |
| Incorrect temperature data type rejected | PASS |
| Recovery following valid settings | PASS |
| Normal color at full brightness | PASS |
| Normal color at reduced brightness | PASS |

Invalid configuration tests returned exit status 1.

The simulated executable's log remained empty during
these tests, confirming that no display adjustment
commands were attempted.

Valid configuration tests returned exit status 0 and
produced the expected display commands.

### External Command Failure Testing

| Test | Result |
| --- | --- |
| Simulated Gammastep execution failure | PASS |
| Unresponsive Gammastep executable | PASS |
| Missing Gammastep executable | PASS |
| Recovery following execution failures | PASS |

### Timeout Verification

A simulated executable was configured to delay its
response for 15 seconds.

Gammastep Control terminated the operation after its
configured five-second timeout.

| Measurement | Result |
| --- | --- |
| Configured timeout | 5 seconds |
| Measured elapsed time | 5.044 seconds |
| Exit status | 1 |
| Diagnostic error message | Reported |

### Recovery Verification

After restoring the working simulated executable,
automatic restoration successfully resumed.

The expected display command was recorded and the
application returned exit status 0.


## First-Time User Testing

First-time user behavior was tested on the Mini-PC using
the installed application with a temporary home directory.

This provided an environment without existing application
preferences while preserving the user's original configuration.

| Test | Result |
| --- | --- |
| Application startup without existing preferences | PASS |
| Default temperature of 4500K | PASS |
| Default brightness of 100% | PASS |
| Default Large interface size | PASS |
| Automatic restoration disabled by default | PASS |
| Automatic configuration directory creation | PASS |
| Automatic settings file creation | PASS |
| Owner-only settings file permissions (600) | PASS |
| Display and preference status notifications | PASS |
| Restoration of original personal preferences | PASS |
| Temporary test directory cleanup | PASS |

## Uninstallation and Reinstallation Testing

These tests were performed on the Mini-PC using the
version 1.1.0 Debian installer.

Personal preferences and the automatic startup entry
were backed up before testing.

Automatic restoration was disabled before removing
the application, following the documented uninstallation
procedure.

| Test | Result |
| --- | --- |
| Removal simulation | PASS |
| Automatic startup entry removal | PASS |
| Debian package removal | PASS |
| Application executable removal | PASS |
| Desktop launcher removal | PASS |
| Manual page removal | PASS |
| Underlying Gammastep utility retained | PASS |
| Personal preferences preserved | PASS |
| Package reinstallation | PASS |
| Reinstalled executable integrity | PASS |
| Previous display preferences restored | PASS |
| Previous interface size restored | PASS |
| Automatic restoration successfully re-enabled | PASS |
| Startup preference retained after reopening | PASS |

SHA-256 comparisons confirmed that the personal settings
file remained unchanged following package removal.

The reinstalled executable matched the previously
verified application source code.


## Testing Observations

### APT Sandbox Notice

The StarBook and ThinkPad displayed an informational
notice because the restricted `_apt` account could not
access the installer in the user's Downloads directory.

APT accessed the local installer as root instead.

Both installations completed successfully, and the
installed executables matched the verified source code.

### High-Resolution Display

All three interface sizes were successfully tested
on the StarBook's 4K display.

The custom checkbox indicator and checkmark resized
with the selected interface size.

### Preference Saving Notifications

During repeated successful display adjustments, the
Preferences saved message remained visually unchanged.

Independent inspection of the saved configuration file
confirmed that updated preferences were recorded.

Additional visual feedback during preference saving
may be considered for a future release.

## Testing Limitations

Testing was conducted on three computers running
Linux Mint 22 MATE with X11.

- Other Linux distributions and desktop environments
  have not been formally tested.
- Native Wayland sessions are not supported.
- Automatic dependency installation on a completely
  clean Linux system was not tested with this release.
- Display adjustments were evaluated visually.
- Selected failure conditions were simulated using
  isolated development environments.
- Testing does not cover every possible hardware,
  software or filesystem configuration.

These tests do not constitute an independent professional
security audit or guarantee that the software is free
of defects.

## Conclusion

Gammastep Control 1.1.0 successfully completed the
documented installation, upgrade, functional and
reliability checks within the tested environments.

Existing personal preferences were preserved during
upgrades on all three computers.

Automatic restoration at desktop login was successfully
demonstrated on the Mini-PC, StarBook and ThinkPad.

The application also successfully completed package
removal, reinstallation and first-time user testing
on the Mini-PC.
