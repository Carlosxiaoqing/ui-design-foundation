"""Offline regression checks. Network calls are stubbed."""
import io
import json
import re
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import catalog
import patterns


def results(*args):
    output = io.StringIO()
    with patch.object(sys, "argv", ["catalog", *args, "--json"]), redirect_stdout(output):
        catalog.main()
    return json.loads(output.getvalue())


def query(*args):
    return [r["id"] for r in results(*args)]


class CatalogTest(unittest.TestCase):
    def test_mappings(self):
        rows = catalog.load()
        self.assertEqual(len([r for r in rows if r["id"].isdigit()]), 100)
        with redirect_stdout(io.StringIO()):
            catalog.build(rows, False)

    def test_filters(self):
        self.assertIn("M01", query("find", "--scene", "mobile", "倒计时"))
        self.assertIn("G02", query("find", "--scene", "game-ui", "--tag", "计分", "--tag", "聚会"))
        self.assertNotIn("G02", query("find", "--scene", "game-engine"))
        self.assertEqual(query("find", "m02"), ["M02"])
        self.assertNotIn("058", query("find"))
        self.assertNotIn("058", query("due", "--include-manual"))
        self.assertEqual(query("find", "058", "--include-manual"), ["058"])

    def test_invalid_or_repeated_entry(self):
        row = next(r for r, _ in catalog.records("catalog/sources") if r["id"] == "G01")
        with patch.object(catalog, "records", return_value=[(row, "one"), (row, "two")]):
            with self.assertRaisesRegex(ValueError, "重复"):
                catalog.load()

    def test_tasks(self):
        for terms, card in [
            (["--product", "office", "--platform", "web", "跨页"], "paged-selection"),
            (["--platform", "miniapp", "防连点"], "booking-submit"),
            (["--product", "game", "手柄", "切换"], "game-menu-focus"),
            (["--task", "键位冲突"], "game-key-rebinding"),
            (["--style", "深色"], "appearance-preference"),
            (["--interaction", "取消", "--component", "按钮", "X02"], "button-press"),
            (["--scene", "ai", "停止生成"], "chat-stop"),
        ]:
            with self.subTest(terms=terms):
                self.assertIn(card, query("pattern", *terms))
        self.assertNotIn("booking-submit", query("pattern", "--platform", "ios"))
        self.assertNotIn("cart-quantity", query("pattern", "--platform", "miniapp", "预约"))
        self.assertNotIn("booking-submit", query("pattern", "App"))
        self.assertIn("appearance-preference", query("pattern", "App"))
        self.assertIn("I03", query("find", "固定操作区"))

    def test_reference_lookup(self):
        card, = results("pattern", "chat-scroll")
        self.assertEqual([r["id"] for r in card["sources"]], card["refs"])
        self.assertTrue((catalog.ROOT / card["path"]).is_file())
        for source in card["sources"]:
            self.assertIn(card["id"], results("find", source["id"])[0]["patterns"])
            self.assertTrue(source["evidence"])
        self.assertEqual(query("pattern", "058", "--include-manual"), [])

    def test_card_validation(self):
        cards, sources = catalog.load_cards(catalog.load())
        valid = cards[0]
        for changes in ({"refs": ["UNKNOWN"]}, {"refs": ["058"]}, {"platforms": ["x"]},
                        {"components": []}, {"id": "../etc"}, {"tasks": ["x", "x"]}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                patterns.validate([(dict(valid, **changes), "samples")], sources)
        with self.assertRaisesRegex(ValueError, "重复"):
            patterns.validate([(valid, "a"), (valid, "b")], sources)

    def test_public_tree(self):
        for path in catalog.ROOT.rglob("*"):
            if ".git" not in path.parts:
                self.assertNotIn(path.name.lower(), {"project", "projects"})
                self.assertNotIn(path.suffix.lower(), {".zip", ".rar", ".7z", ".tar", ".tgz"})

    def test_reviews(self):
        original = catalog.records
        rev = dict(id="051", checked="2026-12-20", url="https://example.org/review",
                   evidence="unit test", limits="only text")

        def with_review(directory):
            if directory == "research/reviews":
                return [(rev, "test.json")]
            return original(directory)

        with patch.object(catalog, "records", side_effect=with_review):
            row = next(r for r in catalog.load() if r["id"] == "051")
            self.assertEqual(row["reviewed_url"], rev["url"])
            self.assertNotEqual(row["url"], rev["url"])

    def test_updates(self):
        output = io.StringIO()
        commit = dict(sha="e" * 40, commit={"committer": {"date": "2026-12-19"}})
        with patch.object(catalog, "github", side_effect=[[commit], {"tag_name": "v1"}]) as api:
            with redirect_stdout(output):
                catalog.updates(catalog.load(), ["G01", "051"])
            self.assertEqual(api.call_count, 2)
            self.assertIn("与记录不同", output.getvalue())
            self.assertIn("v1", output.getvalue())
            with self.assertRaises(ValueError):
                catalog.updates(catalog.load(), ["058"])

    def test_local_references(self):
        for page in catalog.ROOT.rglob("*.md"):
            if ".git" in page.parts:
                continue
            body = page.read_text(encoding="utf-8")
            for path in re.findall(r"\]\(([^\s)#<>]+)", body):
                if "://" not in path:
                    self.assertTrue((page.parent / path).exists(), f"{page.name} → {path}")
