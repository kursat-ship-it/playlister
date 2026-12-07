#!/usr/bin/env python3
"""Haftalık keşif rutini (tür sorgusu kullanmaz).

Adımlar (hepsi ücretsiz, hesapsız):
  1. rss      — watchlist.json kanallarının RSS akışından son yüklemeler, izlenme/gün. İzlenmeler
                data/discovery/video_snapshots.csv'ye eklenir; bir sonraki turda hız ölçülür
                (vpd_basis: 'measured' = iki gözlem arası fark, 'estimate' = views/yaş).
  2. outliers — watchlist kanallarında kanal medyanının çok üstünde izlenen yeni videolar
                (yt-dlp flat /videos + RSS yayın tarihi). Zincirin tohumları buradan seçilir.
  3. chain    — tohum videoların yanındaki önerilen videolar (watch sayfası ytInitialData).
                YouTube ~15 sayfadan sonra 429 verir: 12 sn bekleme, art arda 2 hatada durur
                ve kalan tohumları chain_pending.json'a yazar (yedek yol: README).
  4. clusters — zincir + RSS başlıklarını parçalara ayırır; aynı başlık kalıbını kullanan
                >=3 farklı kanal = "kopya kümesi" (yükselen tema işareti). Her kümeye risk
                bayrağı eklenir (benzer adlı kanallar, AI ibaresi); eleme yapılmaz. Yeni kanallar
                watchlist_candidates.json'a yazılır.
  5. suggest  — kümelerin kalıplarını YouTube ve Google ("spotify <kalıp>") otomatik
                tamamlamasıyla doğrular.
Spotify rekabeti ayrıca: node spotify_search.js <queries.json> <out.json>

Kullanım: python3 weekly.py [--date YYYY-MM-DD] [--seeds 15] [adım ...]
Çıktı: ../data/discovery/<tarih>/
"""
import argparse, collections, csv, datetime, json, os, re, statistics, sys, time
import urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
NS = {'a': 'http://www.w3.org/2005/Atom', 'm': 'http://search.yahoo.com/mrss/', 'yt': 'http://www.youtube.com/xml/schemas/2015'}
NOISE = re.compile(r'christmas|xmas|santa|holiday|navidad|thanksgiving|grinch|carol|jingle|new year|halloween', re.I)
STOP = {'mix', 'playlist', 'music', 'full album', 'vol', 'no ads', '1 hour', '2 hours', '3 hours', '4k', 'live', 'best of'}


def get(url, timeout=20):
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept-Language': 'en-US', 'Cookie': 'CONSENT=YES+1; SOCS=CAI'})
    return urllib.request.urlopen(req, timeout=timeout).read()


def jload(p, default=None):
    try:
        with open(p) as f:
            return json.load(f)
    except Exception:
        return default


def jdump(o, p):
    with open(p, 'w') as f:
        json.dump(o, f, indent=1, ensure_ascii=False)


# ---------------------------------------------------------------- snapshots (gerçek hız)
SNAP_FIELDS = ['date', 'video_id', 'channel_id', 'views']


def snap_append(path, today, rows):
    """RSS izlenmelerini tarihli kayda ekler; aynı gün aynı video ikinci kez yazılmaz."""
    new = not os.path.exists(path)
    seen = set()
    if not new:
        with open(path, newline='') as f:
            seen = {(r['date'], r['video_id']) for r in csv.DictReader(f)}
    with open(path, 'a', newline='') as f:
        w = csv.writer(f)
        if new:
            w.writerow(SNAP_FIELDS)
        for r in rows:
            if (today.isoformat(), r['id']) not in seen and r.get('views') is not None:
                w.writerow([today.isoformat(), r['id'], r['cid'], r['views']])


def snap_prev(path, today):
    """video_id -> (tarih, izlenme): bugünden önceki en son gözlem."""
    prev = {}
    if not os.path.exists(path):
        return prev
    with open(path, newline='') as f:
        for r in csv.DictReader(f):
            d = datetime.date.fromisoformat(r['date'])
            if d < today and (r['video_id'] not in prev or d > prev[r['video_id']][0]):
                prev[r['video_id']] = (d, int(r['views']))
    return prev


def speed(views, age, prev, today):
    """(vpd, temel): iki gözlem varsa ölçülen hız ('measured'), yoksa views/yaş ('estimate')."""
    if prev and prev[1] <= views:
        return round((views - prev[1]) / max((today - prev[0]).days, 1)), 'measured'
    return round(views / age), 'estimate'


