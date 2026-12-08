# Gammastep Control — Development Guide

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

The application stores only its display and interface
preferences in a local configuration file.

### Command Execution

Gammastep Control invokes the Gammastep executable
using an explicitly defined executable path and
structured command-line arguments.

Commands are executed without invoking a shell.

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

On compatible Debian-based Linux distributions,
install the required dependencies:

```bash
sudo apt install python3 python3-tk gammastep
```

Open a terminal in the directory containing the Python
source file and run:

```bash
python3 gammastep_control.py
```

Installing the Gammastep Control Debian package is
not necessary when running directly from source.

### Modification and Development

Users and developers are encouraged to study, modify,
and improve the application in accordance with the
project's open-source license.

The source code and Debian packaging files are provided
to support independent development and package creation.

### Building and Testing

For complete automated and manual Debian package
building instructions, see the
[Debian Package Building Guide](BUILDING.md).

For documented application, installation, and
package verification results, see
[Testing Results](TESTING.md).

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
