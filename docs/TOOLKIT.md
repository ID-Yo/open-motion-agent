# Local animation toolkit

Install the native showcase using [Getting started](GETTING_STARTED.md). The optional examples require Node.js 22+ and npm. The installer uses exact npm lockfiles and disables npm install scripts.

| Profile | Installs |
| --- | --- |
| `native` | Python environment and Chromium for the SVG showcase |
| `toolkit` | Native plus Line Art, Sakuga, Rough.js and Three.js smoke study |
| `motion-canvas` | Native plus the independent Motion Canvas study |
| `all` | Native, toolkit and Motion Canvas |

On Windows, run `./scripts/install.ps1 --profile all`. On macOS/Linux, run `sh scripts/install.sh --profile all`. Keep the Chromium environment variable and venv Python from [Getting started](GETTING_STARTED.md). Then run these commands with that Python:

```sh
python scripts/install.py doctor --profile all
python -m unittest discover -s tests -v
npm --prefix examples/toolkit-smoke test
python scripts/render_toolkit.py
npm --prefix examples/motion-canvas-study run typecheck
python scripts/render_motion_canvas.py
```

- The [toolkit smoke study](../examples/toolkit-smoke/README.md) shows Line Art for character motion, a seeded Sakuga adaptation for bursts, Rough.js for sketch strokes, and Three.js for camera geometry. It saves five PNGs and a silent 3-second H.264 MP4 under `examples/toolkit-smoke/renders/` and prints its QA summary as JSON.
- The [Motion Canvas study](../examples/motion-canvas-study/README.md) opens a local editor, exports frames and encodes a silent 3-second H.264 MP4 under `examples/motion-canvas-study/output/`.
- [HyperFrames](HYPERFRAMES.md) has its own lockfile and install command. Use it for an HTML composition that benefits from a seekable GSAP timeline.

Use the [design review guide](DESIGN_REVIEW.md) against the rendered stills and video. See [toolkit provenance](../third_party/TOOLKIT_SOURCES.md) for exact versions, notices and references, including the Meng To technique notes.

For agent instructions on Line Art, Sakuga, Rough.js, Three.js and Motion Canvas, see the [agent handbook](AGENT_HANDBOOK.md#animation-toolkit).
