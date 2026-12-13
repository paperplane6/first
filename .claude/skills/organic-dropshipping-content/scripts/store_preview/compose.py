#!/usr/bin/env python3
"""Compose the rendered home + product pages into one clickable preview page for an Artifact.
Usage: python3 compose.py <theme_dir_with_preview_html> <out_dir> "<Title>" <heading_font> <body_font> <accent_hex>
Writes <out_dir>/index.html; copy theme assets (+ optional clipN.mp4) into <out_dir>/assets/ and publish with `files`."""
import re, sys
D, P, TITLE, HF, BF, ACC = sys.argv[1:7]
MONEY = sys.argv[7] if len(sys.argv) > 7 else "${{amount}}"
SINGLE = len(sys.argv) > 8 and sys.argv[8] == "single"  # one-page store: product page only, no tabs

def read(f): return open(f'{D}/{f}').read()
def body(f):
    t = read(f); b = t[t.index('<body'):]; return b[b.index('>') + 1:b.rindex('</body>')]
def headstyle(f):
    t = read(f); return re.search(r'<style>.*?</style>', t[:t.index('</head>')], re.S).group(0)
def split(b):
    i = b.index('<main'); j = b.index('</main>') + len('</main>'); return b[:i], b[i:j], b[j:]

top, hmain, foot = split(body('preview-index.html'))
_, pmain, _ = split(body('preview-product.html'))
hmain = hmain.replace('id="MainContent"', 'id="view-home"', 1).replace('<main', '<div', 1)[:-len('</main>')] + '</div>'
pmain = pmain.replace('id="MainContent"', 'id="view-product" hidden', 1).replace('<main', '<div', 1)[:-len('</main>')] + '</div>'
css = headstyle('preview-index.html') + '\n<style>\n' + read('assets/base.css') + '\n</style>'
js = read('assets/theme.js')
fam = lambda f: f.replace(' ', '+')
fonts = (f'<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         f'<link href="https://fonts.googleapis.com/css2?family={fam(HF)}:wght@600;700;800;900&family={fam(BF)}:wght@400;500;600;700&display=swap" rel="stylesheet">')
bar = '''<div class="pv-bar" role="navigation" aria-label="Preview pages">
  <span class="pv-bar__label">Store preview</span>
  <a href="#home" class="pv-tab" data-view="home">Home page</a>
  <a href="#product" class="pv-tab" data-view="product">Product page</a>
  <span class="pv-bar__note">Sample price. Checkout runs on your live store.</span>
</div>
<div class="pv-toast" id="pv-toast" hidden>Preview only: on your Shopify store this adds the product to the cart.</div>'''
extra_css = '''<style>
html,body{background:#ffffff}
.pv-bar{display:flex;flex-wrap:wrap;align-items:center;gap:8px 14px;padding-block:8px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));background:#1b1b1b;color:#d9d9d9;font:600 13px/1.3 system-ui,sans-serif}
.pv-bar__label{color:#fff;font-weight:800;letter-spacing:.06em;text-transform:uppercase;font-size:11px}
.pv-tab{color:#d9d9d9;text-decoration:none;padding:6px 12px;border-radius:999px;border:1px solid #3a3a3a}
.pv-tab.is-active{background:ACC;border-color:ACC;color:#fff}
.pv-tab:focus-visible{outline:2px solid #fff;outline-offset:2px}
.pv-bar__note{margin-left:auto;font-weight:500;color:#9a9a9a;font-size:12px}
.pv-toast{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(84px + env(safe-area-inset-bottom,0px));z-index:100;background:#111;color:#fff;padding:12px 18px;border-radius:12px;font:600 14px/1.4 system-ui,sans-serif;box-shadow:0 10px 30px rgba(0,0,0,.3);max-width:calc(100% - 32px);text-align:center}
.sticky-atc{padding-bottom:env(safe-area-inset-bottom,0px)}
.site-header--sticky{top:env(safe-area-inset-top,0px)}
</style>'''.replace('ACC', ACC)
router = '''<script>
(function(){
  var views={home:document.getElementById('view-home'),product:document.getElementById('view-product')};
  var tabs=document.querySelectorAll('.pv-tab');
  function show(){
    var h=(location.hash||'').replace('#','');
    var v=h==='product'?'product':'home';
    Object.keys(views).forEach(function(k){views[k].hidden=(k!==v);});
    tabs.forEach(function(t){t.classList.toggle('is-active',t.getAttribute('data-view')===v);});
    if(h==='home'||h==='product'){window.scrollTo(0,0);}
    else if(h){var el=views.home.querySelector('#'+h);if(el)el.scrollIntoView();}
    document.querySelectorAll('.js-sticky-atc').forEach(function(s){s.classList.remove('is-visible');});
  }
  window.addEventListener('hashchange',show);show();
  var toast=document.getElementById('pv-toast'),tm;
  function note(){toast.hidden=false;clearTimeout(tm);tm=setTimeout(function(){toast.hidden=true;},2600);}
  document.addEventListener('submit',function(e){e.preventDefault();note();},true);
  document.querySelectorAll('.dynamic-checkout button').forEach(function(b){b.addEventListener('click',function(e){e.preventDefault();note();});});
  document.querySelectorAll('a[href="/"],a[href="/cart"]').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();if(a.getAttribute('href')==='/'){location.hash='home';}else{note();}});});
  document.querySelectorAll('video').forEach(function(v){v.muted=true;var p=v.play();if(p&&p.catch)p.catch(function(){});});
})();
</script>'''
page = (f'<title>{TITLE}</title>\n' + fonts + '\n' + css + '\n' + extra_css + '\n' + bar + '\n' + top + '\n' + hmain + '\n' + pmain + '\n' + foot +
        '\n<script>window.themeMoneyFormat=' + __import__('json').dumps(MONEY) + ';</script>\n<script>\n' + js + '\n</script>\n' + router)
if SINGLE:
    top, smain, foot = split(body('preview-product.html'))
    sbar = re.sub(r'\s*<a href="#home".*?</a>\s*<a href="#product".*?</a>', '', bar, flags=re.S).replace('Sample price. Checkout runs on your live store.', 'One-page store: your homepage opens this product page. Checkout runs on your live store.')
    srouter = re.sub(r"var views=.*?window.addEventListener\('hashchange',show\);show\(\);", "", router, flags=re.S)
    page = (f'<title>{TITLE}</title>\n' + fonts + '\n' + css + '\n' + extra_css + '\n' + sbar + '\n' + top + '\n' + smain + '\n' + foot +
            '\n<script>window.themeMoneyFormat=' + __import__('json').dumps(MONEY) + ';</script>\n<script>\n' + js + '\n</script>\n' + srouter)
    page = page.replace("if(a.getAttribute('href')==='/'){location.hash='home';}else{note();}", "if(a.getAttribute('href')==='/'){window.scrollTo(0,0);}else{note();}")
open(f'{P}/index.html', 'w').write(page)
print(f'{P}/index.html', len(page))
