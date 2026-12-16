# Open Motion Agent showcase — three runnable examples

Three independent 12-second silent scenes, each with an editable SVG/JavaScript source, English on-screen text and a common seekable preview. No account, npm install, paid API, or external assets are needed for the browser preview.

## Try it

After cloning the repository, open `examples/showcase/index.html` in a modern browser (Chrome/Edge recommended). Select a scene and press Play or drag the time slider. If your browser blocks file URLs, run `python -m http.server 8000 --bind 127.0.0.1` from the repository root and open http://127.0.0.1:8000/examples/showcase/ . Stop the server with Ctrl+C.

## The three examples

| ID / source | What it demonstrates | Timed storyboard |
| --- | --- | --- |
| courier / courier.js | Character rig, adapted two-bone Line Art walking solver, seeded city and local impact effect | 0–0.6s introduction; 0.6–9.4s walk; 9.5–10.35s parcel transfer; 10.28–11.12s effect; delivered hold to 12s |
| request / request.js | Educational diagram, hand-drawn-style seeded outlines, staged data flow and captions | 0–3s request; 3–6s route; 6–9s work; 9–12s result |
| aura / aura.js | Fictitious product concept, procedural torus mesh with perspective projection, rotating geometry and shading | 0–2.5s reveal; 2.5–8.5s turntable; 8.5–12s end title/continued movement |

These examples use plain SVG and JavaScript. The courier adapts the walk math from Line Art (MIT; see LICENSE-line-art.txt). Its art and impact effect are original. The sketch style and 3D math are native implementations, **not** Rough.js, Sakuga, Three.js or Motion Canvas runtime integrations. They are useful reference scenes for future adapters; do not report those packages as tested by this showcase.

## Export / verify locally

From the repository root, with Python 3.10+, local FFmpeg and FFprobe on PATH:
~~~sh
# First follow the local install in docs/GETTING_STARTED.md.
# Use the repository venv Python and the same browser path.
python scripts/render_showcase.py --stills-only
python scripts/render_showcase.py --demo courier
python scripts/render_showcase.py --demo request
python scripts/render_showcase.py --demo aura
# Or render all three in one run:
python scripts/render_showcase.py
~~~

Default output: `output/showcase/{courier,request,aura}.mp4` (1280x720, H.264, 24 fps, 12 s, silent). Optional flags: `--width 960|1280|1920`, `--fps 24|30`, `--output <directory>`. The renderer uses a local Chromium browser, blocks HTTP requests, seeks by absolute time, rasterizes SVG in Chromium, and pipes frames to local FFmpeg. It checks seven stills per scene in forward/reverse order, frame uniqueness, FFprobe metadata and full decode. `qa.json` records the most recent invocation. Each demo can be rendered separately if the host imposes a process timeout.

## Edit with Codex

Open the repository and ask Codex to read AGENTS.md and this README. Keep the source scene function pure in time: `window.scenes.<id>(seconds)` returns SVG markup. Modify a single example, test the same-time hashes, inspect actual frame PNGs and the encoded video, record limitations, then commit the changes on a dedicated branch. Do not add a service dependency to these baseline demos. Review the actual visual result rather than relying on hash checks.

## Provenance

Line Art: https://github.com/JDhruv14/line-art-animation at c43d698913cf0ad44f984c7ae14c5348010594d3, adapted gait math, original license included. All remaining artwork, scene code and text in this showcase were authored for Motion Studio. No third-party fonts, media, trademarks or private assets are bundled.

Generated MP4s are ignored by Git and can be reproduced locally.

See the [agent guide to SVG scenes and still export](../../docs/AGENT_HANDBOOK.md#native-svg-playwright-and-still-images).
