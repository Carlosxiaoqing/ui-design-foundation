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
        for key in ("009", "021", "035", "043", "044", "045", "046", "047", "058", "068"):
            self.assertNotIn(key, self.sources)
            self.assertEqual(results("find", key), [])
            self.assertEqual(results("find", key, "--include-manual")[0]["id"], key)

    def test_source_and_demo_coverage(self):
        ids = {ref for card in self.cards for ref in card["refs"]}
        demo_ids = {card["demo"] for card in self.cards if "demo" in card}
        self.assertGreaterEqual(len(demo_ids), 12)
        for n in range(1, 17):
            key = f"D{n:02}"
            self.assertIn(key, ids)
            source = self.sources[key]
            if "repo" in source:
                prefix = source["repo"] + "/blob/"
                self.assertTrue(source["url"].startswith(prefix))
                sha = source["url"][len(prefix):].split("/")[0]
                self.assertRegex(sha, "^[a-f0-9]{40}$")
                self.assertTrue(source["license_url"].startswith(prefix + sha + "/"))
