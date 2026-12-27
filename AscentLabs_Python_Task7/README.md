# CRYPTGUARD — Password Strength Checker & Generator

**Ascent Labs · Python Task 7**

CRYPTGUARD is a responsive cybersecurity-themed web application built with Python and Flask. It checks a password against basic strength criteria and generates random passwords using Python's cryptographically secure `secrets` module.

> **Privacy note:** This project does not save passwords. Avoid entering a password you currently use for an important account. The strength score is an educational heuristic, not a guarantee that a password is safe from attack.

## Features

### Password strength checker
- Analyses length, uppercase letters, lowercase letters, numbers and special symbols.
- Returns a numerical score out of 100.
- Assigns one of five ratings: Very Weak, Weak, Moderate, Strong or Very Strong.
- Displays a checklist and improvement suggestion.

### Secure password generator
- Uses Python's `secrets` module instead of `random`.
- Lets users select password length (8–64 in the website; backend accepts 4–128).
- Supports uppercase, lowercase, numbers and symbols.
- Can exclude confusing characters such as `0`, `O`, `1`, `l`, `I` and `|`.
- Ensures each selected character category is represented.
- Includes copy and regenerate controls.

### Interface
- Dark navy, electric-blue and violet cybersecurity design.
- Responsive layout for desktop and mobile.
- Dark/light theme toggle.
- Original local SVG shield illustration.
- Flask API connects the frontend to Python logic.

## Technology used

- Python 3
- Flask
- HTML5
- CSS3
- JavaScript
- Python `secrets` module

## Project structure

```text
AscentLabs_Python_Task7/
├── backend/
│   ├── __init__.py
│   ├── app.py
│   ├── password_utils.py
│   └── routes.py
├── frontend/
│   ├── templates/
│   │   └── index.html
│   └── static/
│       ├── css/style.css
│       ├── js/script.js
│       └── images/shield.svg
├── tests/
│   └── test_password_utils.py
├── cli.py
├── sample_run.py
├── sample_run.txt
├── requirements.txt
├── setup.bat
├── run_app.bat
├── run_sample.bat
├── .gitignore
└── README.md
```

## Setup on Windows

1. Install Python 3.10 or newer.
2. Extract this project ZIP.
3. Open the extracted folder in VS Code.
4. Double-click `setup.bat`, or run these commands in the terminal:

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Run the website

```bash
python -m backend.app
```

Open **http://127.0.0.1:5000** in your browser.

Alternatively, double-click `run_app.bat` after setup.

## Run the terminal application

```bash
python cli.py
```

The terminal version offers a menu to check password strength, generate a password, or exit.

## Create the terminal sample screenshot

The project includes a repeatable demo specifically for the Ascent Labs README requirement.

1. Open the project folder in VS Code.
2. Open Terminal → New Terminal.
3. Activate the virtual environment if you created one:

```bash
venv\Scripts\activate
```

4. Run:

```bash
python sample_run.py
```

5. Maximise the terminal, make sure the complete output is visible, and take a screenshot.
6. Save the screenshot as `screenshots/terminal-sample.png` and add it to this README if desired.

`sample_run.py` uses a fictional example password for analysis and generates a fresh random demo password each time. Do not use the generated demo password for a real account.

A saved text transcript is also included in `sample_run.txt`. The demo output is illustrative and may differ in the generated password.

## Run tests

Install pytest if needed:

```bash
pip install pytest
pytest -q
```
## 📸 Project Screenshots

### 1. Terminal Sample Run – Part 1
![Terminal Sample Run 1](screenshots/sample-run%201.jpg)

### 2. Terminal Sample Run – Part 2
![Terminal Sample Run 2](screenshots/sample-run%202.jpg)

### 3. Website Preview
![CRYPTGUARD Website](screenshots/website.jpg)


## Strength score logic

The score is calculated from length and character variety. Length contributes up to 30 points; uppercase contributes 15, lowercase 15, numbers 20 and symbols 20. The total is capped at 100. The score is a simple learning-oriented heuristic and does not test against breached-password lists or estimate real-world cracking time.

## Security considerations

- Password generation uses Python's `secrets` module.
- The application does not write passwords to files or a database.
- Flask responses use `Cache-Control: no-store`.
- Use HTTPS and a production WSGI server before deploying publicly.
- Do not enable debug mode in production.
- Use a trusted password manager for unique passwords.

## Future improvements

- Add a password blocklist check without storing submitted passwords.
- Add more detailed passphrase guidance.
- Add accessibility and automated browser tests.
- Add deployment-specific configuration and secure secret management.

---

**CRYPTGUARD — Check. Generate. Protect.**
