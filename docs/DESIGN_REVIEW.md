# Animation design-review gate

This local checklist adapts ideas from Impeccable 4.11.1 and Hallmark 2.0.0 for video review. It is a human/agent review guide and runs no upstream scripts or services.

1. Inspect five stills spread across each changed scene, plus frames before, during and after every transition. Compare the encoded MP4 against the source scene.
2. Check intent and hierarchy. Each beat should have one focal action, a clear entry, development and readable hold. No decoration should compete with the message.
3. Check geometry at delivery size and half size. Text, faces, strokes and controls must stay within the frame, have enough contrast and avoid overlap or tiny labels.
4. Check motion continuity and timing. Moving objects must keep their spatial logic. Scrub forward and backward to reveal flashes, drift, dropped layers, black frames and seek dependence.
5. Check source truth. Brand names, screenshots, metrics, logos, testimonials and footage need verifiable provenance. Concept UI and synthetic data must be labelled.
6. Check technical delivery with FFprobe and full decode. Confirm codec, resolution, fps, duration, aspect, silence or licensed audio, and final source editability.
7. Record each observed defect, correction and rerun in a short REVIEW.md. A code-only review does not satisfy visual QA.

Impeccable source commit 2fc5e1459efbbf06d92c7306517c286bf12490cf, Apache-2.0. Hallmark source commit 04977e15f3dfd6ee4b74c887dac3eb52665d6c92, MIT. Their website design rules are context for judgment, not mandatory rules for film composition.
