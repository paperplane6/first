# Store preview + Theme Check

Used by the store-site workflow (CLAUDE.md §9b): every website delivery gets a live, clickable preview link, not screenshots.

1. `npm i @shopify/theme-check-node liquidjs` in a scratch folder, then unzip the theme to `<scratch>/theme`.
2. Theme Check: `node theme_check.mjs <scratch>/theme` (fix every ERROR; Google Fonts RemoteAsset warnings are fine).
3. Render: `node render.mjs <scratch>/theme index preview-index.html` and `... product preview-product.html`.
   It's a local approximation of Shopify's renderer with a sample product ($49.99 / $89.99) and optional clip files `assets/clipN.mp4` for the Video clips section.
4. Compose a single page with a Home / Product toggle (hash `#home` / `#product`), inline the CSS + JS, intercept add-to-cart with a "preview only" note, then publish it as a private Artifact with the images/clips in `files`.
   Legit Sit preview: https://claude.ai/artifact/62AwiBKjX2XyzWsJ9RLSSg
   Add-ons: pass `"addons":[{"handle","title","price"}]` in preview.json so upsell tick-boxes render (all_products).
