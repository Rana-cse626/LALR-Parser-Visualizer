# LALR Parser Visualizer

<p align="center">

**An interactive web-based tool for visualizing LALR parser generation and parsing behavior using GNU Bison.**

</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/Flask-Web%20Framework-black?logo=flask" alt="Flask">
  <img src="https://img.shields.io/badge/GNU-Bison-orange" alt="GNU Bison">
  <img src="https://img.shields.io/badge/Compiler%20Design-Educational-green" alt="Compiler Design">
</p>

---

## Overview

**LALR Parser Visualizer** is a Compiler Design educational project that demonstrates how a parser is generated and how arithmetic expressions are processed using the **LALR (Look-Ahead LR) parsing technique**.

The application uses **GNU Bison**, a YACC-compatible parser generator, to generate a parser from a predefined arithmetic grammar. Users can enter expressions and explore parser states, parsing traces, generated reports, and automaton graphs through a web-based interface.

The project aims to make parser generation and parsing behavior easier to understand through practical visualization.

## Features

- **Expression Parsing** — Test arithmetic expressions containing integers and arithmetic operators.
- **LALR Parser Generation** — Generate a parser using GNU Bison.
- **Parser State Reports** — Explore generated parser states through Bison's report output.
- **Automaton Visualization** — Generate parser automaton graphs using DOT format.
- **SVG Graph Rendering** — Render automaton graphs using Graphviz.
- **Parsing Trace** — View parser execution and debugging information.
- **Syntax Validation** — Identify valid and invalid arithmetic expressions.
- **Accept/Reject Result** — Display whether an input expression is successfully parsed.
- **Tool Integration** — Integrate Python, Flask, Bison, GCC and Graphviz.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend logic and application orchestration |
| Flask | Web server and routing |
| GNU Bison | LALR parser generation |
| GCC | Compilation of generated C parser |
| Graphviz | Automaton graph rendering |
| HTML | Web interface structure |
| CSS | UI styling |
| JavaScript | Frontend interaction |

## Project Structure

```text
LALR-Parser-Visualizer/
│
├── app.py                  # Flask application
├── parser.y                # Bison grammar and parser definition
├── requirements.txt         # Python dependencies
├── README.md               # Project documentation
│
├── templates/
│   └── index.html          # Web interface
│
└── static/
    ├── style.css          # Frontend styles
    └── script.js          # Frontend JavaScript
```

### Generated Files

During parser generation and analysis, the application may generate the following files:

| File | Description |
|---|---|
| `parser.c` | Generated C parser source code |
| `parser.exe` | Compiled parser executable on Windows |
| `parser.output` | Bison parser state report |
| `parser.gv` | Automaton graph in DOT format |
| `parser.svg` | SVG visualization of the automaton, if Graphviz is available |

---

## System Requirements

The project is designed for Windows.

| Requirement | Description |
|---|---|
| Operating System | Windows 10 / Windows 11 |
| Python | Python 3.10 or later |
| Code Editor | Visual Studio Code (recommended) |
| MSYS2 | GCC and Bison environment |
| GNU Bison | Parser generator |
| GCC | C compiler |
| Graphviz | Optional — automaton SVG rendering |

---

## Installation and Setup

### 1. Install Python

Download Python from the official website:

[Download Python](https://www.python.org/downloads/windows/)

During installation:

- Enable **Add Python to PATH**
- Ensure **pip** is installed

Verify the installation using PowerShell:

```powershell
py -0p
py -3.10 --version
```

### 2. Install MSYS2

Download and install MSYS2:

[Download MSYS2](https://www.msys2.org/)

Open the **MSYS2 UCRT64 terminal** and update the system:

```bash
pacman -Syu
```

If the terminal asks you to close it, reopen MSYS2 and complete the update.

### 3. Install Bison and GCC

Run the following command inside the MSYS2 UCRT64 terminal:

```bash
pacman -S bison mingw-w64-ucrt-x86_64-gcc
```

Verify both installations:

```bash
bison --version
gcc --version
```

Typical executable locations:

```text
C:\msys64\usr\bin\bison.exe
C:\msys64\ucrt64\bin\gcc.exe
```

### 4. Install Graphviz (Optional)

Graphviz is required only if you want to render the generated DOT automaton graph as SVG.

Download it from:

[Download Graphviz](https://graphviz.org/download/)

Alternatively, if the MSYS2 package is available:

```bash
pacman -S mingw-w64-ucrt-x86_64-graphviz
```

Verify installation:

```bash
dot -V
```

---

## Running the Project

### Step 1: Open the Project

Open the project folder in Visual Studio Code.

Open a terminal in the project root directory:

```text
E:\LALR-Parser-Visualizer
```

### Step 2: Create a Virtual Environment

Use the Windows Python launcher to avoid selecting MSYS2 Python accidentally:

```powershell
py -3.10 -m venv .venv
```

### Step 3: Activate the Virtual Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate the environment again:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

Upgrade pip:

```powershell
python -m pip install --upgrade pip
```

Install the project dependencies:

```powershell
python -m pip install -r requirements.txt
```

### Step 5: Start the Application

Run:

```powershell
python app.py
```

Open the application in your browser:

**http://127.0.0.1:5000**

To stop the application, press:

```text
Ctrl + C
```

---

## How It Works

The application follows this workflow:

1. The user enters an arithmetic expression through the web interface.
2. Flask receives the input and validates the permitted expression characters.
3. GNU Bison generates a parser from the predefined grammar.
4. Bison generates parser source code, state reports, and an automaton graph.
5. GCC compiles the generated C parser.
6. The generated parser processes the submitted expression.
7. The application displays the parsing result, execution trace, state report, and automaton visualization.

```mermaid
flowchart TD
    A[User enters expression] --> B[Flask Web Application]
    B --> C[Input Validation]
    C --> D[GNU Bison]
    D --> E[Generate Parser and States]
    E --> F[GCC Compilation]
    F --> G[Execute Parser]
    G --> H[Parsing Result]
    E --> I[DOT Automaton Graph]
    I --> J[Graphviz SVG Rendering]
    H --> K[Display Results]
    J --> K
```

---

## Supported Expressions

The current grammar supports:

| Feature | Supported |
|---|---|
| Integer numbers | Yes |
| Addition (`+`) | Yes |
| Subtraction (`-`) | Yes |
| Multiplication (`*`) | Yes |
| Division (`/`) | Yes |
| Parentheses (`( )`) | Yes |
| Unary minus | Yes |
| Spaces and tabs | Yes |

The grammar uses operator precedence and associativity rules to handle arithmetic expressions correctly, including higher precedence for multiplication and division over addition and subtraction.

---

## Test Cases

The following expressions can be used to test the parser.

| Expression | Expected Result |
|---|---|
| `2+3*4` | Accepted |
| `2+(3*4)` | Accepted |
| `(5+2)/3` | Accepted |
| `10-4` | Accepted |
| `-5+2` | Accepted |
| `2+*3` | Rejected |
| `(5+3` | Rejected |
| `4/` | Rejected |

---

## Custom Tool Paths

The application attempts to locate Bison, GCC, and Graphviz using standard paths and the system PATH.

If MSYS2 is installed in a different directory, configure the executable paths before starting the application.

Example PowerShell configuration:

```powershell
$env:MSYS2_ROOT = "D:\Tools\msys64"
$env:BISON_EXE = "D:\Tools\msys64\usr\bin\bison.exe"
$env:GCC_EXE = "D:\Tools\msys64\ucrt64\bin\gcc.exe"
$env:DOT_EXE = "D:\Tools\msys64\ucrt64\bin\dot.exe"

python app.py
```

Default paths used by the application:

```text
C:\msys64\usr\bin\bison.exe
C:\msys64\ucrt64\bin\gcc.exe
C:\msys64\ucrt64\bin\dot.exe
```

---

## Troubleshooting

### Bison executable not found

Verify Bison inside MSYS2:

```bash
bison --version
```

Or directly from Windows CMD:

```cmd
C:\msys64\usr\bin\bison.exe --version
```

If Bison is installed elsewhere, configure `BISON_EXE` or `MSYS2_ROOT`.

### GCC executable not found

Verify GCC:

```bash
gcc --version
```

Default executable location:

```text
C:\msys64\ucrt64\bin\gcc.exe
```

If required, configure `GCC_EXE`.

### Python selects MSYS2 Python

Use the Windows Python launcher to create the virtual environment:

```powershell
py -3.10 -m venv .venv
```

Activate the environment and use the environment's Python and pip.

### Virtual environment activation fails

Verify that the following file exists:

```text
.venv\Scripts\Activate.ps1
```

If virtual environment creation failed, remove the incomplete `.venv` folder and recreate it:

```powershell
py -3.10 -m venv .venv
```

### Automaton graph is not displayed

Graphviz is optional.

Install Graphviz and verify that `dot` is available. If it is installed in a custom directory, configure `DOT_EXE`.

The parser report and DOT graph output can still be useful for analysis even when SVG rendering is unavailable.

---

## GitHub Setup

### Create a Repository

1. Sign in to GitHub.
2. Click **New repository**.
3. Enter the repository name:

   `LALR-Parser-Visualizer`

4. Choose Public or Private.
5. For an existing local project, create the repository without initializing an additional README or `.gitignore`.
6. Click **Create repository** and copy the repository URL.

### Initialize Git

Run these commands from the project root:

```bash
git init
git add .
git commit -m "Initial commit: LALR Parser Visualizer"
git branch -M main
```

Connect your GitHub repository:

```bash
git remote add origin https://github.com/YOUR-USERNAME/LALR-Parser-Visualizer.git
```

Push the project:

```bash
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username.

### Push Future Updates

After modifying project files:

```bash
git add .
git commit -m "Update parser visualizer"
git push
```

---

## Future Improvements

- Support user-defined grammars
- Generate and display ACTION and GOTO parsing tables
- Interactive parser-state selection
- Animated parsing stack visualization
- Step-by-step Shift, Reduce, Accept, and Error operations
- Interactive state-transition exploration
- Export parser reports and automaton graphs
- Improved cross-platform executable detection

---

## Project Status

**Status: Educational Prototype**

The current version demonstrates LALR parser generation for a predefined arithmetic grammar using GNU Bison. It provides parser execution, generated state reports, DOT automaton output, and optional SVG graph rendering.

Advanced interactive parsing-table and animated parsing-stack features are planned for future development.

---

## License

This project is intended for educational and academic purposes.

A license can be added when the project is published publicly. Consider choosing an appropriate open-source license before allowing reuse and redistribution.

---

<p align="center">

**Built for learning Compiler Design and LALR Parsing**

</p>
