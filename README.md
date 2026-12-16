# Open Motion Agent

An agent-friendly toolkit for making editable motion graphics and rendering them to MP4 on your own machine. Start with a short SVG animation, scrub it in your browser, then export it with Chromium and FFmpeg. No account or API key is required.

## Try it

```sh
git clone https://github.com/ID-Yo/open-motion-agent.git
cd open-motion-agent
```

Open [examples/showcase/index.html](examples/showcase/index.html) in your browser. Select **Night delivery**, **Request to result**, or **AURA product reveal**, then press **Play** or drag the timeline.

Follow [Getting started](docs/GETTING_STARTED.md) for your first MP4, a small editing exercise, and a prompt you can give to a coding agent.

## Choose a workflow

| Workflow | Start here |
| --- | --- |
| Plain SVG and JavaScript for character motion, explainers, or product reveals | [Showcase](examples/showcase/README.md) |
| Ink characters, seeded effects, sketch strokes, or 3D geometry | [Local animation toolkit](docs/TOOLKIT.md) |
| Code-first scenes with an editor and timeline | [Motion Canvas study](examples/motion-canvas-study/README.md) |
| HTML compositions with seekable GSAP timelines | [HyperFrames smoke example](examples/hyperframes-smoke/README.md) |

Use the [brief template](docs/NEW_VIDEO_BRIEF_TEMPLATE.md) to start your own project and the [design review guide](docs/DESIGN_REVIEW.md) to evaluate the result. See [Contributing](CONTRIBUTING.md) and [Troubleshooting](docs/TROUBLESHOOTING.md).

## License

Original code and documentation are available under the [MIT License](LICENSE). Vendored material keeps its original notices. See [toolkit provenance](third_party/TOOLKIT_SOURCES.md) for source pins and licenses.
