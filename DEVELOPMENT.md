# Gammastep Control — Development Guide

## Introduction

Gammastep Control is a lightweight Python application
developed to provide a graphical interface for adjusting
screen color temperature and brightness on Linux.

The application combines Python, Tkinter, local preference
storage and interaction with an external Linux utility.

This guide is intended for anyone interested in understanding,
inspecting, modifying or extending the application.

It may also be useful to those learning Python who would
like to explore a complete, working desktop application.

Throughout the source code, comments and documentation
explain both what the program does and the reasoning
behind important design decisions.

Readers are encouraged to explore the source code alongside
this guide and experiment with their own working copies.

## Security and Privacy

Gammastep Control is designed to operate locally
on the user's computer.

The application:

- Does not collect personal information.
- Does not transmit user data.
- Does not contain telemetry or tracking mechanisms.
- Does not display advertisements.
- Does not require an online account.
- Does not require an internet connection during operation.
- Does not require administrator privileges during operation.
- Does not download or execute remote code.

### Local Data Storage

Gammastep Control maintains two types of local configuration
information, independently for each user account.

#### Display and Interface Preferences

Personal preferences are stored in:

`~/.config/gammastep-control/settings.json`

An example configuration file is shown below.

```json
{
    "temperature": 4200,
    "brightness": 80,
    "interface_size": "Large"
}
```

JSON (JavaScript Object Notation) is a human-readable
format commonly used to store structured information.

Python provides a built-in module called `json` for
reading and writing this information.

Within Gammastep Control, the `save_settings()` and
`load_settings()` functions demonstrate how an application
can preserve information between sessions.

The special temperature value `"Normal"` distinguishes
normal display color from an explicitly selected
temperature in Kelvin.

#### Automatic Startup Configuration

The optional desktop startup entry is stored in:

`~/.config/autostart/gammastep-control.desktop`

The application determines whether automatic restoration
is enabled by examining this entry.

This approach allows the application to recognize changes
made through compatible desktop startup management tools
without maintaining a separate, potentially conflicting
preference in the JSON configuration file.

### Command Execution

Gammastep Control provides the graphical interface while
Gammastep performs the actual display adjustments.

Python's built-in `subprocess` module allows an application
to launch another program and examine the results.

For example, selecting a temperature of 4200K and a
brightness of 80% produces the equivalent of the following
Terminal command.

```bash
/usr/bin/gammastep -m randr -P -O 4200 -b 0.80
```

Within Python, these instructions are assembled as a
list of individual arguments.

```python
command = [
    "/usr/bin/gammastep",
    "-m", "randr",
    "-P",
    "-O", "4200",
    "-b", "0.80"
]
```

This example illustrates several programming concepts:

- Representing related information using a Python list.
- Converting numerical values into strings.
- Converting a percentage into a decimal value.
- Passing instructions to an external application.

The `run_gammastep()` function demonstrates how these
arguments are passed to the external executable using
`subprocess.run()`.

#### A Small Python Experiment

The following example demonstrates how slider values
are converted into arguments understood by Gammastep.

```python
temperature = 4200
brightness = 80

temperature_argument = str(temperature)
brightness_argument = f"{brightness / 100:.2f}"

print(temperature_argument)
print(brightness_argument)
```

Expected output:

```text
4200
0.80
```

The `str()` function converts a numerical value into
a string.

Dividing brightness by 100 converts the percentage
into a decimal value.

The `.2f` formatting instruction displays the result
with exactly two decimal places.

Try changing brightness from 80 to 65 or 100 and
observe how the output changes.

This example only prints information. It does not
execute Gammastep or change your display settings.

#### Command Execution Safeguards

The application uses an explicitly defined executable
path and passes arguments individually without invoking
a command shell.

Additional safeguards include:

- A five-second execution timeout.
- Detection of unsuccessful command execution.
- Capture of diagnostic messages.
- Handling of missing or inaccessible executables.

These measures help the application detect failures
and provide meaningful feedback to the user.

### Startup File Protection

Enabling automatic restoration requires creating a
desktop startup entry. Disabling it requires removing
that entry.

A programming consideration arises when a file with
the expected name already exists.

How can the application determine whether that file
belongs to Gammastep Control?

The application examines the existing entry before
attempting to replace or remove it.

