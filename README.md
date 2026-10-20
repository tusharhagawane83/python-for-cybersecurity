# Python for Cybersecurity: Multi-Port Analyzer

A beginner-friendly Python project that accepts comma-separated port numbers, validates their range, and maps common port numbers to service names.

## Features

- Accepts multiple comma-separated port numbers.
- Removes unnecessary whitespace from input.
- Validates port numbers against the range `1–65535`.
- Identifies common service names for ports such as SSH, DNS, HTTP, HTTPS, and FTP.
- Handles non-numeric input without stopping the processing of remaining items.
- Uses Python functions, dictionaries, loops, and exception handling.

## Requirements

- Python 3
- No third-party libraries required

## How to Run

1. Clone or download this repository.
2. Open a terminal in the project directory.
3. Run:

   ```bash
   python multi-port-analyzer.py
   ```

   If your system uses `python3` instead, run:

   ```bash
   python3 multi-port-analyzer.py
   ```

4. Enter port numbers separated by commas when prompted.

## Example

Input:

```text
22, 80, abc, 443, 70000, 65535
```

Output:

```text
Port: 22 → SSH
Port: 80 → HTTP
Invalid input: abc
Port: 443 → HTTPS
Port: 70000 → INVALID PORT
Port: 65535 → UNKNOWN
```

## Concepts Practiced

- Variables and data types
- Strings and `.split()`
- Lists and `for` loops
- Functions and return values
- Dictionaries and `.get()`
- Conditional statements
- Integer conversion and `ValueError` handling
- Input validation

## Safety and Limitations

This program only analyzes port numbers supplied by the user. It does not connect to computers, scan networks, test whether ports are open, or verify which services are running.

Service names are based on a small, predefined lookup table. An `UNKNOWN` result means the port is not included in that table; it does not mean the port is unused or unsafe.

This project is intended for learning Python programming and basic networking concepts. Any future network-testing features should be used only on systems you own or have explicit permission to test.

## Future Improvements

- Add automated unit tests.
- Allow users to add custom service mappings.
- Improve input validation and error messages.
- Add a feature to export results to a text or CSV file.
- Build a separate, authorized network-observation project.

## Author

Created as part of my Python for Cybersecurity learning journey.
