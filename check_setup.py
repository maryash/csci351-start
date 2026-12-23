"""Is this laptop ready for CSCI 351?   uv run check_setup.py

It looks, and changes nothing except setup_report.txt.
"""
import importlib.metadata
import json
import os
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def ask(*command: str, wait: int = 60) -> str | None:
    """Run a command and return what it prints, or None if it is missing or fails."""
    program = shutil.which(command[0])
    if not program:
        return None
    try:
        done = subprocess.run([program, *command[1:]], capture_output=True, text=True, timeout=wait, cwd=HERE, encoding="utf-8", errors="replace")
    except (OSError, subprocess.TimeoutExpired):
        return None
    return (done.stdout.strip() or done.stderr.strip()) if done.returncode == 0 else None


def numbers(text: str | None) -> tuple[int, ...]:
    found = re.search(r"\d+(?:\.\d+)+", text or "")
    return tuple(int(n) for n in found[0].split(".")) if found else ()


def python():
    now = platform.python_version()
    return sys.version_info >= (3, 12), f"Python {now}", "Step 8 of the guide: start me with uv run check_setup.py"


def packages():
    missing = []
    for name in ("pytest", "flask", "waitress"):
        try:
            importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            missing.append(name)
    return not missing, "pytest, Flask and waitress", "Step 8: start me with uv run check_setup.py, inside your home"


def git():
    name, email = ask("git", "config", "user.name"), ask("git", "config", "user.email")
    return bool(name and email), "Git knows who you are", "Step 3: Git is missing, or has no name and email yet"


def home():
    found = re.search(r"github\.com[:/]([^/\s]+)/([^/\s]+?)(?:\.git)?$", ask("git", "remote", "get-url", "origin") or "")
    if not found:
        return False, "This folder is your home on GitHub", "Step 6: this folder was not cloned from your own GitHub page"
    if found[2] == "csci351-start":
        return False, "This folder is your home on GitHub", "Step 6: this is the model. Make your own from it, then clone yours"
    answer = ask("curl", "-s", "-o", os.devnull, "-w", "%{http_code}", f"https://api.github.com/repos/{found[1]}/{found[2]}")
    if answer == "200":
        return False, "Your home is private", "Step 6: everybody can read it. On GitHub: Settings, at the very bottom, Change visibility"
    return True, f"Your home is {found[1]}/{found[2]}" + (", and private" if answer == "404" else ""), ""


def node():
    version = numbers(ask("node", "--version"))
    if version >= (22, 23, 4):
        return True, f"Node.js {'.'.join(map(str, version))}", ""
    if version >= (22, 19):
        return True, f"Node.js {'.'.join(map(str, version))}, a little old; warnings may be ignored", ""
    return False, "Node.js", "Step 5: you need 22.23.4 or higher"


def pi():
    return bool(ask("pi", "--version")), "Pi is installed", "Step 5: open a new terminal and try again, or install it"


def lab():
    return "cail-pi" in (ask("pi", "list") or ""), "Pi has the package of the CUNY AI Lab", "Step 5, last line"


def login():
    folder = Path(os.environ.get("PI_CODING_AGENT_DIR", Path.home() / ".pi" / "agent"))
    try:
        signed = "cail" in json.loads((folder / "auth.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        signed = False
    return signed or bool(os.environ.get("AILAB_API_KEY")), "Pi is signed in to the Lab", "Step 7: /login cail"


def main() -> None:
    lines, passed = [], 0
    checks = (python, git, home, node, pi, lab, login, packages)
    for check in checks:
        good, title, help_ = check()
        passed += good
        lines.append(("PASS  " if good else "FAIL  ") + title + ("" if good else f"\n      {help_}"))
        print(lines[-1], flush=True)
    lines.append(f"\n{passed} of {len(checks)}")
    print(lines[-1])
    (HERE / "setup_report.txt").write_text(f"{platform.system()} {platform.release()}\n\n" + "\n".join(lines) + "\n", encoding="utf-8")
    print("\nReady. Now send it home: step 9." if passed == len(checks) else "\nRepair the first one that failed, then run me again. Stuck? Send me this list.")


if __name__ == "__main__":
    main()
