# Current state of the business (snapshot 2026-12-13)

Organic-only (no paid ads) Shopify dropshipping. Content is AI-generated UGC (Higgsfield) posted on TikTok/Instagram, up to ~10 posts a day per product. Every product has its own folder: `products/<product>/tracker.md` (media/job IDs, approvals, teardowns), `error-log.md` (mistakes + fixes, read before every generation) and `video-ideas.md` (beat sheets, hooks, edit rounds).

## Priorities right now
1. **Wolkenstift (puffy pens, Germany, German content), the cash cow.** About $3.5k per million views. Making all-new clips for hooks and showcase, then ~20 edit variations.
2. **Fairway Optik (golf glasses), rebrand to the US golf niche in English.** Not converting in Germany. The golf niche converts ~$40k per million views. Needs the new orange-glasses product image, then English clips and a US account.
3. **New product: car back-seat air mattress.** Competitors at 9M / 6M / 3M / 1M views. Angles being scored: US fishing (open), Germany (new country), dog car-sickness (comment-police risk). Run the product-selection scorecard before any credits.
- **Paused:** monster slippers (Knutschmonster). Older products (Legit Sit wearable chair, Gab Bag phone purse, cat socks, book lamp and others) are lessons, not active.

## Wolkenstift: what wins (own Instagram data)
| Format | Best views | Text hook |
|---|---|---|
| **Coffee prank** (mom pours coffee on the kid's drawing → kid devastated → gift redemption = the pens → cupcake colour + dryer puff → Advent-wreath finger pokes) | **266K** | „MÄDCHEN-MAMAS, bitte hasst mich nicht.. 🤩💕" + sound "It's the Most Wonderful Time of the Year" |
| Kid 3-2-1 (kid behind the page with a hair dryer, "Drei, zwei, eins!", it puffs, awe) | 130K | „Zeig das NICHT einer Mama mit Kindern, die gern malen 🙈" |
| Mom cloth 3-2-1 (towel over the box, "Drei, zwei, eins!", whip-off reveal) | 94.9K | Zeig das NICHT… |
| Siblings 3-2-1 | 75.7K | Zeig das NICHT… |
| POV unicorn puff opener | 29K | „JUNGS-MAMAS, ihr werdet mich lieben.. 🤩💙" |
Flops (under ~6K): store walk-ins, microwave hook, hold-up-first, top-down kid face, cream-knit mom, toddler slime, exact reposts (suppressed).
**Winning body:** hook (1.8–4s) → unboxing jump cut (~1.75s) → 3–4 POV colour→dryer-puff clips (1–2s each, kid's hands flat either side, adult hand brings the dryer from top right) → ONE payoff (finger squish/pokes), 12.5–16s total. CTA in text at ~7.9–11s: „Kommentiere „MALEN", wenn du sie haben willst".
**Product truth:** shipped pens have white tips, coloured barrels printed "POPCORN PEN" and caps; the puff is LOW (1–2 mm) with a fine grainy texture, never thick blobs; it's activated with a hair dryer (never a spray bottle); every inked area including black outlines puffs. The locked box is "box v3" (in the tracker).
**Editing style:** TikTok Classic font, white with black outline, centred 12–20% from the top, text ends with ".." + 2 emojis. Text plates are cut from the user's own posted reels (`text_plate.py`), never re-rendered.

## Numbers that decide products (see product-selection.md)
Revenue ≈ views (millions) × $ per million views. Target ~$100k from a product. At $3k/M that's ~33M views; at $40k/M (golf) 2.5M. Test gate: ~30 posts; keep going if several clear ~1M (DE) / ~3M (US); rethink if everything stays under ~300k.

## Tools and accounts
- **Higgsfield** (MCP connector) for all images and video. Costs: Wan 3.0 4s = 6 cr / 5s = 7.5; Seedance 2.5 4s = 28 / 5s = 35; MAGI 5s = 12.5; GPT Image medium = 1, high = 1.25.
- **Shopify** stores per product (theme zips built from `scripts/shopify_theme/`). Credentials live only in environment variables; never print, log or commit them.
- **Product finder bot** (Apify + Telegram, GitHub Actions). v2 (TikTok + Instagram, fresh posts ≤7 days, sellers posting 2+ times in 24h) is built on a branch but not live; needs Apify credit.
