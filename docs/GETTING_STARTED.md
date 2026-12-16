# Getting started

## 1. Preview a scene

From a clone of the repository, open [the showcase](../examples/showcase/index.html) in a modern browser. You can play and scrub all three examples before installing any dependencies. If local file URLs are blocked, run `python -m http.server 8000 --bind 127.0.0.1` from the repository root and open [the local showcase](http://127.0.0.1:8000/examples/showcase/). Stop the server with Ctrl+C.

## 2. Export your first MP4

Install Git, Python 3.10+ and FFmpeg with FFprobe and the `libx264` encoder. Make sure `git`, `ffmpeg` and `ffprobe` are on PATH. The first install downloads Python packages and Chromium. The export runs locally. Node.js is required only for the optional examples.

Run these commands from the repository root.

### Windows PowerShell

```powershell
./scripts/install.ps1
$env:PLAYWRIGHT_BROWSERS_PATH = Join-Path (Get-Location) 'output/.playwright-browsers'
$py = './.venv/Scripts/python.exe'
& $py scripts/install.py doctor
& $py scripts/render_showcase.py --demo courier
```

### macOS or Linux

```sh
sh scripts/install.sh
export PLAYWRIGHT_BROWSERS_PATH="$PWD/output/.playwright-browsers"
PY=.venv/bin/python
"$PY" scripts/install.py doctor
"$PY" scripts/render_showcase.py --demo courier
```

Open `output/showcase/courier.mp4`. Expect a 12-second silent H.264 video at 1280×720 and 24 fps. The renderer writes seven PNG samples and `output/showcase/qa.json`, compares the same times in two frame orders, checks encoded metadata, and decodes the whole MP4. Inspect the stills and play the result.

## 3. Edit a scene

Open [courier.js](../examples/showcase/courier.js). Change the closing delivery label in the SVG text, reload the showcase, and scrub near the end. Rerun the same export command to compare the edited MP4. For a faster review, add `--stills-only`. Use a separate `--output` directory when you want to keep both versions.

When writing motion, drive the position, scale and opacity from the supplied time. Preview controls can use a playback clock, but the result of seeking to a time should be independent of which frames ran first.

## 4. Work with a coding agent

Open the clone in your editor and give your coding agent a concrete task:

> Read AGENTS.md and examples/showcase/README.md. Change the closing delivery label in the courier scene to “All set”. Keep its timing and layout. Render the courier MP4, inspect the closing frames, and report the output path and QA results.

For a new video, start with the [brief template](NEW_VIDEO_BRIEF_TEMPLATE.md). Pick a renderer, create an independent example folder, storyboard each beat with exact times, and check the output against the [design review guide](DESIGN_REVIEW.md).

See the [toolkit guide](TOOLKIT.md) for Node-based examples and [troubleshooting](TROUBLESHOOTING.md) for installation or browser errors.

For detailed tool selection and project instructions, use the [agent handbook](AGENT_HANDBOOK.md) and [practical use cases](USE_CASES.md).
