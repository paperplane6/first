# Store site: logo → product images → specs → Shopify theme zip → live preview

Run this only when the user says "build the site". Output goes in `products/<product>/store/`.

1. **Logo:** use the user's upload (log the media ID). If there's none, quiz: user sends it / Claude designs one (price first) / text wordmark for now.
2. **Product images:** 2 by default, price first, one per shot. **Never use the 2.75-credit GPT Image model for product images.** Compare other models and quote first. (a) White-background hero with every part visible. (b) On-body/in-use shot on a clean studio background. **Square 1:1.** The product must match the supplier photos exactly, with no logos, text, watermarks or Chinese text, and must not look like AliExpress. Save to `store/images/` and log the job IDs.
3. **Specs:** take them from the supplier listing or the competitor link. "Use web specs for now" means placeholders: no placeholder note on the site, but list them on the README must-edit checklist and in the tracker.
4. **Theme:** copy `templates/store-config.example.json` to `store/store-config.json` (colors, fonts, announcement bar, hero, benefits, buy box, how it works, video clips, comparison, specs, reviews, FAQ, CTA). Then run `python3 <skill>/scripts/build_store.py products/<product>/store/store-config.json` from the repo root. It outputs `<slug>-theme.zip` (Online Store 2.0, everything editable in the Shopify editor).
5. **QA before sending:**
   - Run Shopify Theme Check (`scripts/store_preview/theme_check.mjs`) and fix every ERROR.
   - **No `"default": ""` anywhere in a schema.** Shopify's upload silently rejects the whole section, and Theme Check doesn't catch it. Symptoms: home page shows "Page not found" and "Liquid error: 'footer' is not a valid section type". The builder now strips empty strings, but never write them in a schema.
   - **Labels and info ≤ 70 characters.** Same silent rejection.
   - Don't hide content behind reveal animations (opacity 0 until JS runs). Use transform only.
   - Scope sticky add-to-cart bars per section.
   - Render the local preview and look at desktop and phone screenshots at full size. The buy box sits right under the hero.
6. **Honesty:** no fake reviews, review counts, star ratings or fake scarcity. The reviews section stays hidden until it has real reviews or a reviews app. Free shipping, guarantee and shipping-time claims go on the must-edit checklist. Trust badges under checkout use plain names. Mark anything to "confirm with your supplier".
7. **Deliver:**
   - Send the zip and `store/README.md` (upload steps + must-edit checklist).
   - Send a **live, clickable preview link** (home + product page, works on phone). **Always a real interactive preview, never just screenshots.**
   - Build the preview by composing one page with a Home/Product toggle (`store_preview/compose.py`), inlining CSS/JS, intercepting add-to-cart with a "preview only" note, and publishing it as a private web page/artifact.
   - Then commit and push.

## README must-edit checklist (template)
- Specs are placeholders → confirm with the supplier.
- Promises (free shipping, 30-day guarantee, ships in 1–3 days) → keep only the real ones and match the Shopify policies.
- Logo and favicon built in (Theme settings > Logo).
- Video clips section is hidden until a video is uploaded.
- Reviews are hidden until real reviews or an app exist; leave the rating line blank.
- Footer: support email plus a "footer" menu (Shipping, Refund, Contact, Privacy). Header uses "main-menu".
