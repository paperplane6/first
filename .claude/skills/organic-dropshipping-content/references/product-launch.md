# New product launch: automated pipeline (user's rule, 2026-12-07)

The user sends a supplier link (and competitor links). Claude runs the whole pipeline without being walked through it. The user only does three things: give price go-aheads, approve results, and add text hooks in the app.

Several products can launch at the same time. Keep one folder per product, and run their steps in parallel where nothing depends on the other product.

## 1. Intake (free)
- Copy `products/_template/` to `products/product-N-<slug>/`.
- From the supplier link, Claude collects these itself (never ask the user to screenshot or download):
  - title, price, variants, dimensions, materials
  - exactly how it's used
  - every listing image (`ae01.alicdn.com` / `aliexpress-media.com` URLs in the page or JSON)
- Save the originals in `supplier/`.
- Pick the single cleanest image of the product: whole product, sharpest, least text or watermark. Upload it to Higgsfield and log its media ID.

## 2. Product-only reference image FIRST (price first)
- If the supplier photo shows the product on a person, animal or prop, first make ONE clean image of the product alone (e.g. a cat onesie without the cat). Use a white or neutral background, every part present, exact shape, color, print and details.
- No logos, watermarks, Chinese text or supplier branding.
- Use a cheap edit model (quote first; never the 2.75-credit GPT Image model for product images).
- Once the user approves it, this image is the product's base truth. Every later product photo, frame and video uses it as the product reference.

## 3. More product photos: ONLY after the content gets a green light (user's rule, 2026-12-07)
- At launch, the ONE product-only image from step 2 is all we make. No hero, angles or on-body shots yet.
- When the content signals are good and the user says "build the site", generate 1-3 more product photos from the approved product-only image. That means a white-background hero (square 1:1), and in-use/scale shots where they fit. Price first, one per shot, product only, nothing extra.
- Log job IDs under "Store images".

## 4. Competitor teardown (free)
- Run `scripts/teardown.py` on every competitor link. Record views/likes/comments, post date, why it went viral, the exact voice lines, which settings are taken, and how the product is used step by step.
- Write the go/no-go in the tracker. Also flag policy or "comment police" risk.
- **Shot-match prompting (user's rule, 2026-12-07):** for every competitor shot we copy (especially product demos like loading, unboxing, putting on):
  1. Run `scripts/shot_frames.py <video> <start> <end> <sheet.jpg> 5` and read it 0.2s at a time.
  2. Write a SHOT CARD covering:
     - camera (POV or third person, height, angle, distance, handheld drift)
     - framing (where the product sits)
     - setting and background
     - light
     - wardrobe, hands and jewelry
     - product orientation
     - every hand movement with timestamps, including the count of taps and pushes
     - cut points
  3. Write the prompt straight from the shot card, in time order with second-by-second beats.
  4. Split anything with 2 big movements into 2 clips (one clear job per clip).
  5. Save the shot cards + prompts in `video-ideas.md` before generating.
- **Note the competitor's edit beats:** shot length per cut, where the hook lands, speed-ups, where the product first appears. These set our cut timing.

## 5. Clips (price first)
- Script our better version: a different setting, ICP or hook, following the viral structure in `video-playbook.md`.
- Show the beat sheet, quote credits, wait for the go.
- Deliver every clip as it finishes: download, send, commit.

## 6. First edits: 5-6 videos, NO TEXT
- Once clips exist, edit 5-6 videos with `scripts/edit_build.py`, copying the competitor's beat timing (or the user's style from `split-testing.md` once they have posted reels for this product). Mix them as a first test:
  - different visual hooks in front of the same body
  - 1-2 different bodies
  - at least 2 different concepts
- **No text hooks, no CTA plates, no rendered text.** The user writes and adds the text in the app (Apple text and emojis).
- Name them `NN_LAUNCH_<concept>_<variant>__SOUND-<suggestion>.mp4` and add `POSTING_ORDER.md` with a text-hook idea column (ideas only; the user decides).
- Status: ⏳ AWAITING YOUR REVIEW.
- After the user posts them, the product moves into the outlier split-test loop (`split-testing.md`).

## 7. Store (only when the user says "build the site")
See `store-site.md`. The product photos from step 3 are reused.

## Launch delivery: one video with every approved clip (user rule, 2026-12-11)
When the user says "everything in one video", stitch EVERY approved clip of the product (hooks, body, showcase) into `products/<product>/clips/<PRODUCT>_LAUNCH_ALL.mp4` with `tools/stitch.py`, no text, and send it. The user edits and split-tests in CapCut. No new generations until the product shows the right signal and the user brings back test data; the next round is built from that data.
