#!/usr/bin/python3
# SPDX-License-Identifier: GPL-3.0-or-later
#
# Gammastep Control
# Copyright (C) 2026 Tom Kohler, to the extent applicable.
#
# Conceived, directed, and tested by Tom Kohler.
# Developed with assistance from OpenAI's ChatGPT.
#
# This program is free software: you can redistribute it
# and/or modify it under the terms of the GNU General
# Public License as published by the Free Software
# Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will
# be useful, but WITHOUT ANY WARRANTY; without even the
# implied warranty of MERCHANTABILITY or FITNESS FOR
# A PARTICULAR PURPOSE.
#
# See the LICENSE file for the full license text.

"""
Gammastep Control

A lightweight graphical utility for adjusting screen color
temperature and brightness on Linux systems running X11.

Provides adjustable temperature and brightness controls,
daytime, evening and night presets, selectable interface
sizes, scalable controls, and automatic preference saving.

Optional restoration at desktop login reapplies previously
saved display settings without opening a graphical window
or requiring a continuously running background process.

Command-line operation:
    --restore    Apply saved display settings and exit.
                 Return 0 on success or 1 on a handled failure.

Startup management includes checks to protect unrelated
desktop entries and reject symbolic links.

Uses Python's Tkinter library for the graphical interface
and the external Gammastep executable for display adjustments.

This application is an independent graphical frontend for
Gammastep and does not include or modify Gammastep itself.

Local configuration files:
    ~/.config/gammastep-control/settings.json
        Saved display and interface preferences.

    ~/.config/autostart/gammastep-control.desktop
        Optional desktop login restoration entry.

Existing display preferences from version 1.0.1 remain
compatible with this version.
"""

# ---------------------------------------------------------------------
# Imports
# ---------------------------------------------------------------------

import json
import subprocess
import sys
import tempfile
import tkinter as tk
from pathlib import Path
from tkinter import messagebox


# ---------------------------------------------------------------------
# Application constants and configuration paths
# ---------------------------------------------------------------------

# Use an explicit executable path rather than searching the system PATH.
GAMMASTEP_EXECUTABLE = "/usr/bin/gammastep"

# Store preferences in the current user's local configuration directory.
CONFIG_DIR = Path.home() / ".config" / "gammastep-control"
SETTINGS_FILE = CONFIG_DIR / "settings.json"

# Store the optional login restoration entry in the
# current user's desktop autostart directory.
AUTOSTART_DIR = Path.home() / ".config" / "autostart"
AUTOSTART_FILE = AUTOSTART_DIR / "gammastep-control.desktop"



# ---------------------------------------------------------------------
# Runtime state
# ---------------------------------------------------------------------

# Restore saved display settings without opening the graphical
# interface when invoked automatically at desktop login.
RESTORE_MODE = sys.argv[1:] == ["--restore"]

# Identifier of a scheduled display update, if one is pending.
pending_update = None

# Distinguishes normal display color from an explicit Kelvin setting.
normal_color = False

# Retains the last successful settings for recovery after a failure.
last_applied_settings = None

# Prevents repeated dialogs for the same consecutive Gammastep error.
last_reported_error = None


# ---------------------------------------------------------------------
# Configuration management
# ---------------------------------------------------------------------

def save_settings(interface_only=False):
    """
    Save user preferences to the local JSON configuration file.

    When interface_only is True, preserve the previously saved
    temperature and brightness while updating the interface size.

    Write preferences to a temporary file before replacing the
    existing configuration file. This reduces the risk of leaving
    an incomplete configuration file if writing fails.

    Returns:
        bool: True if saving succeeds, False if an I/O error occurs.
    """
    if interface_only:
        temperature, brightness, _ = load_settings()
    else:
        temperature = "Normal" if normal_color else slider.get()
        brightness = brightness_slider.get()

    data = {
        "temperature": temperature,
        "brightness": brightness,
        "interface_size": selected_interface_size
    }

    temporary_path = None

    try:
        CONFIG_DIR.mkdir(parents=True, exist_ok=True)

        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=CONFIG_DIR,
            prefix=".settings-",
            suffix=".tmp",
            delete=False
        ) as temporary_file:
            temporary_path = Path(temporary_file.name)
            json.dump(data, temporary_file, indent=4)

        temporary_path.replace(SETTINGS_FILE)
        return True

    except OSError as error:
        print(f"Could not save settings: {error}")
        return False

    finally:
        if temporary_path is not None:
            try:
                temporary_path.unlink(missing_ok=True)
            except OSError as error:
                print(f"Could not remove temporary file: {error}")


