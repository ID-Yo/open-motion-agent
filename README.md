# Open Motion Agent

Open Motion Agent is a framework for making videos, animations and images locally with a coding agent such as ChatGPT Codex or Claude Code. The agent edits source files and runs the local tools. You can produce editable SVG artwork, PNG stills and MP4 videos without a separate creative application, a hosted renderer, a paid media API or an external production service.

The render pipeline uses local command-line dependencies: Python, Chromium and FFmpeg, with Node.js for the optional workflows. Initial setup downloads those dependencies. Your choice of coding agent may have its own sign-in or connectivity requirements.

## Watch before installing

| Video | What to look for | Playback |
| --- | --- | --- |
| Animation Toolkit · 3 s | An ink character walks past a hand-drawn panel while a seeded impact and a projected 3D object animate independently. | [Watch MP4](https://raw.githubusercontent.com/ID-Yo/open-motion-agent/main/media/demos/animation-toolkit.mp4) · [GitHub file](media/demos/animation-toolkit.mp4) |
| Motion Canvas · 3 s | A moving dot draws a line, changes the caption and holds the destination for reading. | [Watch MP4](https://raw.githubusercontent.com/ID-Yo/open-motion-agent/main/media/demos/motion-canvas.mp4) · [GitHub file](media/demos/motion-canvas.mp4) |
| HyperFrames · 4 s | An SVG title card enters on a GSAP timeline with a ring accent, subtitle and progress line. | [Watch MP4](https://raw.githubusercontent.com/ID-Yo/open-motion-agent/main/media/demos/hyperframes.mp4) · [GitHub file](media/demos/hyperframes.mp4) |

All three previews are silent H.264. If your browser downloads the video, open the downloaded MP4 in its built-in player. The [demo manifest](media/demos/README.md) records how each clip was rendered.

## What you can make

| Output | How to make it |
| --- | --- |
| Editable graphics and stills | Author SVG titles, diagrams, illustrations, thumbnails and key art. Export PNG frames at chosen times using headless Chromium. |
| Character animation and effects | Build an SVG rig with reusable ink limbs, gait cycles, contact poses and seeded bursts. Use Rough.js for sketch textures and hand-drawn diagrams. |
| Product animation and 3D motion studies | Model simple geometry with Three.js or code-native shapes. Animate a camera, rotation or exploded assembly, and project geometry to SVG when a vector result fits. |
| Explainers and training clips | Use timed scenes, callouts, diagrams and captions. Choose plain SVG for a short insert or Motion Canvas when a code-first editor helps. |
| Title sequences and multi-beat compositions | Use local HTML, SVG, CSS and GSAP timelines with HyperFrames for seekable entrances, layered transitions and timed holds. |
| Local video finishing and QA | Encode with FFmpeg, join matching clips, inspect frame progression and verify codec, resolution, cadence and duration with FFprobe. |

## Start a project

```sh
git clone https://github.com/ID-Yo/open-motion-agent.git
cd open-motion-agent
```

Open [the standalone showcase](examples/showcase/index.html) from your clone to play and scrub three native SVG scenes before installing the render dependencies. Follow [Getting started](docs/GETTING_STARTED.md) for your first MP4.

Open the clone in your coding agent and give it the intended output, audience, duration, aspect ratio and local assets. [AGENTS.md](AGENTS.md) and [CLAUDE.md](CLAUDE.md) point to the same workflow. The [agent handbook](docs/AGENT_HANDBOOK.md) explains when and how to use every tool. The [use cases](docs/USE_CASES.md) contain seven project briefs you can adapt.

For a new project, use the [video brief template](docs/NEW_VIDEO_BRIEF_TEMPLATE.md), the [toolkit setup](docs/TOOLKIT.md) and the [design review guide](docs/DESIGN_REVIEW.md). See [Contributing](CONTRIBUTING.md) and [Troubleshooting](docs/TROUBLESHOOTING.md).

## License

Original code and documentation are available under the [MIT License](LICENSE). Vendored material keeps its original notices. See [toolkit provenance](third_party/TOOLKIT_SOURCES.md) for source pins and licenses.
