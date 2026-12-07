// Açılan listelerin takipçi (save) sayısını kaydeder: hangi keşif sinyalinin gerçekten takipçi getirdiğini görmek için.
// Kullanım (haftada bir, rutinin sonunda): NODE_PATH=$(npm root -g) node discovery/followers.js
// Okur:  discovery/watchlist.json -> theme_status içinde playlist id'si olan temalar
// Yazar: data/discovery/playlist_saves.csv (date, theme, playlist, saves)  +  theme_status[tema].saves = {tarih: sayı}
// Spotify'a yalnız okuma: oturumsuz herkese açık playlist sayfası. Hesapta hiçbir şey değişmez.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const WL = path.join(__dirname, 'watchlist.json');
const CSV = path.join(__dirname, '..', 'data', 'discovery', 'playlist_saves.csv');
const today = new Date().toISOString().slice(0, 10);

(async () => {
  const wl = JSON.parse(fs.readFileSync(WL, 'utf8'));
  const items = Object.entries(wl.theme_status || {}).filter(([, v]) => v.playlist);
  const b = await chromium.launch(); const ctx = await b.newContext({ locale: 'en-US' }); const rows = [];
  for (const [theme, v] of items) {
    let saves = null;
    for (let t = 0; t < 2 && saves === null; t++) {
      const p = await ctx.newPage();
      try {
        await p.goto('https://open.spotify.com/playlist/' + v.playlist, { waitUntil: 'domcontentloaded', timeout: 30000 });
        await p.waitForSelector('main h1', { timeout: 15000 }); await p.waitForTimeout(1500);
        const m = (await p.locator('main').innerText()).match(/([\d,\.]+)\s+saves?/i);
        saves = m ? parseInt(m[1].replace(/[,\.]/g, ''), 10) : 0;   // 0 save'de Spotify sayıyı hiç göstermiyor
      } catch (e) { console.log('  hata', theme, String(e).slice(0, 80)); } finally { await p.close(); }
    }
    console.log(theme.padEnd(28), v.playlist, saves === null ? 'okunamadı' : saves + ' save');
    if (saves === null) continue;
    rows.push([today, theme, v.playlist, saves]);
    v.saves = Object.assign(v.saves || {}, { [today]: saves });
  }
  await b.close();
  fs.mkdirSync(path.dirname(CSV), { recursive: true });
  const old = fs.existsSync(CSV) ? fs.readFileSync(CSV, 'utf8').trim().split('\n').slice(1) : [];
  const keep = old.filter(l => !rows.some(r => l.startsWith(`${r[0]},${r[1]},`)));   // aynı gün tekrar çalışırsa son değer kalır
  fs.writeFileSync(CSV, ['date,theme,playlist,saves', ...keep, ...rows.map(r => r.join(','))].join('\n') + '\n');
  fs.writeFileSync(WL, JSON.stringify(wl, null, 1) + '\n');
  console.log(`${rows.length}/${items.length} liste kaydedildi -> ${path.relative(process.cwd(), CSV)}`);
})();