def load_settings():
    """
    Load and validate previously saved user preferences.

    Use safe default settings when the configuration file is
    missing, unreadable, malformed, or contains incompatible data.

    Validate temperature, brightness, and interface size before
    passing their values to the graphical interface.

    Normalize numeric values to match the available slider
    increments: 100 Kelvin for temperature and 5% for brightness.

    The special temperature value "Normal" represents the
    display's normal color mode rather than a numeric temperature.

    Returns:
        tuple: Temperature, brightness, and interface size.

    Default preferences:
        Temperature: 4500K
        Brightness: 100%
        Interface size: Large
    """
    try:
        data = json.loads(
            SETTINGS_FILE.read_text(encoding="utf-8")
        )

        if not isinstance(data, dict):
            return 4500, 100, "Large"

        temperature = data.get("temperature", 4500)
        brightness = int(data.get("brightness", 100))
        interface_size = data.get("interface_size", "Large")

        if interface_size not in ("Normal", "Large", "Extra Large"):
            interface_size = "Large"

        if temperature != "Normal":
            temperature = int(temperature)

            if not 2500 <= temperature <= 6500:
                temperature = 4500

            temperature = round(temperature / 100) * 100

        if not 30 <= brightness <= 100:
            brightness = 100

        brightness = round(brightness / 5) * 5

        return temperature, brightness, interface_size

    except (OSError, ValueError, TypeError, OverflowError):
        return 4500, 100, "Large"

# ---------------------------------------------------------------------
# Gammastep command execution and error recovery
# ---------------------------------------------------------------------

def report_gammastep_error(message):
    """
    Display a Gammastep error without repeating identical dialogs.

    Remember the most recently reported error to prevent repeated
    interruptions when the user adjusts the display controls.

    A different error is reported immediately. A successful
    Gammastep command clears the remembered error, allowing
    subsequent failures to be reported again.

    Args:
        message (str): Error message to display.
    """
    global last_reported_error

    # During automatic login restoration, report errors to
    # standard error without creating a graphical dialog.
    if RESTORE_MODE:
        print(f"Gammastep Control: {message}", file=sys.stderr)
        return

    if message != last_reported_error:
        last_reported_error = message
        messagebox.showerror(
            "Gammastep Control",
            message,
            parent=root
        )

def run_gammastep(arguments):
    """
    Execute a Gammastep command and report its outcome.

    Use an explicit executable path and pass arguments directly
    to subprocess without invoking a command shell.

    Limit command execution to five seconds to prevent an
    unresponsive Gammastep process from blocking the application
    indefinitely.

    Capture diagnostic output and report execution failures,
    unsuccessful exit codes, and command timeouts.

    Successful execution clears the previous error record so
    that future failures can be reported normally.

    Known limitation:
        Command execution is synchronous. The graphical interface
        may temporarily become unresponsive during the timeout.

    Args:
        arguments (list): Command-line arguments for Gammastep.

    Returns:
        bool: True if the command succeeds, False otherwise.
    """
    global last_reported_error

    try:
        subprocess.run(
            [GAMMASTEP_EXECUTABLE] + arguments,
            check=True,
            timeout=5,
            capture_output=True,
            text=True
        )
        last_reported_error = None
        return True

    except subprocess.TimeoutExpired:
        report_gammastep_error(
            "Gammastep did not respond within 5 seconds."
        )

    except subprocess.CalledProcessError as error:
        report_gammastep_error(
            error.stderr.strip() or "Gammastep command failed."
        )

    except OSError as error:
        report_gammastep_error(
            f"Could not execute Gammastep:\n{error}"
        )

    return False

