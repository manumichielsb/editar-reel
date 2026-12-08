// Renderiza cada <section class="story"> animada (animaciones CSS) a MP4 1080x1920, cuadro por cuadro y sin saltos.
// Uso: NODE_PATH=$(npm root -g) node render_stories_video.js <archivo.html> <carpeta-salida> [prefijo] [fps] [solo-id]
// Duración por story: window.DUR[id] en segundos (default 7). Nombre: data-name o id.
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
(async () => {
  const [html, out, prefix = '', fpsArg = '30', only] = process.argv.slice(2);
  const fps = +fpsArg;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.resolve(html));
  await p.evaluate(() => document.fonts.ready);
  await p.addStyleTag({ content: 'body{background:#000!important;margin:0!important} .story{margin:0!important}' });
  const stories = await p.$$eval('section.story', els => els.map(e => [e.id, e.dataset.name || e.id, (window.DUR || {})[e.id] || 7]));
  for (const [id, name, dur] of stories) {
    if (only && id !== only) continue;
    await p.evaluate(id => {
      document.querySelectorAll('section.story').forEach(s => s.style.display = s.id === id ? 'block' : 'none');
      document.getAnimations().forEach(a => a.pause());
    }, id);
    const file = path.join(out, `${prefix}${name}.mp4`);
    const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-',
      '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', file]);
    const n = Math.round(dur * fps);
    for (let i = 0; i < n; i++) {
      await p.evaluate(ms => document.getAnimations().forEach(a => { a.currentTime = ms; }), (i / fps) * 1000);
      const buf = await p.screenshot({ type: 'jpeg', quality: 95, clip: { x: 0, y: 0, width: 1080, height: 1920 } });
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    }
    ff.stdin.end();
    await new Promise(r => ff.on('close', r));
    console.log(file);
  }
  await b.close();
})();
