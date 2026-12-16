# HyperFrames smoke example

Four seconds of original SVG/GSAP animation; 1280×720 at 24 fps, silent. This is a **technical smoke test**, not a commercial video.

From the repository root, after checking the [prerequisites and browser setup](../../docs/HYPERFRAMES.md):

~~~sh
python scripts/hyperframes.py --project examples/hyperframes-smoke doctor
python scripts/hyperframes.py --project examples/hyperframes-smoke install
python scripts/hyperframes.py --project examples/hyperframes-smoke check
python scripts/hyperframes.py --project examples/hyperframes-smoke render --output renders/hyperframes-smoke.mp4
~~~

Expected output: `examples/hyperframes-smoke/renders/hyperframes-smoke.mp4` and `*.qa.json`; the browser check is written to `qa/hyperframes-check.json`. **Visual inspection still required.** No audio and no remote API usage.

The pinned HyperFrames and GSAP dependencies are installed into this example by npm.

See the [agent guide to HyperFrames and seekable GSAP timelines](../../docs/AGENT_HANDBOOK.md#hyperframes-and-gsap--html-composition-and-seekable-transitions).