def restore_last_applied():
    """
    Restore the interface to the last successfully applied settings.

    If a Gammastep command fails, return the temperature and
    brightness controls to their previous successful values.

    Temporarily disable slider callbacks while restoring values
    to prevent unintended commands or additional update requests.

    Restore the normal color state and refresh the displayed
    temperature and brightness labels.

    If no command has succeeded since application startup,
    leave the current controls unchanged.
    """
    global normal_color

    if last_applied_settings is None:
        return

    temperature, brightness, normal_color = last_applied_settings

    slider.config(command="")
    brightness_slider.config(command="")

    slider.set(temperature)
    brightness_slider.set(brightness)

    temperature_label.config(
        text="Normal" if normal_color else f"{temperature}K"
    )
    brightness_label.config(text=f"{brightness}%")

    slider.config(command=set_temperature)
    brightness_slider.config(command=set_brightness)


def apply_settings():
    """
    Apply the requested temperature and brightness settings.

    Use Gammastep's reset command when normal color and full
    brightness are requested. Otherwise, apply the selected
    temperature and brightness through the X11 RandR method.

    Record successfully applied settings before attempting
    to save user preferences.

    If the Gammastep command fails, restore the controls to
    their last successfully applied values, when available,
    without saving the unsuccessful display settings.

    Report display adjustment and preference saving separately
    so that a successful display adjustment is not confused
    with a successful configuration file update.
    """
    global pending_update, last_applied_settings
    pending_update = None

    status_label.config(text="Applying settings...")
    status_label.update_idletasks()

    temperature = slider.get()
    brightness = brightness_slider.get()


    if normal_color and brightness == 100:
        success = run_gammastep(["-m", "randr", "-x"])
    else:
        success = run_gammastep([
            "-m", "randr",
            "-P",
            "-O", str(temperature),
            "-b", f"{brightness / 100:.2f}"
        ])

    if success:
        last_applied_settings = (
            temperature,
            brightness,
            normal_color
        )
        status_label.config(text="Settings applied")

        if save_settings():
            preferences_status_label.config(text="Preferences saved")
        else:
            preferences_status_label.config(text="Preferences not saved")
    else:
        restore_last_applied()
        status_label.config(text="Settings not applied")
        preferences_status_label.config(
            text="No new display preferences saved"
        )


# ---------------------------------------------------------------------
# Display controls and scheduled updates
# ---------------------------------------------------------------------

def schedule_update():
    """
    Schedule a display adjustment after a short delay.

    Cancel any previously scheduled update before requesting
    a new one. This prevents excessive Gammastep commands
    while the user moves a slider.

    Apply the most recent settings after 150 milliseconds
    without another update request.

    This technique, known as debouncing, reduces unnecessary
    command execution during rapid control adjustments.
    """
    global pending_update

    if pending_update is not None:
        root.after_cancel(pending_update)

    pending_update = root.after(150, apply_settings)


def set_temperature(value):
    """
    Handle a user adjustment of the temperature slider.

    Leave normal color mode when an explicit Kelvin value
    is selected.

    Update the temperature label immediately and schedule
    the actual display adjustment through the debounce timer.

    Args:
        value (str): Slider value supplied by Tkinter.
    """
    global normal_color

    normal_color = False
    temperature_label.config(text=f"{int(float(value))}K")

    schedule_update()


def set_brightness(value):
    """
    Handle a user adjustment of the brightness slider.

    Update the brightness label immediately while deferring
    the actual display adjustment through the debounce timer.

    Preserve the current temperature and normal color state.

    Args:
        value (str): Slider value supplied by Tkinter.
    """
    brightness_label.config(text=f"{int(float(value))}%")

    schedule_update()


def select_preset(temperature):
    """
    Select a predefined color temperature.

    Leave normal color mode and temporarily disable the
    temperature slider callback while setting the preset value.

    Update the temperature label and schedule a display
    adjustment without changing the current brightness.

    Args:
        temperature (int): Preset color temperature in Kelvin.
    """
    global normal_color

    normal_color = False

    slider.config(command="")
    slider.set(temperature)
    slider.config(command=set_temperature)

    temperature_label.config(text=f"{temperature}K")

    schedule_update()


