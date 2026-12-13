# Split testing an outlier + exact-style editing (user's framework, 2026-12-07)

Editing is done locally with ffmpeg: free, no credits. Proven on Wolkenstift (puffy pens) and Fairway Optik (golf glasses).

## When to run it
A posted video becomes an outlier (clearly more views than the rest). The user sends the posted reels (Drive link or files) and a views screenshot.

## Step 1: Read the numbers
- Save posted reels to `products/<p>/posted/<platform>/` as `G01.mp4…` (oldest first) plus `index.txt` and the views screenshot.
- Write `posted/<platform>/ANALYSIS.md`: a views table, the outliers, and for each reel its hook text, hook shot, body cuts, sound and CTA timing.
- Say which phase we're in and which variables are locked.

## Step 2: Map the user's exact edit (every second counts)
- `python3 scripts/frame_map.py products/<p>/clips posted/<platform>/G05.mp4 …`
- The output gives each cut as `out t0-t1 ← clip in s0-s1`. From it read off:
  - **Jump cuts:** the same clip, but the in-time skips forward. The user cuts out AI glitches this way, e.g. the pull-out freezes, then it's already halfway out.
  - **Speed changes:** the in-span differs from the out-span, e.g. 1.78x.
  - **Hook length and beat timing.**
- Write each reel's segment list into ANALYSIS.md. These lists are the source of truth for every rebuild: copy them exactly, never "about right".

## Step 3: Text = the user's own plates (never render text or emojis)
- The user's text is the TikTok/IG "Classic" font with Apple emojis. Rendered text and Noto/Android emojis look wrong, so they're banned.
- Cut each hook and CTA out of a posted reel with:
  `python3 scripts/text_plate.py <reel.mp4> text-plates/plate_<NAME>.png <8-12 timestamps across different cuts>`
- Pick timestamps only while that text is on screen. Find the exact second a CTA switches in (e.g. 7.9s, not on a cut).
- Check each plate on green and on magenta at full size.
- Log every plate in `text-plates/README.md` with its exact text and source reel.
- **New hook text the user hasn't posted yet:** the user types it in the app, saves without posting and sends the file, then cut it with text_plate.py.
- **Brand-new products (no posted reels yet): edits have NO text at all.** The user adds the text hooks in the app.

## Step 4: Phase-1 batch (~10 edits, one variable at a time)
Change ONE variable per edit against the outlier and keep everything else identical:

1. **Text hook:** the outlier's cuts with another hook plate.
2. **Visual hook:** a new opening shot (1-3s), then the outlier's body and text.
3. **Body:** the outlier's hook, then a different B-roll body (often another winner's body).
4. **Sound:** an identical edit, labelled `SOUND-NEW-TEST`. The user picks a trending sound in the app.
5. **Concept:** a new hook format (3-2-1, store shot, gifting, idea vs product…), then the outlier's body.

Plus at least **2 brand-new concepts every day**, built on the current best locked text and sound.

## Step 5: Build
- One spec JSON per edit, then run `python3 scripts/edit_build.py spec.json`.
- Output is 1080x1920, 30fps, crf18. Segments are `[clip, in, out(, speed)]`.
- **Hook timing:**
  - `hook` plate shows until `hook_end`.
  - `cta` plate shows from `cta_t`.
  - `cta: null` with `hook_end` = the hook stays the whole video.
  - No CTA if the outlier had none.
- **Crop white bands and letterboxing** with `crop` (e.g. `crop=992:1764:44:156,`), then fill 9:16.
- **Retired clips are never used again.** Log them in the error log (e.g. old box, retired avatar, scratched clips).

## Step 6: Deliver
- Files go to `products/<p>/edits/roundN/`, named:
  `NN_<outlier>_<variable>_<variant>__SOUND-<outlier|NEW-TEST>.mp4`
  (e.g. `01_G05_texthook_weihnachtsgeschenk__SOUND-G05.mp4`). NN = posting order.
- Write `POSTING_ORDER.md`: a table with #, file, what changes, which sound to use.
- Log the round in `video-ideas.md`. Status: ⏳ AWAITING YOUR REVIEW.
- Send each file, then commit and push.

## Next phases
- Read the data, then LOCK the winning variable. Test the remaining ones with the locked ones held fixed, narrowing down to 1 variable.
- Text hooks can be tested down to a single emoji.
- Before every batch: review the posted numbers, name the outliers, state the phase and the locked variables, then propose the ~10 variants.

## Edit rules from the user (2026-12-10, Wolkenstift round 3)
- ONE payoff per video, always the last clip. It has to match the body: paper drawings → kids hold up the pages; shirt body → kid touches the puffy shirt. Never mix paper and shirt in one body.
- Wearing/touching clips are cut right after the touch; no raised hands except as the final payoff of a contrast concept (tie-dye).
- Retention first: ~10–13s, short colour → jump to puff, box clip ~1.75s, no repeated payoffs, no dragging.
