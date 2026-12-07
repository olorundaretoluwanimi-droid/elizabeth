// node tools/thumbs.mjs → out/thumb_A.jpg, thumb_B.jpg, thumb_C.jpg (1280×720) from thumbs/index.html
import fs from 'fs'; import path from 'path'; import { fileURLToPath, pathToFileURL } from 'url';
const LIB = process.env.LIB || 'C:/Users/HP/lemo-opuscar';
const { openDemo, closeServer } = await import(pathToFileURL(path.join(LIB, 'core/render/page.mjs')).href);
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'); const out = path.join(ROOT, 'out'); fs.mkdirSync(out, { recursive: true });
for (const k of ['A', 'B', 'C']) {
  const { browser, page } = await openDemo(path.join(ROOT, 'thumbs'), {});
  await page.setViewportSize({ width: 1280, height: 720 });
  await page.evaluate(async k => { await document.fonts.load('700 40px Sans'); await document.fonts.load('600 40px Mono'); await window.draw(k); }, k);
  fs.writeFileSync(path.join(out, `thumb_${k}.jpg`), await (await page.$('canvas')).screenshot({ type: 'jpeg', quality: 92 }));
  await browser.close();
}
console.log('thumbs done'); closeServer(); process.exit(0);