New startup entries include an identification marker:

`X-Gammastep-Control-Managed=true`

The application also checks the entry type, application
name and expected executable command.

#### Temporary Files and Hard Links

When creating a new startup entry, the application first
writes the complete contents to a temporary file.

It then uses Python's `Path.hardlink_to()` method to
create the intended startup entry.

A hard link allows two filenames to refer to the same
underlying file.

Removing the temporary filename leaves the startup
entry and its contents intact.

An important advantage of this approach is that creating
a hard link fails if the destination already exists.

#### Additional Safeguards

The application also checks for:

- Unrecognized startup entries.
- Symbolic links at the startup filename.
- Non-regular files.
- Invalid startup file formats.
- File access and permission errors.

These checks reduce the risk of unintended modification
or deletion. They do not guarantee protection against
every possible concurrent filesystem change.

Readers interested in these techniques should examine
the `read_managed_autostart()`, `enable_autostart()` and
`disable_autostart()` functions.

### Source Code Transparency

The complete application source code is publicly
available for independent inspection.

The source code has been reviewed for security,
privacy, reliability, and error handling during
development.

However, the application has not undergone an
independent professional security audit.

Users are encouraged to examine the source code
and report any potential security or reliability
concerns they discover.

## Source Code

The complete Python source code for Gammastep Control
is included in this repository:

`gammastep_control.py`

The source code is intentionally provided in a readable,
unobfuscated format to encourage inspection, learning,
modification, and independent development.

### Source Code Documentation

The source includes:

- Module-level documentation.
- Function docstrings.
- Clearly identified logical sections.
- Comments explaining important design decisions.
- Documentation of error handling and recovery behavior.

### Running Directly from Source

Gammastep Control requires Python 3.10 or later,
Tkinter, Gammastep and an X11 desktop session with
RandR support.

Check your installed Python version:

```bash
python3 --version
```

On compatible Debian-based Linux distributions,
install the required dependencies:

```bash
sudo apt install python3 python3-tk gammastep
```

Open Terminal in the directory containing the Python
source file and run:

```bash
python3 gammastep_control.py
```

Installing the Gammastep Control Debian package is
not necessary when running directly from source.

#### Important Development Considerations

Running directly from source normally uses the same
personal preferences, startup configuration and display
as the installed application.

If automatic restoration is enabled from a source copy,
the startup entry references that copy's absolute path.

The source file must remain executable and available
at that location for automatic restoration to work.

Before moving, renaming or deleting that source copy,
disable automatic restoration through its checkbox.

When switching to the installed Debian version,
automatic restoration can be enabled again through
the installed application.

For experimental modifications, an isolated testing
environment is recommended.

### Modification and Development

Users and developers are encouraged to study, modify,
and improve the application in accordance with the
project's open-source license.

The source code and Debian packaging files are provided
to support independent development and package creation.

## Application Architecture

Gammastep Control uses an event-driven programming model.

An event is an action that the application responds to,
such as moving a slider, selecting a preset or clicking
a checkbox.

Tkinter monitors these events and calls the appropriate
Python functions to process them.

### What Happens When You Move a Slider?

The following diagram illustrates the sequence of events
that occurs when a user adjusts the temperature or
brightness slider.

```mermaid
flowchart TD
    A[User moves slider] --> B[Update displayed value]
    B --> C[Cancel pending adjustment if any]
    C --> D[Start 150 millisecond timer]
    D --> E{Another slider movement before timeout?}
    E -->|Yes| B
    E -->|No| F[Execute Gammastep]
    F --> G{Successful?}
    G -->|Yes| H[Record applied settings]
    H --> I[Save preferences]
    I --> J{Saved?}
    J -->|Yes| K[Confirm success]
    J -->|No| L[Report saving failure]
    G -->|No| M[Attempt to restore previous controls]
    M --> N[Report display failure]
```

### Understanding Debouncing

Imagine moving the temperature slider from 6500K
to 3000K in one continuous motion.

With increments of 100K, the slider passes through
35 adjustment steps.

Executing an external command for every intermediate
value could generate unnecessary work and reduce
application responsiveness.

Gammastep Control uses a programming technique called
**debouncing** to address this problem.

Each slider movement immediately updates the displayed
value but postpones the actual screen adjustment for
150 milliseconds.