# 1 ---------------------------------------------------------------- RSS
def rss_one(cid):
    try:
        root = ET.fromstring(get(f'https://www.youtube.com/feeds/videos.xml?channel_id={cid}'))
        out = []
        for e in root.findall('a:entry', NS):
            st = e.find('m:group/m:community/m:statistics', NS)
            out.append(dict(id=e.find('yt:videoId', NS).text, title=e.find('a:title', NS).text,
                            pub=e.find('a:published', NS).text[:10], views=int(st.get('views')) if st is not None else None))
        return cid, out
    except Exception as ex:
        return cid, {'error': str(ex)[:120]}


def step_rss(ctx):
    wl = ctx['watch']
    with ThreadPoolExecutor(8) as ex:
        res = dict(ex.map(rss_one, list(wl)))
    prev = snap_prev(ctx['snap'], ctx['today'])
    rows = []
    for cid, vs in res.items():
        if isinstance(vs, dict):
            continue
        for v in vs:
            age = max((ctx['today'] - datetime.date.fromisoformat(v['pub'])).days, 1)
            if age <= 30 and v['views']:
                vpd, basis = speed(v['views'], age, prev.get(v['id']), ctx['today'])
                rows.append(dict(v, cid=cid, channel=wl[cid]['name'], theme=wl[cid].get('theme'), days=age, vpd=vpd, vpd_basis=basis))
    rows.sort(key=lambda r: -r['vpd'])
    snap_append(ctx['snap'], ctx['today'], [dict(v, cid=cid) for cid, vs in res.items() if isinstance(vs, list) for v in vs])
    jdump(res, ctx['p']('rss_raw.json'))
    jdump(rows, ctx['p']('rss_recent.json'))
    # tema özeti: son 30 gün toplam izlenme ve aktif kanal sayısı
    th = collections.defaultdict(lambda: dict(views=0, channels=set(), videos=0))
    for r in rows:
        t = th[r['theme']]; t['views'] += r['views']; t['channels'].add(r['channel']); t['videos'] += 1
    summ = sorted(({'theme': k, 'views_30d': v['views'], 'active_channels': len(v['channels']), 'videos_30d': v['videos']} for k, v in th.items()), key=lambda x: -x['views_30d'])
    jdump(summ, ctx['p']('theme_summary.json'))
    errs = sum(1 for v in res.values() if isinstance(v, dict))
    measured = sum(1 for r in rows if r['vpd_basis'] == 'measured')
    print(f'[rss] {len(res)} kanal ({errs} hata), {len(rows)} video (30 gün), {measured} videoda ölçülen hız')
    for s in summ[:15]:
        print(f"   {s['theme']:28} {s['views_30d']:>9} izl  {s['active_channels']} kanal  {s['videos_30d']} video")


# 2 ---------------------------------------------------------------- outliers
def flat_channel(cid, n=30):
    import yt_dlp
    try:
        with yt_dlp.YoutubeDL(dict(quiet=True, no_warnings=True, extract_flat='in_playlist', skip_download=True, playlistend=n)) as y:
            d = y.extract_info(f'https://www.youtube.com/channel/{cid}/videos', download=False)
        return cid, [{k: e.get(k) for k in ('id', 'title', 'view_count', 'duration')} for e in d.get('entries') or [] if e.get('id')]
    except Exception as ex:
        return cid, {'error': str(ex)[:120]}


