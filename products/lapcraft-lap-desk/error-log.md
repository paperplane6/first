# <Product> — Error Log

| Date | What went wrong | Fix / rule now | Shot / job ID |
|---|---|---|---|

## Watch-outs (before generation)
- S1: twine bow and ripping were dropped (2026-12-14) because AI video often tangles string and fingers; the proven foil + X cut is used instead.
- Product ref v1 (2026-12-14): the bottle pocket came out as a stiff, round, built-in cup holder that sticks out. In all 3 competitor reels it is a SOFT fabric slip pocket on the outer side of the leg, same honeycomb fabric, flat when empty, that only stretches round around a bottle. Fix (user 2026-12-14): the two pockets are IDENTICAL, both the same flat phone-style slip pocket, one on the outer side of each leg. What goes in them is the avatar's choice (phone, water bottle, yarn balls). Evidence: `reference/product/competitors_bottle_pocket.jpg`.
- S1 start frame v1 (2026-12-14): the box is too small and flat. In the 3M reference the box fills ~95% of the frame width, is tall and boxy (its front side visible, a big puffy wrap), and the view is top-down but tilted slightly forward. Ours fills ~75% and reads as a thin flat package from straight above. Fix: make the box fill nearly the whole width, deep/tall with its front side showing, slight forward tilt. Evidence: `frames/_S1_scale_compare.jpg`.
- Clip A v1 (2026-12-14), REJECTED: movements did not follow the reference (cut started at the bottom, not from the top-left corner by an arm from the upper right), and the END was wrong: a rounded travel-neck pillow with the opening facing down in white tissue paper. Reference end: big boxy U pillow filling the box, opening facing RIGHT, nested in black paper. The squeeze was fine. Fix: build an approved END frame from the reference 4.85s + the locked product ref, then run Wan 3.0 start_image + end_image, copying every movement in `reference/S1_frames/MOVEMENTS.md`.