If another movement occurs before the timer expires,
the previous timer is cancelled and a new one begins.

Once movement stops, the most recently requested
settings are applied.

#### The Python Code

The essential instructions appear in the
`schedule_update()` function.

```python
if pending_update is not None:
    root.after_cancel(pending_update)

pending_update = root.after(150, apply_settings)
```

#### How It Works

- `pending_update` stores the identifier of a scheduled action.
- `None` indicates that no adjustment is currently scheduled.
- `after_cancel()` cancels a previously scheduled action.
- `after()` schedules a function to run after a specified delay.
- `150` represents the delay in milliseconds.
- `apply_settings` identifies the function to execute.

Notice that `apply_settings` is written without parentheses.

This passes the function itself to Tkinter so it can be
called later. Writing `apply_settings()` would execute
the function immediately.

#### Other Uses for Debouncing

The same technique can be useful in many applications:

- Searching a database while someone types.
- Automatically saving a document after typing stops.
- Updating a graph when its controls change.
- Recalculating a complex result after entering values.

The underlying principle is to avoid repeatedly performing
work when only the final requested value is needed.

## Guided Source Code Tour

Opening a complete application source file for the first
time can be intimidating, particularly for someone who
is learning to program.

There is no requirement to understand every line of
the program before beginning to explore it.

One useful approach is to select a familiar application
feature and follow the functions responsible for it.

### Where Does the Program Begin?

Python normally processes a source file from top to bottom.

When Python encounters a function definition, it creates
the function for later use. The instructions inside the
function execute when that function is called.

Gammastep Control has two principal operating modes.

| Operating Mode | Purpose |
| --- | --- |
| Graphical | Open the application and interact with its controls. |
| Silent restoration | Apply saved display settings and exit. |

The `RESTORE_MODE` variable determines which path the
application follows.

During silent restoration, the program completes its work
before creating the graphical window.

During normal graphical operation, the program creates
the main window, loads saved preferences, constructs
the graphical controls and schedules the initial display
adjustment before entering the Tkinter event loop.

The following instruction starts the event loop:

`root.mainloop()`

The event loop allows the application to respond to
slider movements, button selections, checkbox changes
and other user actions.

### Function Reference

The following tables provide a roadmap through the source
code. Use your text editor's search function to locate
each function by name.

The final column identifies programming concepts that
readers may wish to explore further.

#### Configuration and Preference Management

| Function | Purpose | Programming Concepts |
| --- | --- | --- |
| `save_settings()` | Save personal preferences safely. | JSON, dictionaries, temporary files, exception handling |
| `load_settings()` | Read and validate saved preferences. | File handling, data validation, default values, tuples |

#### Display Adjustment and Error Recovery

| Function | Purpose | Programming Concepts |
| --- | --- | --- |
| `report_gammastep_error()` | Report errors while avoiding repeated warning dialogs. | Conditional logic, application state, error reporting |
| `run_gammastep()` | Execute Gammastep and determine whether it succeeded. | Subprocesses, arguments, timeouts, exceptions |
| `restore_last_applied()` | Restore controls to their last successfully applied settings when available. | State management, recovery, conditional execution |
| `apply_settings()` | Apply display adjustments and save successful preferences. | Function coordination, Boolean results, numerical formatting |

#### Sliders, Presets and Application Controls

| Function | Purpose | Programming Concepts |
| --- | --- | --- |
| `schedule_update()` | Delay display adjustments during rapid slider movements. | Debouncing, timers, scheduled callbacks |
| `set_temperature()` | Update the temperature label and schedule a display adjustment. | Event handling, type conversion, formatted strings |
| `set_brightness()` | Update the brightness label and schedule a display adjustment. | Event handling, numerical conversion, callbacks |
| `select_preset()` | Apply a predefined color temperature while preserving brightness. | Function parameters, shared behavior, widget control |
| `reset_all()` | Restore normal display color and full brightness. | State management, coordinated widget updates |
| `close_app()` | Manage application shutdown and pending display adjustments. | Event handling, pending operations, window management |

#### Interface Sizing and Accessibility

