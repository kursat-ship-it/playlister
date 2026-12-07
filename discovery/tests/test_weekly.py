"""Offline tests for discovery/weekly.py (no network). Run: cd discovery && python3 -m unittest discover -s tests"""
import datetime, json, os, sys, tempfile, types, unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import weekly as w

TODAY = datetime.date(2026, 12, 14)


def ctx_for(tmp, watch=None, theme_status=None, **args):
    a = types.SimpleNamespace(include_done=False, seeds=15, extra_channels=None, seed_ids=None, patterns=None,
                              ingest=None, force_chain=False, resume=False, decks=None, deck=None,
                              decks_per_run=2, max_add=40, dry_run=False, apify_seeds=8)
    a.__dict__.update(args)
    return dict(args=a, today=TODAY, watch=watch or {}, theme_status=theme_status or {},
                wl_path=os.path.join(tmp, 'watchlist.json'), p=lambda f: os.path.join(tmp, f), snap=os.path.join(tmp, 'video_snapshots.csv'), state=os.path.join(tmp, 'state.json'))


class Segments(unittest.TestCase):
    def test_split_and_clean(self):
        self.assertEqual(w.segments('Mafia Techno 2026 | Dark Minimal Mix (Vol. 3) • 1 hour'),
                         ['mafia techno', 'dark minimal mix'])

    def test_single_words_and_stop_phrases_dropped(self):
        self.assertEqual(w.segments('Jazz | full album | Late Night Jazz'), ['late night jazz'])


class Snapshots(unittest.TestCase):
    def test_measured_after_second_observation(self):
        with tempfile.TemporaryDirectory() as tmp:
            snap = os.path.join(tmp, 's.csv')
            w.snap_append(snap, datetime.date(2026, 12, 7), [{'id': 'v1', 'cid': 'c', 'views': 1000}])
            w.snap_append(snap, datetime.date(2026, 12, 7), [{'id': 'v1', 'cid': 'c', 'views': 1200}])  # same day: ignored
            prev = w.snap_prev(snap, TODAY)
            self.assertEqual(prev['v1'], (datetime.date(2026, 12, 7), 1000))
            self.assertEqual(w.speed(8000, 10, prev['v1'], TODAY), (1000, 'measured'))
            self.assertEqual(w.speed(8000, 10, None, TODAY), (800, 'estimate'))
            self.assertEqual(w.snap_prev(snap, datetime.date(2026, 12, 7)), {})  # same-day row is not "previous"


class Clusters(unittest.TestCase):
    def test_cluster_threshold_risk_flags_and_candidates(self):
        with tempfile.TemporaryDirectory() as tmp:
            ctx = ctx_for(tmp, watch={'UCa': {'name': 'A'}})
            chain = {'seed': [
                {'title': 'Reggae Soul Blues | Smoky Vibes', 'cid': 'UCb', 'meta': ['Jazz Noir Radio', '10K views', '3 days ago']},
                {'title': 'Reggae Soul Blues | Late Night Mix', 'cid': 'UCc', 'meta': ['Jazz Noir Vibes', '5K views']},
                {'title': 'reggae soul blues | AI music', 'cid': 'UCd', 'meta': None},
                {'title': 'Other thing | x y', 'cid': None, 'meta': []},
            ]}
            w.jdump(chain, ctx['p']('chain.json'))
            w.jdump([{'title': 'Reggae Soul Blues', 'cid': 'UCa', 'channel': 'A', 'views': 9, 'days': 2}], ctx['p']('rss_recent.json'))
            w.step_clusters(ctx)
            cl = {c['pattern']: c for c in w.jload(ctx['p']('clusters.json'))}
            c = cl['reggae soul blues']
            self.assertEqual(c['n_channels'], 4)
            self.assertEqual(c['ai_hint_channels'], 1)
            self.assertLess(c['independent_channels'], c['n_channels'])   # Jazz Noir Radio / Jazz Noir Vibes
            self.assertEqual(len(c['risk']), 2)
            self.assertNotIn('late night mix', cl)                        # only 1 channel
            self.assertEqual(set(w.jload(ctx['p']('watchlist_candidates.json'))), {'UCb', 'UCc', 'UCd'})


