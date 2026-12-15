# Password Strength Checker

A simple **Cyber Security learning project** built with Python and Tkinter. It checks a password against basic security rules, displays a strength rating, and provides suggestions to improve it.

## Features

- **Password strength rating:** WEAK, MEDIUM, or STRONG.
- **Five security checks:**
  - At least 8 characters
  - At least one uppercase letter (A–Z)
  - At least one lowercase letter (a–z)
  - At least one number (0–9)
  - At least one special symbol
- **Common-password detection:** warns against a small built-in list of common passwords.
- **Improvement suggestions:** explains which password requirements are missing.
- **Show/Hide password:** toggle password visibility while typing.
- **Progress bar:** displays the number of checks passed.
- **Clear button:** resets the checker.
- **Local processing:** the password is checked within the application and is not saved by the program.

## Requirements

- Python 3
- Tkinter (usually included with standard Python installations)

No third-party Python packages are required.

## How to Run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

   ```bash
   python password_checker.py
   ```

   On some systems, use:

   ```bash
   python3 password_checker.py
   ```

4. Enter a password and click **Check Strength**.
5. Review the strength rating, security checks, and suggestions.

## How Strength Is Calculated

The checker awards one point for each of the five security checks:

| Check | Point |
|---|---:|
| At least 8 characters | 1 |
| Uppercase letter | 1 |
| Lowercase letter | 1 |
| Number | 1 |
| Special symbol | 1 |
| **Maximum score** | **5** |

The application assigns a rating using these rules:

- **WEAK:** fewer than 8 characters, a password found in the built-in common-password list, or a score of 2 or less.
- **MEDIUM:** a score of 3 or 4, provided the password does not meet the WEAK conditions.
- **STRONG:** a score of 5, provided the password does not meet the WEAK conditions.

The application also displays suggestions for missing requirements.

## Project Structure

```text
.
├── password_checker.py
└── README.md
```

## Privacy and Security Note

The application processes the entered password locally and does not save it. The strength rating is a basic educational heuristic, not a guarantee that a password is secure. The common-password check uses only a small built-in list and does not check leaked-password databases.

For better account security, use a long, unique password or passphrase for every account, and consider using a trusted password manager.

## Technologies Used

- Python 3
- Tkinter
- Python standard-library modules: `string` and `re`

## Purpose

This project demonstrates basic password-security checks, conditional logic, functions, and GUI development using Python Tkinter. It is intended for learning and demonstration purposes.
