import { themeCheckRun } from '@shopify/theme-check-node';
const root = process.argv[2];
const res = await themeCheckRun(root, undefined, (m)=>{});
const offenses = res.offenses || res;
for (const o of offenses) console.log(`${o.severity===0?'ERROR':o.severity===1?'WARN':'INFO'} ${o.check} ${o.uri.split('/theme/')[1]}:${o.start?.line ?? ''} ${o.message}`);
console.log('total', offenses.length);