def reset_all():
    """
    Restore normal display color and full brightness.

    Cancel any pending display update to prevent an earlier
    request from interfering with the reset operation.

    Temporarily disable both slider callbacks while restoring
    their values to 6500 Kelvin and 100% brightness.

    Enable normal color mode and update both display labels.

    Apply the reset immediately rather than waiting for the
    debounce timer, providing a direct return to normal
    display settings when the Daytime button is selected.
    """
    global pending_update, normal_color

    if pending_update is not None:
        root.after_cancel(pending_update)
        pending_update = None

    normal_color = True

    slider.config(command="")
    brightness_slider.config(command="")

    slider.set(6500)
    brightness_slider.set(100)

    slider.config(command=set_temperature)
    brightness_slider.config(command=set_brightness)

    temperature_label.config(text="Normal")
    brightness_label.config(text="100%")

    apply_settings()


def close_app():
    """
    Complete any pending display adjustment before closing.

    If a debounced update is waiting to execute, cancel its
    scheduled callback and apply the requested settings
    immediately.

    This gives the final display adjustment an opportunity
    to be applied and saved before the application closes.

    Destroy the main Tkinter window to terminate the
    graphical interface.

    Closing the application does not intentionally reset
    the current display settings.
    """
    if pending_update is not None:
        root.after_cancel(pending_update)
        apply_settings()

    root.destroy()


# ---------------------------------------------------------------------
# Interface management
# ---------------------------------------------------------------------

def resize_interface():
    """
    Resize the graphical controls using the selected interface scale.

    Adjust heading fonts, value labels, slider dimensions,
    preset buttons, menu fonts, and status notifications.

    Provide three interface sizes:
        Normal:      1.0 times the base scale
        Large:       1.5 times the base scale
        Extra Large: 2.0 times the base scale

    Larger interface sizes improve readability and usability,
    particularly on high-resolution displays.

    Resizing changes only the graphical interface and does
    not request a temperature or brightness adjustment.

    Preference saving is handled separately by the
    change_interface_size function.
    """
    scale = interface_sizes[selected_interface_size]

    temperature_heading.config(font=("Arial", round(14 * scale)))
    brightness_heading.config(font=("Arial", round(14 * scale)))

    temperature_label.config(font=("Arial", round(18 * scale)))
    brightness_label.config(font=("Arial", round(18 * scale)))

    slider.config(
        length=round(350 * scale),
        width=15 if scale == 1 else 35,
        font=("Arial", round(10 * scale))
    )

    interface_size_label.config(font=("Arial", round(10 * scale)))
    update_checkbox_images(scale)
    autostart_checkbox.config(
        font=("Arial", round(10 * scale))
    )
    interface_size_menu.config(font=("Arial", round(10 * scale)))
    interface_size_menu["menu"].config(font=("Arial", round(10 * scale)))


    brightness_slider.config(
        length=round(350 * scale),
        width=15 if scale == 1 else 35,
        font=("Arial", round(10 * scale))
    )

    daytime_button.config(font=("Arial", round(10 * scale)))
    evening_button.config(font=("Arial", round(10 * scale)))
    night_button.config(font=("Arial", round(10 * scale)))

    status_label.config(font=("Arial", round(10 * scale)))
    preferences_status_label.config(
        font=("Arial", round(10 * scale))
    )

def change_interface_size(selected_size):
    """
    Apply and save the user's selected interface size.

    Update the active interface size and resize the graphical
    controls immediately.

    Save the interface preference independently of the current
    display settings, preserving the previously saved temperature
    and brightness values.

    Report whether preference saving succeeded without altering
    the existing display adjustment status.

    If saving fails, retain the selected interface size for
    the current session and notify the user.

    Args:
        selected_size (str): Normal, Large, or Extra Large.
    """
    global selected_interface_size
    selected_interface_size = selected_size
    resize_interface()

    if save_settings(interface_only=True):
        preferences_status_label.config(text="Interface size saved")
        print(f"Interface size saved: {selected_size}")
    else:
        preferences_status_label.config(text="Interface size not saved")
