"""Offline tests for discovery/weekly.py (no network). Run: cd discovery && python3 -m unittest discover -s tests"""
import datetime, json, os, sys, tempfile, types, unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import weekly as w

TODAY = datetime.date(2026, 12, 14)


def ctx_for(tmp, watch=None, theme_status=None, **args):
    a = types.SimpleNamespace(include_done=False, seeds=15, extra_channels=None, seed_ids=None, patterns=None,
                              ingest=None, force_chain=False, resume=False)
    a.__dict__.update(args)
    return dict(args=a, today=TODAY, watch=watch or {}, theme_status=theme_status or {},
                p=lambda f: os.path.join(tmp, f), snap=os.path.join(tmp, 'video_snapshots.csv'), state=os.path.join(tmp, 'state.json'))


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


if __name__ == '__main__':
    unittest.main()