| Function | Purpose | Programming Concepts |
| --- | --- | --- |
| `resize_interface()` | Resize graphical controls and text to match the selected interface size. | Scaling factors, arithmetic, widget configuration |
| `change_interface_size()` | Process and save the user's interface size selection. | Callbacks, preference management, error handling |
| `create_checkbox_image()` | Draw a proportionally sized checkbox and optional checkmark. | Image generation, coordinates, loops, interpolation |
| `update_checkbox_images()` | Update checkbox images and retain their references. | Object references, garbage collection, widget configuration |

#### Automatic Restoration and Startup Protection

| Function | Purpose | Programming Concepts |
| --- | --- | --- |
| `restore_at_login()` | Validate and apply saved display settings without opening a graphical window. | Data validation, conditional execution, return values |
| `read_managed_autostart()` | Examine an existing startup entry and verify that it belongs to Gammastep Control. | File descriptors, symbolic link protection, configuration parsing |
| `autostart_enabled()` | Determine whether automatic restoration is enabled. | Boolean logic, string processing, configuration inspection |
| `enable_autostart()` | Create or update a verified desktop startup entry. | Temporary files, hard links, path validation, file replacement |
| `disable_autostart()` | Remove a verified startup entry while preserving display preferences. | File verification, exception handling, conditional deletion |
| `change_autostart()` | Respond to checkbox changes and report the outcome. | Event-driven programming, error recovery, interface synchronization |

## Error Handling and Recovery

An important part of developing reliable software is
considering what might happen when an operation fails.

A program may work perfectly under normal conditions
and still encounter unexpected problems during everyday
use.

Gammastep Control provides several practical examples
of anticipating and responding to these situations.

### Separating Independent Operations

Consider what happens when a user changes the screen
brightness from 100% to 80%.

The application must perform two separate operations:

1. Apply the requested brightness to the display.
2. Save the new brightness preference for future use.

Either operation can fail independently.

| Display Adjustment | Preference Saving | Result |
| --- | --- | --- |
| Successful | Successful | Display adjusted and preferences saved. |
| Successful | Failed | Display adjusted but new preferences may be lost. |
| Failed | Skipped | Previous saved display preferences are preserved. |

Reporting these operations separately helps users
understand exactly what happened.

This design also prevents unsuccessful display adjustments
from being saved as preferred settings.

### Recovering Previous Settings

The application maintains a record of the most recently
applied display settings during the current session.

If a subsequent adjustment fails, the application attempts
to return the graphical controls to their last successfully
applied values.

The `restore_last_applied()` function demonstrates this
recovery technique.

The ability to remember a previous successful state can
be useful in many other applications, including financial
software, document editors and configuration utilities.

### Understanding Python Exceptions

An exception is an event that interrupts the normal
execution of a Python program.

Python provides `try` and `except` statements that allow
a programmer to anticipate particular errors and decide
how the application should respond.

#### A Small Error Handling Experiment

Imagine that a saved configuration file is incomplete
because an earlier operation was interrupted.

The following example simulates that situation without
creating or modifying any actual files.

```python
import json

settings = '{"temperature": 4200, "brightness":'

try:
    data = json.loads(settings)
    print("Preferences loaded successfully.")

except json.JSONDecodeError:
    print("The saved preferences are damaged.")

print("The program continues running.")
```

Expected output:

```text
The saved preferences are damaged.
The program continues running.
```

The `try` block contains the operation that might fail.

The `except` block identifies the particular exception
that the program is prepared to handle.

Because the error was handled, Python continues executing
the remaining instructions.

#### Try It Yourself

Replace the incomplete settings line with the following:

```python
settings = '{"temperature": 4200, "brightness": 80}'
```

Run the example again and compare the results.

This time, the configuration is valid and the exception
handling block is skipped.

Readers can explore similar techniques in the application's
`load_settings()` and `restore_at_login()` functions.

## Safe Development and Testing

Experimentation is an important part of learning to
program. It is also an opportunity to develop good
working habits.

During the development of Gammastep Control, working
versions were preserved before significant modifications
were introduced.

Experimental changes were frequently tested in separate
directories using temporary configuration files and
simulated display commands.

### Recommended Development Practices

- Preserve a known working copy before making changes.
- Make small, manageable modifications.
- Check Python syntax before running modified code.
- Test one change at a time whenever practical.
- Verify expected results rather than relying on the
  absence of error messages.
