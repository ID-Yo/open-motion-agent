# Practical use cases for Open Motion Agent

Each brief below describes a realistic production task, the source inputs to give an agent, the tools to start with and what to verify. Durations and dimensions marked as targets are project settings to implement. The bundled examples have their own fixed formats. Open the nearest [preview](../README.md#watch-before-installing) to see the technique before installing.

## 1. Product feature walkthrough for a release

**Goal.** Make a 15-second 16:9 video introducing a single feature, with an approved product capture or a clearly labelled illustrative interface.

**Give the agent.** Two or three local screens, verified feature name and copy, the exact click sequence, the brand mark and the destination for the final call to action.

**Build.** Use HTML/SVG with [HyperFrames and GSAP](AGENT_HANDBOOK.md#hyperframes-and-gsap--html-composition-and-seekable-transitions). Open with the task the user wants to complete, then show the selection and result. Keep the cursor and zoom anchored to real targets. Add the call to action during the final hold. For a vertical version, restage the product capture and copy with the same timing.

**Delivery check.** Supply the editable composition, the MP4 and a still from the completion beat. Verify the claim against the supplied source, the cursor target at the moment of action, readable labels and the call to action before the cut.

## 2. Training insert that explains a process

**Goal.** Teach a four-step workflow in 20–30 seconds and supply a still for slide notes.

**Give the agent.** The step names in order, definitions in one sentence each, accessible color choices and terms that must be spelled exactly.

**Build.** Start from the [SVG Request scene](../examples/showcase/request.js) for a single diagram or [Motion Canvas](../examples/motion-canvas-study/README.md) for a lesson with multiple scenes. Establish the process once, then highlight one stage at a time. Move the marker and update its label together. Use a short hold after each reveal.

**Delivery check.** Supply MP4, a diagram PNG and editable source. Confirm the ordering, read each hold at intended presentation size and verify a reviewer can scrub to each stage without losing context.

## 3. Mascot delivery or character bumper

**Goal.** Make a 6–10 second clip in which an original mascot walks in, makes contact with an object and reacts.

**Give the agent.** An owned mascot design, desired silhouette, the contact point, approved palette and whether the moment should feel quiet or energetic.

**Build.** Start from [Line Art and Sakuga](AGENT_HANDBOOK.md#animation-toolkit). Rig the character in figure space. Block foot placement, object approach and the contact pose first. Add one seeded impact burst exactly at contact and allow the reaction to settle. Use a sketch-style background only if it preserves the silhouette.

**Delivery check.** Supply the MP4 and a PNG at contact. Check planted feet, visible hand-to-object alignment and the same contact frame after seeking backward. For a bumper loop, check the last-to-first frame boundary.

## 4. Product turntable or assembly breakdown

**Goal.** Create a short turntable of a fictional device or an owned object, followed by a simple exploded view showing where three parts fit.

**Give the agent.** Approved dimensions or reference images, named parts, approved labels and the viewing angle that best shows the fit.

**Build.** Use [Three.js](AGENT_HANDBOOK.md#threejs--camera-shape-and-projection) to model the agreed forms or plan a separate local WebGL composition if solid shading is required. Establish a readable three-quarter view before moving the parts along their true assembly axes. Use stable label anchors. Keep the final configuration on screen long enough to read.

**Delivery check.** Supply a video and a hero still. Check the silhouette at the front and edge-on views, part order, readable labels and alignment when parts move back into place. Label a simplified reconstruction where it could be read as an exact technical model.

## 5. Campaign thumbnail and still image set

**Goal.** Produce matching 16:9, square and 9:16 images for an event or video campaign, plus editable artwork.

**Give the agent.** Approved headline, event details, logos and fonts, a local hero image if desired, and safe areas for each placement.

**Build.** Use [native SVG and PNG capture](AGENT_HANDBOOK.md#native-svg-playwright-and-still-images). Build the hero composition, then reposition and reflow elements for each aspect. For a same-style frame from a video, sample the authored timeline at the exact timestamp. Crop and composite supplied images locally. Produce a PNG with alpha when the target needs a transparent overlay and the source supports it.

**Delivery check.** Supply the source SVG and named PNGs at the requested dimensions. Check headline spelling, safe-area margins, text contrast and any transparency. This workflow covers authored graphics, composition and frame capture. It uses no text-to-image model.

## 6. Repeatable branded title cards for an episode series

**Goal.** Make one timing template and produce a batch of intro cards with different titles, names and episode numbers.

**Give the agent.** A CSV or JSON list of the title variants, owned graphics, the longest and shortest strings, and the timing shared by all episodes.

**Build.** Use [HyperFrames](../examples/hyperframes-smoke/README.md) with a fixed local layout and a finite GSAP timeline. Keep approved strings in a local data file. Create a separate output per episode and ensure content never changes timing just because a line wraps. Render the longest title and a representative title before the rest of the batch.

**Delivery check.** Supply individual MP4s, the data and template source. Verify every filename and title against the input list, check the longest labels at delivery resolution and confirm equal runtime, dimension and video settings across the batch.

## 7. Offline cuts of supplied footage with animated overlays

**Goal.** Turn locally supplied product footage or a screen recording into a short clip with a title, timed callouts and a closing card.

**Give the agent.** Local input video, in/out timecodes, approved overlay copy and graphics, output aspect and any licensed audio. Identify sensitive information that must stay outside the final frame.

**Build.** Use the [FFmpeg workflow](AGENT_HANDBOOK.md#ffmpeg-and-ffprobe--finish-diagnose-and-validate) to probe, trim and assemble the source. Author overlay cards in native SVG or HyperFrames and choose timing from the edit. For a transparent graphic, use an alpha-capable intermediate such as PNG. Composite locally and encode the final deliverable. Use Motion Canvas for a longer animated explanatory insert between clips.

**Delivery check.** Supply the final MP4 and a reproducible edit description or command. Inspect cut boundaries, audio sync when applicable, private-data masking, overlay readability and the final frame. Verify the finished video streams and decode the entire output.

## Prompt to adapt

> Read AGENTS.md, the agent handbook and use case 2. Create a 24-second, 1920×1080, 24 fps explainer from the approved copy in my local brief. Use the supplied assets and follow the four-step order. Show a storyboard with exact beat times before the first render. Produce editable source, an H.264 MP4, three key PNGs, and REVIEW.md with the commands and verification results. Keep project assets and rendering local.