# ---------------------------------------------------------------------
# Graphical interface initialization
# ---------------------------------------------------------------------

# ---------------------------------------------------------------------
# Automatic display restoration at desktop login
# ---------------------------------------------------------------------

def restore_at_login():
    """
    Restore saved display settings without creating a GUI.

    Reject missing or invalid display preferences to avoid
    applying unintended default settings at desktop login.

    Do not modify the existing preferences file.

    Returns:
        bool: True if restoration succeeds, otherwise False.
    """
    try:
        data = json.loads(
            SETTINGS_FILE.read_text(encoding="utf-8")
        )

        if not isinstance(data, dict):
            raise ValueError("Invalid settings format.")

        temperature = data["temperature"]
        brightness = data["brightness"]

        # Unlike interactive startup, unattended restoration
        # must not substitute defaults or round invalid values.
        # Require exact slider increments and integer types.
        # Explicit type checks also reject JSON boolean values.
        if temperature != "Normal":
            if (
                type(temperature) is not int
                or not 2500 <= temperature <= 6500
                or temperature % 100 != 0
            ):
                raise ValueError("Invalid temperature.")

        if (
            type(brightness) is not int
            or not 30 <= brightness <= 100
            or brightness % 5 != 0
        ):
            raise ValueError("Invalid brightness.")

    except (OSError, ValueError, KeyError) as error:
        report_gammastep_error(
            f"Cannot restore saved settings: {error}"
        )
        return False

    # Restore normal color and full brightness using reset.
    if temperature == "Normal" and brightness == 100:
        return run_gammastep(["-m", "randr", "-x"])

    # A reset would also restore full brightness. Use our
    # neutral 6500K setting instead so reduced brightness
    # can be applied independently.
    if temperature == "Normal":
        temperature = 6500

    return run_gammastep([
        "-m", "randr",
        "-P",
        "-O", str(temperature),
        "-b", f"{brightness / 100:.2f}"
    ])


# Complete restoration before initializing Tkinter so that
# desktop login does not create an application window.
# Exit status 0 indicates success and 1 indicates a handled
# failure, allowing external processes to check the result.
if RESTORE_MODE:
    sys.exit(0 if restore_at_login() else 1)


# ---------------------------------------------------------------------
# Automatic startup management
# ---------------------------------------------------------------------

def read_managed_autostart():
    """
    Read and verify the Gammastep Control startup entry.

    Reject symbolic links, non-regular files and unrelated
    startup entries to prevent unintended modification.

    Return None when no startup entry exists.
    """
    import os
    import stat

    try:
        # Refuse to follow a symbolic link at the final
        # filename and avoid blocking on a named pipe.
        # Open read-only because verification must never
        # modify the existing startup entry.
        descriptor = os.open(
            AUTOSTART_FILE,
            os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
        )
    except FileNotFoundError:
        return None
    except OSError as error:
        import errno

        if error.errno == errno.ELOOP:
            raise ValueError(
                "The startup entry is a symbolic link.\n"
                "For safety, Gammastep Control will not "
                "modify or remove it."
            ) from error
        raise

    # Inspect the actual opened file descriptor instead
    # of performing a separate filename-based type check.
    with os.fdopen(descriptor, "rb") as startup_file:
        if not stat.S_ISREG(os.fstat(descriptor).st_mode):
            raise ValueError("Startup entry is not a regular file.")

        content = startup_file.read().decode("utf-8")

    # Recognize the original unmarked development entry
    # only when its complete contents match our template.
    executable = Path(__file__).resolve()

    legacy_entry = (
        "[Desktop Entry]\n"
        "Type=Application\n"
        "Name=Gammastep Control\n"
        "Comment=Restore saved screen color and brightness\n"
        f'Exec="{executable}" --restore\n'
        "Terminal=false\n"
        "StartupNotify=false\n"
    )

    if content == legacy_entry:
        return content

    # Validate marked startup entries before allowing changes.
    import configparser

    # Preserve literal values and case-sensitive desktop
    # entry keys when validating the startup configuration.
    parser = configparser.ConfigParser(interpolation=None)
    parser.optionxform = str

    try:
        parser.read_string(content)
    except configparser.Error as error:
        raise ValueError("Invalid startup file format.") from error

    if parser.defaults() or not parser.has_section("Desktop Entry"):
        raise ValueError("Unrecognized startup file.")

    entry = parser["Desktop Entry"]

    if (
        entry.get("X-Gammastep-Control-Managed") != "true"
        or entry.get("Type") != "Application"
        or entry.get("Name") != "Gammastep Control"
        or entry.get("Exec") != f'"{executable}" --restore'
    ):
        raise ValueError(
            "An unrelated or modified startup file exists. "
            "It will not be overwritten or removed."
        )

    return content


