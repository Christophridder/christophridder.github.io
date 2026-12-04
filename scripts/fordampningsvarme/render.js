const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({deviceScaleFactor: 1.5});
  for (const f of process.argv.slice(2)) {
    const svg = fs.readFileSync(f, 'utf8');
    const vb = svg.match(/viewBox="0 0 (\d+) (\d+)"/);
    const w = +vb[1], h = +vb[2];
    await p.setViewportSize({width: w, height: h});
    await p.setContent(`<html><body style="margin:0">${svg.replace('<svg ', `<svg width="${w}" height="${h}" `)}</body></html>`);
    await p.screenshot({path: f.replace('.svg', '.png')});
    await p.pdf({path: f.replace('.svg', '.pdf'), width: w+'px', height: h+'px', printBackground: true, pageRanges: '1'});
  }
  await b.close();
})();
