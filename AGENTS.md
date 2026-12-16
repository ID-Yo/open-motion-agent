# Open Motion Agent

Read [Getting started](docs/GETTING_STARTED.md), the requested example's README, and the video brief before editing. Choose a renderer using the [toolkit guide](docs/TOOLKIT.md). Keep changes confined to the requested example and its supporting code.

- Derive frames from absolute time. Keep real-time input, accumulated frame state and network access out of the rendering path.
- Use local rendering and dependency lockfiles for the bundled examples. Use assets with documented redistribution rights.
- For a changed scene, inspect at least five stills and its transition boundaries. Run the relevant tests and review the encoded MP4's codec, dimensions, cadence, duration and full decode.
- Record the source, renderer, commands, observed issues and visual review in a short REVIEW.md for a delivered video. Keep generated output out of source control.

Use the [agent handbook](docs/AGENT_HANDBOOK.md) for tool-specific techniques and verification commands. The [practical use cases](docs/USE_CASES.md) provide briefs for video, animation and still image work.