class Outliers(unittest.TestCase):
    def test_done_theme_channels_not_fetched(self):
        with tempfile.TemporaryDirectory() as tmp:
            watch = {'UCopen': {'name': 'O', 'theme': 'mafia-techno'}, 'UCnew': {'name': 'N', 'theme': 'new'}}
            ctx = ctx_for(tmp, watch=watch, theme_status={'mafia-techno': {'status': 'opened'}})
            fetched = []
            vids = [{'id': f'x{i}', 'title': 't', 'view_count': 1000, 'duration': 3600} for i in range(5)]
            vids.append({'id': 'hot', 'title': 'Hot New Theme', 'view_count': 60000, 'duration': 3600})

            def fake_flat(cid, n=30):
                fetched.append(cid)
                return cid, vids
            w.jdump({cid: [{'id': 'hot', 'title': 'Hot New Theme', 'pub': '2026-12-10', 'views': 60000}] for cid in watch},
                    ctx['p']('rss_raw.json'))
            orig, w.flat_channel = w.flat_channel, fake_flat
            try:
                w.step_outliers(ctx)
            finally:
                w.flat_channel = orig
            self.assertEqual(fetched, ['UCnew'])
            rows = w.jload(ctx['p']('outliers.json'))
            self.assertEqual(rows[0]['vpd_basis'], 'estimate')
            self.assertEqual(w.jload(ctx['p']('chain_seeds.json')), ['hot'])


class Fallback(unittest.TestCase):
    def test_most_distinctive_segment(self):
        with tempfile.TemporaryDirectory() as tmp:
            ctx = ctx_for(tmp)
            w.jdump([{'id': 'v', 'title': 'Deep House | Philosophical Deep House for Thinkers'}], ctx['p']('outliers.json'))
            q = w.fallback_queries(ctx, ['v'])[0]['arguments']
            self.assertEqual(q['q'], '"philosophical deep house for thinkers"')
            self.assertEqual(q['publishedAfter'], '2026-11-14T00:00:00Z')


class Unicode(unittest.TestCase):
    def test_nfkc_and_extra_separators(self):
        self.assertEqual(w.segments('𝐆𝐀𝐍𝐆𝐒𝐓𝐄𝐑 𝐏𝐀𝐑𝐀𝐃𝐈𝐒𝐄 ｜ Dark Minimal Techno'), ['gangster paradise', 'dark minimal techno'])
        self.assertEqual(w.segments('“offline for a while” night drive ambient'), ['offline for a while', 'night drive ambient'])


class DoneThemes(unittest.TestCase):
    def test_done_clusters_split_off(self):
        with tempfile.TemporaryDirectory() as tmp:
            watch = {f'UC{i}': {'name': f'M{i}', 'theme': 'mafia-techno'} for i in range(3)}
            ctx = ctx_for(tmp, watch=watch, theme_status={'mafia-techno': {'status': 'opened'}})
            rss = [{'title': f'Mafia Techno | Dark Minimal Set | x{i}', 'cid': f'UC{i}', 'channel': f'M{i}', 'views': 9, 'days': 2} for i in range(3)]
            rss += [{'title': f'Offline For A While | ch{i}', 'cid': f'UCn{i}', 'channel': f'Other {i} Sound', 'views': 9, 'days': 2} for i in range(3)]
            w.jdump(rss, ctx['p']('rss_recent.json'))
            w.step_clusters(ctx)
            new = {c['pattern'] for c in w.jload(ctx['p']('clusters.json'))}
            done = {c['pattern'] for c in w.jload(ctx['p']('clusters_done.json'))}
            self.assertEqual(new, {'offline for a while'})
            self.assertEqual(done, {'mafia techno', 'dark minimal set'})


