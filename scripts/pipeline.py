"""Prepare both Furbai targets without building or accessing devices.
Run host setup before reading configuration or checking source. Persist
non-secret progress and terminal outcomes as JSON and Markdown.
"""
from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess
import sys
import sysconfig

ROOT = Path(__file__).resolve().parents[1]
LOCAL = ROOT / ".agentic-pipelines/venv/bin/python"


def execute(*args):
    result = subprocess.run(args, cwd=ROOT)
    if result.returncode in (-2, 130):
        raise KeyboardInterrupt
    result.check_returncode()


def main():
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    folder = ROOT / "reports" / run_id
    events = []

    def record(message, status="running"):
        print(message, flush=True)
        events.append(message)
        data = dict(run=run_id, status=status, events=events)
        (folder / "run.json").write_text(json.dumps(data, indent=2) + "\n")
        narrative = "\n".join(f"- {event}" for event in events)
        (folder / "run.md").write_text(f"# Furbai {run_id} ({status})\n\n{narrative}\n")

    folder.mkdir(parents=True)
    try:
        record("Checking build and deployment prerequisites")
        execute(sys.executable, "-B", "scripts/bootstrap.py")
        record("Bootstrap passed. Checking source governance")
        python = LOCAL if LOCAL.exists() else sys.executable
        execute(python, "-B", "agentic-pipelines/scripts/check_source_governance.py")
        record("Source checks passed. Validating pipeline.yaml")
        if LOCAL.exists():
            packages = sysconfig.get_path("purelib", vars={"base": str(LOCAL.parents[1])})
            sys.path.insert(0, packages)
        import yaml
        try:
            config = yaml.safe_load((ROOT / "pipeline.yaml").read_text())
        except yaml.YAMLError:
            raise ValueError("Invalid pipeline YAML") from None
        if not isinstance(config, dict) or config.get("pipeline") != "build-deploy" or config.get("mode") != "bootstrap":
            raise ValueError("Expected build-deploy bootstrap mode")
        targets = config.get("targets")
        if not isinstance(targets, dict) or set(targets) != {"orange-pi", "esp32"}:
            raise ValueError("Expected Orange Pi and ESP32 targets")
        if any(not isinstance(name, str) or not name.strip() for name in targets.values()):
            raise ValueError("Each target needs a name")
        for target in targets.values():
            record(f"{target} skipped. Build and deployment are pending.")
        record("Preparation complete. Nothing built or deployed.", "no-op")
        return 0
    except KeyboardInterrupt:
        record("Preparation interrupted", "interrupted")
        return 130
    except subprocess.CalledProcessError as error:
        record(f"Preparation stopped at {error.cmd[-1]} (exit {error.returncode})", "failed")
        return error.returncode
    except (ValueError, ImportError, OSError) as error:
        record(f"Preparation failed ({error})", "failed")
        return 1


if __name__ == "__main__":
    sys.exit(main())