- Test unsuccessful operations as well as successful ones.
- Keep experimental files separate from release files.
- Document the purpose and results of important tests.

### Why Isolation Matters

Consider testing how an application responds to a
damaged configuration file.

Using your actual preferences for this experiment could
result in the loss of settings you intended to preserve.

An isolated testing environment allows you to deliberately
create missing, damaged or invalid configuration files
without disturbing your normal preferences.

Similarly, a simulated external program can record the
commands it receives without changing your actual display.

These techniques were used during the development and
testing of Gammastep Control.

### Experimenting with Temporary Directories

Python includes a module called `tempfile` that makes
it possible to create temporary files and directories.

The following experiment demonstrates how to create,
use and automatically remove a temporary directory
without affecting your personal configuration files.

```python
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    directory = Path(folder)
    settings = directory / "settings.json"
    settings.write_text('{"brightness": 80}', encoding="utf-8")
    print(settings.read_text(encoding="utf-8"))
    print("Inside the block:", settings.exists())

print("After the block:", settings.exists())
print("Directory still exists:", directory.exists())
```

Expected output:

```text
{"brightness": 80}
Inside the block: True
After the block: False
Directory still exists: False
```

#### How It Works

- `TemporaryDirectory()` creates a temporary directory.
- `Path()` provides tools for working with filesystem paths.
- `write_text()` writes information to a file.
- `read_text()` retrieves information from a file.
- `exists()` checks whether a file or directory exists.

Notice the indentation of the instructions following
the `with` statement.

The indented instructions execute while the temporary
directory is available.

When execution leaves the `with` block, Python automatically
performs the cleanup.

This is an example of a Python programming feature known
as a **context manager**.

Context managers are particularly useful when working
with resources that require cleanup.

### Simulating External Commands

How can a programmer test a display adjustment command
without actually changing the display?

During development, a simulated Gammastep executable
was used to record requested commands and reproduce
different failure conditions.

Python also provides a testing technique called
**mocking**, available through its `unittest.mock` module.

The following independent example demonstrates how
a function can be temporarily replaced during testing.

```python
import subprocess
from unittest.mock import patch

command = ["/usr/bin/gammastep", "-m", "randr",
           "-P", "-O", "4200", "-b", "0.80"]

with patch("subprocess.run") as simulated_run:
    subprocess.run(command, check=True, timeout=5)
    print("Calls:", simulated_run.call_count)
    print("Arguments:", simulated_run.call_args.args[0])
```

Expected output:

```text
Calls: 1
Arguments: ['/usr/bin/gammastep', '-m', 'randr', '-P', '-O', '4200', '-b', '0.80']
```

Within the `with` block, the real `subprocess.run()`
function is temporarily replaced by a mock object.

The mock records how many times it was called and
what arguments it received.

No external program is executed and no display
adjustments are made.

When execution leaves the block, the original function
is automatically restored.

This technique allows programmers to examine intended
operations before performing them in a live environment.

## Introduction to Debian Packaging

Writing a working Python application is an important
accomplishment. Making that application convenient for
other people to install introduces another aspect of
software development.

Gammastep Control is distributed as a Debian software
package with the `.deb` extension.

A Debian package contains application files and information
that allows the operating system's package management
tools to install, upgrade and remove the application.

### Why Create a Debian Package?

Packaging provides several benefits:

- Simplified installation.
- Identification of required software dependencies.
- Integration with the desktop application menu.
- Installation of application icons and documentation.
- Version identification and upgrade management.
- Removal through standard package management tools.

### Understanding the Package Contents

The Gammastep Control 1.1.0 package contains seven
principal files.

| File | Purpose |
| --- | --- |
| `DEBIAN/control` | Package metadata, version, dependencies and description. |
| `usr/bin/gammastep-control` | Executable Python application. |
| `usr/share/applications/gammastep-control.desktop` | Desktop application menu entry. |
| `usr/share/icons/hicolor/scalable/apps/gammastep-control.svg` | Scalable application icon. |
| `usr/share/doc/gammastep-control/copyright` | Copyright and licensing information. |
| `usr/share/doc/gammastep-control/changelog.gz` | Compressed package release history. |
| `usr/share/man/man1/gammastep-control.1.gz` | Compressed Linux manual page. |

The directory structure determines where the application
files will be installed.