class Engagement(unittest.TestCase):
    def test_low_engagement_flag(self):
        self.assertTrue(w.engagement(34331, 7)['low_engagement'])
        self.assertFalse(w.engagement(57614, 484)['low_engagement'])
        self.assertFalse(w.engagement(2000, 0)['low_engagement'])      # az izlenme: oran anlamsız
        self.assertIsNone(w.engagement(5000, None)['likes_per_1k'])


class FallbackShared(unittest.TestCase):
    def test_prefers_phrase_shared_by_channels_and_dedupes(self):
        with tempfile.TemporaryDirectory() as tmp:
            ctx = ctx_for(tmp)
            w.jdump([{'id': 'a', 'cid': 'C1', 'title': 'offline for a while | a very long unique video title here'},
                     {'id': 'b', 'cid': 'C2', 'title': 'Offline For A While | another unique long name'}], ctx['p']('outliers.json'))
            w.jdump([], ctx['p']('rss_recent.json'))
            out = w.fallback_queries(ctx, ['a', 'b'])
            self.assertEqual([o['arguments']['q'] for o in out], ['"offline for a while"'])
            self.assertEqual(out[0]['phrase_channels'], 2)


class Ingest(unittest.TestCase):
    def test_data_api_responses_to_chain(self):
        with tempfile.TemporaryDirectory() as tmp:
            ctx = ctx_for(tmp)
            resp = {'data': {'items': [{'id': {'kind': 'youtube#video', 'videoId': 'AAAAAAAAAAA'},
                                        'snippet': {'title': 'offline for a while.', 'channelId': 'UCx', 'channelTitle': 'thelune', 'publishedAt': '2026-11-26T00:00:00Z'}}]},
                    'details': {'items': [{'id': 'AAAAAAAAAAA', 'statistics': {'viewCount': '57614'}}]}}
            f = os.path.join(tmp, 'r.json'); w.jdump({'SEEDSEEDSEE': resp}, f)
            w.jdump(['SEEDSEEDSEE', 'OTHEROTHERO'], ctx['p']('chain_pending.json'))
            ctx['args'].ingest = [f]
            w.step_ingest(ctx)
            chain = w.jload(ctx['p']('chain.json'))
            self.assertEqual(chain['SEEDSEEDSEE'][0]['meta'][:2], ['thelune', '57614 views'])
            self.assertEqual(w.jload(ctx['p']('chain_pending.json')), ['OTHEROTHERO'])


class RunState(unittest.TestCase):
    def test_recent_429_and_run_dir(self):
        with tempfile.TemporaryDirectory() as tmp:
            now = datetime.datetime(2026, 12, 7, 12, tzinfo=datetime.timezone.utc)
            st = os.path.join(tmp, 'state.json')
            self.assertFalse(w.recent_429(st, now))
            w.jdump({'last_429': (now - datetime.timedelta(hours=3)).isoformat()}, st)
            self.assertTrue(w.recent_429(st, now))
            self.assertFalse(w.recent_429(st, now + datetime.timedelta(days=2)))
            d1 = w.run_dir(tmp, '2026-12-07', ['rss'], False)
            w.jdump({}, os.path.join(d1, 'rss_raw.json'))
            d2 = w.run_dir(tmp, '2026-12-07', ['rss', 'outliers'], False)
            self.assertTrue(d2.endswith('2026-12-07-2'))
            self.assertEqual(w.run_dir(tmp, '2026-12-07', ['clusters'], False), d2)   # sonraki adımlar son klasörde
            self.assertEqual(w.run_dir(tmp, '2026-12-07', ['rss'], True), d2)        # --resume


