# Open Motion Agent handbook

Use this guide to turn a brief into editable media and to verify the result. The commands below run from the repository root. Read the [setup guide](GETTING_STARTED.md) first and use its virtual-environment Python wherever an example says `python`. Use the required local dependencies for the chosen workflow. The [use cases](USE_CASES.md) show how to combine tools for a real deliverable.

## Work from a brief to a verified export

1. **Define the output.** Record audience, message, duration, target size, aspect, fps, delivery format and audio. List approved screenshots, fonts, images, logos and their rights. Ask for the missing inputs that affect the outcome. Use the [brief template](NEW_VIDEO_BRIEF_TEMPLATE.md).
2. **Choose the closest runnable example.** Use native SVG for a direct, short timeline. Choose the animation toolkit when the scene calls for ink, seeded effects, sketch geometry or 3D projection. Use Motion Canvas for a code-first editor and HyperFrames for an HTML composition with explicit timeline positions. Use FFmpeg for composition finishing and validation.
3. **Run the unchanged example first.** Confirm which installation profile, package versions, renderer and browser work. Note commands and expected outputs. Keep a new project in its own folder and apply the smallest necessary adaptations for the requested duration, composition and assets.
4. **Storyboard with times.** Define the first readable frame, focal action, transitions, final information hold and, for a loop, its seam. Preview an early sample at delivery aspect. Add details after the scene reads at its intended display size.
5. **Make frames seekable.** In SVG and HTML render paths, compute visual state from seconds and fixed input. Re-sample times in a different order. Wait for local assets to load before capture. Keep browser UI playback clocks outside frame computation.
6. **Export and inspect.** Sample at least five frames per changed scene and at the edges of transitions. Check small-screen readability and play the encoded output to check cadence. Validate with FFprobe and a full decode. Return source, local output links and a REVIEW.md with the exact command, tool versions, observed results and open issues. See [visual review](DESIGN_REVIEW.md).

## Native SVG, Playwright and still images

Start with [the showcase](../examples/showcase/README.md). [runtime.js](../examples/showcase/runtime.js) supplies interpolation and deterministic random helpers. The browser selects a function such as `window.scenes.courier(seconds)`, sets its SVG in the stage and exposes `window.renderAt(seconds)`. The renderer inlines the bundled scripts, blocks network requests during rendering and encodes the resulting frames with FFmpeg.

- Use a viewBox, named scene groups and reusable defs for gradients, masks and clip paths. Keep layout separate from timing. Group elements that travel together and set transform origins deliberately.
- Map each beat to a clamped progress value, then apply an ease and derive attributes. Provide complete state at every time, including hidden elements and final holds. Avoid adding DOM nodes repeatedly without removing old ones.
- Use project-relative still assets. For self-contained SVG export, inline authorized images and fonts as data where appropriate. An SVG serialized and rasterized as an image has different resource-loading rules from an SVG displayed in an HTML page. Verify a frame through the actual export path before promising support for a new asset format.
- For thumbnails, diagrams or poster frames, deliver the editable SVG and a PNG at the target size. The showcase renderer already exports representative PNGs. For a required exact timestamp, use Playwright to set the viewport, load the scene, wait for assets and fonts, call `window.renderAt(seconds)`, and capture the stage. Use a transparent PNG capture for an overlay only after removing the scene background and verifying the alpha channel.
- The stock showcase CLI is for the three 12-second 16:9 scenes. It offers 960, 1280 or 1920 px widths and 24 or 30 fps. For a new aspect or duration, adjust the source layout, preview controls, render dimensions, time samples, encoder frame count and verification together in the new project.

```sh
python scripts/render_showcase.py --demo courier --stills-only --output output/courier-stills
python scripts/render_showcase.py --demo request --width 1920 --fps 30 --output output/request-hd
```

Look for equal hashes at the same time across forward and reverse seeks, distinct intended motion samples, and no browser errors. Inspect the exported PNGs and MP4 at scale. Keep a reproducible browser and font configuration when pixel identity matters.

## Animation Toolkit

Install the `toolkit` profile using [the install guide](TOOLKIT.md). Start with [main.ts](../examples/toolkit-smoke/main.ts), which creates the SVG stage objects once and updates them under `renderAt(seconds)`.

```sh
npm --prefix examples/toolkit-smoke run build
npm --prefix examples/toolkit-smoke test
python scripts/render_toolkit.py
```

The smoke renderer reads the built entry point. It checks out-of-order seeking and writes five PNGs and a 960×540 silent H.264 under `examples/toolkit-smoke/renders/`. It accepts `--project`, `--duration` and `--fps`. The output is always 960×540 with the shipped runner. Changing duration also requires changing how the scene samples time. Rebuild after TypeScript edits.

### Line Art · expressive ink and grounded movement

