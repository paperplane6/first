# <Product> — Error Log

| Date | What went wrong | Fix / rule now | Shot / job ID |
|---|---|---|---|

## Watch-outs (before generation)
- S1: twine bow and ripping were dropped (2026-12-14) because AI video often tangles string and fingers; the proven foil + X cut is used instead.
- Product ref v1 (2026-12-14): the bottle pocket came out as a stiff, round, built-in cup holder that sticks out. In all 3 competitor reels it is a SOFT fabric slip pocket on the outer side of the leg, same honeycomb fabric, flat when empty, that only stretches round around a bottle. Fix (user 2026-12-14): the two pockets are IDENTICAL, both the same flat phone-style slip pocket, one on the outer side of each leg. What goes in them is the avatar's choice (phone, water bottle, yarn balls). Evidence: `reference/product/competitors_bottle_pocket.jpg`.
- S1 start frame v1 (2026-12-14): the box is too small and flat. In the 3M reference the box fills ~95% of the frame width, is tall and boxy (its front side visible, a big puffy wrap), and the view is top-down but tilted slightly forward. Ours fills ~75% and reads as a thin flat package from straight above. Fix: make the box fill nearly the whole width, deep/tall with its front side showing, slight forward tilt. Evidence: `frames/_S1_scale_compare.jpg`.
- Clip A v1 (2026-12-14), REJECTED: movements did not follow the reference (cut started at the bottom, not from the top-left corner by an arm from the upper right), and the END was wrong: a rounded travel-neck pillow with the opening facing down in white tissue paper. Reference end: big boxy U pillow filling the box, opening facing RIGHT, nested in black paper. The squeeze was fine. Fix: build an approved END frame from the reference 4.85s + the locked product ref, then run Wan 3.0 start_image + end_image, copying every movement in `reference/S1_frames/MOVEMENTS.md`.
- Clip B v1 (2026-12-14), REJECTED: when the pillow lands on her lap it deflates into a soft, rounded nursing-pillow shape; the product must stay the rigid boxy U from the reference frames. Also the reference has a hard CUT at 5.9s (close lap slide → wide laptop shot); we merged them into one take. Fix: copy the reference 1:1 (only avatar + background change): B1 = close lap slide with an approved END frame (rigid U resting on her lap, built from ref 5.85s) so the shape is locked; B2 = separate wide shot from ref 5.9–7.0s with the crochet in place of the laptop. Evidence: `reference/S2_frames/REF_S2S3_sheet.jpg` vs `OURS_clipB_v1_sheet.jpg`.

## 2026-12-14: Clip B2 v1, crochet hook warped
- **What happened:** In the B2 wide clip the crochet hook warped/bent as she set the blanket down. The start frame had the hook already in her hand, so the video had to move a thin rigid object through the set-down motion.
- **User fix:** Set the fabric down first, THEN she pulls the hook out from her lap.
- **Rule:** Keep thin rigid tools (hooks, needles, pens) out of the hands during a set-down motion. Start frames show the fabric alone; the tool appears in its own simple, separate move.

## 2026-12-14: Clip B2 v2, hook still drops and the pose looks stiff
- **What happened:** v2 (same start frame, the hook "drops into her lap" then she pulls it out) still dropped and glitched the hook. She also sat upright and stiff with the desk held away from her.
- **User fix:** Start over. She leans back against the couch, the lap desk is pushed up snug against her, and she is already crocheting (no set-down, no pick-up). Natural sounds only: crocheting and sitting, no music.
- **Rule:** For craft payoffs, start mid-activity with the tool already in hand. Avoid set-down or pick-up moves with thin tools. Avatars sit relaxed (leaning back, desk snug), never stiff and upright.

## 2026-12-14: B2 frames v2/v3, couch looked off and too cinematic
- **What happened:** v3 stretched the whole couch so it looked funny, and the frames had a glossy, cinematic AI look unlike the reference's casual phone footage.
- **User fix:** Extend ONLY the seat cushion she sits on, so her feet hang a little off the floor and it still looks real. Everything should look shot on an iPhone 17 Pro Max, not cinematic.
- **Rule:** Every frame prompt asks for a casual iPhone 17 Pro Max look: natural light, true colors, deep focus, no bokeh, no film grade or glow. Use the masked reference frame as a look reference. Change furniture only locally, never stretch whole objects.

## 2026-12-14: C2 start frame v1, body and hand on the wrong side
- **What happened:** v1 framed her torso square to the camera with the hand coming in like C1. In the reference, the camera switches to her other (left) side for the second pocket: torso turned at the upper left, LEFT hand reaching down from the upper right.
- **Rule:** When a reference cuts to the other side of the product, copy which side the camera is on, which hand she uses and where her body sits. Say all three in the prompt, and use the reference frame that shows the hand most clearly.

## 2026-12-14: Clip E v1, crocheting looks fake (no loops form)
- **What happened:** Her hands moved the hook, but no loops were created, so it didn't read as real crocheting.
- **User fix:** The loops must show. A new loop has to start and finish so it looks authentic.
- **Rule:** For any crochet or knit action, write out the real stitch step by step: hook into the stitch, yarn over, pull a loop through (a loop visibly appears on the hook), yarn over again, pull through, and the new stitch tightens onto the edge. Ask for a slow, natural, readable pace (still real time) and a hook and yarn big enough to see.
- **Update (E v2):** Writing the stitch out step by step did not help; still no real loops. Conclusion: Wan 3.0 cannot reliably render a close-up crochet stitch. Do not spend more credits retrying it. In close-ups, use actions with no stitch detail (smoothing or lifting the finished piece), or crafts that read easily on video (sketching, diamond painting).
