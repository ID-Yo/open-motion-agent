# HyperFrames local rendering

Use the optional HyperFrames smoke example to render a short HTML/SVG composition driven by a paused GSAP timeline. The standalone showcase has its own renderer.

## Setup

You need Python 3.10+, Node.js 22+ with npm, FFmpeg and FFprobe, and a local Chrome or Chromium browser. From the repository root, run these commands. On systems where Python is installed as `python3`, use that command in place of `python`.

~~~sh
python scripts/hyperframes.py --project examples/hyperframes-smoke doctor
python scripts/hyperframes.py --project examples/hyperframes-smoke install
python scripts/hyperframes.py --project examples/hyperframes-smoke check
python scripts/hyperframes.py --project examples/hyperframes-smoke render --output renders/hyperframes-smoke.mp4
~~~

If HyperFrames does not detect your browser, set `HYPERFRAMES_BROWSER_PATH` to the browser executable before running `check` or `render`. You can also use the Chromium headless shell installed by the [native setup](GETTING_STARTED.md). On Windows PowerShell, from the repository root:

~~~powershell
$env:HYPERFRAMES_BROWSER_PATH = (Get-ChildItem output/.playwright-browsers -Recurse -Filter headless_shell.exe | Select-Object -First 1).FullName
~~~

If the render reports low disk space, point the current shell's temporary directory at a writable folder on a drive with more space. On Windows, set both `TEMP` and `TMP`.

## Output and projects

The example produces `examples/hyperframes-smoke/renders/hyperframes-smoke.mp4`, a 4-second silent H.264 video at 1280×720 and 24 fps. Look for its sibling `hyperframes-smoke.qa.json` and the browser report at `examples/hyperframes-smoke/qa/hyperframes-check.json`. Inspect the playback as well as the reports.

For another composition, keep `index.html`, `package.json` and `package-lock.json` together in a project folder in the checkout. The launcher expects HyperFrames 0.9.15 pinned in the manifest and lockfile. The smoke example also pins GSAP 3.14.2, installed from npm under the [GSAP Standard License](https://gsap.com/standard-license/). HyperFrames uses Apache-2.0.

Declare the composition ID, size, duration and frame rate on the root element. Register a finite paused timeline in `window.__timelines[compositionId]`. Drive frame state from time and keep assets local. The launcher supports local `preview` and `stop` commands in addition to the commands above.

Run `python -m unittest discover -s tests -v` for the launcher and FFmpeg verification tests.

For timeline authoring, GSAP patterns and visual checks, see the [agent handbook](AGENT_HANDBOOK.md#hyperframes-and-gsap--html-composition-and-seekable-transitions).
