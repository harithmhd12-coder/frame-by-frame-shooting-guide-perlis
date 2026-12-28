const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const dir = process.argv[2];
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1000 } });
  const files = fs.readdirSync(dir).filter(f => f.endsWith('.html')).sort();
  const meta = [];
  for (const f of files) {
    await page.goto('file://' + path.join(dir, f));
    await page.evaluate(() => document.fonts.ready);
    const info = await page.evaluate(() => {
      const r = e => { const b = e.getBoundingClientRect(); return [b.left, b.top, b.right, b.bottom]; };
      return {
        h: Math.ceil(document.documentElement.scrollHeight),
        links: [...document.querySelectorAll('[data-goto]')].map(e => ({ to: e.dataset.goto, r: r(e) })),
        anchors: [...document.querySelectorAll('[data-anchor]')].map(e => ({ id: e.dataset.anchor, r: r(e) })),
      };
    });
    const out = path.join(dir, f.replace('.html', '.pdf'));
    await page.pdf({ path: out, width: '1080px', height: (info.h + 2) + 'px', printBackground: true, pageRanges: '1' });
    meta.push({ file: f, ...info });
  }
  fs.writeFileSync(path.join(dir, 'meta.json'), JSON.stringify(meta));
  await browser.close();
})();