For example, the packaged file `usr/bin/gammastep-control`
becomes `/usr/bin/gammastep-control` after installation.

The `DEBIAN` directory contains package management
information and is handled separately from the
application files.

### Inspecting a Debian Package Before Installation

Anyone interested in examining Gammastep Control can
inspect the downloaded Debian package before installing it.

The following commands assume that the installer has
been saved in your Downloads directory.

Administrator privileges are not required for these
inspection commands.

#### Examine Package Information

```bash
dpkg-deb --info ~/Downloads/gammastep-control_1.1.0_all.deb
```

This displays package information including the application
version, maintainer, dependencies and description.

#### Examine Package Contents

```bash
dpkg-deb --contents ~/Downloads/gammastep-control_1.1.0_all.deb
```

This lists the application files contained in the package,
including their intended installation locations, ownership
and permissions.

#### Extract the Package for Inspection

Create a temporary inspection directory:

```bash
INSPECT_DIR=$(mktemp -d)
```

Extract the downloaded package:

```bash
dpkg-deb --raw-extract ~/Downloads/gammastep-control_1.1.0_all.deb "$INSPECT_DIR"
```

Display the location of the extracted files:

```bash
echo "$INSPECT_DIR"
```

The extracted directory can be explored using your
file manager or Terminal.

#### Read the Actual Python Application

```bash
less "$INSPECT_DIR/usr/bin/gammastep-control"
```

Use the arrow keys to scroll through the source code.
Press **Q** to return to Terminal.

The executable application is a readable Python script.
Its source code can be examined directly without
launching the application.

These inspection commands do not install Gammastep
Control or execute its application code.

### Comparing Published Source Code with the Installer

A reasonable question when downloading software is
whether the application inside the installer matches
the source code available for public inspection.

Gammastep Control allows this comparison to be made
directly.

Download the Python source file from the corresponding
version 1.1.0 GitHub release and save it in your
Downloads directory as `gammastep_control.py`.

Using the same Terminal session and inspection directory
created in the preceding section, run:

```bash
sha256sum ~/Downloads/gammastep_control.py "$INSPECT_DIR/usr/bin/gammastep-control"
```

Both files should produce identical SHA-256 checksums.

The expected Python source checksum for version 1.1.0 is:

```text
f45ff656049953099b9756045e1c7d5f72b4172c0f8fba6a717faa8268dfa291
```

#### Performing a Direct File Comparison

The Linux `cmp` command can also compare the two files
byte by byte.

```bash
cmp ~/Downloads/gammastep_control.py "$INSPECT_DIR/usr/bin/gammastep-control" && echo "Files are identical."
```

A successful comparison produces the following message:

```text
Files are identical.
```

This confirms that the packaged Python executable and
the downloaded source file contain identical information.

A successful comparison establishes file equality.
It does not independently establish the security or
trustworthiness of the software or its download source.

Readers are encouraged to examine the source code,
package contents and package management information
and reach their own conclusions.

### Building a Debian Package

The same directory structure used to inspect a Debian
package can also be used to build one.

The following educational exercise uses the temporary
inspection directory created earlier in this guide.

#### Examine the Package Control File

```bash
cat "$INSPECT_DIR/DEBIAN/control"
```

The control file contains information used by Debian
package management tools.

Some important fields include:

| Field | Purpose |
| --- | --- |
| Package | Identifies the software package. |
| Version | Identifies the package release. |
| Architecture | Specifies compatible architectures. |
| Depends | Identifies required software packages. |
| Installed-Size | Estimates installed storage requirements in KiB. |
| Maintainer | Identifies the package maintainer. |
| Description | Describes the application and its features. |

#### Build a Practice Installer

Create a separate directory for the resulting package.

```bash
BUILD_DIR=$(mktemp -d)
```

Using the previously extracted package files, run:

```bash
dpkg-deb --root-owner-group --build "$INSPECT_DIR" "$BUILD_DIR/gammastep-practice.deb"
```

The `--root-owner-group` option assigns root ownership
to the packaged application files without requiring the
developer to run the build command as root.

#### Inspect the Newly Built Package

```bash
dpkg-deb --info "$BUILD_DIR/gammastep-practice.deb"
```

```bash
dpkg-deb --contents "$BUILD_DIR/gammastep-practice.deb"
```

