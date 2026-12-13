// Preview-only stand-ins for Shopify's payment_type_svg_tag (the live store renders Shopify's official icons).
const box = (inner, bg = '#fff', stroke = '#d9d9d9') =>
  `<svg class="payment-icon" viewBox="0 0 38 24" width="38" height="24" role="img"><rect x=".5" y=".5" width="37" height="23" rx="3" fill="${bg}" stroke="${stroke}"/>${inner}</svg>`;
export const PAYMENT_ICONS = {
  visa: box(`<text x="19" y="16" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-size="10" font-weight="900" font-style="italic" fill="#1a1f71">VISA</text>`),
  master: box(`<circle cx="15.5" cy="12" r="6.5" fill="#eb001b"/><circle cx="22.5" cy="12" r="6.5" fill="#f79e1b" fill-opacity=".9"/><path d="M19 6.6a6.5 6.5 0 0 1 0 10.8 6.5 6.5 0 0 1 0-10.8z" fill="#ff5f00"/>`),
  american_express: box(`<text x="19" y="15.5" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-size="8" font-weight="900" fill="#fff">AMEX</text>`, '#016fd0', '#016fd0'),
  paypal: box(`<text x="19" y="15.5" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-size="8.5" font-weight="900" font-style="italic"><tspan fill="#003087">Pay</tspan><tspan fill="#009cde">Pal</tspan></text>`),
  apple_pay: box(`<text x="19" y="15.5" text-anchor="middle" font-family="-apple-system,Helvetica,Arial,sans-serif" font-size="6.4" font-weight="600" fill="#fff">Apple Pay</text>`, '#000', '#000'),
  google_pay: box(`<text x="19" y="15.5" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-size="8" font-weight="700"><tspan fill="#4285f4">G</tspan><tspan fill="#5f6368"> Pay</tspan></text>`),
  shopify_pay: box(`<text x="19" y="15.5" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-size="8" font-weight="800" fill="#fff">shop</text>`, '#5a31f4', '#5a31f4'),
};
