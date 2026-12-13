# Lessons by product (distilled error logs)

Turn the relevant lines into pre-flight questions and prompt negatives for any similar product.

## General patterns (apply to every product)
| Failure | Fix |
|---|---|
| Text alone can't fix geometry (e.g. both struts drawn behind one leg even with explicit LEFT/RIGHT wording) | **Give the model a picture:** add an approved frame with the correct fit as an image reference, and pick an angle where the geometry is visible (3/4 rear-side) |
| End states described only in text, so the video model invents poses (strap round the neck like a necklace, cable bunched, objects missing) | Keyframe-first: an approved end still, with the prompt listing every object and its final location |
| A reference image carries an unwanted state (the box reference showed the drawer half-open, so every reveal came out open) | Use a reference that shows exactly the wanted state (the closed box), or say what to ignore. Check each reference for stray elements |
| A start frame drifts in the first 1–1.5s | Trim it in the edit, or add an end still |
| Identical start and end frame, so the model freezes then hops | Use the start frame only, or a genuinely different approved end still |
| Kling asked for walking + re-sitting + tool handling in one clip, so the product morphs | Kling = ONE simple motion. Hands + tools + product together goes to Seedance |
| People frozen, or staring from frame 1 | A per-person, per-second timeline; onlookers notice only at the reaction beat |
| Jump cut mid-clip because the end frame isn't reachable or has a different camera/light | End frame from the same camera, physically reachable in the time |
| Real logos on background people's shoes or clothes | "plain unbranded sneakers/clothing" for everyone |
| Generated without a go / wrong item upscaled / ran video before the end frame was approved | See working-rules.md: price, quiz, gate |

## Wearable product (Legit Sit, a leg-strapped wearable chair)
- **Geometry:** an exoskeleton, with one rigid strut per leg strapped along the back of that leg and attached to that leg's shoe. Never standing on the ground like crutches, never an extra "third shoe" (the strut ends in a small foot tip centered behind the heel). Exactly two shoes. From the front only the pants, waist buckle and front straps show.
- **Sit height:** thighs parallel, knees 90°, locks there. Never lower.
- **Bounce:** already seated → stands (no jumping) → dips to ~45° → back. Feet flat the whole time, no hops.
- **Seated clips came out looking like a stool:** add the approved correct-fit frame as a reference plus "struts hidden behind the calves, nothing in front of the shins".
- **Clip-on close-up:** starts unbuckled → waist clip → each thigh strap wraps the front of the thigh and clicks into that leg's strut buckle. Never left dangling.
- **Strategy that worked:** ordinary places nobody runs (barber shop, ice fishing, warehouse, TSA). Filmer voice line: "Hey ___, they're laughing at you". Older people and tired workers as ICPs.
- Realistic props: a real wet perch with natural markings and slime sheen (not plastic). A fall = one leg plunges and the bucket tips beside him (doesn't fly).

## Bag / accessory with cords and straps (Gab Bag, a retro telephone purse)
- **Coiled cord never switches ends of the handset.** Root cause: lifting with the hand on the far side makes the handset cross over. Fix: lift with the hand on the cord side, gripping the end nearest the cord, straight up to the ear on that same side, never crossing the body. Write the sentence into every prompt.
- **Shoulder strap** stays clipped to the same two rings: one continuous strap, never detaches, swaps sides or passes through the body. Crossbody = over the head, resting on ONE shoulder, diagonal across the chest, purse at the opposite hip.
- **Inside cable is anchored:** one end is fixed inside the purse, and only the free plug end lifts out. It's short, smooth, traceable and colour-matched (pink). The plug visibly slides fully into the port, a connection chime plays and the lock screen lights up, given its own ≥1s beat.
- **Packing:** the prompt lists every object and where it ends (phone, lip gloss and water bottle inside; only the candle left on the vanity).
- **False-claim risk:** confirm product function (aux vs USB-C, working vs decorative) with the supplier before posting a demo.
- **Competitor format:** seated with the purse on the vanity/lap, not walking in. Quiz on this before building setting frames.

## Small home-decor product with packaging (Little Lit Co. mini book lamp)
- **True scale:** dollhouse-scale listings can be tiny (~2 in) vs the competitor's 4–9 in. Find the real variant and show its size next to a hand and books, or buyers feel misled.
- **Copy the competitor's frames** (setting, angle, framing, props, progression), then swap in your avatar, box and lamp and make it better. Generic descriptions of "a store" or "a shelf" were rejected.
- **Store hook** = ONE natural take: gasp → "Stop, no way!" → pan to our boxes on the shelf. The boxes-on-shelf frame is that take's END, not a separate clip. Leave the store's name and logo out (the text overlay names it).
- **Drawer box unboxing:** the sleeve stays flat and rigid. The drawer moves only while fingers visibly pull the knob, sliding straight out toward the camera. Nothing lifts or hinges like a lid.
- **Upright box (3-2-1 reveal):** closed, logo facing the camera, plain front. The drawer end is the BOTTOM, resting on the desk, so the drawer and knob are never visible. Shorter, gift-box proportions.
- **3-2-1 cloth reveal:** natural UGC at home (desk, bed, bookshelf corner), phone propped up, cloth off only on the last line. Use the talking-to-camera rules.
- **Shelf placement clips (Kling):** hand only, no sleeve; the lamp starts mid-air with a visible gap and shadow → set down → switch or pull chain → glow. No end frame needed.
- **Lit look:** light glows THROUGH the coloured glass, with soft multicolour pools on the shelf and spines. Unlit, the glass looks pastel and milky.
- **Shelf look:** wooden, lived-in but cute; a real reader's mix of creased paperbacks, special editions with sprayed edges, bookmarks and a mug. Not colour-sorted, no real titles or cover art.
- **Both variants in one video:** 3-2-1 → unbox A → shelf A → unbox B → shelf B, with body clips trimmed to ~2.5–3s to stay near 15–20s.

## Pet/apparel teardown (cat socks)
- Tuxedo-cat paw socks, with the cat reacting to the "paw" socks across family members. A 12s video, 6 shots, no speech, one held text line, and the caption "Comment 'Socks'…". Very high comment-to-like ratio (4.9%). Pattern: a real animal reaction plus a family/gift angle.

## Fold-up / roll-up product with a reveal (Latte Loop latte tote, 2026-12-11)

The opening took ~15 jobs to get right. What to do from the first generation:
- **Copy the reference, beat by beat.** Every proposed clip names the competitor time code it copies. If the competitor jump-cuts past a hard transformation (rolled → full bag), we jump-cut too; never invent an on-camera transformation the reference doesn't show.
- **Define product states from real frames** (rolled / open / folded) and quote them in every prompt. Never write "pouch" or "wallet" for a rolled bag.
- **Chain from real last frames** (Wan start_image), so the store, hands, sleeves and product stay identical.
- **References only hold what belongs in the shot** (stray wrapping paper in a still came through in the video).
- **No Genjutsu on text-burned or soft competitor footage**: the quality drops, and the product swap can still come out wrong.
- **Cheapest model that can do the motion**: Wan for one-motion clips; Seedance only for acting or reactions.
- **Draft stitch + cut-point sheet every 2 clips** to catch continuity gaps early.