def autostart_enabled():
    """
    Determine whether automatic restoration is enabled.

    Check the user's desktop startup entry so the checkbox
    reflects changes made outside Gammastep Control.
    """
    try:
        content = read_managed_autostart()

        if content is None:
            return False

        # Desktop startup managers may disable an entry
        # without deleting it. Recognize common desktop
        # environment flags when setting the checkbox state.
        for line in content.splitlines():
            setting = line.strip().lower()

            if setting in (
                "hidden=true",
                "x-mate-autostart-enabled=false",
                "x-gnome-autostart-enabled=false"
            ):
                return False

        return "[Desktop Entry]" in content

    except (OSError, ValueError):
        return False


def enable_autostart():
    """
    Enable automatic display restoration at desktop login.

    Use the current program's absolute path so that both
    development and installed versions can be tested.
    """
    executable = Path(__file__).resolve()

    # Reject characters that require additional escaping
    # or have special meaning in desktop Exec entries.
    # Quoting the absolute path permits directory names
    # containing ordinary spaces.
    if any(c in str(executable) for c in '"`$\\%\n\r'):
        raise ValueError("Unsupported startup executable path.")

    entry = (
        "[Desktop Entry]\n"
        "Type=Application\n"
        "X-Gammastep-Control-Managed=true\n"
        "Name=Gammastep Control\n"
        "Comment=Restore saved screen color and brightness\n"
        f'Exec="{executable}" --restore\n'
        "Terminal=false\n"
        "StartupNotify=false\n"
    )

    # Create the user's startup directory if necessary.
    # Write the complete entry to a temporary file in the
    # same directory before making it available at login.
    AUTOSTART_DIR.mkdir(parents=True, exist_ok=True)

    temporary_path = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=AUTOSTART_DIR,
            prefix=".gammastep-control-",
            suffix=".tmp",
            delete=False
        ) as temporary_file:
            temporary_path = Path(temporary_file.name)
            temporary_file.write(entry)

        # Verify existing entries before replacement.
        # Create new entries without overwriting a file
        # that appeared during startup file creation.
        if read_managed_autostart() is None:
            # A hard link creates the destination only if
            # it does not already exist, avoiding accidental
            # replacement during initial file creation.
            AUTOSTART_FILE.hardlink_to(temporary_path)
        else:
            temporary_path.replace(AUTOSTART_FILE)

    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)


def disable_autostart():
    """
    Disable automatic display restoration at desktop login.

    Remove only the Gammastep Control startup entry.
    Preserve all saved display and interface preferences.

    A missing startup entry is already disabled and
    therefore does not constitute an error.
    """
    # Verify the startup entry before removing it.
    # Leave unrelated or unrecognized files untouched.
    if read_managed_autostart() is not None:
        AUTOSTART_FILE.unlink(missing_ok=True)


def change_autostart():
    """
    Update automatic startup when the checkbox changes.

    Report the result and restore the actual checkbox
    state if the requested operation fails.
    """
    try:
        if autostart_var.get():
            enable_autostart()
            message = "Restore at login enabled"
        else:
            disable_autostart()
            message = "Restore at login disabled"

        preferences_status_label.config(text=message)

    except (OSError, ValueError) as error:
        # Recheck the startup entry after a failure so
        # the checkbox reflects the detected configuration
        # rather than the unsuccessful requested change.
        autostart_var.set(autostart_enabled())

        preferences_status_label.config(
            text="Startup preference not saved"
        )

        messagebox.showerror(
            "Gammastep Control",
            f"Could not update startup settings:\n{error}",
            parent=root
        )