- Use [ink.ts](../studio/toolkit/line-art/upstream/lib/ink.ts) helpers such as `el`, `limb`, `pen`, `shoe` and `place`. Create a figure group and paint rear limbs behind the body. The built-in figure coordinates pivot around x=40, with the ground at y=120. Keep local rig proportions separate from its placement and scale in the scene.
- Build a solver with [gait.ts](../studio/toolkit/line-art/upstream/lib/gait.ts), choosing `walk`, `shuffle` or `run`. Sample `gait.pose(localSeconds / gait.period)`. Draw hip → knee → ankle and orient shoes with `pitch`. Apply `dir * gait.speed * scale * localSeconds` for constant ground speed. When easing speed, derive position and gait phase from the same travel distance so stance feet hold. Use the optional `go` blend when transitioning to rest and inspect the planted foot around the blend.
- Add an anticipatory lean, overlap in the arms and a deliberate reaction pose for acting. For hand contact, target a scene position and inspect the hand and object together before, during and after contact. The solver supplies leg poses. Author gestures and facial cues with their own timed curves.
- Borrow `clamp`, `minJerk`, `sequence` and fixed-seed patterns from [motion.ts](../studio/toolkit/line-art/upstream/lib/motion.ts). Keep its interactive `run`, pointer response, mutable springs and unseeded `rnd` out of an absolute-time export unless you precompute and sample a deterministic trajectory. Compare stance frames and reverse seeks at the actual output scale.

### Sakuga · seeded accents and bursts

[The SVG adapter](../examples/toolkit-smoke/sakuga.ts) derives a burst polygon from a seed and seconds. [The upstream reference](../studio/toolkit/sakuga/upstream/core.js) explains the interactive effect behind the adapter.

- Place an effect at the actual contact or reveal. Give it a distinct start, peak and fade. Derive local phase from elapsed time over a finite duration and clamp it. Return empty geometry before and after the burst.
- Seed per effect instance. Sample the seed afresh at each frame, or precompute fixed geometry once. Keep random point order stable while radius, tint and opacity evolve. Use different stable seeds for layers with distinct silhouettes.
- To adapt the shipped polygon to a new scene, move the center and timing in the project adapter and tune the alternating radii and easing. Pair it with a staggered ring or short accent only where the focal action still reads. Check the first flash, peak, expiry and a repeated backward seek.

### Rough.js · reproducible sketch geometry

- Use the pinned `roughjs` import and `rough.svg(svg)`. The toolkit draws a rectangle with explicit `seed`, `roughness`, `strokeWidth` and `fillStyle`. Apply the same pattern to diagram paths, boxes or underlines. Use stable per-shape seeds and create static textures once.
- For drawing effects, animate a mask, clip, group transform or reveal over fixed artwork. If regenerating geometry is necessary, keep the same seed and derive all inputs from absolute time. Avoid fresh random strokes per frame, which look like flicker.
- Tune hatch density and stroke weight at the final compressed size. Use stronger contrast for labels than for background texture. Inspect lines on both a full frame and downscaled output.

### Three.js · camera, shape and projection

- Begin with the toolkit's `PerspectiveCamera`, `EdgesGeometry` and one object. Keep geometry present across frames. Set rotation and position from time, call `mesh.updateMatrixWorld(true)`, transform edge vertices into world coordinates, project through the camera and map normalized coordinates into the SVG viewport. Update camera projection when aspect or FOV changes and refresh camera matrices when it moves.
- Choose framing first. Longer focal lengths flatten perspective, and wider ones emphasize depth. Keep enough clearance for the entire silhouette, including rotating corners and any exploded offsets. The SVG example draws projected edges. For solid faces, perspective clips, occlusion or lighting, decide whether to add projection logic or create a separate local WebGL composition and test its Chromium/GPU path.
- Use bounded time curves for orbit, tilt and exploded movement. Compare front, three-quarter and edge-on frames. Inspect for geometry crossing the near plane, inverted depth order and camera jitter. See the [camera lens reference](../third_party/meng-to/agent-skills/3d/control-camera-lenses/SKILL.md).

## Motion Canvas · code-first scenes and timing

Start with [study.tsx](../examples/motion-canvas-study/src/scenes/study.tsx), the [project entry](../examples/motion-canvas-study/src/project.ts) and its metadata. Install the `motion-canvas` profile. A scene generator composes nodes such as `Txt`, `Rect`, `Line` and `Circle`. Use `createRef` for nodes that animate, `yield*` to sequence, `all` for parallel motion, and `waitFor` for an intentional hold.

```sh
npm --prefix examples/motion-canvas-study run typecheck
npm --prefix examples/motion-canvas-study run serve
```

Open the loopback editor URL from the terminal to scrub. Stop that preview with Ctrl+C. For an automated export:

```sh
python scripts/render_motion_canvas.py
```

