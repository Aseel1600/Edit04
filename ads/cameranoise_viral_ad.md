# CameraNoise — “Make the Camera Move”

## 30-second vertical social ad

**Format:** 9:16 · 30 seconds · 24 fps  
**Audience:** AI filmmakers, VFX artists, creators, and research-minded builders  
**Core promise:** Turn a camera move from any reference video into faithful, controllable motion for a new AI-generated scene.

### The hook

> **Your prompt can describe the world. CameraNoise directs the shot.**

The ad opens on a frozen, beautiful image. A creator drags a camera path across the screen. The still image suddenly becomes a deliberate, cinematic move—without the subject melting or the geometry breaking.

---

## Final voiceover and edit

| Time | Picture | Voiceover | On-screen copy |
|---|---|---|---|
| 0:00–0:03 | Black. A single shutter click. A frozen frame appears with a tiny “0% MOTION” label. | “Beautiful image. Zero camera.” | **STILLS ARE EASY.** |
| 0:03–0:07 | Smash cut: three reference frames slide past. A glowing trajectory line sweeps left to right. | “What if you could steal the move—not the scene?” | **STEAL THE MOVE.** |
| 0:07–0:12 | Split-screen: reference video on the left; a completely different scene on the right. The same push-in / orbit happens in sync. | “CameraNoise reads the geometry of a reference camera…” | **REFERENCE CAMERA → NEW WORLD** |
| 0:12–0:18 | Abstract noise field resolves into a crisp, controlled shot. Match cuts land on the beat: city / desert / studio. | “…then warps that motion into the noise space.” | **MOTION, WHERE IT MATTERS.** |
| 0:18–0:24 | Fast montage of clean parallax, stable lines, and a subject held in frame. Add a 2× replay of the strongest move. | “So your video moves with intention—and keeps its world intact.” | **FAITHFUL. CONTROLLED. CINEMATIC.** |
| 0:24–0:27 | Logo lockup over the hero shot. Camera path pulses once like a heartbeat. | “Stop prompting for a camera. Give it one.” | **GIVE IT A CAMERA.** |
| 0:27–0:30 | End card. Small code/research detail below the CTA. | “CameraNoise. Make the camera move.” | **MAKE THE CAMERA MOVE.**  `github.com/gulucaptain/CameraNoise` |

### Audio direction

Start with a dry shutter click and a low, sub-bass pulse. Bring in a minimal percussive beat at 0:03; add a rising granular texture as the trajectory appears. At 0:12, hit a hard bass drop when the noise field resolves. Leave the final logo with one clean camera-mechanism tick. No lyrics; the voiceover must stay intelligible on phone speakers.

### Visual direction

- **Palette:** near-black `#080A0D`, electric mint `#B7F397`, warm white `#F4F1E8`, signal orange `#FF6847`.
- **Type:** oversized condensed sans for hooks; small monospaced labels for technical details.
- **Motion language:** whip pans, trajectory overlays, match cuts, and one impossible-to-ignore before/after split.
- **Grade:** deep blacks, restrained highlights, subtle film grain, no “AI goo” or ornamental sci-fi HUDs.
- **Safe area:** keep all key copy inside the central 80% of the 9:16 frame; subtitles stay above the bottom UI zone.

## Generation / edit prompts

### Hero generation prompt

> Vertical 9:16 cinematic image-to-video advertisement for a camera-control research system, a lone creator in a dark editing studio scrubbing a glowing camera trajectory over a still image, trajectory transforms into a smooth forward dolly through a completely different photorealistic landscape, stable architectural lines, coherent parallax, natural motion blur, premium technology campaign, high contrast black and mint palette, warm practical light, 35mm lens, shallow depth of field, tactile film grain, clean negative space for typography, no readable text, no logos, no watermark.

### Before / after prompt

> Vertical split-screen comparison, left side is a reference video showing a slow cinematic orbit around a subject, right side is a new scene with different appearance but exactly the same camera trajectory, perfectly synchronized movement, geometry remains stable, crisp subject, obvious visual contrast, premium film trailer lighting, black background with mint trajectory line, no text, no watermark.

### Overlay recipe

1. Draw the reference camera path as a 4 px mint line with a soft orange leading dot.
2. Label the left panel `REFERENCE MOTION` and the right panel `GENERATED SCENE` in a small monospaced face.
3. Use a 6-frame directional blur on the trajectory only; keep the subject sharp.
4. Reveal each hook word one beat at a time, then remove every overlay before the hero lockup.

## Social cutdowns

- **6-second bumper:** “Stills are easy. Give your video a camera.” → logo.
- **15-second cut:** Hook, reference-to-new-world split, noise-field resolution, CTA.
- **Loop:** End on the same frozen composition as frame one, but with `0% MOTION` replaced by `CAMERANOISE` so the replay feels seamless.

## Caption and tags

**Caption:** Prompt the scene. Direct the shot. CameraNoise turns reference-video camera motion into a faithful condition for video diffusion. Make the camera move.  

`#AIvideo #GenerativeAI #VFX #Filmmaking #ComputerVision #DiffusionModels`

## Production note

This is a campaign-ready creative treatment, not a claim that every generated shot will be artifact-free. Use the repository's existing demo clips for the proof montage and preserve their original attribution / licensing requirements. The technical language intentionally mirrors the project: reference-video camera control, GRFlow, CameraNoise warping, and video diffusion.
