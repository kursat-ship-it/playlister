"""Offline tests for discovery/weekly.py (no network). Run: cd discovery && python3 -m unittest discover -s tests"""
import datetime, json, os, sys, tempfile, types, unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import weekly as w

TODAY = datetime.date(2026, 12, 14)


def ctx_for(tmp, watch=None, theme_status=None, **args):
    a = types.SimpleNamespace(include_done=False, seeds=15, extra_channels=None, seed_ids=None, patterns=None)
    a.__dict__.update(args)
    return dict(args=a, today=TODAY, watch=watch or {}, theme_status=theme_status or {},
                p=lambda f: os.path.join(tmp, f), snap=os.path.join(tmp, 'video_snapshots.csv'))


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


if __name__ == '__main__':
    unittest.main()