- Pair related signals, such as a moving dot and its progress line, in the same `all` block. Use a separate cue for changed information. The example changes label text at zero opacity. Schedule reading time using the actual copy length.
- Keep shared layout, type scale and color tokens consistent across scenes. Derive any sampled state from timeline signals. Test transitions with the real editor, including re-entering the scene after seeking.
- The stock script drives the local Vite editor and expects 90 newly written PNGs at 30 fps and 960×540. A different project, duration or resolution needs matching render metadata, output path, frame rules and FFmpeg verification. Inspect the last exported frame and guard against stale frames from an earlier render.

## HyperFrames and GSAP · HTML composition and seekable transitions

Use [the HyperFrames setup](HYPERFRAMES.md), then open the smoke [HTML composition](../examples/hyperframes-smoke/index.html) and [timeline](../examples/hyperframes-smoke/main.js). The project pins HyperFrames and GSAP locally. The wrapper calls the local CLI from the project's `node_modules`.

```sh
python scripts/hyperframes.py --project examples/hyperframes-smoke install
python scripts/hyperframes.py --project examples/hyperframes-smoke check
python scripts/hyperframes.py --project examples/hyperframes-smoke render --output renders/hyperframes-smoke.mp4 --fps 24 --quality delivery
```

- Set the root's `data-composition-id`, `data-width`, `data-height`, `data-duration` and `data-fps`. Keep CSS staging and SVG viewBoxes aligned to those dimensions. Use an isolated project folder with its own lockfile and serve assets locally.
- Create a finite paused GSAP timeline and register it in `window.__timelines[compositionId]`. Set explicit start values with `fromTo` when seek behavior depends on them. Use timeline positions or labels for every beat, and keep the total duration aligned with the root. Update complete state on arbitrary seeks, including when a reveal has yet to start.
- Prefer transforms and opacity for motion. Animate SVG attributes through `attr` when the shape itself changes. For a transition with matching objects, decide which scene owns each object and when it crosses layers. Use a final hold so the caption remains readable.
- Run the local browser check, inspect its JSON and render before claiming success. Use `--quality draft` for quick iterations, `--quality delivery` for the final candidate and `--workers 1` when diagnosing resource contention. Set `HYPERFRAMES_BROWSER_PATH` when local browser discovery fails. Use local licensed font files or generic system font families, and check logs for missing assets or font resolution. The optional CLI can attempt font resolution for named families.
- Use the [GSAP reference](../third_party/meng-to/agent-skills/web-design/gsap/SKILL.md) for staging inspiration. Keep the film timeline explicit and finite when adapting scroll-based or repeating web patterns. Inspect around the actual boundaries even when the automated check reports success.

## FFmpeg and FFprobe · finish, diagnose and validate

Keep the editable project as the source of truth. Use FFmpeg for an already-decided encoding, packaging or output conversion. Keep stills and intermediates in the project's ignored output folder. For a numbered PNG sequence, use the same fps as the scene. When adding an approved audio file, confirm its usage rights, exact cut and duration first, then verify both audio and video streams. The bundled examples render silent.

```sh
ffprobe -v error -count_frames -show_entries stream=codec_type,codec_name,width,height,avg_frame_rate,nb_read_frames:format=duration -of json output/film.mp4
ffmpeg -v error -xerror -i output/film.mp4 -f null -
ffmpeg -ss 2.4 -i output/film.mp4 -frames:v 1 output/frame-02p4.png
```

For concatenation without re-encoding, inputs must agree on codec, stream layout and compatible encoding properties. Probe first. For mixed sources, normalize dimensions, frame rate and stream layout in the new delivery or use an explicit filter workflow. For vertical or square delivery, recompose titles and subjects for the new aspect and inspect the crop. Validate the final encoded deliverable, including the first frame, transition frames, last readable hold, streams and exact decoded frame count.

## Use the technique references during review

- [Animation systems](../third_party/meng-to/agent-skills/web-design/animation-systems/SKILL.md) helps make duration, easing and stagger choices consistent. Apply it when adjacent beats look unrelated or transitions compete with reading.
- [Ambient section particles](../third_party/meng-to/agent-skills/web-design/ambient-section-particles/SKILL.md) offers depth and density ideas. Derive particle positions from time and fixed seeds. Keep foreground copy stable.
- [Paper cinder transition](../third_party/meng-to/agent-skills/web-design/paper-cinder-transition/SKILL.md) offers a texture-reveal reference. Make the matte progress explicit, keep the old and new states readable and inspect the midpoint for stray holes or contrast loss.
- [Impeccable and Hallmark review criteria](DESIGN_REVIEW.md) guide a human or agent review of the rendered work. Evaluate hierarchy, geometry, motion, claims and technical delivery. These adaptations run as a checklist. The upstream references and licenses are listed in [toolkit provenance](../third_party/TOOLKIT_SOURCES.md).
