"""Offline tests for the radar (stdlib only): python -m unittest discover -s tests   (run from pilot/)."""
import datetime, os, re, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import pick_candidates, profiles, radar_lib as rl

D = datetime.date
TODAY = D(2026, 11, 10)
GENRE = profiles.title_re("downtempo")
GENERIC = profiles.generic_tokens("downtempo")


def vid(i="a", views=10000, up="20261101", subs=1000, dur=3600, title="Dark Trip-Hop Mix", ch="c1", live="not_live"):
    return {"id": i, "title": title, "channel": ch, "channel_id": ch, "channel_follower_count": subs,
            "view_count": views, "upload_date": up, "duration": dur, "live_status": live}


class VideoSignal(unittest.TestCase):
    def test_skips_short_live_and_undated(self):
        self.assertIsNone(rl.video_signal(vid(dur=300), TODAY))
        self.assertIsNone(rl.video_signal(vid(live="is_live"), TODAY))
        self.assertIsNone(rl.video_signal(vid(up=None), TODAY))

    def test_single_snapshot_is_an_estimate(self):
        s = rl.video_signal(vid(views=45000, up="20261101", subs=1000), TODAY)
        self.assertEqual((s["vpd_basis"], s["recent_vpd"], s["accel"]), ("estimate", None, None))
        self.assertEqual(s["lifetime_vpd"], 5000)
        self.assertEqual(s["label"], "breakout")

    def test_old_video_without_history_is_steady(self):
        self.assertEqual(rl.video_signal(vid(views=900000, up="20250101"), TODAY)["label"], "steady")

    def test_measured_rise_of_an_old_video(self):
        # 400 days old, 100k views (250/day lifetime) but +6000 in the last 6 days -> 1000/day, 4x its average
        s = rl.video_signal(vid(views=106000, up="20251006"), TODAY, [(D(2026, 11, 4), 100000)])
        self.assertEqual((s["vpd_basis"], s["recent_vpd"], s["window_days"]), ("measured", 1000, 6))
        self.assertEqual(s["accel_basis"], "lifetime_avg")
        self.assertGreater(s["accel"], 3)
        self.assertEqual(s["label"], "rising")

    def test_three_snapshots_use_previous_window_and_detect_fading(self):
        hist = [(D(2026, 11, 1), 10000), (D(2026, 11, 5), 50000)]            # 10k/day before
        s = rl.video_signal(vid(views=55000, up="20261025"), TODAY, hist)    # 1k/day now
        self.assertEqual((s["accel_basis"], s["accel"], s["label"]), ("snapshots", 0.1, "fading"))

    def test_same_day_snapshot_is_ignored(self):
        s = rl.video_signal(vid(), TODAY, [(TODAY, 10000)])
        self.assertEqual(s["vpd_basis"], "estimate")

    def test_early_signal_small_channel(self):
        s = rl.video_signal(vid(views=2400, up="20261106", subs=2000), TODAY)   # 600/day, 1.2x subs, 4 days old
        self.assertEqual(s["label"], "early")


class Phrases(unittest.TestCase):
    def test_compound_genre_is_never_cut(self):
        p = rl.title_phrases("Dark Jazz, Noir Jazz & Downtempo Trip-Hop // 4AM: Empty Highway")
        self.assertIn("noir jazz downtempo trip hop", p)
        self.assertIn("dark jazz", p)
        self.assertFalse(any(x.endswith(" trip") for x in p))

    def test_dates_and_edge_stopwords_dropped(self):
        p = rl.title_phrases("TRIP HOP MIX 2026 • Music for Late Night Drives | October 2026")
        self.assertIn("trip hop mix", p)
        self.assertNotIn("for late night", p)
        self.assertFalse(any("2026" in x or "october" in x for x in p))

    def test_intent_levels(self):
        self.assertEqual(rl.intent_level("dark trip hop", GENRE, GENERIC, 3), "medium_tail")
        self.assertEqual(rl.intent_level("trip hop mix", GENRE, GENERIC, 3), "broad_baseline")
        self.assertEqual(rl.intent_level("dark jazz", GENRE, GENERIC, 3), "context_only")
        self.assertEqual(rl.intent_level("dark trip hop", GENRE, GENERIC, 1), "creator_identity")
        # a channel merely containing a genre word must not turn a genre phrase into its identity
        self.assertEqual(rl.intent_level("dark trip hop", GENRE, GENERIC, 3, ["Byose Trip", "A", "B"]), "medium_tail")

    def _hot(self, specs):
        return [rl.video_signal(vid(i=str(n), title=t, ch=c, views=45000), TODAY) for n, (t, c) in enumerate(specs)]

    def test_theme_needs_two_channels(self):
        one = self._hot([("Smoky Trip-Hop Mix | vol 1", "c1"), ("Smoky Trip-Hop Mix | vol 2", "c1")])
        self.assertEqual(rl.mine_phrases(one, GENRE, GENERIC), [])
        two = self._hot([("Smoky Trip-Hop Mix | vol 1", "c1"), ("Smoky Trip Hop for Rainy Nights", "c2")])
        rows = rl.mine_phrases(two, GENRE, GENERIC)
        self.assertEqual([r["phrase"] for r in rows], ["smoky trip hop"])
        self.assertEqual((rows[0]["channels"], rows[0]["intent_level"]), (2, "medium_tail"))

    def test_solo_mode_keeps_single_channel_genre_phrases(self):
        one = self._hot([("Anatolian Downtempo Mix | vol 1", "c1")])
        rows = rl.mine_phrases(one, GENRE, GENERIC, min_channels=1, solo=True)
        self.assertEqual([(r["phrase"], r["intent_level"], r["channels"]) for r in rows], [("anatolian downtempo mix", "medium_tail", 1)])
        sug = {"anatolian downtempo": {"query": "anatolian downtempo", "yt_hits": 1, "google_hits": 0, "prefixes": ["a"]}}
        rows = rl.mine_phrases(one, GENRE, GENERIC, sug, min_channels=1, solo=True)
        self.assertEqual(rows[0]["phrase"], "anatolian downtempo")           # the autocompleted phrase wins over the longer one
        broad = self._hot([("Trip Hop Mix | vol 1", "c1")])
        self.assertEqual(rl.mine_phrases(broad, GENRE, GENERIC, min_channels=1, solo=True), [])

    def test_context_phrase_needs_autocomplete(self):
        hot = self._hot([("Late Night | Trip-Hop", "c1"), ("Late Night | Downtempo", "c2")])
        self.assertEqual(rl.mine_phrases(hot, GENRE, GENERIC), [])
        sug = {"late night": {"query": "late night", "yt_hits": 2, "google_hits": 0, "prefixes": ["x"]}}
        self.assertEqual([r["phrase"] for r in rl.mine_phrases(hot, GENRE, GENERIC, sug)], ["late night"])

    def test_query_package_has_all_four_levels(self):
        hot = self._hot([("Smoky Trip-Hop Mix | Rainy Night", "Chan One"), ("Smoky Trip Hop | Rain", "c2")])
        sug = {"smoky trip hop jazz": {"query": "smoky trip hop jazz", "yt_hits": 1, "google_hits": 0, "prefixes": ["a"]},
               "what is smoky trip hop": {"query": "what is smoky trip hop", "yt_hits": 0, "google_hits": 9, "prefixes": ["a"]}}
        row = rl.mine_phrases(hot, GENRE, GENERIC, sug)[0]
        q = rl.query_package(row, GENRE, ["trip hop mix"])
        self.assertEqual(q["broad_baseline"], "trip hop mix")
        self.assertEqual(q["medium_tail"], ["smoky trip hop", "smoky trip hop jazz"])   # question row filtered out
        self.assertTrue(q["creator_identity"] and q["exact_title"])


