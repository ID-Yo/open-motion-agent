# Troubleshooting

| Symptom | What to check |
| --- | --- |
| Python is missing on Windows | Install Python 3.10+ and reopen the terminal. Check `python --version`. On macOS/Linux check `python3 --version`. |
| FFmpeg or FFprobe is missing | Install an FFmpeg build that includes FFprobe and `libx264`, add its binaries to PATH, and reopen the terminal. Run `ffmpeg -version` and `ffprobe -version`. |
| Chromium executable is missing | Repeat the install step and set `PLAYWRIGHT_BROWSERS_PATH` in the shell that runs the renderer, as shown in [Getting started](GETTING_STARTED.md). For the showcase you can also set `CHROME_PATH` to an installed Chrome or Chromium executable. |
| Chromium reports missing shared libraries on Linux | On a Playwright-supported distribution, run `.venv/bin/python -m playwright install-deps chromium`. Your system may ask for package installation privileges. |
| The browser blocks local files | From the root, serve the clone with `python -m http.server 8000 --bind 127.0.0.1` and open [the local showcase](http://127.0.0.1:8000/examples/showcase/). |
| An optional example cannot find npm or packages | Check that Node.js 22+ and npm are on PATH. Install the matching [profile](TOOLKIT.md) or follow the separate [HyperFrames setup](HYPERFRAMES.md). |
| Rendered frames differ when seeking | Reproduce using the same browser build and host. Check the scene for state left over from earlier frames, late-loading fonts or images, timers and unseeded randomness. Compare the generated PNGs before exporting again. |

For a bug report, include the command, error, operating system, tool versions and the smallest scene that reproduces the problem.