class Probes(unittest.TestCase):
    def test_rotation_moves_through_decks_and_items(self):
        with tempfile.TemporaryDirectory() as tmp:
            decks = {'decks': {
                'a': {'per_run': 2, 'items': [{'label': f'a{i}', 'q': f'qa{i}', 'regionCode': 'BR', 'relevanceLanguage': 'pt'} for i in range(3)]},
                'b': {'per_run': 2, 'items': [{'label': f'b{i}', 'q': f'qb{i}'} for i in range(2)]},
                'c': {'per_run': 2, 'items': [{'label': f'c{i}', 'q': f'qc{i}'} for i in range(2)]}}}
            f = os.path.join(tmp, 'd.json'); w.jdump(decks, f)
            ctx = ctx_for(tmp, decks=f)
            w.state_update(ctx['state'], last_429='2026-12-07T00:00:00+00:00')
            w.step_probes(ctx)
            r1 = w.jload(ctx['p']('probe_queries.json'))
            self.assertEqual([q['key'] for q in r1], ['probe:a:a0', 'probe:a:a1', 'probe:b:b0', 'probe:b:b1'])
            self.assertEqual(r1[0]['arguments']['regionCode'], 'BR')
            self.assertTrue(r1[0]['arguments']['q'].startswith('qa0 -christmas'))
            self.assertEqual(r1[0]['arguments']['publishedAfter'], '2026-11-30T00:00:00Z')
            w.step_probes(ctx)
            r2 = [q['key'] for q in w.jload(ctx['p']('probe_queries.json'))]
            self.assertEqual(r2, ['probe:c:c0', 'probe:c:c1', 'probe:a:a2', 'probe:a:a0'])   # sıradaki desteler, imleç devam
            st = w.jload(ctx['state'])
            self.assertIn('last_429', st)                                                      # 429 kaydı ezilmedi
            self.assertEqual(len(st['rotation']['history']), 2)


class IngestSources(unittest.TestCase):
    def test_probe_results_become_seeds_with_views_from_details(self):
        with tempfile.TemporaryDirectory() as tmp:
            ctx = ctx_for(tmp)
            probe = {'probe:region:BR pt': {'data': {'items': [
                {'id': {'videoId': f'PROBEVID00{i}'}, 'snippet': {'title': t, 'channelId': f'UCp{i}', 'channelTitle': f'P{i}'}}
                for i, t in enumerate(['Natal Christmas hits', 'Samba &amp; domingo', 'Pagode na laje', 'Bossa na varanda', 'Forró'])]}}}
            det = {'details': {'items': [{'id': 'PROBEVID001', 'statistics': {'viewCount': '121000'}}]}}
            files = []
            for n, d in (('p.json', probe), ('d.json', det)):
                files.append(os.path.join(tmp, n)); w.jdump(d, files[-1])
            w.jdump(['x'], ctx['p']('chain_seeds.json'))
            ctx['args'].ingest = files
            w.step_ingest(ctx)
            got = w.jload(ctx['p']('chain.json'))['probe:region:BR pt']
            self.assertEqual(got[1]['title'], 'Samba & domingo')            # &amp; çözülür
            self.assertEqual(got[1]['meta'][1], '121000 views')             # izlenme başka dosyadaki ayrıntıdan
            # Noel videosu tohum olmaz, sorgu başına ilk 3
            self.assertEqual(w.jload(ctx['p']('chain_seeds.json')), ['x', 'PROBEVID001', 'PROBEVID002', 'PROBEVID003'])


