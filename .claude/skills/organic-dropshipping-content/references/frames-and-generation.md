# Frames and generation (Higgsfield)

## Models, settings and costs (as used, Nov 2026)

| Use | Model (Higgsfield id) | Settings | Cost seen |
|---|---|---|---|
| Hero/complex clips: people acting, reactions, voice lines, unboxing hands | **Seedance** `seedance_2_5` | 9:16, 720p, 4s default (5s for a 3-2-1 talking hook); start_image, optional end_image, image_references | 720p 4s = 28, 5s = 35; 1080p 5s = 80 |
| B-roll, simple product showcase, placing/switch-on, short patches | **Kling 4.0** `kling4_0` | 9:16, start_image, optional end_image | ~9 per 4s |
| Hero stills / start frames | **GPT Image (latest)** `gpt_image_2_6` high | 9:16 | 2.75 |
| Simple stills (glow states, small fixes, end frames of small changes) | GPT Image medium | 9:16 | 1 |
| Brand box / product renders / store images | FLUX `flux_3_image` (not the 2.75 GPT model for product images) | 1:1 for store | 3 |
| Upscale grainy clip | `upscale_video` Topaz 1080p (or ByteDance with preset) | 9:16 | ~5 for 8s |

- Defaults: **9:16 vertical** for all content, **4s**, **720p**, count 1. Never default to Nano Banana Pro or old Kling.
- Use free generations when available. B-roll goes straight to video with no still first.
- If a generation gets flagged (NSFW/IP), soften and plainly reword it without changing what was asked.
- If Higgsfield sits in the queue for a very long time (~1h), the user may want it reported via feedback. Ask first.

## Uploading local media to Higgsfield
1. `media_upload` (filename, content_type) returns an upload_url and media_id.
2. `curl -X PUT -H "Content-Type: <type>" -H "If-None-Match: *" --data-binary @file '<upload_url>'` should return 200.
3. `media_confirm` (type image/video, media_id).
4. Log the media ID in the tracker with a plain description.

Raw competitor frames only go in as **composition references after masking** (blur their logos, text and boxes). They never go straight into a video.

## Frame-building workflow (the bottleneck)
1. **Reference-first:** with reference photos, keep the angle, framing and positioning exactly and swap in only the product and ICP. Don't quiz about angles when a reference exists.
2. **Compare to the competitor before setting frames:** quiz (tap-to-answer) on body position (seated vs walking in), where the product sits, camera distance and angle, and who's in frame.
3. **Build from originals only** (the original product and pose uploads, or an approved frame).
4. **Never build on an unconfirmed result.** If it's wrong, drop it and rewrite from the originals.
5. **Single-change passes:** once something is approved, freeze it. Each fix touches one thing (product only, background only, avatar only).
6. **Approved frame = new reference** for later frames in that concept (e.g. an approved correct-fit frame fixed "both struts behind one leg").
7. **Start/end pairs:** generate frame 1, then build frame 2 from frame 1's result. The end frame takes its pose from the uploaded pose reference and its identity and background from frame 1. Never invent an end pose from text alone.
8. **Keyframe-first when the end state differs:** build an approved END still (matched to the competitor's frame for that moment: where the strap sits, where the cable runs, what's left on the table) so the model only animates between two approved poses. Stills are cheap; videos aren't.
9. **End frame must be reachable** from the start pose in the clip's duration, with the same camera and light. Otherwise Seedance jump-cuts mid-clip.
10. **Don't use an identical start and end frame** for a there-and-back move: Seedance ignores it, freezes, then hops. If the clip ends where it starts, use the start frame only.
11. **With a start frame only,** Seedance can drift for the first ~1–1.5s. Plan to trim it, or add an approved end still.
12. Don't auto-generate the video once frames are ready: the user gives the action first.
13. Batches: pairs run sequentially (1&2, then 3&4). Independent pairs can run in parallel, up to 6.

## Pre-flight checklist (before every submit)
- [ ] 9:16, correct length, 720p, correct model, count 1
- [ ] Text-safe framing (top 25% and bottom 20% clear, face mid-frame)
- [ ] Price stated and a go given for THIS exact item; end frame approved if one is used
- [ ] Each reference image contains only what belongs in this shot (no stray elements, no open-drawer box when it should be closed)
- [ ] Building from originals or approved frames only
- [ ] Product: every part present, real geometry from this angle, straight and centered, true scale
- [ ] People: natural pose, balance, relaxed feet, natural walk, face visible (unless a hands-only shot)
- [ ] Logic: directions, positions and sequence make sense
- [ ] No blur or grain, natural light, iPhone UGC look, 3D skin
- [ ] No competitor frames, brand names or real titles going in
- [ ] Product error log checked and known failures written out of the prompt

## Cheap fix techniques
- **Kling patch (instead of a full Seedance redo):** trim the good part of the clip → extract its real last frame → build a new end frame (1 credit) → **user approves it** → run Kling start→end (~9 credits) → join the two parts with ffmpeg so the seam is invisible.
- **Trim, don't redo:** cut drifting first seconds or bad tails in the edit (free).
- **Free voice line** with `add_voice_line.sh` instead of regenerating.
- **Speed tweak:** slow a beat with `setpts` (e.g. 0.75–0.8x on a bounce after the voice line) for free.
- **Upscale** a grainy clip (Topaz 1080p) rather than regenerating. Confirm WHICH clip first.

## QA and editing (Claude's QA = full size, frame by frame)
- Compare side by side with the competitor's matching frame and check against the product's error log (cords, straps, cables, leftover objects, outfit leaks, box drawer showing). Never sign off from a small contact sheet.
- Timed contact sheet: `ffmpeg -i in.mp4 -vf "fps=4,scale=180:-2,drawtext=text='%{pts\:flt}':x=5:y=5:fontsize=22:fontcolor=yellow:box=1,tile=8x2" -frames:v 1 sheet.png`
- Scene cuts: `ffmpeg -i in.mp4 -vf "select='gt(scene,0.25)',showinfo" -f null -`
- Last frame: `ffmpeg -sseof -0.1 -i in.mp4 -frames:v 1 last.png`
- Trim (re-encode for clean cuts): `ffmpeg -ss A -to B -i in.mp4 -c:v libx264 -crf 16 -c:a aac out.mp4`
- Transcribe speech with faster-whisper (word timestamps) to place voice lines and check that dialogue lands where the beat sheet says.
- Kling clips come out at 732x1296 with no audio. stitch.py crops them to 720x1280 and borrows ambience.

## Avatars and hands
- Use realistic human references as the realism base. Approved avatar = the reference. Don't ask for new faces unless needed.
- Hands-only shots are fine for unboxing and placement (no face). Keep the same ring, bracelet, nails and sleeve on the same hand in every shot for continuity. Or show no sleeve at all, so hand clips can be reused across avatars.
- Nails follow the ICP: e.g. a nerdy reader gets clean, short, unpainted nails, not "done nails".
