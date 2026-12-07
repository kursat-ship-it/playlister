// Spotify rekabet kontrolü (Playwright, oturumsuz, en-US).
// Kullanım: NODE_PATH=$(npm root -g) node discovery/spotify_search.js queries.json out.json [save_okunacak_kart=4]
//   queries.json: sorgu metinlerinin dizisi, ör. ["offline for a while", "dark ambient drive"]
//
// Yöntem: https://open.spotify.com/search/<sorgu>/playlists adresi açılır. 2026-12-07'de 3 sorguda
// (mafia techno, reggae soul blues, enigma inspired) arama kutusuna yazıp Playlists sekmesine tıklamakla
// karşılaştırıldı: tıklama tarayıcıyı aynı adrese götürüyor ve ilk 10 kart aynı sırayla geldi.
// Bu yüzden AGENTS.md bu adresi Playlists sekmesine eşdeğer kabul eder.
//
// Her sorgu yeni bir sayfada açılır (bir hata sonrakini bozmasın) ve gerekirse 2 kez yeniden denenir.
// Kartlar yalnız arama sonuç ızgarasından okunur ([data-testid^="search-category-card-"]).
//   status = completed     -> en az 2 sonuç kartı yüklendi ya da sayfa "sonuç yok" dedi (cards boş olabilir)
//            suspect       -> 3 denemede de yalnız 0-1 kart; elle bak, "rekabet yok" diye okuma
//            access_issue  -> sayfa/kartlar yüklenmedi; bu sorgu için rekabet bilinmiyor
//   kart: href, title, owner, spotify_owned (Spotify'ın kendi listesi: 37i9dQZF... id veya sahibi "Spotify"), saves
//   saves yalnız Spotify'ın kendi listesi olmayan ilk N kart için okunur.
const { chromium } = require('playwright'); const fs = require('fs');
const qs = JSON.parse(fs.readFileSync(process.argv[2]));
const SAVES_TOP = parseInt(process.argv[4] || '4', 10);
const LOCALE = 'en-US'; const TRIES = 3;
const CARD = '[data-testid^="search-category-card-"] a[href*="/playlist/"]';

async function searchOnce(ctx, q) {
  const p = await ctx.newPage();
  try {
    await p.goto('https://open.spotify.com/search/' + encodeURIComponent(q) + '/playlists', { waitUntil: 'domcontentloaded', timeout: 30000 });
    const loaded = await Promise.race([
      p.waitForSelector(CARD, { timeout: 15000 }).then(() => 'cards'),
      p.getByText(/No results found|Couldn't find/i).first().waitFor({ timeout: 15000 }).then(() => 'empty'),
    ]).catch(() => null);
    if (!loaded) return { status: 'access_issue', error: 'sonuç kartı ya da "sonuç yok" yazısı 15 sn içinde görünmedi', cards: [] };
    if (loaded === 'empty') return { status: 'completed', cards: [] };
    await p.waitForTimeout(1000);  // geç gelen kartlar
    const cards = await p.$$eval(CARD, els => els.slice(0, 8).map(e => {
      const c = e.closest('[data-testid^="search-category-card-"]');
      const href = e.getAttribute('href'); const owner = ((c && c.innerText) || '').split('\n').slice(-1)[0].replace(/^By\s+/i, '');
      return { href, title: e.textContent, owner, spotify_owned: /\/playlist\/37i9dQZ/.test(href) || /^Spotify$/i.test(owner.trim()) };
    }));
    return { status: cards.length >= 2 ? 'completed' : 'suspect', cards };
  } catch (e) {
    return { status: 'access_issue', error: String(e).slice(0, 200), cards: [] };
  } finally { await p.close(); }
}

async function readSaves(ctx, c) {
  const p = await ctx.newPage();
  try {
    await p.goto('https://open.spotify.com' + c.href, { waitUntil: 'domcontentloaded', timeout: 30000 });
    await p.waitForFunction(() => /\bsaves?\b/i.test((document.querySelector('main') || {}).innerText || ''), null, { timeout: 10000 });
    const m = (await p.locator('main').innerText()).match(/([\d,\.]+)\s+saves?/i); return m ? m[1] : null;
  } catch (e) { return null; } finally { await p.close(); }
}

(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ locale: LOCALE }); const out = {};
  for (const q of qs) {
    let r, tries = 0;
    while (tries < TRIES) {
      tries++; r = await searchOnce(ctx, q);
      if (r.status === 'completed') break;
      await new Promise(res => setTimeout(res, 3000 * tries));
    }
    const rec = { query: q, checked_at: new Date().toISOString(), locale: LOCALE, session: 'logged-out',
      method: 'url /search/<q>/playlists (Playlists sekmesine eşdeğer)', tries, ...r };
    for (const c of rec.cards.filter(c => !c.spotify_owned).slice(0, SAVES_TOP)) c.saves = await readSaves(ctx, c);
    out[q] = rec;
    console.log('##', q, '|', rec.status, `(${tries}. deneme)`, rec.error ? '| ' + rec.error : '');
    for (const c of rec.cards) console.log('   ', (c.title || '').slice(0, 60), '|', (c.owner || '').slice(0, 30), '|', c.saves ?? '', c.spotify_owned ? '| SPOTIFY' : '');
  }
  fs.writeFileSync(process.argv[3], JSON.stringify(out, null, 1)); await b.close();
})();
