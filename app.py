from flask import Flask, render_template, request
import subprocess
import os
import tempfile
import shutil

app = Flask(__name__)
PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))

# MSYS2 defaults. If installed elsewhere, set BISON_EXE and GCC_EXE environment vars.
MSYS2_ROOT = os.environ.get("MSYS2_ROOT", r"C:\msys64")
BISON_CANDIDATES = [
    os.environ.get("BISON_EXE", ""),
    os.path.join(MSYS2_ROOT, "usr", "bin", "bison.exe"),
    shutil.which("bison") or "",
]
GCC_CANDIDATES = [
    os.environ.get("GCC_EXE", ""),
    os.path.join(MSYS2_ROOT, "ucrt64", "bin", "gcc.exe"),
    shutil.which("gcc") or "",
]
DOT_CANDIDATES = [
    os.environ.get("DOT_EXE", ""),
    os.path.join(MSYS2_ROOT, "ucrt64", "bin", "dot.exe"),
    shutil.which("dot") or "",
]


def find_executable(candidates, command_name):
    for candidate in candidates:
        if candidate and (os.path.isfile(candidate) or shutil.which(candidate)):
            return candidate
    return shutil.which(command_name)


def command_env():
    env = os.environ.copy()
    paths = [
        os.path.join(MSYS2_ROOT, "usr", "bin"),
        os.path.join(MSYS2_ROOT, "ucrt64", "bin"),
    ]
    env["PATH"] = os.pathsep.join(paths + [env.get("PATH", "")])
    return env


def run_cmd(cmd, cwd=PROJECT_DIR, timeout=15):
    try:
        result = subprocess.run(
            cmd, cwd=cwd, env=command_env(), text=True,
            capture_output=True, timeout=timeout
        )
        return result.returncode, result.stdout, result.stderr
    except FileNotFoundError:
        return 127, "", f"Command not found: {cmd[0]}. Check MSYS2 installation or PATH."
    except subprocess.TimeoutExpired:
        return 124, "", "Command timed out."


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")



@app.route("/analyze", methods=["POST"])
def analyze():
    expression = request.form.get("expression", "").strip()
    if not expression:
        return render_template("index.html", error="Please enter an expression.")

    allowed = set("0123456789+-*/() .\\t")
    if any(ch not in allowed for ch in expression):
        return render_template("index.html", error="Only numbers, + - * / and parentheses are allowed.")

    bison = find_executable(BISON_CANDIDATES, "bison")
    gcc = find_executable(GCC_CANDIDATES, "gcc")
    dot_exe = find_executable(DOT_CANDIDATES, "dot")
    if not bison:
        return render_template("index.html", error=(
            "Bison executable not found. Expected C:\\msys64\\usr\\bin\\bison.exe. "
            "Install it with pacman -S bison in MSYS2."
        ))
    if not gcc:
        return render_template("index.html", error=(
            "GCC executable not found. Expected C:\\msys64\\ucrt64\\bin\\gcc.exe. "
            "Install it in MSYS2 UCRT64."
        ))

    # Generate Bison's C parser, state report and DOT automaton.
    rc, bison_out, bison_err = run_cmd(
        [bison, "--report=all", "--graph=parser.gv", "-o", "parser.c", "parser.y"]
    )
    report_path = os.path.join(PROJECT_DIR, "parser.output")
    dot_path = os.path.join(PROJECT_DIR, "parser.gv")
    report = open(report_path, encoding="utf-8", errors="replace").read() if os.path.isfile(report_path) else ""
    dot = open(dot_path, encoding="utf-8", errors="replace").read() if os.path.isfile(dot_path) else ""

    if rc != 0:
        return render_template("index.html", expression=expression,
                             parse_result="Bison generation failed", report=report,
                             dot=dot, bison_error=bison_err or bison_out)

    compile_rc, compile_out, compile_err = run_cmd([gcc, "parser.c", "-o", "parser.exe"])
    if compile_rc != 0:
        return render_template("index.html", expression=expression,
                             parse_result="Compilation failed", report=report,
                             dot=dot, bison_error=bison_err,
                             compile_error=compile_err or compile_out)

    # Feed the expression into the generated parser. Bison debug trace is written to stderr.
    try:
        p = subprocess.run(
            ["parser.exe"], cwd=PROJECT_DIR, env=command_env(),
            input=expression + "\n", text=True, capture_output=True, timeout=5
        )
        accepted = p.returncode == 0 and "Valid expression" in p.stdout
        parse_result = "Accepted" if accepted else "Rejected"
        trace = p.stderr + p.stdout
        if not trace.strip():
            trace = "No parser trace was emitted. Parser output: " + p.stdout
    except subprocess.TimeoutExpired:
        parse_result, trace = "Parser timed out", "The generated parser did not finish within 5 seconds."
    except FileNotFoundError as exc:
        parse_result, trace = "Parser execution error", str(exc)

    svg = ""
    if dot_exe and os.path.isfile(dot_path):
        graph_rc, graph_out, graph_err = run_cmd([dot_exe, "-Tsvg", "parser.gv", "-o", "parser.svg"])
        svg_path = os.path.join(PROJECT_DIR, "parser.svg")
        if graph_rc == 0 and os.path.isfile(svg_path):
            svg = open(svg_path, encoding="utf-8", errors="replace").read()

    return render_template(
        "index.html", expression=expression, report=report, dot=dot,
        svg=svg, parse_result=parse_result, trace=trace,
        bison_error=bison_err, compile_error=""
    )


if __name__ == "__main__":
    app.run(debug=True)