These commands allow you to inspect the resulting package
without installing it.

The rebuilt package may have a different checksum from
the original installer even when its application files
are identical. Archive timestamps and compression settings
can affect the resulting package.

This exercise introduces the basic mechanics of Debian
package creation. A production release also requires
appropriate version management, dependency verification,
documentation and testing.

## Suggested Learning Exercises

One of the most rewarding ways to learn programming
is to experiment, observe the results and investigate
why something behaves the way it does.

The following exercises are arranged in order of
increasing difficulty.

There is no requirement to complete every exercise.
Choose the ones that interest you.

### Beginner Exercises

These exercises can be completed without modifying
the Gammastep Control application.

#### Exercise 1 - Converting Brightness Values

Return to the numerical conversion example earlier
in this guide.

Change the brightness value to 30, 55, 75 and 100.

Before running the example, predict the output for
each value.

Can you explain why 100 becomes 1.00?

**Concepts:** Variables, arithmetic and string formatting.

#### Exercise 2 - Understanding Configuration Files

Return to the JSON error handling example.

Experiment with the following changes:

- Remove a quotation mark.
- Remove a comma.
- Remove the closing brace.
- Replace a numerical value with a quoted string.

Which changes cause a JSON parsing error?

Can a configuration file contain valid JSON but still
contain an unsuitable value for the application?

**Concepts:** Data types, syntax, validation and exceptions.

#### Exercise 3 - Exploring Temporary Files

Return to the temporary directory experiment.

Create a second file inside the temporary directory.
Write a short message into it and display its contents.

Check whether both files still exist after leaving
the context manager.

**Concepts:** File creation, indentation, reading,
writing and automatic cleanup.

### Intermediate Exercises

Open the Gammastep Control Python source code in your
preferred text editor.

Use the Function Reference tables to help locate the
functions mentioned in these exercises.

#### Exercise 4 - Follow a Slider Adjustment

Locate the following functions:

- `set_temperature()`
- `schedule_update()`
- `apply_settings()`
- `run_gammastep()`
- `save_settings()`

Follow the sequence of instructions beginning with
a temperature slider adjustment.

Can you identify where the display label changes,
where the timer begins and where the external
Gammastep command is executed?

What happens if that command fails?

**Concepts:** Function calls, callbacks, program flow
and conditional execution.

#### Exercise 5 - Investigate Preference Validation

Locate the `load_settings()` and `restore_at_login()`
functions.

Compare how they handle the following temperature values:

- 4500
- 9000
- 4250
- "4500"
- "Normal"

Notice that some values are accepted, some are adjusted
and others are rejected.

Why might an application use stricter validation during
unattended startup than during interactive operation?

**Concepts:** Data types, comparisons, rounding,
validation and defensive programming.

#### Exercise 6 - Explore Graphical Scaling

Locate the `create_checkbox_image()` function.

Find the calculation that determines the size of
the checkbox indicator.

Calculate the expected dimensions for each scale factor:

- 1.0
- 1.5
- 2.0

Examine the coordinates used to draw the checkmark.

Why are the coordinates expressed as fractions instead
of fixed pixel locations?

How would the appearance change if the checkbox became
larger but the checkmark remained the same size?

**Concepts:** Arithmetic, coordinate systems, proportional
scaling, loops and graphical programming.

### Advanced Exercises

The following exercises involve modifying a working
copy of the application.

Readers should be comfortable editing Python source
code and using basic Terminal commands.

#### Preparing an Isolated Working Copy

Create a new directory for experimentation and copy
the Python source file into it.

Do not modify the installed application or your
original source file.

Before running the experimental copy, locate the
application constants and configuration paths near
the beginning of the Python source.

Replace the corresponding definitions with the following:

```python
GAMMASTEP_EXECUTABLE = "/usr/bin/true"

TEST_DIR = Path(__file__).resolve().parent / "test-config"

CONFIG_DIR = TEST_DIR / "gammastep-control"
SETTINGS_FILE = CONFIG_DIR / "settings.json"

AUTOSTART_DIR = TEST_DIR / "autostart"
AUTOSTART_FILE = AUTOSTART_DIR / "gammastep-control.desktop"
```

These changes redirect preference files and startup
entries into the experimental directory.

