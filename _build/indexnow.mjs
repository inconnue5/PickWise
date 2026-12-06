// indexnow.mjs - tells Bing and the other IndexNow engines which PickWise pages changed.
// Google does not use IndexNow; for Google, resubmit the sitemap in Search Console.
// Run after publishing:  node _build/indexnow.mjs              (every URL in the sitemap)
//                        node _build/indexnow.mjs URL [URL...]  (only these URLs)
// The key is public by design. The key file lives under /PickWise/, so keyLocation is sent
// and only URLs under https://inconnue5.github.io/PickWise/ can be submitted with it.
const HOST = 'inconnue5.github.io';
const BASE = 'https://inconnue5.github.io/PickWise/';
const KEY = '166486a3f2745107e7f439d8d7c1f5b0';
const KEY_URL = BASE + KEY + '.txt';
const UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36';

async function get(url) {
  const r = await fetch(url + (url.includes('?') ? '&' : '?') + 'v=' + Date.now(), { headers: { 'User-Agent': UA } });
  return { status: r.status, text: await r.text() };
}

const k = await get(KEY_URL);
if (k.status !== 200 || k.text !== KEY) {
  console.error('Key file check failed: ' + k.status + ' ' + JSON.stringify(k.text.slice(0, 60)));
  process.exit(1);
}

let urls = process.argv.slice(2);
if (!urls.length) {
  const sm = await get(BASE + 'sitemap.xml');
  urls = [...sm.text.matchAll(/<loc>([^<]+)<\/loc>/g)].map(m => m[1].trim());
}
urls = urls.filter(u => u.startsWith(BASE));
if (!urls.length) { console.error('No URLs under ' + BASE); process.exit(1); }

const res = await fetch('https://api.indexnow.org/indexnow', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json; charset=utf-8', 'User-Agent': UA },
  body: JSON.stringify({ host: HOST, key: KEY, keyLocation: KEY_URL, urlList: urls })
});
console.log('IndexNow answered ' + res.status + ' for ' + urls.length + ' URLs. ' + (await res.text()).slice(0, 200));
console.log('200 or 202 means received, not processed. Bing Webmaster Tools > IndexNow shows what was accepted.');
