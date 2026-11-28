// Disegna le icone dell'app (smeraldo con il cappello di Kiko) e le salva in docs/.
// Uso: node tools/icone.js   (richiede Playwright)
const { chromium } = require('playwright');
const path = require('path');
const draw = size => `
  const c = document.createElement('canvas'); c.width = c.height = ${size}; document.body.appendChild(c);
  const x = c.getContext('2d'), s = ${size} / 512; x.scale(s, s);
  const g = x.createRadialGradient(256, 230, 40, 256, 256, 360);
  g.addColorStop(0, '#2c6b45'); g.addColorStop(1, '#0c1f17'); x.fillStyle = g; x.fillRect(0, 0, 512, 512);
  x.fillStyle = 'rgba(80,255,170,0.18)'; x.beginPath(); x.arc(256, 290, 150, 0, Math.PI * 2); x.fill();
  x.save(); x.translate(256, 300); x.scale(11, 11);
  x.fillStyle = '#22c97a'; x.strokeStyle = '#0b5c36'; x.lineWidth = 0.9; x.lineJoin = 'round';
  x.beginPath(); x.moveTo(-5, -8); x.lineTo(5, -8); x.lineTo(9, -2); x.lineTo(0, 10); x.lineTo(-9, -2); x.closePath(); x.fill(); x.stroke();
  x.fillStyle = '#8dffc9'; x.beginPath(); x.moveTo(-5, -8); x.lineTo(0, -2); x.lineTo(-9, -2); x.closePath(); x.fill();
  x.fillStyle = '#5ff0a8'; x.beginPath(); x.moveTo(5, -8); x.lineTo(9, -2); x.lineTo(0, -2); x.closePath(); x.fill();
  x.restore();
  x.save(); x.translate(256, 168); x.scale(9, 9);
  x.fillStyle = '#d8962e'; x.beginPath(); x.ellipse(0, 3, 11, 2.6, 0, 0, Math.PI * 2); x.fill();
  x.fillStyle = '#f2b440'; x.beginPath(); x.ellipse(0, 1.8, 7, 6, 0, Math.PI, Math.PI * 2); x.fill();
  x.fillStyle = '#2a8c5a'; x.fillRect(-7, 0, 14, 2);
  x.restore();
  c.toDataURL('image/png');`;
(async () => {
  const b = await chromium.launch(); const pg = await b.newPage();
  for (const [size, name] of [[512, 'icon-512.png'], [192, 'icon-192.png'], [180, 'apple-touch-icon.png']]) {
    const url = await pg.evaluate(draw(size));
    require('fs').writeFileSync(path.join(__dirname, '..', 'docs', name), Buffer.from(url.split(',')[1], 'base64'));
  }
  await b.close(); console.log('icone salvate in docs/');
})();
