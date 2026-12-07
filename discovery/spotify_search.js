// Spotify rekabet kontrolü (Playwright, oturumsuz, en-US).
// Kullanım: NODE_PATH=$(npm root -g) node discovery/spotify_search.js queries.json out.json [save_okunacak_kart=4]
//
// Yöntem: https://open.spotify.com/search/<sorgu>/playlists adresi açılır. 2026-12-07'de 3 sorguda
// (mafia techno, reggae soul blues, enigma inspired) arama kutusuna yazıp Playlists sekmesine tıklamakla
// karşılaştırıldı: tıklama tarayıcıyı aynı adrese götürüyor ve ilk 10 kart aynı sırayla geldi.
// Bu yüzden AGENTS.md bu adresi Playlists sekmesine eşdeğer kabul eder.
//
// Her sorgu için kaydedilenler: zaman, locale, oturum, yöntem, durum ve görünen ilk 8 kart.
//   status = completed     -> kartlar yüklendi (ya da sayfa "sonuç yok" dedi; cards boş olabilir)
//            access_issue  -> sayfa/kartlar yüklenmedi; bu sorgu için rekabet bilinmiyor
//   kart: href, title, owner, spotify_owned (Spotify'ın kendi listesi: 37i9dQZF... id veya sahibi "Spotify"), saves
const { chromium } = require('playwright'); const fs = require('fs');
const qs = JSON.parse(fs.readFileSync(process.argv[2]));
const SAVES_TOP = parseInt(process.argv[4] || '4', 10);
const LOCALE = 'en-US';
(async () => {
  const b = await chromium.launch(); const p = await (await b.newContext({ locale: LOCALE })).newPage(); const out = {};
  for (const q of qs) {
    const rec = { query: q, checked_at: new Date().toISOString(), locale: LOCALE, session: 'logged-out',
      method: 'url /search/<q>/playlists (Playlists sekmesine eşdeğer)', status: 'access_issue', cards: [] };
    try {
      await p.goto('https://open.spotify.com/search/' + encodeURIComponent(q) + '/playlists', { waitUntil: 'domcontentloaded' });
      const loaded = await Promise.race([
        p.waitForSelector('a[href*="/playlist/"]', { timeout: 15000 }).then(() => 'cards'),
        p.getByText(/No results found|Couldn't find/i).first().waitFor({ timeout: 15000 }).then(() => 'empty'),
      ]).catch(() => null);
      if (loaded) {
        await p.waitForTimeout(1000);  // geç gelen kartlar
        rec.cards = await p.$$eval('a[href*="/playlist/"]', els => els.slice(0, 8).map(e => {
          const c = e.closest('[data-encore-id="card"]') || e.parentElement.parentElement;
          const href = e.getAttribute('href'); const owner = ((c && c.innerText) || '').split('\n').slice(-1)[0].replace(/^By\s+/i, '');
          return { href, title: e.textContent, owner, spotify_owned: /\/playlist\/37i9dQZ/.test(href) || /^Spotify$/i.test(owner.trim()) };
        }));
        rec.status = 'completed';
      } else rec.error = 'kartlar ya da "sonuç yok" yazısı 15 sn içinde görünmedi';
      for (const c of rec.cards.slice(0, SAVES_TOP)) {
        try {
          await p.goto('https://open.spotify.com' + c.href, { waitUntil: 'domcontentloaded' });
          await p.waitForFunction(() => /\bsaves?\b/i.test((document.querySelector('main') || {}).innerText || ''), null, { timeout: 10000 });
          const m = (await p.locator('main').innerText()).match(/([\d,\.]+)\s+saves?/i); c.saves = m ? m[1] : null;
        } catch (e) { c.saves = null; }
      }
    } catch (e) { rec.status = 'access_issue'; rec.error = String(e).slice(0, 200); }
    out[q] = rec;
    console.log('##', q, '|', rec.status, rec.error ? '| ' + rec.error : '');
    for (const c of rec.cards) console.log('   ', (c.title || '').slice(0, 60), '|', (c.owner || '').slice(0, 30), '|', c.saves ?? '', c.spotify_owned ? '| SPOTIFY' : '');
  }
  fs.writeFileSync(process.argv[3], JSON.stringify(out, null, 1)); await b.close();
})();
