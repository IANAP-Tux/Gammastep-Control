# Gammastep Control — User Guide

## Getting Started

Gammastep Control allows you to adjust the color and
brightness of your computer screen to suit your personal
viewing preferences.

You do not need programming knowledge or administrative
privileges to use the application.

### Opening Gammastep Control

Open your desktop application menu and select
**Gammastep Control** under Utilities.

### Your First Adjustment

1. Select the **Evening** preset.
2. Move the brightness slider to 80%.
3. Observe how the appearance of your screen changes.
4. Adjust either slider until you find a comfortable setting.

Your preferences are saved automatically.

You can return to normal display color and full brightness
at any time by selecting **Daytime**.

## Understanding the Controls

### Color Temperature

Color temperature describes how warm or cool the colors
on your screen appear. It is measured in Kelvin (K).

Lower numbers produce a warmer, more amber appearance.
Higher numbers produce a cooler, more neutral appearance.

| Temperature | Appearance |
| --- | --- |
| 6500K | Neutral daylight appearance |
| 5500K | Slightly warmer than daylight |
| 4500K | Warm evening appearance |
| 3500K | Similar to warm household lighting |
| 3000K | Soft amber appearance |
| 2500K | Very warm amber appearance |

Move the temperature slider to experiment with settings
between 2500K and 6500K in increments of 100K.

There is no single correct setting. Choose the appearance
that you find most comfortable.

### Brightness

The brightness slider adjusts the apparent brightness of
your screen from 30% to 100% in increments of 5%.

Brightness and color temperature can be adjusted
independently.

For example, you may prefer normal display color with
reduced brightness during the day and a warmer display
with the same brightness in the evening.

Brightness is adjusted through software and does not
directly control the monitor's physical backlight.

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

Gammastep Control offers three interface sizes to
accommodate different screen resolutions and individual
readability preferences.

| Interface Size | Relative Scale |
| --- | --- |
| Normal | 100% |
| Large | 150% |
| Extra Large | 200% |

Use the **Interface Size** drop-down menu to select
the size that is most comfortable for you.

The text, buttons, sliders and checkbox indicator resize
automatically to improve visibility and ease of use.

This can be particularly helpful on high-resolution
displays or for anyone who finds smaller controls
difficult to see or operate.

Changing the interface size does not affect your
screen color, brightness or other desktop applications.

Your selected interface size is saved automatically.

### Restore Settings at Login

Would you like your computer screen to look the same
tomorrow morning as it did when you shut down tonight?

The **Restore settings at login** checkbox allows you
to do just that.

#### When the checkbox is checked

- Your saved color temperature and brightness are
  automatically applied when you log in.
- Gammastep Control does not open a window.
- No continuously running background process is required.

#### When the checkbox is unchecked

- Gammastep Control makes no display adjustments at login.
- Your personal preferences remain saved.
- Opening Gammastep Control applies your saved settings.

#### An everyday example

Suppose you find that a color temperature of 4200K
and a brightness of 80% provide comfortable viewing.

1. Adjust the sliders to your preferred settings.
2. Check **Restore settings at login**.
3. Confirm that a green checkmark appears.
4. Close Gammastep Control.
5. Shut down your computer normally.

The next time you log in, your screen will automatically
return to 4200K and 80% brightness.

You can change your preferences at any time simply by
opening Gammastep Control and adjusting the sliders.

Automatic restoration is optional and is configured
separately for each user account.

### Status Notifications

Two status messages appear near the bottom of the
application window.

The first reports whether your display adjustments
were successful. The second reports whether your
preferences were saved or updated.

#### Display status

| Message | Meaning |
| --- | --- |
| Applying settings... | A display adjustment is in progress. |
| Settings applied | Your display was adjusted successfully. |
| Settings not applied | The requested adjustment failed. |

#### Preference status

| Message | Meaning |
| --- | --- |
| Preferences saved | Your display preferences were saved. |
| Preferences not saved | Your preferences could not be saved. |
| Interface size saved | Your selected interface size was saved. |
| Interface size not saved | Your interface size could not be saved. |
| Restore at login enabled | Automatic restoration is enabled. |
| Restore at login disabled | Automatic restoration is disabled. |
| Startup preference not saved | The requested startup change failed. |
| No new display preferences saved | An unsuccessful display adjustment was not saved. |

A successful display adjustment and successful preference
saving are two separate operations.

For example, your screen may change exactly as requested,
but a problem saving your preferences could prevent those
changes from being restored the next time you log in.

If a failure message appears, consult the Troubleshooting
section of this guide.

### Closing the Application

Once you are satisfied with your display settings,
simply close Gammastep Control.

Your current display adjustments remain in effect.
There is no need to leave the application running
or minimized.

If **Restore settings at login** is enabled, your saved
display preferences will also be applied the next time
you log in.

