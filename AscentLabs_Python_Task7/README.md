# 🔐 CRYPTGUARD – Password Strength Checker & Generator

A Python-based Password Strength Checker and Secure Password Generator built as part of **Task 7 of my Python Programming Internship at Ascent Labs**.

CRYPTGUARD helps users understand how strong their passwords are and generate secure random passwords according to their preferred requirements. It features a modern, dark-themed cybersecurity dashboard built using Python, Flask, HTML and CSS.

---

## ✨ Features

### 🔒 1. Password Strength Checker
- Check the strength of a user-entered password.
- Analyse password length and character variety.
- Check for uppercase letters, lowercase letters, numbers and special symbols.
- Display a numerical password strength score out of 100.
- Show a strength rating and a checklist of password requirements.
- Provide suggestions to improve password strength.

### 🔑 2. Secure Password Generator
- Generate random passwords using Python's secure `secrets` module.
- Choose the desired password length.
- Select character types:
  - Uppercase letters (A–Z)
  - Lowercase letters (a–z)
  - Numbers (0–9)
  - Special symbols
- Exclude confusing characters such as 0, O, 1, l and I.
- Copy the generated password easily.

### 💻 3. Additional Features
- Interactive web dashboard with a modern cybersecurity-inspired design.
- Command-line interface (CLI) for terminal-based usage.
- Numerical password strength scoring.
- Customisable password generation.
- Input validation and password generation checks.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming and application logic |
| Flask | Backend and web application |
| HTML5 | Website structure |
| CSS3 | Styling and dashboard design |
| JavaScript | Frontend interactions |
| Secrets Module | Secure random password generation |
| Pytest | Application testing |

---

## 📁 Project Structure

```text
AscentLabs_Python_Task7/
│
├── backend/
│   └── Python backend files
│
├── frontend/
│   └── HTML, CSS and JavaScript files
│
├── screenshots/
│   ├── sample-run 1.jpg
│   ├── sample-run 2.jpg
│   └── website.png
│
├── tests/
│   └── Test files
│
├── cli.py
├── sample_run.py
├── sample_run.txt
├── requirements.txt
├── run_app.bat
├── run_sample.bat
├── README.md
└── .gitignore
```

---

## 🚀 How to Run the Project

### Prerequisites
- Python 3.9 or newer
- VS Code (recommended)
- Git (optional)

### Step 1: Clone the Repository

```bash
git clone https://github.com/ghoshsimran8-arch/AscentLabs_Python_Task7.git
```

### Step 2: Open the Project Folder

```bash
cd AscentLabs_Python_Task7
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows Command Prompt:

```cmd
venv\Scripts\activate
```

For Windows PowerShell, if script execution is restricted, you can use the virtual environment's Python executable directly in the following steps.

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

If you haven't activated the virtual environment, use:

```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Step 6: Run the Web Application

```bash
python -m backend.app
```

Alternatively, on Windows, you can run:

```text
run_app.bat
```

### Step 7: Open the Website

Visit the following address in your browser:

```text
http://127.0.0.1:5000
```

---

## 🖥️ Running the Terminal Version

To run the command-line application:

```bash
python cli.py
```

To view the complete sample interaction:

```bash
python sample_run.py
```

The sample run demonstrates password strength checking, numerical scoring, custom password generation and the option to exit the application.

---

## 📸 Project Screenshots

### 1. Terminal Sample Run – Part 1

Shows password strength analysis, the numerical score, rating and password requirement checklist.

![Terminal Sample Run Part 1](screenshots/sample-run%201.jpg)

### 2. Terminal Sample Run – Part 2

Shows the custom password generation process, selected character options and the generated password.

![Terminal Sample Run Part 2](screenshots/sample-run%202.jpg)

### 3. CRYPTGUARD Website Dashboard

A preview of the CRYPTGUARD web application, featuring the password strength checker and secure password generator.

![CRYPTGUARD Website Dashboard](screenshots/website.png)

---

## 📚 What I Learned

Working on this project helped me bring together several Python concepts I had learned throughout my internship.

Some of the key things I practised were:

- Working with strings and character manipulation.
- Using conditional statements, loops and functions.
- Understanding random password generation and Python's `secrets` module.
- Implementing password strength scoring logic.
- Building a web application using Flask.
- Connecting frontend components with backend functionality.
- Organising code into separate modules.
- Testing and debugging the application.

I also explored how small security-focused features can make an application more practical and useful.

---

## 🌟 Task 7 – Level-Up Features

As part of the additional requirements, I implemented:

- A numerical password strength score out of 100.
- An option to exclude confusing characters during password generation.

These features make the password generator more flexible and the strength checker more informative.

---

## 👩‍💻 Internship Project

**Internship:** Python Programming Internship  
**Organisation:** Ascent Labs  
**Task:** Task 7 – Password Strength Checker & Generator  
**Project Name:** CRYPTGUARD

🔗 **GitHub Repository:**  
https://github.com/ghoshsimran8-arch/AscentLabs_Python_Task7

---

*Built with Python, Flask and a focus on better password habits. 🔐*
