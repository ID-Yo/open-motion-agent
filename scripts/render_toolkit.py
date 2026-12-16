"""Render a local, seekable example to stills and a silent H.264 preview."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
from pathlib import Path

os.environ.setdefault("PLAYWRIGHT_BROWSERS_PATH", str(Path(__file__).resolve().parents[1] / "output/.playwright-browsers"))
from playwright.sync_api import sync_playwright
from browser_runtime import chromium_launch, render_environment

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "examples" / "toolkit-smoke"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", type=Path, default=PROJECT)
    parser.add_argument("--duration", type=float, default=3)
    parser.add_argument("--fps", type=int, default=12)
    args = parser.parse_args()
    project = args.project.resolve()
    index = project / "index.html"
    if not index.is_file():
        parser.error("Missing example index.html")
    if args.duration <= 0 or args.fps <= 0:
        parser.error("Duration and fps must be positive")
    target = project / "renders"
    target.mkdir(exist_ok=True)
    with sync_playwright() as playwright:
        # Chromium's partial raster can change antialiasing along dirty-rect edges.
        browser = chromium_launch(playwright, args=("--disable-partial-raster",))
        page = browser.new_page(viewport={"width": 960, "height": 540}, device_scale_factor=1)
        page.route("http://**/*", lambda route: route.abort())
        page.route("https://**/*", lambda route: route.abort())
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(index.as_uri(), wait_until="load")
        page.wait_for_function("typeof window.renderAt === 'function'")

        def frame(seconds: float, *, kind: str = "png") -> bytes:
            page.evaluate("""t => {
                window.renderAt(t);
                return new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
            }""", seconds)
            return page.screenshot(type=kind, animations="disabled")

        first = frame(args.duration * 0.5)
        later = frame(args.duration * 0.9)
        if first == later:
            raise RuntimeError("The smoke animation did not advance")
        repeated = frame(args.duration * 0.5)
        if first != repeated:
            (target / "seek-first.png").write_bytes(first)
            (target / "seek-repeat.png").write_bytes(repeated)
            raise RuntimeError("Out-of-order render is nondeterministic")
        stills = []
        for index_no in range(5):
            seconds = args.duration * (index_no + 0.5) / 5
            path = target / f"still-{index_no + 1:02d}.png"
            path.write_bytes(frame(seconds))
            stills.append(str(path))
        if errors:
            raise RuntimeError("Browser errors: " + "; ".join(errors))
        output = target / "toolkit-smoke.mp4"
        command = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "image2pipe",
                   "-framerate", str(args.fps), "-vcodec", "mjpeg", "-i", "pipe:0",
                   "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", str(output)]
        with subprocess.Popen(command, stdin=subprocess.PIPE, stderr=subprocess.PIPE,
                              env=render_environment()) as process:
            for number in range(round(args.duration * args.fps)):
                process.stdin.write(frame(number / args.fps, kind="jpeg"))
            process.stdin.close()
            error = process.stderr.read().decode(errors="replace")
            if process.wait() != 0:
                raise RuntimeError("FFmpeg failed: " + error)
        browser.close()
    probe = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                            "format=duration:stream=codec_name,width,height,r_frame_rate",
                            "-of", "json", str(output)], capture_output=True, text=True,
                           env=render_environment(), check=True)
    metadata = json.loads(probe.stdout)
    video = metadata["streams"][0]
    if video["codec_name"] != "h264" or video["width"] != 960 or video["height"] != 540:
        raise RuntimeError("Unexpected MP4 stream metadata")
    subprocess.run(["ffmpeg", "-v", "error", "-i", str(output), "-f", "null", "-"],
                   capture_output=True, env=render_environment(), check=True)
    print(json.dumps({"output": str(output), "stills": stills, "metadata": metadata,
                      "seek_hash": hashlib.sha256(first).hexdigest()}, indent=2))


if __name__ == "__main__":
    main()