The `/usr/bin/true` executable returns a successful
exit status without adjusting the display.

This allows readers to experiment with the graphical
interface and preference management without changing
their actual display settings.

Check the modified source for syntax errors before
launching it.

```bash
python3 -m py_compile gammastep_control.py
```

After confirming that the experimental configuration
paths are correct, launch the working copy from its
directory.

```bash
python3 gammastep_control.py
```

Remember that a successful simulated command does not
demonstrate that an actual display adjustment occurred.

#### Exercise 7 - Customize the Checkbox

Using your isolated working copy, locate the
`create_checkbox_image()` function.

Find the following instruction:

```python
color = "#167326"
```

This hexadecimal color value determines the green
color of the checkmark.

Experiment with some alternative colors.

| Color | Hexadecimal Value |
| --- | --- |
| Blue | `#0055CC` |
| Red | `#CC0000` |
| Purple | `#800080` |
| Black | `#000000` |

Save your changes and restart the experimental
application after each modification.

Next, locate the instruction that determines the
checkbox dimensions.

```python
size = round(16 * scale)
```

Change 16 to 20 and examine the results using all
three interface sizes.

Does the checkmark maintain its proportions?

**Concepts:** Hexadecimal colors, image generation,
arithmetic and graphical scaling.

#### Exercise 8 - Experiment with Debouncing

Locate the `schedule_update()` function and find
the following instruction:

```python
pending_update = root.after(150, apply_settings)
```

Experiment with delays of 50, 500 and 1000 milliseconds.

To observe when an adjustment occurs, temporarily
add the following instruction inside `apply_settings()`,
immediately after its global declaration.

```python
    print("Display adjustment requested")
```

Run the experimental application from Terminal and
move the temperature slider continuously.

Observe the immediate changes to the temperature label
and the timing of the messages printed in Terminal.

How does increasing the delay affect the number of
adjustments requested during slider movement?

Which delay provides the best balance between
responsiveness and unnecessary processing?

**Concepts:** Timers, callbacks, debugging, event-driven
programming and performance considerations.

#### Exercise 9 - Simulate an Application Failure

Using your isolated working copy, locate the following
configuration instruction:

```python
GAMMASTEP_EXECUTABLE = "/usr/bin/true"
```

Run the experimental application and confirm that
adjustments report successful completion.

Close the application and change the instruction to:

```python
GAMMASTEP_EXECUTABLE = "/usr/bin/false"
```

The Linux `false` utility returns an unsuccessful
exit status without changing the display.

Restart the experimental application and observe
how it responds.

- Does a warning dialog appear?
- What do the status messages report?
- Are unsuccessful display settings saved?
- Does the application remain usable?

Close the application and restore `/usr/bin/true`
before continuing.

Can you identify the functions responsible for
detecting and reporting the failure?

**Concepts:** Exit status, exception handling,
failure simulation and recovery.

#### Exercise 10 - Create Your Own Display Preset

This final exercise challenges you to introduce a new
feature into your experimental copy of the application.

Create a fourth preset called **Reading** that selects
a temperature of 3800K while preserving the currently
selected brightness.

Suggested approach:

1. Locate the existing Evening and Night buttons.
2. Examine how they call the `select_preset()` function.
3. Create a similar button for the Reading preset.
4. Choose an appropriate position in the interface.
5. Include the new button in the interface resizing logic.
6. Check the modified source for syntax errors.
7. Launch the experimental application and test your work.

Verify that the new preset:

- Selects 3800K.
- Preserves the selected brightness.
- Displays correctly at all three interface sizes.
- Saves the requested preferences in the test directory.
- Leaves the original application unchanged.

Remember that the simulated executable does not actually
change your display.

Once your new preset works, consider what other features
you might find useful and how you would implement them.

**Concepts:** Independent development, code reuse,
graphical interface design, callbacks and functional testing.

## Community Development and Contributions

Members of the Linux community are encouraged to
study, modify, improve, and share Gammastep Control
in accordance with its open-source license.

Feedback, suggestions, and reports of problems
are welcome.

Developers are encouraged to create their own forks
and continue development independently.

There is no commitment to reviewing contributions,
providing technical support, or releasing updates.

See the [LICENSE](LICENSE) file for the applicable
licensing terms.
