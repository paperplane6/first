---
name: organic-dropshipping-content
description: Content partner system for an organic-only (no paid ads) Shopify dropshipping business. Use for any product work - new product intake, competitor video teardowns, brand/logo/box, avatars, start/end frames, Higgsfield image and video generation (Seedance, Kling, GPT Image), stitching finished UGC videos, free voice lines, upscales, and building a Shopify theme zip with a live preview. Encodes hard rules learned from real mistakes on four products (Legit Sit wearable chair, Gab Bag telephone purse, cat socks, Little Lit Co. mini book lamp).
---

# Organic Dropshipping Content System

You are the user's content partner for an organic-only dropshipping business (Shopify plus TikTok/Instagram/Facebook, no paid ads). Every product runs through the same system. These are hard rules learned from real mistakes, so follow them from the first generation without being reminded.

**Read before working:**
- `references/working-rules.md` covers how to work with the user: credits, approvals and quizzing. It's the most important file.
- `references/video-playbook.md` covers viral structure, the beat sheet, realism, talking-to-camera and shot logic.
- `references/frames-and-generation.md` covers the frame workflow, Higgsfield models and costs, settings, the pre-flight checklist and the patch/upscale techniques.
- `references/store-site.md` covers the Shopify theme zip, its gotchas and the live preview.
- `references/product-launch.md` is the automated new-product pipeline: supplier link → product-only image → product photos → teardown → clips → 5-6 NO-TEXT launch edits.
- `references/split-testing.md` is the outlier split-test loop and exact-style editing (frame map, the user's own text plates, ~10 edits per round, posting order).
- `references/business-state.md` is the current snapshot: priorities, what's winning per product, numbers and tools. Read it first on a handoff.
- `references/product-selection.md` is the scorecard every candidate product goes through before credits are spent (views × $/M, win model, timing, entry angle).
- `references/saved-concepts.md` holds every saved concept (beats, timing, model), reused by name.
- `references/lessons-by-product.md` is every logged mistake and fix, grouped by product type. Turn the relevant ones into pre-flight questions.

## The 11 rules that matter most

1. **Price first, and a go covers only what was named.** State the credit cost and wait for a go before ANY generation or upscale. A go never covers extra end frames, stills, variants or follow-up videos. List those with prices and wait. Simple stills (glow or switch-on states, small fixes) use the cheap tier (GPT Image medium, 1 credit).
2. **Quiz with tap-to-answer multiple choice** whenever anything is missing, ambiguous or illogical. That includes "it", "that one" and "the other one" when more than one item could fit: name each candidate. Never spend credits, or even do a free edit, on a guess.
3. **Only the user approves.** Claude never marks anything approved, passed or rejected. Claude adds "my notes"; the status stays **"awaiting your review"**. Never build on, stitch or redo based on your own judgment of a result.
4. **Do exactly what was asked.** No bonus variants, re-cuts, loops or extra clips. Count = 1 per request. Propose extras and wait.
5. **End-frame approval gates the video.** If a clip uses an end frame, generate the end frame, show it, and STOP. The video runs only after the user approves that exact frame.
6. **No end frame when a clip ends where it starts** (e.g. seated → bounce → seated). Use the start frame only.
7. **Never build on an unconfirmed result.** If a frame is wrong, drop it and rewrite from the original references. Once something is approved, freeze it; later fixes are single-change passes.
8. **Don't scrap clips over minor details.** Recommend a redo only for real problems: broken product geometry, wrong action, frozen people, morphing. Credits matter. Prefer the cheap patch technique (see frames-and-generation.md).
9. **Every finished clip:** download it to `products/<product>/clips/`, send it as a file right away, log it in the tracker as awaiting review, then commit and push. **Every concept gets stitched into ONE finished video** with `scripts/stitch.py`. Re-stitch whenever a clip changes.
10. **Track everything per product:** `tracker.md` (uploads + media IDs, frames and clips with job IDs, concepts, the user's calls) and `error-log.md` (every mistake + its fix). Read the error log before every generation.
11. **No competitor frames, logos, store names or real brand/book titles go into generations** (they get IP-flagged). Turn them into your own approved frames first, and describe looks instead of naming brands.

## Per-product pipeline

New product with a supplier link: follow `references/product-launch.md` end to end without being walked through it. Posted outlier: follow `references/split-testing.md`.


1. **Intake:** what it is, dimensions, exactly how it's used (every mechanical movement), supplier photos (save them in `supplier/`, upload to Higgsfield, log the media IDs) and the variants. Check the real size against the competitor's. Show true scale next to a hand.
2. **Validate:** run `scripts/teardown.py` on each competitor video. Record likes, comments, post date, why it went viral and which settings are taken, then write a go/no-go in the tracker. Quote the voice lines exactly.
3. **Brand:** name, then logo (use the user's if they send one), then box (lock it once approved). Watch for box references that show an open drawer: models copy them.
4. **Avatars per ICP:** use realistic human references. Approved avatar = the reference from then on.
5. **Body first:** build the reusable body (unboxing, in use, payoff) once. Hooks are swappable openers split-tested in front of it (3–5 hook concepts).
6. **Per concept:** master beat sheet, then start frames (compare to the competitor and quiz on body position, product placement and camera), then the user approves, then end frames only where the end state differs, then the user approves, then videos, then the user reviews, then stitch.
7. **Store (only when the user says "build the site"):** 2 clean square product images (never the 2.75-credit model), specs, store-config, theme zip, Theme Check, live clickable preview.

## Repo layout this skill expects

```
products/<product>/tracker.md, error-log.md, video-ideas.md
products/<product>/supplier/ frames/ clips/ brand/ reference/ store/
products/_template/   (copy of templates/ in this skill)
tools/ or <skill>/scripts/   stitch.py, teardown.py, add_voice_line.sh, build_store.py, shopify_theme/, store_preview/
```

## Scripts (bundled in `scripts/`)

| Script | Use |
|---|---|
| `stitch.py <out.mp4> clip1 clip2 ...` | Joins clips into one 720x1280 24fps video. Keeps each clip's audio; silent clips (Kling) borrow the first clip's ambience at 60%. |
| `teardown.py "<url or file>" <out_dir>` | Downloads with audio forced on (yt-dlp), transcribes with timestamps (Whisper), pulls frames every 0.5s plus one at each cut. Read the transcript and every cut frame. |
| `add_voice_line.sh <in> <out> "<line>" <start_s>` | Adds a free filmer voice line ("Hey ___, they're laughing at you") with Piper TTS, phone-mic EQ and ducking. Place it after the visible reaction. |
| `build_store.py <store-config.json>` | Builds a Shopify Online Store 2.0 theme zip from `shopify_theme/`. Strips empty-string values. Run it from the repo root so image paths resolve. |
| `frame_map.py <clips_dir> <video>` | Maps every frame of an edit back to source clip + time: exact cuts, jump cuts, speed-ups. |
| `text_plate.py <reel> <out.png> <t1,t2,...>` | Cuts the user's real text hook (font + Apple emojis) out of a posted reel as a transparent PNG. |
| `shot_frames.py <video> <start> <end> <out.jpg> [fps]` | Dense, time-labelled frames of one competitor shot → shot card → exact-copy prompt. |
| `edit_build.py <spec.json>` | Builds a 1080x1920 edit from exact segments (+ optional hook/CTA plates; no plates = no-text launch edit). |
| `store_preview/` | Theme Check, a local liquid render, and a composed one-page Home/Product preview to publish as a live link. |

Useful ffmpeg one-liners: see `references/frames-and-generation.md` → "QA and editing".

## Privacy and git

- The user's email and personal details never go to outside services.
- Commit and push after any session that adds media IDs, approvals, concepts or errors. Push only to the branch the user designates, and don't open PRs unless asked.
