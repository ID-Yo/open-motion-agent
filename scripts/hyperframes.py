"""Opt-in local HyperFrames runner for isolated Open Motion Agent projects.

No global npm installation, cloud renderer, credentials, or remote API is used.
Install is an explicit action and requires a committed lockfile.
The standalone SVG showcase renderer is independent.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
MIN_NODE_MAJOR = 22
PINNED_HYPERFRAMES = "0.9.15"
ALLOWED_ENV = {
    "SYSTEMROOT", "WINDIR", "PATH", "PATHEXT", "COMSPEC", "TEMP", "TMP",
    "USERPROFILE", "LOCALAPPDATA", "APPDATA", "PROGRAMFILES", "PROGRAMFILES(X86)",
    "PROGRAMDATA", "HOMEDRIVE", "HOMEPATH", "HOME", "XDG_CACHE_HOME",
    "PLAYWRIGHT_BROWSERS_PATH", "CHROME_PATH", "HYPERFRAMES_BROWSER_PATH",
}


class SetupError(RuntimeError):
    """Fail fast with actionable messages and no partial output."""


def safe_environment() -> dict[str, str]:
    """Pass only local tool paths, never API keys or tokens to subprocesses."""
    env = {k: v for k, v in os.environ.items() if k.upper() in ALLOWED_ENV}
    env.update({
        "HYPERFRAMES_NO_TELEMETRY": "1",
        "DO_NOT_TRACK": "1",
        "NPM_CONFIG_AUDIT": "false",
        "NPM_CONFIG_FUND": "false",
        "NPM_CONFIG_UPDATE_NOTIFIER": "false",
        "NPM_CONFIG_USERCONFIG": os.devnull,
    })
    return env


def project_path(value: str) -> Path:
    project = (ROOT / value).resolve()
    if not project.is_relative_to(ROOT):
        raise SetupError("Project must be inside this Open Motion Agent checkout")
    if not project.is_dir():
        raise SetupError(f"Project directory not found: {project}")
    return project


def pinned_manifest(project: Path) -> str:
    """Never use a floating npm version or run a project without a lockfile."""
    pkg_file = project / "package.json"
    lock_file = project / "package-lock.json"
    index_file = project / "index.html"
    if not all(p.is_file() for p in (pkg_file, lock_file, index_file)):
        raise SetupError("Project needs index.html, package.json and package-lock.json")
    try:
        pkg = json.loads(pkg_file.read_text(encoding="utf-8"))
        lock = json.loads(lock_file.read_text(encoding="utf-8"))
        spec = pkg.get("devDependencies", {}).get("hyperframes") or pkg.get("dependencies", {}).get("hyperframes")
        locked_spec = lock["packages"][""]["devDependencies"]["hyperframes"]
        installed_version = lock["packages"]["node_modules/hyperframes"]["version"]
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise SetupError(f"Invalid HyperFrames npm manifest/lockfile: {exc}") from exc
    if not isinstance(spec, str) or not re.fullmatch(r"\d+\.\d+\.\d+", spec):
        raise SetupError("Pin HyperFrames to an exact X.Y.Z version (no ^, ~, or latest)")
    if spec != locked_spec or spec != installed_version:
        raise SetupError("HyperFrames version must agree in package.json and package-lock.json")
    if spec != PINNED_HYPERFRAMES:
        raise SetupError(f"Only vetted HyperFrames {PINNED_HYPERFRAMES} is supported by this launcher")
    return spec


def node_executable() -> str:
    exe = shutil.which("node")
    if not exe:
        raise SetupError("Node.js 22+ is required")
    result = subprocess.run([exe, "--version"], capture_output=True, text=True,
                            encoding="utf-8", env=safe_environment(), check=False)
    match = re.match(r"v?(\d+)\.", result.stdout.strip())
    if result.returncode or not match or int(match.group(1)) < MIN_NODE_MAJOR:
        raise SetupError("Node.js 22+ is required")
    return exe


def cli_path(project: Path) -> Path:
    cli = project / "node_modules" / "hyperframes" / "bin" / "hyperframes.mjs"
    if not cli.is_file():
        raise SetupError("Local HyperFrames CLI missing. Run: python scripts/hyperframes.py --project <path> install")
    return cli


def execute(cmd: list[str], cwd: Path, *, capture: bool = False) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, cwd=cwd, env=safe_environment(), text=True,
                          encoding="utf-8", capture_output=capture, check=False)


def check(project: Path, node: str, cli: Path) -> int:
    result = execute([node, str(cli), "check", "--json"], cwd=project, capture=True)
    qa = project / "qa"
    qa.mkdir(exist_ok=True)
    (qa / "hyperframes-check.json").write_text(result.stdout, encoding="utf-8")
    (qa / "hyperframes-check.log").write_text(result.stderr, encoding="utf-8")
    if result.stdout:
        print(result.stdout)
    if result.stderr:
        print(result.stderr, file=sys.stderr)
    if result.returncode:
        return result.returncode
    try:
        if json.loads(result.stdout).get("ok") is not True:
            print("HyperFrames check reported ok=false", file=sys.stderr)
            return 1
    except (ValueError, AttributeError):
        print("HyperFrames check did not return valid JSON", file=sys.stderr)
        return 1
    return 0


def render_output(project: Path, output: str) -> Path:
    # Keep generated files within the selected project, never touch other videos.
    path = (project / output).resolve()
    renders = (project / "renders").resolve()
    if path.suffix.lower() != ".mp4" or not path.is_relative_to(renders):
        raise SetupError("Render output must be an MP4 under <project>/renders/")
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def verify_mp4(path: Path) -> dict:
    probe = shutil.which("ffprobe")
    ffmpeg = shutil.which("ffmpeg")
    if not probe or not ffmpeg:
        raise SetupError("FFmpeg and FFprobe are required for MP4 verification")
    result = execute([probe, "-v", "error", "-show_entries", "format=duration:stream=codec_name,codec_type,width,height,r_frame_rate,nb_frames", "-of", "json", str(path)], cwd=path.parent, capture=True)
    if result.returncode:
        raise SetupError(f"FFprobe failed: {result.stderr[-500:]}")
    try:
        meta = json.loads(result.stdout)
        video = next(s for s in meta["streams"] if s["codec_type"] == "video")
        if video.get("codec_name") != "h264" or float(meta["format"]["duration"]) <= 0:
            raise ValueError("missing H.264 video or invalid duration")
    except (ValueError, KeyError, StopIteration, TypeError) as exc:
        raise SetupError(f"Invalid MP4 metadata: {exc}") from exc
    decoded = execute([ffmpeg, "-v", "error", "-i", str(path), "-f", "null", "-"], cwd=path.parent, capture=True)
    if decoded.returncode:
        raise SetupError(f"Full MP4 decode failed: {decoded.stderr[-500:]}")
    report = {"ok": True, "fullDecode": True, "video": str(path), "stream": video, "duration": float(meta["format"]["duration"])}
    (path.parent / (path.stem + ".qa.json")).write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Optional, pinned local HyperFrames runner for Open Motion Agent")
    parser.add_argument("--project", required=True, help="Project directory relative to repository root")
    commands = parser.add_subparsers(dest="action", required=True)
    for action in ("doctor", "install", "check", "preview", "stop"):
        commands.add_parser(action)
    render = commands.add_parser("render")
    render.add_argument("--output", default="renders/hyperframes-final.mp4")
    render.add_argument("--quality", choices=["draft", "delivery"], default="delivery")
    render.add_argument("--fps", type=int, choices=[24, 25, 30, 60], default=24)
    render.add_argument("--workers", type=int, choices=[1, 2, 3, 4], default=2)
    args = parser.parse_args(argv)
    try:
        project = project_path(args.project)
        version = pinned_manifest(project)
        node = node_executable()
        if args.action == "doctor":
            print(f"Project: {project}\nNode: {node}\nHyperFrames pin: {version}")
            print("Installed locally" if (project / "node_modules/hyperframes/bin/hyperframes.mjs").is_file() else "Not installed (run install)")
            ffmpeg = shutil.which('ffmpeg')
            ffprobe = shutil.which('ffprobe')
            print(f"FFmpeg: {ffmpeg or 'missing'}")
            print(f"FFprobe: {ffprobe or 'missing'}")
            return 0 if ffmpeg and ffprobe else 2
        if args.action == "install":
            npm = shutil.which("npm")
            if not npm:
                raise SetupError("npm is required for install")
            cmd = [npm, "ci", "--ignore-scripts", "--no-audit", "--no-fund"]
            print("Installing project-local pinned npm dependencies (no cloud rendering)")
            result = execute(cmd, cwd=project)
            if result.returncode:
                return result.returncode
            cli_path(project)
            return 0
        cli = cli_path(project)
        if args.action == "check":
            return check(project, node, cli)
        if args.action in ("preview", "stop"):
            flags = ["preview", "--background", "--no-open"] if args.action == "preview" else ["preview", "--stop"]
            return execute([node, str(cli), *flags], cwd=project).returncode
        if args.action == "render":
            if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
                raise SetupError("FFmpeg and FFprobe must be on PATH")
            output = render_output(project, args.output)
            command = [node, str(cli), "render", "--fps", str(args.fps),
                       "--workers", str(args.workers), "--no-browser-gpu",
                       "--quality", args.quality, "-o", str(output)]
            status = execute(command, cwd=project).returncode
            if status:
                return status
            if not output.is_file():
                raise SetupError("HyperFrames exited successfully but did not create an MP4")
            report = verify_mp4(output)
            print(f"Verified H.264 MP4: {report['duration']:.3f} sec -> {output}")
            return 0
    except SetupError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
