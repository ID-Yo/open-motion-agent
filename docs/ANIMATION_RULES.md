# Open Motion Agent animation guidelines - vector motion

These are lightweight synthesis notes informed by the original article's linked repositories. They are not copied from unlicensed source documentation.

1. **Communicate one thing per beat.** Show consequence, not only decorations. Use staging to lead the eye.
2. **Use motion curves.** Ease-out for reveal, ease-in for departure, different acceleration on staggered elements. Avoid linear robotic drift unless conveying a data flow.
3. **Motion continuity.** Preserve the center of attention between scenes. Pair a camera move, shared accent line, matching shape, or continuous background drift with crossfades.
4. **Readability.** At 1920x1080, primary title >= 75 px; subtitle >= 34 px; product UI labels >= 22 px. Test scaled-down mobile views.
5. **Vector quality.** Keep shape geometry and text in SVG; do not turn the whole movie into imported raster screenshots. Native paths, circles, fills, gradients, masks, and transforms are preferred.
6. **Deterministic timeline.** Every rendered frame is a pure function of time `t`: `window.renderAt(t)`. No stochastic frame dependency, network assets, live UI, web fonts fetched on demand, or real-time video screen recording.
7. **No slide show.** A panel should move, transform, draw, reveal or react. Even when title is held, background or fine elements should remain alive and purposeful.
8. **No broken staging.** Every new object must have a reason to be on screen. Avoid off-screen crops, intersecting labels, abrupt scale changes, and mismatched depth.
9. **Character animation extension.** For a later cartoon test, make SVG groups per body part / facial rig, explicit poses, anticipations, eye blinks, reaction delays, squash & stretch, arcs, and contact poses. See the courier character rig in the showcase.
10. **Review is mandatory.** Save scene snapshots, boundary/transition frames and run a deterministic frame-order test. Re-render after corrections.

## Local render engines

SVG + browser scripting in `examples/showcase/`, Playwright controlling exact time, FFmpeg encoding. Rendering happens on the local machine. This is not a generative video API. Local HyperFrames is also approved as an optional authoring, preview and rendering layer when useful; preserve this standalone pipeline and the deterministic timeline. Cloud rendering and paid services require explicit prior approval.