#### Returning to normal display settings

Select the **Daytime** preset to restore normal display
color and 100% brightness.

**Please note:** Selecting Daytime also saves these
settings as your new display preferences when the
adjustment and saving operations succeed.

If you want your preferred evening settings restored
the following morning, simply close the application
without selecting Daytime and leave automatic
restoration enabled.

## Preferences

Gammastep Control automatically saves your personal
preferences. There is no Save button to remember to use.

### Saved Display Preferences

The following settings are stored locally on your computer:

- Color temperature or normal color mode.
- Brightness percentage.
- Selected interface size.

These preferences are stored in:

`~/.config/gammastep-control/settings.json`

The file uses a human-readable format called JSON.

### Automatic Startup Preferences

When you enable **Restore settings at login**, a separate
startup entry is created in:

`~/.config/autostart/gammastep-control.desktop`

Disabling automatic restoration removes the managed
startup entry while preserving your display preferences.

Each user account maintains its own personal preferences
and automatic startup configuration.

### Upgrading Gammastep Control

Your saved preferences are retained when upgrading
from version 1.0.1 to version 1.1.0.

There is no need to uninstall the previous version
or manually re-enter your preferred settings.

### Configuration Reliability

Gammastep Control checks saved settings before using them.

When opening the graphical application, missing or invalid
settings are handled using appropriate default values.

During automatic login restoration, missing or invalid
display settings cause restoration to stop without
attempting a display adjustment.

This prevents unexpected display changes caused by
damaged or incomplete preference files.

Preferences are saved using atomic file replacement
to reduce the risk of incomplete configuration files.

### Restore Default Preferences

You can return Gammastep Control to its original
default settings using the graphical interface.

| Setting | Default Value |
| --- | --- |
| Color temperature | 4500K |
| Brightness | 100% |
| Interface size | Large |
| Restore settings at login | Unchecked |

To restore these preferences:

1. Open Gammastep Control.
2. Select the **Evening** preset.
3. Move the brightness slider to 100%.
4. Select **Large** from the Interface Size menu.
5. Uncheck **Restore settings at login** if enabled.
6. Confirm that no error messages appear.
7. Close the application.

These preferences are saved automatically.

**Remember:** The application's default temperature
of 4500K is different from your display's normal
daytime color.

To restore normal display color and full brightness,
select the **Daytime** preset instead.

## Troubleshooting

### Display Settings Are Not Restored at Login

If your screen returns to normal color and brightness
after restarting your computer, check the following:

1. Open Gammastep Control.
2. Confirm your preferred temperature and brightness.
3. Make sure **Restore settings at login** is checked.
4. Confirm that the green checkmark is visible.
5. Check for any reported errors.
6. Close the application.

After saving any open work, log out and log back in
to test automatic restoration.

Remember that automatic restoration occurs when you
log in to your desktop. It does not change the appearance
of the computer's initial login screen.

#### Additional diagnostic test

If automatic restoration still fails, open Terminal
immediately after logging in, before opening Gammastep
Control, and run the following command.

Opening the graphical application first may conceal
the problem by automatically applying saved settings.

```bash
gammastep-control --restore
```

This command should apply your saved display settings
without opening the graphical interface.

Successful execution normally produces no Terminal
output. If an error occurs, a message should appear
explaining the problem.

### Unable to Enable Automatic Restoration

Gammastep Control includes safeguards designed to
protect existing startup entries.

If an unrelated startup file or symbolic link is
detected at the expected location, the application
will refuse to modify it and display a warning.

Do not delete an unfamiliar startup file without
first determining its purpose.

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

### Missing or Damaged Preferences

If your saved preferences are missing or damaged,
automatic login restoration may be unable to apply
your preferred display settings.

To recreate your preferences:

1. Open Gammastep Control.
2. Select your preferred temperature and brightness.
3. Select your preferred interface size.
4. Confirm that the application reports successful saving.
5. Verify that **Restore settings at login** is enabled
   if desired.
6. Close the application.

If saving continues to fail, consult the Preferences
Are Not Saved section above.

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


## Additional Help

### Linux Manual Page

Gammastep Control includes a built-in Linux manual page,
often referred to as a man page.

The manual is installed with the application and can
be accessed without an internet connection.

Open Terminal and enter the following command:

```bash
man gammastep-control
```

The manual includes information about application
features, command-line options, configuration files
and exit codes.

#### Navigating the manual

| Key | Action |
| --- | --- |
| Up Arrow | Scroll up one line |
| Down Arrow | Scroll down one line |
| Space | Advance one page |
| B | Return to the previous page |
| Q | Exit the manual |

### Further Information

- [Project Overview and Installation](README.md)
- [Development Guide](DEVELOPMENT.md)
- [Version History](CHANGELOG.md)
- [Testing Documentation](TESTING.md)
