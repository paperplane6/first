// Local approximation of Shopify rendering for visual QA only.
import { Liquid } from 'liquidjs';
import { PAYMENT_ICONS } from './payment_icons.mjs';
import fs from 'fs'; import path from 'path';
const T = process.argv[2]; const tpl = process.argv[3] || 'index'; const out = process.argv[4];
// Optional 5th arg: preview.json {title, addons:[{handle,title,price}], shop_name, money_prefix, money_suffix, decimal, currency, locale, description, variants:[{title, price, compare_at_price}]}
const PV = process.argv[5] ? JSON.parse(fs.readFileSync(process.argv[5],'utf8')) : {};
const read = p => fs.readFileSync(path.join(T,p),'utf8');
const SN=path.join(T,'_snip'); fs.mkdirSync(SN,{recursive:true});
let engine;
const money = c => { const s=(Number(c||0)/100).toFixed(2); return (PV.money_prefix ?? '$') + (PV.decimal ? s.replace('.', PV.decimal) : s) + (PV.money_suffix ?? ''); };
const src = x => (x && typeof x==='object') ? (x.src||'') : (x||'');
function registerAll(){
engine.registerFilter('asset_url', f => `assets/${f}`);
engine.registerFilter('stylesheet_tag', u => `<link rel="stylesheet" href="${u}">`);
engine.registerFilter('image_url', (x) => src(x));
engine.registerFilter('image_tag', (u, ...args) => { let cls=''; for (const a of args) if (Array.isArray(a) && a[0]==='class') cls=a[1]; return `<img src="${u}" class="${cls}" alt="">`; });
engine.registerFilter('money', money); engine.registerFilter('money_with_currency', c=>money(c)+' '+(PV.currency||'USD')); engine.registerFilter('money_without_currency', c=>(Number(c||0)/100).toFixed(2));
engine.registerFilter('json', v => JSON.stringify(v));
engine.registerFilter('placeholder_svg_tag', () => '<svg class="placeholder" viewBox="0 0 10 10"></svg>');
engine.registerFilter('payment_type_svg_tag', t => PAYMENT_ICONS[t] || '');
engine.registerFilter('payment_button', () => '<button type="button" class="btn btn--block" style="background:#5a31f4;color:#fff">Buy with Shop Pay</button>');
engine.registerFilter('video_tag', (v) => v ? `<video class="clip__video" src="assets/${v}" autoplay muted loop playsinline preload="metadata"></video>` : '');
engine.registerFilter('default_pagination', () => '');
}
const schemaOf = f => JSON.parse(read(`sections/${f}.liquid`).match(/{%\s*schema\s*%}([\s\S]*?){%\s*endschema\s*%}/)[1]);
function sectionObj(type, id, data){
  const sc = schemaOf(type); const settings = {};
  for (const s of sc.settings||[]) if (s.id) settings[s.id] = s.default ?? '';
  Object.assign(settings, data.settings||{});
  if (settings.product === '' ) settings.product = null;
  const blocks = (data.block_order||[]).map(bid => { const b=data.blocks[bid]; const bd=(sc.blocks||[]).find(x=>x.type===b.type)||{}; const bs={}; for (const s of bd.settings||[]) if (s.id) bs[s.id]=s.default??''; Object.assign(bs,b.settings||{}); return {type:b.type, settings:bs, shopify_attributes:''}; });
  return { id, settings, blocks };
}
// strip schema + replace tags liquidjs lacks
function prep(t){ return t.replace(/{%-?\s*schema\s*-?%}[\s\S]*?{%-?\s*endschema\s*-?%}/,'')
  .replace(/{%-?\s*form\s+'product'[^%]*%}/g,'<form class="product-form" id="product-form-{{ section.id }}">').replace(/{%-?\s*form\s+[^%]*%}/g,'<form>').replace(/{%-?\s*endform\s*-?%}/g,'</form>')
  .replace(/{%-?\s*paginate[^%]*%}/g,'').replace(/{%-?\s*endpaginate\s*-?%}/g,''); }