class ChainFallbacks(unittest.TestCase):
    def test_pending_seeds_get_composio_fallback(self):
        with tempfile.TemporaryDirectory() as tmp:
            ctx = ctx_for(tmp)
            w.state_update(ctx['state'], last_429=datetime.datetime.now(datetime.timezone.utc).isoformat())
            w.jdump(['AAAAAAAAAAA'], ctx['p']('chain_seeds.json'))
            w.jdump([{'id': 'AAAAAAAAAAA', 'cid': 'C', 'title': 'Some Rising Theme | Long Mix For Nights'}], ctx['p']('outliers.json'))
            w.step_chain(ctx)
            self.assertEqual(w.jload(ctx['p']('chain_pending.json')), ['AAAAAAAAAAA'])
            self.assertEqual(w.jload(ctx['p']('fallback_queries.json'))[0]['tool_slug'], 'YOUTUBE_SEARCH_YOU_TUBE')
            self.assertEqual(w.jload(ctx['p']('tinyfish_jobs.json'))[0]['arguments']['browser_profile'], 'lite')
            job = w.jload(ctx['p']('apify_job.json'))
            self.assertEqual(job['arguments']['input']['seedVideoIds'], 'AAAAAAAAAAA')
            self.assertEqual(job['arguments']['maxTotalChargeUsd'], 0.18)                     # 0,02 + 0,015 × 11

    def test_tinyfish_results_get_channel_ids_from_details(self):
        with tempfile.TemporaryDirectory() as tmp:
            ctx = ctx_for(tmp)
            tf = {'SEEDSEEDSEE': {'result': {'videos': [{'video_id': 'TFVIDEO0001', 'title': 'Quiet Dystopia | x', 'channel_name': 'QD'}]}}}
            det = {'details': {'items': [{'id': 'TFVIDEO0001', 'snippet': {'channelId': 'UCqd'}, 'statistics': {'viewCount': '121000'}}]}}
            f1, f2 = os.path.join(tmp, 't.json'), os.path.join(tmp, 'd.json')
            w.jdump(tf, f1)
            ctx['args'].ingest = [f1]
            w.step_ingest(ctx)
            self.assertEqual(w.jload(ctx['p']('details_needed.json'))[0]['arguments']['id'], ['TFVIDEO0001'])
            w.jdump(det, f2)
            ctx['args'].ingest = [f1, f2]
            w.step_ingest(ctx)
            got = w.jload(ctx['p']('chain.json'))['SEEDSEEDSEE'][0]
            self.assertEqual((got['cid'], got['meta'][1]), ('UCqd', '121000 views'))

    def test_apify_rows_grouped_by_seed(self):
        with tempfile.TemporaryDirectory() as tmp:
            ctx = ctx_for(tmp)
            rows = {'data': {'items': [
                {'videoId': 'SEEDSEEDSEE', 'depth': 0, 'itemType': 'seed'},
                {'videoId': 'REL00000001', 'videoTitle': 'Delta Blues 1930s &amp; more', 'channelId': 'UCa', 'channelTitle': 'A',
                 'discoveredVia': 'SEEDSEEDSEE', 'depth': 1, 'itemType': 'video', 'publishedTimeText': '2d ago'},
                {'videoId': 'REL00000002', 'videoTitle': 'x', 'discoveredVia': 'SEEDSEEDSEE', 'depth': 1, 'itemType': 'video'}]}}
            f = os.path.join(tmp, 'a.json'); w.jdump(rows, f)
            w.jdump(['SEEDSEEDSEE'], ctx['p']('chain_pending.json'))
            ctx['args'].ingest = [f]
            w.step_ingest(ctx)
            got = w.jload(ctx['p']('chain.json'))['SEEDSEEDSEE']
            self.assertEqual([(x['id'], x['title'], x['cid']) for x in got], [('REL00000001', 'Delta Blues 1930s & more', 'UCa')])
            self.assertEqual(w.jload(ctx['p']('chain_pending.json')), [])


