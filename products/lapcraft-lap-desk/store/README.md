# Lapcraft Shopify theme

`lapcraft-theme.zip` is an Online Store 2.0 theme. Everything is editable in the Shopify theme editor.
Built from `store-config.json` with the skill's `build_store.py`; layout modeled on softheaven.shop (user's reference).
Live preview: https://claude.ai/artifact/9umfHipRUwdWbVhe6qbQQ1

## Upload
One-page store: the homepage (and collection/search pages) send visitors straight to the product page. The old home page sections are saved in `home-sections-backup.json` if you ever want them back.

1. Shopify admin > Online Store > Themes > Add theme > Upload zip file > `lapcraft-theme.zip` > Publish.
2. Products > Add product: "Lapcraft Lap Pillow", price **$99.99** (no fake compare-at price). Upload the 4 photos from `shopify-upload/` (also in `lapcraft-product-photos.zip`) in order (01 = clean product shot). The photos in `shopify-upload/not-in-gallery/` stay off the product gallery (user 2026-12-18).
3. Bundles: the "2 Lapcrafts" card shows 10% off ($179.98). Create the matching automatic discount: Discounts > Create > Amount off products > Lapcraft, 10%, minimum quantity 2. (Want exactly $179.99? Use a $19.99 fixed amount off instead and set the card's discount to match.)
4. Add-ons: create 2 products, $4.99 each, tag them `upsell`, handles **shipping-protection** and **priority-processing**. They show as tick-boxes in the buy box.
5. Navigation: menu `main-menu` (header) and `footer` (Shipping, Refund, Contact, Privacy).
6. Theme settings > Logo and favicon are built in already.

## Must edit / confirm before going live
- [x] Size confirmed by supplier 2026-12-18: 73 × 60 × 30 cm, 2.05 kg. Still confirm "memory foam" and "knit-texture cover" wording with your supplier.
- [ ] **Promises:** free US shipping, 30-day money-back guarantee, 1-3 days processing + 6-12 business days delivery. Keep only what's true and match your Shopify policies (Settings > Policies).
- [ ] **Shipping protection:** only sell it if you'll really reship/refund lost or damaged orders.
- [ ] **Video clips section** stays hidden until you upload videos in the theme editor (e.g. the viral unboxing).
- [ ] **Reviews** stay hidden until you have real reviews or a reviews app (Judge.me etc.). No fake reviews, counts or star ratings.
- [ ] "🔥 Going viral" / "As seen on Instagram" are fine while the reels are live; change them if that stops being true.
- [ ] Footer: add a support email (theme editor > Footer).

## Add the products (the theme zip can't include them)
Shopify keeps products separate from themes. Import them from `lapcraft-products-import.csv`:
1. Products → Import → choose `lapcraft-products-import.csv` → Upload and preview → Import products.
   This creates 3 products:
   - Lapcraft Lap Pillow, $99.99
   - Shipping protection, $4.99, tagged "upsell"
   - Priority processing, $4.99, tagged "upsell"
2. Open Lapcraft Lap Pillow → Media → drag in the 4 photos from `lapcraft-product-photos.zip`, in order 01–04.
3. On that product, check: Status = Active, Sales channels includes Online Store, Theme template = Default product.
4. For the 2-pack price: Discounts → Create discount → Amount off products → Automatic → 10% → Minimum quantity 2 → applies to Lapcraft Lap Pillow.
5. For free US shipping: Settings → Shipping and delivery → set the US rate to Free.
6. Check the wording on Shipping protection and Priority processing matches what you'll actually do.