def step_outliers(ctx):
    rss = jload(ctx['p']('rss_raw.json'), {})
    extra = ctx['args'].extra_channels
    done = {t for t, v in ctx['theme_status'].items() if v.get('status') in ('opened', 'closed')}
    cids = list(ctx['watch']) + [c for c in (jload(extra, {}) if extra else {})]
    if not ctx['args'].include_done:
        # açılmış/kapatılmış temaların kanalları tohum olmayacağı için yt-dlp ile hiç çekilmez (RSS izlemesi sürer)
        skip = {c for c in cids if ctx['watch'].get(c, {}).get('theme') in done}
        cids = [c for c in cids if c not in skip]
        print(f'[outliers] {len(skip)} kanal atlandı (açılmış/kapalı tema), {len(cids)} kanal taranıyor')
    with ThreadPoolExecutor(8) as ex:
        flat = dict(ex.map(flat_channel, cids))
    jdump(flat, ctx['p']('channels_flat.json'))
    if not rss:
        with ThreadPoolExecutor(8) as ex:
            rss = dict(ex.map(rss_one, cids))
    prev = snap_prev(ctx['snap'], ctx['today'])
    rows = []
    for cid, vids in flat.items():
        if isinstance(vids, dict):
            continue
        longs = [v['view_count'] for v in vids if v.get('view_count') and (v.get('duration') or 0) >= 1200]
        if len(longs) < 5:
            continue
        med = statistics.median(longs)
        pub = {v['id']: v for v in rss.get(cid, []) if isinstance(rss.get(cid), list)}
        dur = {v['id']: v.get('duration') or 0 for v in vids}
        for vid, r in pub.items():
            age = max((ctx['today'] - datetime.date.fromisoformat(r['pub'])).days, 1)
            if age > 21 or not r['views'] or dur.get(vid, 0) < 1200 or NOISE.search(r['title']):
                continue
            vpd, basis = speed(r['views'], age, prev.get(vid), ctx['today'])
            rows.append(dict(id=vid, title=r['title'], cid=cid, channel=ctx['watch'].get(cid, {}).get('name'), days=age,
                             views=r['views'], vpd=vpd, vpd_basis=basis, median=med, ratio=round(r['views'] / max(med, 1), 1)))
    rows.sort(key=lambda r: -(min(r['ratio'], 50) * r['vpd']))
    jdump(rows, ctx['p']('outliers.json'))
    # Playlisti açılmış/kapatılmış temaların kanalları tohum olmaz (yoksa rutin aynı temaları yeniden bulur)
    for r in rows:
        r['theme'] = ctx['watch'].get(r['cid'], {}).get('theme')
        r['theme_done'] = r['theme'] in done
    seeds = [r['id'] for r in rows if r['ratio'] >= 3 and r['views'] >= 3000
             and (ctx['args'].include_done or not r['theme_done'])][:ctx['args'].seeds]
    jdump(seeds, ctx['p']('chain_seeds.json'))
    print(f'[outliers] {len(rows)} aday, {len(seeds)} tohum (açılmış/kapalı temalar hariç: {len(done)})')
    for r in rows[:15]:
        mark = '  [tema tamam]' if r['theme_done'] else ''
        print(f"   x{r['ratio']:<6} {r['vpd']:>7}/g{'*' if r['vpd_basis'] == 'measured' else ' '} {str(r['channel'])[:20]:20} | {r['title'][:80]}{mark}")


# 3 ---------------------------------------------------------------- chain
def browse_id(o):
    """lockupViewModel içindeki ilk kanal kimliği (UC...)."""
    if isinstance(o, dict):
        b = o.get('browseId')
        if isinstance(b, str) and b.startswith('UC'):
            return b
        o = list(o.values())
    if isinstance(o, list):
        for v in o:
            b = browse_id(v)
            if b:
                return b
    return None


def related(vid):
    h = get(f'https://www.youtube.com/watch?v={vid}&hl=en&gl=US').decode('utf-8', 'ignore')
    m = re.search(r'var ytInitialData = (\{.*?\});</script>', h)
    if not m:
        return []
    d = json.loads(m.group(1)); out = []

    def walk(o):
        if isinstance(o, dict):
            if 'lockupViewModel' in o:
                l = o['lockupViewModel']; md = l.get('metadata', {}).get('lockupMetadataViewModel', {})
                parts = [p.get('text', {}).get('content') for r in md.get('metadata', {}).get('contentMetadataViewModel', {}).get('metadataRows', []) for p in r.get('metadataParts', [])]
                if 'VIDEO' in (l.get('contentType') or ''):
                    out.append(dict(id=l.get('contentId'), title=md.get('title', {}).get('content'), meta=parts, cid=browse_id(l)))
                return
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(d.get('contents', {}).get('twoColumnWatchNextResults', {}).get('secondaryResults', {}))
    return out


