# Browser preview clips

These are the small public previews linked from the root README. They were rendered locally on Windows from Open Motion Agent commit `39944793b26b4f5fed9c03ae113685fc3a5dd34e`. All use bundled example artwork and are silent.

| Preview | Reproduce from the repository root with the documented dependencies | Encoded output |
| --- | --- | --- |
| [animation-toolkit.mp4](animation-toolkit.mp4) | `python scripts/render_toolkit.py` | 960×540 · 12 fps · 36 frames · 3 s |
| [motion-canvas.mp4](motion-canvas.mp4) | `python scripts/render_motion_canvas.py` | 960×540 · 30 fps · 90 frames · 3 s |
| [hyperframes.mp4](hyperframes.mp4) | `python scripts/hyperframes.py --project examples/hyperframes-smoke render --output renders/hyperframes-smoke.mp4` | 1280×720 · 24 fps · 96 frames · 4 s |

Use [the toolkit setup](../../docs/TOOLKIT.md) or [the HyperFrames setup](../../docs/HYPERFRAMES.md) as appropriate. These MP4s passed FFprobe checks, full FFmpeg decode and inspection of five sampled frames per clip. The ordinary output directories remain Git-ignored. The three original MP4s and their smaller animated GIF previews are intentionally tracked. The GIFs are downscaled from the MP4s for inline playback on GitHub.
