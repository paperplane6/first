/* Single Product Pro: theme behavior (no dependencies). */
(function () {
  'use strict';

  function formatMoney(cents) {
    var format = window.themeMoneyFormat || '${{amount}}';
    /* Use the shopper's currency (Shopify Markets): derive the format from a sample rendered with the money filter */
    var sample = window.themeMoneySample;
    if (sample) {
      var pats = [[/1\.234\.567,89/, '{{amount_with_comma_separator}}'], [/1,234,567\.89/, '{{amount}}'],
        [/1'234'567\.89/, '{{amount_with_apostrophe_separator}}'], [/1 234 567,89/, '{{amount_with_comma_separator}}'],
        [/1\.234\.568/, '{{amount_no_decimals_with_comma_separator}}'], [/1,234,568/, '{{amount_no_decimals}}']];
      for (var k = 0; k < pats.length; k++) { if (pats[k][0].test(sample)) { format = sample.replace(pats[k][0], pats[k][1]); break; } }
    }
    var value = (Number(cents) || 0) / 100;
    function withDelims(n, decimals, thousands, decimal) {
      var parts = n.toFixed(decimals).split('.');
      parts[0] = parts[0].replace(/\B(?=(\d{3})+(?!\d))/g, thousands);
      return parts.join(decimals ? decimal : '');
    }
    return format.replace(/\{\{\s*(\w+)\s*\}\}/, function (_, key) {
      switch (key) {
        case 'amount_no_decimals': return withDelims(value, 0, ',', '.');
        case 'amount_with_comma_separator': return withDelims(value, 2, '.', ',');
        case 'amount_no_decimals_with_comma_separator': return withDelims(value, 0, '.', ',');
        case 'amount_with_apostrophe_separator': return withDelims(value, 2, "'", '.');
        default: return withDelims(value, 2, ',', '.');
      }
    });
  }

  /* Delivery date window (business days, skips weekends + 25/26 Dec + 1 Jan) */
  document.querySelectorAll('.js-delivery').forEach(function (el) {
    var out = el.querySelector('.js-delivery-text');
    var min = parseInt(el.getAttribute('data-min'), 10), max = parseInt(el.getAttribute('data-max'), 10);
    if (!out || !min || !max) return;
    function addBiz(n) {
      var d = new Date();
      while (n > 0) {
        d.setDate(d.getDate() + 1);
        var wd = d.getDay(), md = (d.getMonth() + 1) + '-' + d.getDate();
        if (wd !== 0 && wd !== 6 && md !== '12-25' && md !== '12-26' && md !== '1-1') n--;
      }
      return d;
    }
    try {
      var lang = document.documentElement.lang || undefined;
      var fmt = { weekday: 'short', day: 'numeric', month: 'short' };
      out.textContent = el.getAttribute('data-prefix') + ' ' + addBiz(min).toLocaleDateString(lang, fmt) + ' ' + el.getAttribute('data-join') + ' ' + addBiz(max).toLocaleDateString(lang, fmt);
    } catch (e) {}
  });

  /* Announcement bar rotation */
  document.querySelectorAll('.js-announcement').forEach(function (track) {
    var items = track.querySelectorAll('.announcement__item');
    if (items.length < 2) return;
    var i = 0;
    setInterval(function () {
      items[i].classList.remove('is-active');
      i = (i + 1) % items.length;
      items[i].classList.add('is-active');
    }, 4000);
  });

  /* Product buy boxes */
  document.querySelectorAll('[data-product]').forEach(function (root) {
    var jsonEl = root.querySelector('.js-product-json');
    var product = jsonEl ? JSON.parse(jsonEl.textContent) : null;
    var form = root.querySelector('form.product-form');
    var idInput = root.querySelector('.js-variant-id');
    var selects = root.querySelectorAll('.js-option');
    var mainImg = root.querySelector('.js-gallery-main');
    var thumbs = root.querySelectorAll('.gallery__thumb');
    var sticky = (root.parentElement && root.parentElement.querySelector('.js-sticky-atc')) || null;

    var dots = root.querySelectorAll('.gallery__dot');
    var galIdx = 0;
    thumbs.forEach(function (t, i) { if (t.classList.contains('is-active')) galIdx = i; });
    function setMain(src, activeBtn) {
      if (!mainImg || !src) return;
      mainImg.removeAttribute('srcset');
      mainImg.src = src;
      thumbs.forEach(function (t, i) {
        var on = t === activeBtn;
        t.classList.toggle('is-active', on);
        if (on) { galIdx = i; if (t.scrollIntoView && t.parentElement) t.parentElement.scrollTo({ left: t.offsetLeft - t.parentElement.clientWidth / 2 + t.clientWidth / 2, behavior: 'smooth' }); }
      });
      dots.forEach(function (d, i) { d.classList.toggle('is-active', i === galIdx); });
    }
    function galGo(step) {
      if (!thumbs.length) return;
      var n = (galIdx + step + thumbs.length) % thumbs.length;
      var b = thumbs[n];
      if (mainImg) { mainImg.classList.remove('is-swipe-l', 'is-swipe-r'); void mainImg.offsetWidth; mainImg.classList.add(step > 0 ? 'is-swipe-l' : 'is-swipe-r'); }
      setMain(b.getAttribute('data-full'), b);
    }
    thumbs.forEach(function (btn) {
      btn.addEventListener('click', function () { setMain(btn.getAttribute('data-full'), btn); });
    });
    var gMain = root.querySelector('.gallery__main');
    var gPrev = root.querySelector('.js-gallery-prev'), gNext = root.querySelector('.js-gallery-next');
    if (gPrev) gPrev.addEventListener('click', function () { galGo(-1); });
    if (gNext) gNext.addEventListener('click', function () { galGo(1); });
    if (gMain && thumbs.length > 1) {
      var sx = 0, sy = 0, tracking = false;
      gMain.addEventListener('touchstart', function (e) { var t = e.touches[0]; sx = t.clientX; sy = t.clientY; tracking = true; }, { passive: true });
      gMain.addEventListener('touchend', function (e) {
        if (!tracking) return; tracking = false;
        var t = e.changedTouches[0], dx = t.clientX - sx, dy = t.clientY - sy;
        if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy) * 1.2) galGo(dx < 0 ? 1 : -1);
      }, { passive: true });
      gMain.setAttribute('tabindex', '0');
      gMain.addEventListener('keydown', function (e) {
        if (e.key === 'ArrowRight') { e.preventDefault(); galGo(1); }
        if (e.key === 'ArrowLeft') { e.preventDefault(); galGo(-1); }
      });
    }

    /* Quantity */
    var qty = root.querySelector('.js-qty');
    var minus = root.querySelector('.js-qty-minus');
    var plus = root.querySelector('.js-qty-plus');
    if (qty && minus && plus) {
      minus.addEventListener('click', function () { qty.value = Math.max(1, (parseInt(qty.value, 10) || 1) - 1); });
      plus.addEventListener('click', function () { qty.value = (parseInt(qty.value, 10) || 1) + 1; });
    }

    /* Quantity bundles (1/2/3 packs of one product, no variants) */
    var qtyCards = root.querySelectorAll('.js-qty-bundle');
    var bundleQty = root.querySelector('.js-bundle-qty');
    function applyBundle(radio) {
      if (!radio) return;
      var total = parseInt(radio.getAttribute('data-total'), 10) || 0;
      var compare = parseInt(radio.getAttribute('data-compare'), 10) || 0;
      if (bundleQty) bundleQty.value = radio.value;
      var onSale = compare > total;
      document.querySelectorAll('[data-price]').forEach(function (el) { el.textContent = formatMoney(total); });
      root.querySelectorAll('[data-compare]').forEach(function (el) { el.hidden = !onSale; if (onSale) el.textContent = formatMoney(compare); });
      root.querySelectorAll('[data-save]').forEach(function (el) { el.hidden = !onSale; });
      root.querySelectorAll('[data-save-amount]').forEach(function (el) { if (onSale) el.textContent = formatMoney(compare - total); });
      root.querySelectorAll('.bundle').forEach(function (card) { card.classList.toggle('is-active', card.contains(radio)); });
    }
    qtyCards.forEach(function (radio) { radio.addEventListener('change', function () { applyBundle(radio); }); });

    if (!product || !product.variants) return;
    var current = product.variants.find(function (v) { return String(v.id) === String(idInput && idInput.value); }) || product.variants[0];

    function render(variant) {
      if (!variant) return;
      if (idInput) idInput.value = variant.id;
      var onSale = variant.compare_at_price && variant.compare_at_price > variant.price;
      document.querySelectorAll('[data-price]').forEach(function (el) { el.textContent = formatMoney(variant.price); });
      root.querySelectorAll('[data-compare]').forEach(function (el) { el.hidden = !onSale; if (onSale) el.textContent = formatMoney(variant.compare_at_price); });
      root.querySelectorAll('[data-save]').forEach(function (el) { el.hidden = !onSale; });
      root.querySelectorAll('[data-save-amount]').forEach(function (el) { if (onSale) el.textContent = formatMoney(variant.compare_at_price - variant.price); });
      document.querySelectorAll('.js-add').forEach(function (btn) {
        btn.disabled = !variant.available;
        var label = btn.querySelector('.js-add-label');
        if (label) label.textContent = variant.available ? btn.getAttribute('data-label') : 'Sold out';
      });
      if (variant.featured_media && variant.featured_media.preview_image) {
        var match = Array.prototype.find.call(thumbs, function (t) { return t.getAttribute('data-media-id') === String(variant.featured_media.id); });
        setMain(match ? match.getAttribute('data-full') : variant.featured_media.preview_image.src, match);
      }
      if (window.history && window.history.replaceState && root.closest('.template-product, body.template-product')) {
        var url = new URL(window.location.href);
        url.searchParams.set('variant', variant.id);
        window.history.replaceState({}, '', url.toString());
      }
    }

    selects.forEach(function (sel) {
      var idx = parseInt(sel.getAttribute('data-index'), 10);
      if (current && current.options && current.options[idx] != null) sel.value = current.options[idx];
      sel.addEventListener('change', function () {
        var chosen = Array.prototype.map.call(selects, function (s) { return s.value; });
        var v = product.variants.find(function (variant) {
          return variant.options.every(function (opt, i) { return opt === chosen[i]; });
        });
        if (v) { current = v; render(v); }
        else {
          document.querySelectorAll('.js-add').forEach(function (btn) {
            btn.disabled = true;
            var label = btn.querySelector('.js-add-label');
            if (label) label.textContent = 'Unavailable';
          });
        }
      });
    });

    /* Bundle cards (one radio per variant) */
    root.querySelectorAll('.js-variant-card').forEach(function (radio) {
      radio.addEventListener('change', function () {
        var v = product.variants.find(function (x) { return String(x.id) === radio.value; });
        if (v) { current = v; render(v); }
        root.querySelectorAll('.bundle').forEach(function (card) { card.classList.toggle('is-active', card.contains(radio)); });
      });
    });

    /* Sticky add-to-cart: show once the main form scrolls out of view */
    if (sticky && form && 'IntersectionObserver' in window) {
      new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
          var past = !e.isIntersecting && e.boundingClientRect.top < 0;
          sticky.classList.toggle('is-visible', past);
          sticky.setAttribute('aria-hidden', past ? 'false' : 'true');
        });
      }).observe(form);
    }
  });

  /* Reveal sections on scroll */
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -10% 0px' });
    document.querySelectorAll('.benefit, .step, .review, .clip, .specs__table, .compare').forEach(function (el) {
      el.classList.add('reveal');
      io.observe(el);
    });
  }

  /* Upsell add-ons: when a tick-box is checked, add main product + add-ons together, then go to the cart */
  document.querySelectorAll('form.product-form').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      var ticked = f.querySelectorAll('.js-addon:checked');
      if (!ticked.length || !window.fetch) return;
      e.preventDefault();
      var idEl = f.querySelector('[name="id"]');
      var qtyEl = f.querySelector('[name="quantity"]');
      var items = [{ id: Number(idEl && idEl.value), quantity: Number(qtyEl && qtyEl.value) || 1 }];
      ticked.forEach(function (c) { items.push({ id: Number(c.value), quantity: 1 }); });
      var root = (window.Shopify && window.Shopify.routes && window.Shopify.routes.root) || '/';
      fetch(root + 'cart/add.js', { method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' }, body: JSON.stringify({ items: items }) })
        .then(function (r) { if (!r.ok) throw new Error('add'); window.location.href = root + 'cart'; })
        .catch(function () { f.submit(); });
    });
  });
})();