class Refresh(unittest.TestCase):
    def test_adds_cluster_channels_and_retires_done_and_silent(self):
        with tempfile.TemporaryDirectory() as tmp:
            watch = {'UCdone': {'name': 'D', 'theme': 'mafia-techno'}, 'UCquiet': {'name': 'Q', 'theme': 'x'},
                     'UCback': {'name': 'B', 'theme': 'y', 'active': False, 'reason': 'sessiz'}, 'UClive': {'name': 'L', 'theme': 'z'}}
            ts = {'mafia-techno': {'status': 'opened'}}
            w.jdump({'updated': '2026-12-01', 'channels': watch, 'theme_status': ts}, os.path.join(tmp, 'watchlist.json'))
            ctx = ctx_for(tmp, watch=dict(watch), theme_status=ts)
            w.jdump({'UCquiet': [{'pub': '2026-10-01'}], 'UCback': [{'pub': '2026-12-10'}], 'UClive': [{'pub': '2026-12-12'}],
                     'UCdone': [{'pub': '2026-12-12'}]}, ctx['p']('rss_raw.json'))
            w.jdump({'UCnew1': {'name': 'N1', 'patterns': ['Dark Dystopian Ambient'], 'best_cluster': 5, 'best_independent': 4},
                     'UCweak': {'name': 'W', 'patterns': ['x y'], 'best_cluster': 3, 'best_independent': 2},
                     'name:Some Channel': {'name': 'S', 'patterns': ['a b'], 'best_cluster': 6, 'best_independent': 6}},
                    ctx['p']('watchlist_candidates.json'))
            w.step_refresh(ctx)
            wl = w.jload(os.path.join(tmp, 'watchlist.json'))['channels']
            self.assertEqual(wl['UCnew1']['theme'], 'dark-dystopian-ambient')
            self.assertNotIn('UCweak', wl)                 # bağımsız kanal < 3
            self.assertNotIn('name:Some Channel', wl)      # kanal kimliği yok
            self.assertFalse(wl['UCdone']['active'])
            self.assertFalse(wl['UCquiet']['active'])
            self.assertTrue(wl['UCback']['active'])
            self.assertTrue(wl['UClive'].get('active', True))
            r = w.jload(ctx['p']('refresh.json'))
            self.assertEqual((r['active_before'], r['active_after']), (3, 3))
            self.assertIn('UCnew1', ctx['watch'])

    def test_one_big_cluster_does_not_fill_the_list(self):
        with tempfile.TemporaryDirectory() as tmp:
            w.jdump({'channels': {}, 'theme_status': {}}, os.path.join(tmp, 'watchlist.json'))
            ctx = ctx_for(tmp, max_add=6)
            cand = {f'UCbig{i}': {'name': f'B{i}', 'patterns': ['big one'], 'best_cluster': 16, 'best_independent': 16} for i in range(10)}
            cand.update({f'UCs{i}': {'name': f'S{i}', 'patterns': ['small one'], 'best_cluster': 3, 'best_independent': 3} for i in range(3)})
            w.jdump(cand, ctx['p']('watchlist_candidates.json'))
            w.step_refresh(ctx)
            themes = list(w.jload(ctx['p']('refresh.json'))['added'].values())
            self.assertEqual((themes.count('big-one'), themes.count('small-one')), (3, 3))   # temalar sırayla
            ctx['args'].max_add = 40; ctx['args'].dry_run = True
            w.jdump({'channels': {}, 'theme_status': {}}, os.path.join(tmp, 'watchlist.json'))
            w.step_refresh(ctx)
            themes = list(w.jload(ctx['p']('refresh.json'))['added'].values())
            self.assertEqual(themes.count('big-one'), w.PER_THEME)                             # tema başına üst sınır

    def test_dry_run_does_not_write(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = os.path.join(tmp, 'watchlist.json')
            w.jdump({'channels': {}, 'theme_status': {}}, p)
            ctx = ctx_for(tmp, dry_run=True)
            w.jdump({'UCn': {'name': 'N', 'patterns': ['p q'], 'best_cluster': 3, 'best_independent': 3}}, ctx['p']('watchlist_candidates.json'))
            w.step_refresh(ctx)
            self.assertEqual(w.jload(p)['channels'], {})
            self.assertIn('UCn', w.jload(ctx['p']('refresh.json'))['added'])


if __name__ == '__main__':
    unittest.main()