# ---------------------------------------------------------------------
# Scalable checkbox indicator
# ---------------------------------------------------------------------

def create_checkbox_image(scale, checked=False):
    """
    Create a checkbox indicator matching the interface size.

    Normal:      16 pixels
    Large:       24 pixels
    Extra Large: 32 pixels
    """
    # The standard Tkinter checkbox indicator remained
    # small when the interface text was enlarged during
    # testing. Custom images allow the indicator to scale
    # with the text for improved visibility and accessibility.
    size = round(16 * scale)
    border = max(1, round(1.5 * scale))

    image = tk.PhotoImage(width=size, height=size)

    # Draw a dark border around a white interior.
    image.put("#555555", to=(0, 0, size, size))
    image.put(
        "#FFFFFF",
        to=(border, border, size - border, size - border)
    )

    if checked:
        # Draw a green checkmark proportional to the square.
        color = "#167326"
        thickness = max(2, round(2 * scale))

        # Express the checkmark's three control points as
        # fractions of the image dimensions to preserve its
        # shape at every supported interface size.
        points = [
            (0.22, 0.50),
            (0.42, 0.70),
            (0.78, 0.28)
        ]

        # Interpolate between consecutive points to draw
        # the two strokes of the checkmark. Scale stroke
        # thickness along with the indicator dimensions.
        for start, end in zip(points, points[1:]):
            for step in range(size + 1):
                fraction = step / size

                x = round(size * (
                    start[0] + (end[0] - start[0]) * fraction
                ))
                y = round(size * (
                    start[1] + (end[1] - start[1]) * fraction
                ))

                left = x - thickness // 2
                top = y - thickness // 2

                image.put(
                    color,
                    to=(left, top,
                        left + thickness, top + thickness)
                )

    return image


def update_checkbox_images(scale):
    """
    Resize both checkbox indicators to match the interface.

    Retain references to prevent Tkinter from losing
    the images during Python garbage collection.
    """
    unchecked = create_checkbox_image(scale, False)
    checked = create_checkbox_image(scale, True)

    autostart_checkbox.config(
        # Replace the standard indicator while retaining
        # Tkinter's checkbox state and event handling.
        indicatoron=False,
        image=unchecked,
        selectimage=checked,
        compound="left",
        relief="flat",
        offrelief="flat",
        overrelief="flat",
        selectcolor=autostart_checkbox.cget("background"),
        padx=round(6 * scale)
    )

    autostart_checkbox.unchecked_image = unchecked
    autostart_checkbox.checked_image = checked


# Create the main application window.
root = tk.Tk()
root.title("Gammastep Control")

# Define the available interface scaling factors.
interface_sizes = {
    "Normal": 1.0,
    "Large": 1.5,
    "Extra Large": 2.0
}

# Load validated preferences before constructing the graphical controls.
saved_temperature, saved_brightness, selected_interface_size = load_settings()

if selected_interface_size not in interface_sizes:
    selected_interface_size = "Large"
ui_scale = interface_sizes[selected_interface_size]
interface_size_var = tk.StringVar(value=selected_interface_size)

# Calculate initial widget dimensions and font sizes from the saved scale.
heading_font_size = round(14 * ui_scale)
reading_font_size = round(18 * ui_scale)
slider_length = round(350 * ui_scale)
slider_thickness = 15 if ui_scale == 1 else 35
slider_font_size = round(10 * ui_scale)
button_font_size = round(10 * ui_scale)

root.geometry("")

# ---------------------------------------------------------------------
# Temperature and brightness controls
# ---------------------------------------------------------------------

# Construct the color temperature heading, value label, and slider.
temperature_heading = tk.Label(
    root,
    text="Screen Color Temperature",
    font=("Arial", heading_font_size)
)
temperature_heading.pack(pady=15, padx=30)

temperature_label = tk.Label(
    root,
font=("Arial", reading_font_size)
)
temperature_label.pack()