for (const f of fs.readdirSync(path.join(T,'snippets'))) fs.writeFileSync(path.join(SN,f), prep(read('snippets/'+f)));
const img = n => ({ src: n, id: n, preview_image:{src:n} });
const media = (PV.media || ['product-main.jpg','hero.jpg']).map(n => img('assets/' + n));
let product = { title:'Legit Sit Wearable Chair', url:'#', price:4999, compare_at_price:8999, has_only_default_variant:true, options_with_values:[], media, featured_media: media[0], description:'<p>The chair you wear.</p>',
  variants:[{id:1, price:4999, compare_at_price:8999, available:true, options:['Default Title'], featured_media:null}] };
if (PV.variants) {
  const vs = PV.variants.map((v,i)=>({id:i+1, title:v.title, price:v.price, compare_at_price:v.compare_at_price, available:true, options:[v.title], featured_media:null}));
  product = { ...product, title: PV.title || product.title, description: PV.description || product.description, price: vs[0].price, compare_at_price: vs[0].compare_at_price,
    variants: vs, has_only_default_variant: vs.length < 2, options: [PV.option_name || 'Paket'], options_with_values: [{name: PV.option_name || 'Paket', values: vs.map(v=>v.title)}] };
}
product.selected_or_first_available_variant = product.variants[0];
// Optional preview.json "addons": [{handle, title, price}] -> all_products (upsell add-on blocks)
const all_products = {};
for (const [i,a] of (PV.addons||[]).entries()) { const v={id:900+i, price:a.price, available:true, title:'Default Title'};
  all_products[a.handle] = {id:800+i, title:a.title, available:true, featured_image:null, variants:[v], selected_or_first_available_variant:v}; }
const globals = { settings: JSON.parse(read('config/settings_data.json')).current, shop:{name: PV.shop_name || 'Legit Sit', money_format: PV.money_format || '${{amount}}', enabled_payment_types:['visa','master','american_express','paypal','apple_pay','google_pay','shopify_pay']},
  cart:{item_count:1, currency:{iso_code: PV.currency || 'USD'}}, routes:{root_url:'/',cart_url:'/cart',search_url:'/search'}, request:{locale:{iso_code: PV.locale || 'en'}, design_mode:false, page_type: tpl}, product, all_products, page_title: PV.shop_name || 'Legit Sit', template:{name:tpl}, content_for_header:'' };
const schemaG = JSON.parse(read('config/settings_schema.json'));
engine = new Liquid({ root:[SN], extname:'.liquid', strictFilters:false, strictVariables:false, globals });
registerAll();
for (const g of schemaG.slice(1)) for (const s of g.settings||[]) if (s.id && globals.settings[s.id]===undefined) globals.settings[s.id]=s.default??'';
async function renderSection(type, id, data){
  const section = sectionObj(type, id, data);
  if (type==='featured-product') section.settings.product = product;
  if (type==='video-clips') section.blocks.forEach((b,i)=>{ if (fs.existsSync(path.join(T,'assets',`clip${i+1}.mp4`))) b.settings.video = `clip${i+1}.mp4`; });
  return engine.parseAndRender(prep(read(`sections/${type}.liquid`)), {...globals, section});
}
const tj = JSON.parse(read(`templates/${tpl}.json`));
let body=''; for (const id of tj.order){ const d=tj.sections[id]; body += await renderSection(d.type, id, d); }
const st = globals.settings.sections||{};
const ann = await renderSection('announcement-bar','announcement-bar', {settings:st['announcement-bar']?.settings, blocks:st['announcement-bar']?.blocks, block_order:st['announcement-bar']?.block_order});
const hdr = await renderSection('header','header', st.header||{});
const ftr = await renderSection('footer','footer', st.footer||{});
let layout = read('layout/theme.liquid').replace(/{%\s*section 'announcement-bar'\s*%}/,'__ANN__').replace(/{%\s*section 'header'\s*%}/,'__HDR__').replace(/{%\s*section 'footer'\s*%}/,'__FTR__');
let html = await engine.parseAndRender(layout, {...globals, content_for_layout:'__BODY__'});
html = html.replace('__ANN__',ann).replace('__HDR__',hdr).replace('__FTR__',ftr).replace('__BODY__',body);
fs.writeFileSync(path.join(T,out), html); console.log('wrote', out);
