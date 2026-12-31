"""Offline acceptance suite for task routing and recipe boundaries."""
import unittest

import catalog
import guidance
import patterns
from test_catalog import results


class GuidanceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cards, cls.sources = catalog.load_cards(catalog.load())
        cls.recipes = guidance.validate(catalog.records("catalog/recipes"), cls.cards, catalog.SCENES)

    def test_routing(self):
        seen = set()
        covered = set()
        for line in (catalog.ROOT / "scripts/recommendations.tsv").read_text().splitlines():
            if not line or line.startswith("#"):
                continue
            platform, words, expected, *flags = line.split("\t")
            args = ["--platform", platform, *words.split(), *" ".join(flags).split()]
            with self.subTest(query=args):
                self.assertNotIn(tuple(args), seen)
                seen.add(tuple(args))
                response = results("recommend", *args)
                hits = response["matches"]
                self.assertIn(expected, [hit["id"] for hit in hits[:3]])
                self.assertFalse(response["transfer"])
                self.assertLessEqual(len(hits), 3)
                for hit in hits:
                    self.assertIn(platform, hit["platforms"])
                    self.assertTrue(hit["reasons"])
                    self.assertTrue((catalog.ROOT / hit["path"]).is_file())
                covered.add(expected)
        self.assertGreaterEqual(len(seen), 100)
        self.assertTrue({r["id"] for r in self.recipes} <= covered)
        self.assertTrue({c["id"] for c in self.cards} <= covered)

    def test_motion_paths_agree(self):
        # Sources keep their own scenes. Authored motion guidance also qualifies a card.
        expected = {c["id"] for c in self.cards if c.get("motion") or
                    any("motion" in self.sources[k]["scenes"] for k in c["refs"])}
        self.assertIn("game-skill-release", expected)
        self.assertTrue(patterns.in_scene({"refs": ["D01"]}, "motion", self.sources))
        self.assertFalse(patterns.in_scene({"refs": ["D14"]}, "motion", self.sources))
        self.assertEqual(expected, {c["id"] for c in results("pattern", "--scene", "motion")})
        hits = results("recommend", "--scene", "motion", "--kind", "pattern",
                       "--limit", str(len(self.cards)))["matches"]
        self.assertEqual(expected, {c["id"] for c in hits})
        scene = (catalog.ROOT / "scenes/motion/README.md").read_text()
        for card in self.cards:
            self.assertEqual(card["id"] in expected, f"cards/{card['id']}.md)" in scene)
        self.assertFalse(results("recommend", "--scene", "motion", "--input", "keyboard",
                                 "--platform", "web", "技能")["matches"])

    def test_motion_source_routes(self):
        moved = set("005 011 012 013 014 015 016 017 018 019 020 022 023 024 025 "
                    "026 031 032 036 037 038 039 040 041 042".split())
        active = {r["id"] for r in results("find", "--scene", "motion")}
        self.assertFalse(moved & active)
        self.assertTrue({"054", "079", "X07", "D01"} <= active)
        all_rows = {r["id"]: r for r in results("find", "--include-manual")}
        self.assertTrue(moved <= all_rows.keys())
        for key in moved:
            self.assertNotIn("motion", all_rows[key]["scenes"])
        self.assertIn("brand", all_rows["015"]["scenes"])
        self.assertIn("graphics", all_rows["031"]["scenes"])
        self.assertIn("角色动画", all_rows["020"]["tags"])

    def test_reference_pruning(self):
        for key, expected in (("X01", []), ("X03", []), ("X07", ["task-reorder-preview"]),
                              ("D08", ["chart-probe"])):
            self.assertEqual(results("find", key)[0]["patterns"], expected)
        cards = {c["id"]: c for c in self.cards}
        self.assertTrue({"D17", "D18"} <= set(cards["report-empty"]["refs"]))
        self.assertTrue({"W06", "W07", "I08", "X07"} <= set(cards["task-reorder-preview"]["refs"]))
        self.assertNotIn("undo-toast-pause", next(r["cards"] for r in self.recipes
                                                  if r["id"] == "approval-flow"))

    def test_watchlist_is_distinct_from_reports(self):
        for platform in ("web", "h5"):
            for term in ("行情", "K线", "K 线", "自选股"):
                cards = results("pattern", "--platform", platform, term)
                self.assertEqual([c["id"] for c in cards], ["quote-candles"])
                hits = results("recommend", "--platform", platform, term)["matches"]
                self.assertEqual({h["id"] for h in hits}, {"watchlist-quotes", "quote-candles"})

    def test_transfer_and_empty(self):
        resp = results("recommend", "--platform", "ios", "跟随系统")
        self.assertEqual(resp["matches"], [])
        self.assertTrue(resp["transfer"])
        self.assertTrue(all(h["scope"] == "transfer" for h in resp["transfer"]))
        for args in (["--input", "touch", "Dock"], ["--platform", "web", "虚拟摇杆", "--input", "touch"],
                     ["--product", "game", "图表"], ["快速结账凭空猜测"]):
            response = results("recommend", *args)
            self.assertFalse(response["matches"] + response["transfer"])
        self.assertEqual(results("recommend", "--platform", "web", "按钮", "--limit", "1")
                         ["matches"][0]["id"], "button-press")

    def test_invalid_recipe(self):
        sample = self.recipes[0]
        for changes in (dict(cards=["no-such-card", "button-press"]),
                        dict(id="button-press"), dict(id="../oops"), dict(avoid=""),
                        dict(cards=["chat-scroll", "chat-scroll"]), dict(platforms=["miniapp", "ios"]),
                        dict(scenes=["unknown"]), dict(unknown=["field"])):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                guidance.validate([(dict(sample, **changes), "invalid")], self.cards, catalog.SCENES)

    def test_invalid_details(self):
        sample = next(c for c in self.cards if "motion" not in c and "fallback" not in c)
        for changes in (dict(motion=["移动"]), dict(inputs=["hand"]), dict(demo="../file")):
            with self.assertRaises(ValueError):
                patterns.validate([(dict(sample, **changes), "invalid")], self.sources)

    def test_manual_sources(self):
        for key in ("009", "012", "016", "018", "019", "021", "026", "035", "039", "042",
                    "043", "044", "045", "046", "047", "058", "068"):
            self.assertNotIn(key, self.sources)
            self.assertEqual(results("find", key), [])
            self.assertEqual(results("find", key, "--include-manual")[0]["id"], key)

    def test_source_and_demo_coverage(self):
        ids = {ref for card in self.cards for ref in card["refs"]}
        demo_ids = {card["demo"] for card in self.cards if "demo" in card}
        self.assertGreaterEqual(len(demo_ids), 12)
        for n in range(1, 20):
            key = f"D{n:02}"
            self.assertIn(key, ids)
            source = self.sources[key]
            if "repo" in source:
                prefix = source["repo"] + "/blob/"
                self.assertTrue(source["url"].startswith(prefix))
                sha = source["url"][len(prefix):].split("/")[0]
                self.assertRegex(sha, "^[a-f0-9]{40}$")
                self.assertTrue(source["license_url"].startswith(prefix + sha + "/"))
