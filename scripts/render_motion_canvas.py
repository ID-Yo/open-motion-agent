"""Export the pinned local Motion Canvas scene and encode its PNG sequence."""
from __future__ import annotations

import json
import os
import shutil
import socket
import subprocess
import time
import urllib.request
from pathlib import Path

os.environ.setdefault("PLAYWRIGHT_BROWSERS_PATH", str(Path(__file__).resolve().parents[1] / "output/.playwright-browsers"))
from playwright.sync_api import sync_playwright
from browser_runtime import chromium_launch, render_environment

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "examples/motion-canvas-study"
FRAMES = PROJECT / "output/project"
VIDEO = PROJECT / "output/study.mp4"


def main() -> None:
    node = shutil.which("node")
    vite = PROJECT / "node_modules/vite/bin/vite.js"
    if not node or not vite.is_file():
        raise RuntimeError("Install the motion-canvas profile first")
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    url = f"http://127.0.0.1:{port}/"
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    server = subprocess.Popen([node, str(vite), "--host", "127.0.0.1", "--port", str(port), "--strictPort"],
                              cwd=PROJECT, env=render_environment(), stdout=subprocess.DEVNULL,
                              stderr=None)
    try:
        for _ in range(100):
            try:
                with opener.open(url, timeout=1):
                    pass
                break
            except OSError:
                if server.poll() is not None:
                    raise RuntimeError("Motion Canvas server exited")
                time.sleep(0.1)
        else:
            raise RuntimeError("Motion Canvas server did not start")
        started = time.time()
        with sync_playwright() as playwright:
            browser = chromium_launch(playwright)
            page = browser.new_page(viewport={"width": 1600, "height": 900})
            page.route("http://**/*", lambda route: route.continue_()
                       if route.request.url.startswith(url) else route.abort())
            page.route("https://**/*", lambda route: route.abort())
            # The pinned editor fetches this on mount to show an update badge.
            page.route("https://registry.npmjs.org/@motion-canvas/core/latest",
                       lambda route: route.fulfill(json={"version": "3.17.2"}))
            errors = []
            page.on("pageerror", lambda error: errors.append(error.stack or str(error)))
            page.goto(url, wait_until="networkidle")
            page.locator("#render").click()
            for _ in range(240):
                final_frame = FRAMES / "000090.png"
                if final_frame.is_file() and final_frame.stat().st_mtime >= started:
                    break
                time.sleep(0.5)
            else:
                raise RuntimeError("Motion Canvas did not export frame 90")
            browser.close()
            if errors:
                raise RuntimeError("Motion Canvas browser errors: " + "; ".join(errors))
        frames = [FRAMES / f"{index:06d}.png" for index in range(90)]
        if any(not frame.is_file() or frame.stat().st_mtime < started for frame in frames):
            raise RuntimeError("Motion Canvas PNG sequence has missing or stale frames")
        VIDEO.parent.mkdir(exist_ok=True)
        subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-framerate", "30",
                        "-i", str(FRAMES / "%06d.png"), "-frames:v", "90", "-an", "-c:v", "libx264",
                        "-pix_fmt", "yuv420p", str(VIDEO)], env=render_environment(), check=True)
        probe = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                                "format=duration:stream=codec_name,width,height,r_frame_rate",
                                "-of", "json", str(VIDEO)], capture_output=True, text=True,
                               env=render_environment(), check=True)
        metadata = json.loads(probe.stdout)
        stream = metadata["streams"][0]
        if stream["codec_name"] != "h264" or stream["width"] != 960 or stream["height"] != 540:
            raise RuntimeError("Unexpected Motion Canvas MP4 metadata")
        subprocess.run(["ffmpeg", "-v", "error", "-i", str(VIDEO), "-f", "null", "-"],
                       capture_output=True, env=render_environment(), check=True)
        print(json.dumps({"video": str(VIDEO), "frames": 90, "metadata": metadata}, indent=2))
    finally:
        server.terminate()
        try:
            server.wait(timeout=5)
        except subprocess.TimeoutExpired:
            server.kill()
            server.wait()


if __name__ == "__main__":
    main()