slider = tk.Scale(
    root,
    from_=2500,
    to=6500,
    orient=tk.HORIZONTAL,
    length=slider_length,
    width=slider_thickness,
    font=("Arial", slider_font_size),
    resolution=100
)
slider.pack(pady=10)


# Construct the brightness heading, value label, and slider.
brightness_heading = tk.Label(
    root,
    text="Screen Brightness",
    font=("Arial", heading_font_size)
)
brightness_heading.pack(pady=10)

brightness_label = tk.Label(
    root,
font=("Arial", reading_font_size)
)
brightness_label.pack()

brightness_slider = tk.Scale(
    root,
    from_=30,
    to=100,
    orient=tk.HORIZONTAL,
    length=slider_length,
    width=slider_thickness,
    font=("Arial", slider_font_size),
    resolution=5
)
brightness_slider.pack(pady=10)



# ---------------------------------------------------------------------
# Restore saved display preferences
# ---------------------------------------------------------------------

# Initialize the sliders and value labels before connecting
# their callbacks to avoid premature display adjustments.
if saved_temperature == "Normal":
    normal_color = True
    slider.set(6500)
    temperature_label.config(text="Normal")
else:
    slider.set(saved_temperature)
    temperature_label.config(text=f"{saved_temperature}K")

brightness_slider.set(saved_brightness)
brightness_label.config(text=f"{saved_brightness}%")

# Connect slider callbacks after the initial values have been restored.
slider.config(command=set_temperature)
brightness_slider.config(command=set_brightness)


# ---------------------------------------------------------------------
# Display preset buttons
# ---------------------------------------------------------------------

# Daytime restores normal color and full brightness.
# Evening and Night change temperature while preserving brightness.
daytime_button = tk.Button(
    root,
    text="Daytime - Normal / 100%",
    font=("Arial", button_font_size),
    command=reset_all
)
daytime_button.pack(pady=5)

evening_button = tk.Button(
    root,
    text="Evening - 4500K",
    font=("Arial", button_font_size),
    command=lambda: select_preset(4500)
)
evening_button.pack(pady=5)

night_button = tk.Button(
    root,
    text="Night - 3000K",
    font=("Arial", button_font_size),
    command=lambda: select_preset(3000)
)
night_button.pack(pady=(5, 30))

# ---------------------------------------------------------------------
# Interface size selection
# ---------------------------------------------------------------------

# Allow the user to resize the graphical interface independently
# of the current display temperature and brightness.
interface_size_label = tk.Label(root, text="Interface Size", font=("Arial", button_font_size))
interface_size_label.pack(pady=(15, 5))

interface_size_menu = tk.OptionMenu(
    root,
    interface_size_var,
    "Normal",
    "Large",
    "Extra Large",
    command=change_interface_size
)
interface_size_menu.pack(pady=(0, 20))

# ---------------------------------------------------------------------
# Automatic restoration preference
# ---------------------------------------------------------------------

# Reflect the current desktop startup configuration.
autostart_var = tk.BooleanVar(value=autostart_enabled())

autostart_checkbox = tk.Checkbutton(
    root,
    text="Restore settings at login",
    variable=autostart_var,
    command=change_autostart,
    font=("Arial", button_font_size)
)
autostart_checkbox.pack(pady=(0, 15))
update_checkbox_images(ui_scale)


# ---------------------------------------------------------------------
# Status notifications
# ---------------------------------------------------------------------

# Report display adjustment and preference saving independently
# so that success in one operation does not conceal failure in another.
status_label = tk.Label(
    root,
    text="Applying settings...",
    font=("Arial", button_font_size)
)
status_label.pack(pady=(0, 5))

preferences_status_label = tk.Label(
    root,
    text="",
    font=("Arial", button_font_size)
)
preferences_status_label.pack(pady=(0, 15))

# ---------------------------------------------------------------------
# Application startup and event loop
# ---------------------------------------------------------------------

# Route window closure through our controlled shutdown function.
root.protocol("WM_DELETE_WINDOW", close_app)

# Schedule the initial display adjustment after the graphical
# interface has been constructed.
pending_update = root.after(200, apply_settings)

# Enter the Tkinter event loop to process user interactions
# and scheduled callbacks.
root.mainloop()