class Naming(unittest.TestCase):
    def _v(self, title, subs, ch="Some DJ"):
        return rl.video_signal(vid(title=title, subs=subs, ch=ch, views=45000), TODAY)

    def test_known_dj_set_takes_exact_title(self):
        n = rl.naming_mode(self._v("TONI BA | Trip-Hop DJ Set | SECTION.", 120000), ["dark trip hop"])
        self.assertEqual(n["mode"], "exact_title")

    def test_set_known_through_autocomplete(self):
        sug = {"some dj boiler room": {"yt_hits": 1, "google_hits": 0, "prefixes": ["x"]}}
        self.assertEqual(rl.naming_mode(self._v("Some DJ live at Fabric | Trip Hop", 900), [], sug)["mode"], "exact_title")

    def test_unknown_set_is_held_or_falls_back_to_theme(self):
        v = self._v("Dark Trip-Hop | Live Set", 900)
        self.assertEqual(rl.naming_mode(v, [])["mode"], "hold_unknown_set")
        self.assertEqual(rl.naming_mode(v, ["dark trip hop"])["mode"], "theme")

    def test_theme_video_and_offset_word(self):
        self.assertEqual(rl.naming_mode(self._v("Dark Trip-Hop Mix // Sunset Drive", 900000), ["dark trip hop"])["mode"], "theme")
        self.assertEqual(rl.naming_mode(self._v("Mindset Trip-Hop Mix", 900000), [])["mode"], "none")


class ProfilesAndPick(unittest.TestCase):
    def test_default_profile_keeps_pilot_paths(self):
        self.assertTrue(profiles.candidates_file("downtempo").endswith("candidates.txt"))
        self.assertTrue(profiles.day_dir("2026-11-04", "downtempo").endswith(os.path.join("data", "2026-11-04")))
        self.assertTrue(profiles.day_dir("2026-11-04", "house").endswith(os.path.join("data", "house", "2026-11-04")))
        self.assertEqual(len(profiles.suggest_prefixes("downtempo")), 388)

    def test_title_filters(self):
        self.assertTrue(profiles.title_re("house").search("Organic House Mix"))
        self.assertFalse(profiles.title_re("house").search("Coffeehouse Jazz"))
        self.assertTrue(profiles.title_re("rnb").search("Chill R&B Mix"))
        self.assertTrue(profiles.title_re("rnb").search("late night rnb"))

    def test_pick_keeps_listening_queries_only(self):
        a = lambda yt, g, n: {"yt_hits": yt, "google_hits": g, "prefixes": ["p"] * n}
        agg = {"deep house mix": a(3, 1, 3), "what is deep house": a(0, 9, 4), "deep house ableton tutorial": a(4, 0, 4),
               "sunset deep house": a(1, 0, 1), "jazz mix": a(5, 5, 5), "deep house": a(1, 1, 1)}
        self.assertEqual(pick_candidates.pick(agg, profiles.title_re("house")), ["deep house mix", "deep house"])

    def test_latin_script_kept_other_scripts_dropped(self):
        self.assertTrue(rl.is_listening_query("música relajante mix"))
        self.assertTrue(rl.is_listening_query("türkü downtempo"))
        self.assertFalse(rl.is_listening_query("лофи музыка"))
        self.assertFalse(rl.is_listening_query("लोफी गाने"))
        self.assertIn("café", rl.tokens("Café Jazz Mix"))


if __name__ == "__main__":
    unittest.main()