def step_chain(ctx):
    seeds = ctx['args'].seed_ids or jload(ctx['p']('chain_seeds.json'), [])
    res = jload(ctx['p']('chain.json'), {}) or {}
    fails, pending = 0, []
    for i, vid in enumerate(seeds):
        if vid in res:
            continue
        if fails >= 2:
            pending.append(vid); continue
        try:
            res[vid] = related(vid); fails = 0
            print(f'[chain] {vid} {len(res[vid])}')
        except Exception as ex:
            print(f'[chain] {vid} HATA {ex}'); pending.append(vid)
            fails += 1 if '429' in str(ex) else 0
        time.sleep(12)
    jdump(res, ctx['p']('chain.json'))
    jdump(pending, ctx['p']('chain_pending.json'))
    if pending:  # 429 yedeği: Composio YOUTUBE_SEARCH_YOU_TUBE için hazır argümanlar
        jdump(fallback_queries(ctx, pending), ctx['p']('fallback_queries.json'))
    print(f'[chain] {len(res)} tohum okundu, {len(pending)} bekliyor (chain_pending.json)')


def fallback_queries(ctx, vids):
    """Bekleyen tohumların en ayırt edici başlık parçası -> YouTube Data API arama argümanı."""
    titles = {r['id']: r['title'] for r in jload(ctx['p']('outliers.json'), []) or []}
    after = (ctx['today'] - datetime.timedelta(days=30)).isoformat() + 'T00:00:00Z'
    generic = re.compile(r'^(deep house|house|techno|jazz|blues|soul|r&b|chill|lofi|ambient)( mix| music| playlist)?$')
    out = []
    for vid in vids:
        segs = [x for x in segments(titles.get(vid, '')) if not generic.match(x)]
        if not segs:
            continue
        seg = max(segs, key=lambda x: len(x.split()))
        out.append({'seed': vid, 'title': titles.get(vid), 'arguments': {
            'q': f'"{seg}"', 'type': 'video', 'order': 'viewCount', 'videoDuration': 'long',
            'publishedAfter': after, 'maxResults': 25}})
    return out


# 4 ---------------------------------------------------------------- clusters
SEP = re.compile(r'\s*(?:\||•|·|—|–|//|::|\s-\s|【|】|\[|\])\s*')
EMOJI = re.compile(r'[^\w\s&\'×x\.]', re.U)


def segments(title):
    segs = []
    for s in SEP.split(title or ''):
        s = re.sub(r'\b(19|20)\d\d\b|\bvol\.?\s*\d+|\(.*?\)', '', EMOJI.sub(' ', re.sub(r'#\d+', '', s.lower())))
        s = re.sub(r'\s+', ' ', s).strip(" -.'")
        if 2 <= len(s.split()) <= 9 and s not in STOP:
            segs.append(s)
    return segs


AI_HINT = re.compile(r'\bA\.?I\.?\b|\bsuno\b|\budio\b|ai[- ]generated|ai music|artificial intelligence', re.I)
FAMILY_STOP = {'the', 'music', 'radio', 'official', 'channel', 'tv', 'records', 'recordings', 'vibes', 'mix', 'mixes', 'playlist',
               'playlists', 'sounds', 'sound', 'studio', 'hub', 'world', 'lounge', 'beats', 'cafe', 'café', 'club', 'fm'}


def family(name):
    """Kanal adının kaba 'aile' anahtarı: 'Jazz Noir Radio' ile 'Jazz Noir Vibes' aynı aileye düşer."""
    w = [x for x in re.sub(r'[^\w ]+', ' ', (name or '').lower()).split() if x not in FAMILY_STOP]
    return ' '.join(w[:2]) or (name or '').lower()


def risk_flags(d):
    """Küme için uyarı bayrakları. Eleme değil: kanalın bağımsızlığını/AI üretimini elle kontrol etmeye yönlendirir."""
    fams = {family(n) for n in d['channels'].values()}
    risk = []
    if len(fams) < len(d['channels']):
        risk.append('benzer adlı kanallar (aynı operatör olabilir)')
    if d['ai']:
        risk.append(f"{len(d['ai'])} kanalda AI ibaresi")
    return {'independent_channels': len(fams), 'ai_hint_channels': len(d['ai']), 'risk': risk}


