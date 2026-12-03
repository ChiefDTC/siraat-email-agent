// Rendert .preview/*.html naar preview-*.png (alleen de 600 px-kolom, viewport 680 zodat de mobiele CSS niet aanslaat, deviceScaleFactor 2) en mobiel ter controle (390 px).
// Gebruik: node render.js
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const dir = path.join(__dirname, '.preview');
  for (const f of fs.readdirSync(dir).filter(x => x.endsWith('.html')).sort()) {
    const n = f.replace('.html', '');
    for (const [w, suf] of [[680, ''], [390, '-m']]) {
      const pg = await b.newPage({ viewport: { width: w, height: 900 }, deviceScaleFactor: 2 });
      await pg.goto('file://' + path.join(dir, f), { waitUntil: 'networkidle' });
      await pg.waitForTimeout(800);
      const out = suf ? path.join(dir, `${n}${suf}.png`) : path.join(__dirname, `preview-${n}.png`);
      if (suf) await pg.screenshot({ path: out, fullPage: true });
      else await (await pg.$('table.wrap')).screenshot({ path: out });
      const h = await pg.evaluate(() => document.documentElement.scrollHeight);
      const sw = await pg.evaluate(() => document.documentElement.scrollWidth);
      console.log(n, w, 'h', h, 'scrollW', sw);
      await pg.close();
    }
  }
  await b.close();
})();
