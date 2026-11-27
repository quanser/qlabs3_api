"""Build and serve a live preview of the docs.

Usage (from anywhere):
    python docs/preview.py

Creates a .venv at the repo root if needed, installs docs/requirements.txt
plus sphinx-autobuild when they are missing or requirements.txt has changed,
then serves the docs at http://127.0.0.1:8000 and rebuilds on every save.
Press Ctrl+C to stop.
"""

import hashlib
import subprocess
import sys
import venv
from pathlib import Path

DOCS_DIR = Path(__file__).resolve().parent
REPO_ROOT = DOCS_DIR.parent
VENV_DIR = REPO_ROOT / ".venv"
SOURCE_DIR = DOCS_DIR / "source"
BUILD_DIR = DOCS_DIR / "build" / "html"
REQUIREMENTS = DOCS_DIR / "requirements.txt"
STAMP = VENV_DIR / ".docs-requirements.sha256"
PORT = 8000

if sys.platform == "win32":
    VENV_PYTHON = VENV_DIR / "Scripts" / "python.exe"
else:
    VENV_PYTHON = VENV_DIR / "bin" / "python"


def run(*args):
    subprocess.run([str(a) for a in args], check=True)


def ensure_venv():
    if not VENV_PYTHON.exists():
        print(f"Creating virtual environment in {VENV_DIR}")
        venv.create(VENV_DIR, with_pip=True)
    # Keep the venv out of git, as `python -m venv` does.
    gitignore = VENV_DIR / ".gitignore"
    if not gitignore.exists():
        gitignore.write_text("*\n")


def ensure_packages():
    wanted = hashlib.sha256(REQUIREMENTS.read_bytes()).hexdigest()
    if STAMP.exists() and STAMP.read_text().strip() == wanted:
        return
    print("Installing docs packages")
    run(VENV_PYTHON, "-m", "pip", "install", "--upgrade", "pip")
    run(VENV_PYTHON, "-m", "pip", "install", "-r", REQUIREMENTS, "sphinx-autobuild")
    STAMP.write_text(wanted)


def serve():
    print(f"Serving docs at http://127.0.0.1:{PORT} (Ctrl+C to stop)")
    try:
        run(VENV_PYTHON, "-m", "sphinx_autobuild", SOURCE_DIR, BUILD_DIR,
            "--port", PORT, "--open-browser")
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    ensure_venv()
    ensure_packages()
    serve()