def step_clusters(ctx):
    chain = jload(ctx['p']('chain.json'), {}) or {}
    rss = jload(ctx['p']('rss_recent.json'), []) or []
    vids = []
    for lst in chain.values():
        for x in lst or []:
            if not x.get('cid'):
                continue
            meta = [m for m in (x.get('meta') or []) if m]
            vids.append(dict(title=x.get('title') or '', cid=x['cid'], channel=meta[0] if meta else '', views=meta[1] if len(meta) > 1 else '',
                             age=next((m for m in meta if 'ago' in m), '')))
    vids += [dict(title=r['title'], cid=r['cid'], channel=r['channel'], views=r['views'], age=f"{r['days']}d") for r in rss]
    seg = collections.defaultdict(lambda: {'channels': {}, 'examples': [], 'ai': set()})
    for v in vids:
        if NOISE.search(v['title'] or ''):
            continue
        for s in set(segments(v['title'])):
            seg[s]['channels'][v['cid']] = v['channel']
            if AI_HINT.search(f"{v['title']} {v['channel']}"):
                seg[s]['ai'].add(v['cid'])
            if len(seg[s]['examples']) < 5:
                seg[s]['examples'].append(f"{v['channel']} | {v['views']} | {v['age']} | {v['title'][:90]}")
    clusters = sorted(({'pattern': s, 'n_channels': len(d['channels']), 'channels': list(d['channels'].values()), 'examples': d['examples'],
                        **risk_flags(d)}
                       for s, d in seg.items() if len(d['channels']) >= 3), key=lambda c: -c['n_channels'])
    jdump(clusters, ctx['p']('clusters.json'))
    watch = ctx['watch']
    cand = {}
    for c in clusters:
        for v in vids:
            if v['cid'] not in watch and c['pattern'] in segments(v['title']):
                cand.setdefault(v['cid'], {'name': v['channel'], 'patterns': []})
                if c['pattern'] not in cand[v['cid']]['patterns']:
                    cand[v['cid']]['patterns'].append(c['pattern'])
    jdump(cand, ctx['p']('watchlist_candidates.json'))
    print(f'[clusters] {len(clusters)} kalıp (>=3 kanal), {len(cand)} yeni aday kanal')
    for c in clusters[:25]:
        flag = f"  [risk: {', '.join(c['risk'])}]" if c['risk'] else ''
        print(f"   {c['n_channels']:>2} kanal ({c['independent_channels']} bağımsız) | {c['pattern']}{flag}")


# 5 ---------------------------------------------------------------- suggest
def ac(q, yt=True):
    u = 'https://suggestqueries.google.com/complete/search?client=firefox&hl=en&gl=us' + ('&ds=yt' if yt else '') + '&q=' + urllib.parse.quote(q)
    try:
        return json.loads(get(u, 10).decode('utf-8', 'ignore'))[1]
    except Exception:
        return []


def step_suggest(ctx):
    pats = ctx['args'].patterns or [c['pattern'] for c in (jload(ctx['p']('clusters.json'), []) or [])[:30]]

    def run(p):
        return p, {'youtube': list(dict.fromkeys(ac(p) + ac(p + ' '))), 'google_spotify': ac('spotify ' + p, False) + ac(p + ' playlist spotify', False)}
    with ThreadPoolExecutor(6) as ex:
        out = dict(ex.map(run, pats))
    jdump(out, ctx['p']('suggest.json'))
    for p, v in out.items():
        print(f"   {p:40} YT:{len(v['youtube']):>2}  Google/Spotify:{len(v['google_spotify'])}  {', '.join(v['youtube'][:4])}")


STEPS = {'rss': step_rss, 'outliers': step_outliers, 'chain': step_chain, 'clusters': step_clusters, 'suggest': step_suggest}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('steps', nargs='*', default=list(STEPS))
    ap.add_argument('--date', default=datetime.date.today().isoformat())
    ap.add_argument('--seeds', type=int, default=15)
    ap.add_argument('--seed-ids', nargs='*', help='chain için elle tohum video id')
    ap.add_argument('--patterns', nargs='*', help='suggest için elle kalıp')
    ap.add_argument('--extra-channels', help='outliers için ek kanal json (cid -> {...})')
    ap.add_argument('--include-done', action='store_true', help='playlisti açılmış/kapalı temaları da tohum yap')
    ap.add_argument('--out', default=os.path.join(HERE, '..', 'data', 'discovery'))
    a = ap.parse_args()
    out = os.path.join(a.out, a.date); os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, 'watchlist.json')) as f:
        wl = json.load(f)
    ctx = dict(args=a, today=datetime.date.fromisoformat(a.date), watch=wl['channels'], theme_status=wl.get('theme_status', {}),
               p=lambda f: os.path.join(out, f), snap=os.path.join(a.out, 'video_snapshots.csv'))
    for s in a.steps:
        STEPS[s](ctx)


if __name__ == '__main__':
    main()
