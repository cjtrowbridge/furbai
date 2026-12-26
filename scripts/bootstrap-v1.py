"""Check or prepare the local Linux environment for Furbai.
Use Git to initialize a missing pin and install the staged hook.
Install PyYAML only in an ignored virtual environment if unavailable.
"""
import argparse
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
FRAMEWORK = ROOT / "agentic-pipelines"
HOOK = FRAMEWORK / "scripts/install_source_governance_hook.py"
ENV = ROOT / ".agentic-pipelines/venv"
PYTHON = ENV / "bin/python"
RUNTIME = PYTHON if PYTHON.exists() else Path(sys.executable)


def run(*args):
    result = subprocess.run(args, cwd=ROOT, capture_output=True, text=True)
    if result.returncode in (-2, 130):
        raise KeyboardInterrupt
    if result.returncode:
        raise ValueError(f"{Path(args[0]).name} exited {result.returncode}")
    return result.stdout.strip()


def framework():
    pin = run("git", "rev-parse", ":agentic-pipelines")
    if not (FRAMEWORK / ".git").exists():
        raise ValueError("submodule missing")
    if run("git", "-C", FRAMEWORK, "rev-parse", "HEAD") != pin:
        raise ValueError("resolve submodule pin mismatch manually")
    if run("git", "--no-optional-locks", "-C", FRAMEWORK, "status", "--porcelain"):
        raise ValueError("review modified framework checkout")


def initialize():
    if not (FRAMEWORK / ".git").exists():
        run("git", "submodule", "update", "--init", "--", "agentic-pipelines")


def dependency():
    run(RUNTIME, "-B", "-c", "import yaml\nraise SystemExit(int(yaml.__version__.split('.')[0] != '6'))")


def install():
    global RUNTIME
    if ENV.resolve() != ENV:
        raise ValueError("refusing redirected environment")
    if not PYTHON.exists():
        run(sys.executable, "-m", "venv", "--without-pip", ENV)
    RUNTIME = PYTHON
    run(sys.executable, "-m", "pip", "--python", PYTHON, "install", "--no-cache-dir", "PyYAML>=6,<7")


def hook(*args):
    hooks = ROOT / run("git", "rev-parse", "--git-path", "hooks")
    if hooks.resolve() != ROOT / ".git/hooks":
        raise ValueError("custom hooks directory requires manual integration")
    run(RUNTIME, "-B", HOOK, *args)
    if not (hooks / "pre-commit").stat().st_mode & 0o111:
        raise ValueError("pre-commit hook needs execute permission")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    checks = [
        ("Git and pinned framework", framework, initialize),
        ("PyYAML 6", dependency, install),
        ("staged source hook", lambda: hook("--check"), hook),
    ]
    passed = 0
    for name, probe, repair in checks:
        if name == "staged source hook" and passed < 2:
            print(f"FAIL {name} (blocked by prerequisites)")
            continue
        try:
            try:
                probe()
            except (ValueError, OSError):
                if args.check:
                    raise
                print(f"Checking repair for {name}", flush=True)
                repair()
                probe()
        except (ValueError, OSError) as error:
            print(f"FAIL {name} ({error})")
            continue
        print(f"PASS {name}")
        passed += 1
    print(f"Bootstrap complete. {passed} passed, {len(checks) - passed} failed.")
    return int(passed != len(checks))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("Bootstrap interrupted")
        sys.exit(130)
