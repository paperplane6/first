# Lapcraft Shopify theme

`lapcraft-theme.zip` is an Online Store 2.0 theme. Everything is editable in the Shopify theme editor.
Built from `store-config.json` with the skill's `build_store.py`; layout modeled on softheaven.shop (user's reference).
Live preview: https://claude.ai/artifact/9umfHipRUwdWbVhe6qbQQ1

## Upload
1. Shopify admin > Online Store > Themes > Add theme > Upload zip file > `lapcraft-theme.zip` > Publish.
2. Products > Add product: "Lapcraft Lap Pillow", price **$99.99** (no fake compare-at price). Upload the 9 photos from `shopify-upload/` in order (01 = clean product shot).
3. Bundles: the "2 Lapcrafts" card shows 10% off ($179.98). Create the matching automatic discount: Discounts > Create > Amount off products > Lapcraft, 10%, minimum quantity 2. (Want exactly $179.99? Use a $19.99 fixed amount off instead and set the card's discount to match.)
4. Add-ons: create 2 products, $4.99 each, tag them `upsell`, handles **shipping-protection** and **priority-processing**. They show as tick-boxes in the buy box.
5. Navigation: menu `main-menu` (header) and `footer` (Shipping, Refund, Contact, Privacy).
6. Theme settings > Logo and favicon are built in already.

## Must edit / confirm before going live
- [ ] **Size is a placeholder:** 28.7 × 23.6 × 11.8 in (73 × 60 × 30 cm), taken from competitor listings. Confirm with your supplier. Same for "memory foam" and "knit-texture cover".
- [ ] **Promises:** free US shipping, 30-day money-back guarantee, 1-3 days processing + 6-12 business days delivery. Keep only what's true and match your Shopify policies (Settings > Policies).
- [ ] **Shipping protection:** only sell it if you'll really reship/refund lost or damaged orders.
- [ ] **Size chart image** (`shopify-upload/09_C3_size.jpg`) uses the placeholder size: remake it if your supplier's size differs.
- [ ] **Video clips section** stays hidden until you upload videos in the theme editor (e.g. the viral unboxing).
- [ ] **Reviews** stay hidden until you have real reviews or a reviews app (Judge.me etc.). No fake reviews, counts or star ratings.
- [ ] "🔥 Going viral" / "As seen on Instagram" are fine while the reels are live; change them if that stops being true.
- [ ] Footer: add a support email (theme editor > Footer).
