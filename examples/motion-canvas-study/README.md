# Motion Canvas educational scene

The three-second scene demonstrates attention-guiding motion and a stable reading hold. It uses pinned local Motion Canvas 3.17.2 packages. Its scene and project metadata are tracked. It is independent of the native and HyperFrames renderers.

From the repository root, install the motion-canvas profile and run scripts/render_motion_canvas.py with the repository .venv Python. The script opens the local editor, exports image frames and encodes a silent H.264 MP4 under output/. For interactive editing, run npm run serve inside this directory. See the [toolkit guide](../../docs/TOOLKIT.md).

## Brief and timing

Show how motion draws a viewer's eye along a path in a silent, 16:9 teaching insert. Keep the destination visible through the closing caption.

| Time | Action |
| --- | --- |
| 0.00–0.35 s | Establish the starting point with a dot and a static caption. |
| 0.35–1.95 s | Advance the dot and draw the line together. |
| 1.95–2.30 s | Fade out the first caption, replace it at zero opacity and fade in the second caption. |
| 2.30–3.00 s | Hold the destination and closing caption. |

See the [agent guide to Motion Canvas authoring and export](../../docs/AGENT_HANDBOOK.md#motion-canvas--code-first-scenes-and-timing).
