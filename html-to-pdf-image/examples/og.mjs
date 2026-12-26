// Node.js 22+ | node og.mjs [--render]
import { writeFile } from 'node:fs/promises';

const html = `<!doctype html><meta charset="utf-8"><title>OG preview</title>
<style>
body{margin:0}
main{box-sizing:border-box;width:1200px;height:630px;padding:76px;
background:radial-gradient(circle at 94% 120%,#31d6af 0 230px,#184965 231px 302px,transparent 303px),#102447;
color:white;font:30px Arial,sans-serif;border-top:14px solid #57e5bb}
b{color:#87f4cd;letter-spacing:5px;font-size:24px}
h1{font-size:94px;letter-spacing:-3px;line-height:1.04;margin:66px 0}
</style><main><b>ZLM LABS &nbsp; / &nbsp; FIELD NOTES</b>
<h1>From HTML to<br>Open Graph images</h1>Node.js &nbsp; · &nbsp; 1200 × 630</main>`;
await writeFile('og.html', html);
if (process.argv.includes('--render')) {
  const host = 'html-to-pdf-and-image.p.rapidapi.com';
  const key = process.env.RAPIDAPI_KEY;
  if (!key) throw new Error('Set RAPIDAPI_KEY on the server');
  const response = await fetch('https://' + host + '/v1/html-to-image', {
    method: 'POST', redirect: 'error', signal: AbortSignal.timeout(35000),
    headers: { 'X-RapidAPI-Key': key, 'X-RapidAPI-Host': host, 'Content-Type': 'application/json' },
    body: JSON.stringify({ html, format: 'png', width: 1200, height: 630,
      device_scale_factor: 1, resource_mode: 'inline' })
  });
  if (response.status !== 200 || response.headers.get('content-type')?.split(';')[0] !== 'image/png') {
    throw new Error('Unexpected response, HTTP ' + response.status);
  }
  const png = Buffer.from(await response.arrayBuffer());
  if (png.length < 24 || png.toString('hex', 0, 8) !== '89504e470d0a1a0a' ||
      png.readUInt32BE(16) !== 1200 || png.readUInt32BE(20) !== 630) {
    throw new Error('Expected a 1200 × 630 PNG');
  }
  await writeFile('og.png', png);
}
