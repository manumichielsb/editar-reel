// Renderiza cada <section class="story" id="..."> de un HTML a PNG a tamaño real (1080 px de ancho, DPR 1).
// Uso: NODE_PATH=$(npm root -g) node clientes/herramientas/render_stories.js <archivo.html> <carpeta-salida> [prefijo]
// Si la sección tiene data-name, se usa como nombre de archivo; si no, su id.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [html, out, prefix = ''] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.resolve(html));
  await p.evaluate(() => document.fonts.ready);
  const ids = await p.$$eval('section.story', els => els.map(e => [e.id, e.dataset.name || e.id]));
  for (const [id, name] of ids) {
    const f = path.join(out, `${prefix}${name}.png`);
    await p.locator('#' + id).screenshot({ path: f });
    console.log(f);
  }
  await b.close();
})();
