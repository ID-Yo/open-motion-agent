"""Portable local bootstrap for the native renderer and opt-in examples."""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VENV = ROOT / ".venv"
os.environ.setdefault("PLAYWRIGHT_BROWSERS_PATH", str(ROOT / "output/.playwright-browsers"))


def run(*command: str, cwd: Path = ROOT) -> None:
    print("+ " + " ".join(command), flush=True)
    subprocess.run(command, cwd=cwd, check=True)


def python_in_venv() -> Path:
    return VENV / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")


def doctor(profile: str) -> int:
    checks = {
        "Python >=3.10": sys.version_info >= (3, 10),
        "Git": bool(shutil.which("git")),
        "FFmpeg": bool(shutil.which("ffmpeg")),
        "FFprobe": bool(shutil.which("ffprobe")),
        "virtual environment": python_in_venv().is_file(),
    }
    if profile in ("toolkit", "all", "motion-canvas"):
        checks.update({"Node.js": bool(shutil.which("node")), "npm": bool(shutil.which("npm"))})
    projects = {"toolkit": ROOT / "examples/toolkit-smoke",
                "motion-canvas": ROOT / "examples/motion-canvas-study"}
    selected = projects if profile == "all" else {profile: projects[profile]} if profile in projects else {}
    for name, path in selected.items():
        manifest = json.loads((path / "package.json").read_text(encoding="utf-8"))
        lock = json.loads((path / "package-lock.json").read_text(encoding="utf-8"))
        checks[name + " lockfile"] = all(
            lock["packages"]["node_modules/" + package]["version"] == version
            for section in ("dependencies", "devDependencies")
            for package, version in manifest.get(section, {}).items()
        )
        checks[name + " installed"] = (path / "node_modules").is_dir()
    for name, okay in checks.items():
        print(("OK      " if okay else "MISSING ") + name)
    return 0 if all(checks.values()) else 1


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["install", "doctor"])
    parser.add_argument("--profile", choices=["native", "toolkit", "motion-canvas", "all"], default="native")
    args = parser.parse_args()
    if args.action == "doctor":
        return doctor(args.profile)
    if sys.version_info < (3, 10):
        parser.error("Python 3.10+ is required")
    for tool in ("git", "ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            parser.error(tool + " is required on PATH")
    if not VENV.exists():
        run(sys.executable, "-m", "venv", str(VENV))
    py = str(python_in_venv())
    run(py, "-m", "pip", "install", "-r", "requirements.txt")
    run(py, "-m", "playwright", "install", "chromium", "--only-shell")
    if args.profile != "native":
        node = shutil.which("node")
        npm = shutil.which("npm")
        if not node or not npm:
            parser.error("Node.js and npm are required for optional profiles")
        version = subprocess.check_output([node, "--version"], text=True).strip()
        if int(version.lstrip("v").split(".")[0]) < 22:
            parser.error("Node.js 22+ is required")
        projects = {"toolkit": ROOT / "examples/toolkit-smoke",
                    "motion-canvas": ROOT / "examples/motion-canvas-study"}
        selected = projects if args.profile == "all" else {args.profile: projects[args.profile]}
        for project in selected.values():
            run(npm, "ci", "--ignore-scripts", "--no-audit", "--no-fund", cwd=project)
        if args.profile in ("toolkit", "all"):
            run(npm, "run", "build", cwd=projects["toolkit"])
    return doctor(args.profile)


if __name__ == "__main__":
    raise SystemExit(main())
