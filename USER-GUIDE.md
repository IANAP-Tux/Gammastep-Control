# Gammastep Control — User Guide

## User Guide

### Color Temperature

Use the temperature slider to adjust the color appearance
of your display between 2500K and 6500K.

Lower values produce a warmer, more amber appearance.
Higher values produce a cooler, more neutral appearance.

### Brightness

Use the brightness slider to adjust the apparent screen
brightness between 30% and 100%.

Brightness is adjusted through software and does not
directly control the display's hardware backlight.

### Display Presets

| Preset | Temperature | Brightness |
| --- | --- | --- |
| Daytime | Normal display color | 100% |
| Evening | 4500K | Unchanged |
| Night | 3000K | Unchanged |

The Evening and Night presets preserve your selected
brightness.

The Daytime preset restores normal display color and
full brightness.

### Interface Size

Select one of three interface sizes:

- Normal: Standard interface size.
- Large: 150% of the base interface scale.
- Extra Large: 200% of the base interface scale.

Changing the interface size does not alter the display
temperature or brightness.

### Status Notifications

Two separate status messages report the results of
display adjustments and preference saving.

These messages allow you to determine whether your
requested settings have been applied and whether
your preferences have been successfully saved.

### Closing the Application

Closing Gammastep Control does not intentionally reset
your display settings.

To restore normal display color and full brightness
before closing, select the Daytime preset.

## Preferences

Gammastep Control automatically saves your preferences
when display adjustments are successfully applied or
the interface size is changed.

The following preferences are stored:

- Color temperature or normal color mode.
- Brightness percentage.
- Selected interface size.

Preferences are stored locally in:

`~/.config/gammastep-control/settings.json`

The configuration file uses the human-readable JSON
format.

### Automatic Restoration

Saved preferences are loaded when the application starts.
The interface is restored to its selected size, and the
saved display settings are automatically applied.

### Configuration Reliability

Saved values are validated before use. Missing, damaged,
or invalid configuration data is handled using appropriate
default values.

Preferences are saved using atomic file replacement to
reduce the risk of incomplete configuration files.

If preferences cannot be saved, the application reports
the failure through its status notifications.

### Restore Default Preferences

To restore the application's default preferences, close
Gammastep Control and run:

```bash
rm -f ~/.config/gammastep-control/settings.json
```

This removes your saved preferences.

The application will use its default settings the next
time it is launched:

- Color temperature: 4500K
- Brightness: 100%
- Interface size: Large

## Troubleshooting

### Display Settings Are Not Applied

Verify that you are running an X11 desktop session.

To identify your current session type, open a terminal
and run:

```bash
echo "$XDG_SESSION_TYPE"
```

The expected result is `x11`.

Verify that Gammastep is installed by running:

```bash
command -v gammastep
```

The expected executable location is `/usr/bin/gammastep`.

### Unexpected Display Changes

Other applications or background services that adjust
display color or brightness may interfere with
Gammastep Control.

Check whether another instance of Gammastep, Redshift,
or a desktop night light feature is active.

### Preferences Are Not Saved

Verify that your user account has permission to write
to the following configuration directory:

`~/.config/gammastep-control/`

Do not run Gammastep Control with sudo to resolve
configuration permission problems.

### Temporary Interface Unresponsiveness

Gammastep Control allows up to five seconds for a
Gammastep command to complete.

If Gammastep becomes unresponsive, the graphical
interface may temporarily stop responding while
waiting for the command to complete or time out.

### Repeated Error Messages

Identical consecutive Gammastep error dialogs are
suppressed to avoid repeatedly interrupting the user.

A different error, or an error occurring after a
successful command, can produce a new dialog.

The display status notification continues to indicate
whether the requested settings were applied.

### Restore Normal Display Settings

Select the Daytime preset to restore normal display
color and full brightness.

If the graphical application is unavailable, open
a terminal and run:

```bash
gammastep -m randr -x
```

This requests a reset of the display adjustments.
