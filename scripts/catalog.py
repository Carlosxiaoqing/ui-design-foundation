#!/usr/bin/env python3
"""按设计任务查找交互案例和参考来源。"""
import argparse
import csv
import hashlib
import json
import re
import sys
from datetime import date, timedelta
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import quote, urlsplit
from urllib.request import HTTPRedirectHandler, build_opener

import patterns
import guidance

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = "archive/stations.csv"
DIGEST = "bd9f52d050a22f12da2cd2c02871b8f8cce2be2eb6e7490a9b7fe74ebca7092d"
ORIGINAL = ("https://github.com/Carlosxiaoqing/ui-design-foundation/blob/"
            "15c8869721a4b9fabb1abbd61810223bdc640cc7/" + quote("100设计站-原始链接与能力索引-2026-12-06.md"))
SCENES = {
    "mobile": "移动端 手机 App H5",
    "miniapp": "微信小程序",
    "ai": "AI 助手 对话",
    "game-ui": "游戏界面",
    "game-engine": "游戏引擎 运行时",
    "web": "网站 网页",
    "dashboard": "后台 管理 工作台 SaaS",
    "design-system": "设计系统",
    "motion": "动效",
    "graphics": "三维 图形",
    "brand": "品牌",
}
MARK = "<!-- catalog: 自动生成，编辑对应来源后运行 build -->"
BLOCKED = "058"
# Keep film, digital art and historic sites in the archive for explicit research.
INSPIRATION = {"009", "012", "016", "018", "019", "021", "035", "039", "042", "068"}
NEEDS_REVIEW = {"026"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def text(path):
    return (ROOT / path).read_text(encoding="utf-8")


def original_entries():
    snapshot = (ROOT / SNAPSHOT).read_bytes().replace(b"\r\n", b"\n")
    require(hashlib.sha256(snapshot).hexdigest() == DIGEST, "原始快照发生变化，请对照 Git 历史检查")
    sites = list(csv.DictReader(snapshot.decode("utf-8").splitlines()))
    routes = list(csv.DictReader(text("catalog/stations.csv").splitlines()))
    ids = [f"{i:03}" for i in range(1, 101)]
    require([r["id"] for r in sites] == [r["id"] for r in routes] == ids,
            "历史清单及分类映射应保留原始编号顺序")
    for site, route in zip(sites, routes):
        site["line"] = int(site["line"])
        yield dict(site, scenes=route["scenes"].split(), tags=route["tags"].split(),
                   source=f"{ORIGINAL}?plain=1#L{site['line']}")


def records(folder):
    for path in sorted((ROOT / folder).glob("*.json")):
        rows = json.loads(text(path))
        require(isinstance(rows, list) and rows, f"{path} 需要非空 JSON 数组")
        for pos, row in enumerate(rows, 1):
            require(isinstance(row, dict), f"{path} 第 {pos} 条不是对象")
            yield row, str(path.relative_to(ROOT))


def verify(row, fields):
    key = row.get("id", "?")
    for field in fields.split():
        value = row.get(field)
        require(isinstance(value, str) and value.strip(), f"{key} 缺少文本字段 {field}")
    for field in ("url", "repo", "license_url"):
        if field in row:
            u = urlsplit(row[field])
            require(u.scheme == "https" and u.hostname and not u.username and not u.password
                    and not re.search(r"[\s<>]", row[field]), f"{key} 非法链接 {field}")
    if "checked" in row:
        require(date.fromisoformat(row["checked"]) <= date.today(), f"{key} 复核日不能在将来")


def load():
    items = {}
    urls = {}
    for row in original_entries():
        items[row["id"]] = row
    for record, path in records("catalog/sources"):
        row = record.copy()
        verify(row, "id name url use limits checked evidence")
        key = row["id"]
        require(re.fullmatch("[A-Z]+[0-9]{2,}", key) and key not in items, f"{path} 重复或非法编号 {key}")
        allowed = "id name url use limits checked evidence priority scenes tags repo license license_url".split()
        require(not set(row).difference(allowed), f"{key} 未知字段 {set(row).difference(allowed)}")
        require(isinstance(row.get("priority", False), bool), f"{key} priority 需为布尔值")
        if any(k in row for k in ("license", "license_url", "repo")):
            verify(row, "repo license license_url")
        row["source"] = path
        items[key] = row
    for key, row in items.items():
        verify(row, "id name url use")
        for field in ("scenes", "tags"):
            values = row.get(field)
            require(isinstance(values, list) and values and all(isinstance(v, str) and v.strip() for v in values)
                    and len(set(values)) == len(values), f"{key} {field} 需为非空、无重复的文本列表")
        require(set(row["scenes"]) <= SCENES.keys(), f"{key} 未知场景 {row['scenes']}")
        normalized = row["url"].rstrip("/")
        require(normalized not in urls, f"{key} 来源重复，已有 {urls.get(normalized)}")
        urls[normalized] = key
    seen = set()
    for review, path in records("research/reviews"):
        verify(review, "id checked url evidence limits")
        key, when = review["id"], review["checked"]
        require(key in items and key != BLOCKED, f"{path} 未收录或仅人工参考 {key}")
        require((key, when) not in seen, f"{key} {when} 请合并同日记录")
        seen.add((key, when))
        row = items[key]
        if when >= row.get("checked", ""):
            row.update(checked=when, reviewed_url=review["url"], evidence=review["evidence"],
                       limits=review["limits"], review=path)
    return list(items.values())


def status(row):
    if row["id"] == BLOCKED:
        return "人工参考"
    if row["id"] in INSPIRATION:
        return "仅供风格研究"
    if row["id"] in NEEDS_REVIEW and not row.get("review"):
        return "摘要待复核"
    return row["checked"] + " 局部复核" if row.get("checked") else "原文 · " + row["state"]


def cell(value):
    return " ".join(value.split()).replace("|", "\\|")


def rank(row, scene):
    return (not row.get("priority"), "line" in row,
            bool(scene and row["scenes"][0] != scene), row["id"])


def table(rows):
    lines = [MARK, "", "## 可查来源", "",
             "点名称打开原文，点编号查看记录。日期对应本条核对范围。历史状态见[初始资料](../../archive/README.md)。", "",
             "| 编号 | 来源与标签 | 可以研究的任务 | 边界和证据 |", "|---|---|---|---|"]
    for r in rows:
        key = r["id"]
        name = cell(r["name"])
        if key != BLOCKED:
            name = f"[{name}](<{r['url']}>)"
        if r.get("repo") and r["repo"] != r["url"]:
            name += f" · [仓库](<{r['repo']}>)"
        if r.get("license"):
            label = cell(r["license"])
            name += " · " + (f"[{label}](<{r['license_url']}>)" if r.get("license_url") else label)
        evidence = status(r)
        if r.get("review"):
            evidence += f" · [记录](../../{r['review']})"
        if r.get("limits"):
            evidence += "<br>" + cell(r["limits"])
        source = r["source"] if "line" in r else "../../" + r["source"]
        lines.append(f"| [{key}]({source}) | {name}<br>{cell(' · '.join(r['tags']))} "
                     f"| {cell(r['use'])} | {evidence} |")
    return "\n".join(lines) + "\n"


def manual(row):
    return (row["id"] == BLOCKED or row["id"] in INSPIRATION
            or ((row.get("state") == "历史受限" or row["id"] in NEEDS_REVIEW)
                and not row.get("review")))


def load_cards(rows):
    sources = {r["id"]: r for r in rows if not manual(r)}
    cards = patterns.validate(records("catalog/patterns"), sources)
    return cards, sources


def build(rows, write):
    cards, sources = load_cards(rows)
    recipes = guidance.validate(records("catalog/recipes"), cards, SCENES)
    demo_html = text(ROOT / "demos/index.html")
    for card in cards:
        if "demo" in card:
            require(f'id="{card["demo"]}"' in demo_html, f"{card['id']} 演示缺失")
    pages = dict(patterns.pages(cards, sources))
    pages.update(guidance.pages(recipes, cards))
    for scene in SCENES:
        path = ROOT / "scenes" / scene / "README.md"
        doc = text(path)
        intro, mark, _ = doc.partition(MARK)
        require(mark and intro.strip(), f"{path} 缺手工介绍或生成标记")
        group = sorted((r for r in sources.values() if scene in r["scenes"]), key=lambda r: rank(r, scene))
        require(group, f"{scene} 尚无来源")
        matches = [c for c in cards if patterns.in_scene(c, scene, sources)]
        links = "\n".join(f"- [{c['title']}](../../patterns/cards/{c['id']}.md)" for c in matches)
        doc = table(group)
        if links:
            doc = doc.replace("## 可查来源", f"## 相关设计案例\n\n{links}\n\n## 可查来源", 1)
        plans = [f"- [{r['title']}](../../recipes/{r['id']}.md)" for r in recipes if scene in r["scenes"]]
        if plans:
            doc = doc.replace(MARK, MARK + "\n\n## 页面组合\n\n" + "\n".join(plans), 1)
        pages[str(path.relative_to(ROOT))] = intro.rstrip() + "\n\n" + doc
    for folder in ("patterns/cards", "recipes"):
        for path in (ROOT / folder).glob("*.md"):
            require(str(path.relative_to(ROOT)) in pages, f"请检查已移除或改名的条目 {path.name}")
    changed = []
    for name, content in pages.items():
        path = ROOT / name
        if not path.exists() or text(path) != content:
            changed.append(name)
            if write:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8")
    require(write or not changed, f"请运行 build 更新 {', '.join(changed)}")
    print(f"已检查 {len(cards)} 条设计案例、{len(recipes)} 个组合、{len(rows)} 条来源、{len(SCENES)} 个场景。写入 {len(changed)} 页。")


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def github(path):
    """Only fetch public repository metadata from api.github.com. No tokens, no redirects."""
    with build_opener(NoRedirect).open("https://api.github.com/repos/" + path, timeout=12) as response:
        return json.load(response)


def updates(rows, ids):
    by_id = {r["id"]: r for r in rows}
    require(ids and len(ids) <= 5, "updates 每次指定 1–5 个编号，如 updates G01 M01")
    require(all(i in by_id and i != BLOCKED for i in ids), "含未知或限人工编号")
    failed = []
    for key in dict.fromkeys(ids):
        row = by_id[key]
        url = row.get("reviewed_url", row["url"])
        repo = re.fullmatch(r"https://github\.com/([\w.-]+/[\w.-]+)/?", row.get("repo", url))
        if not repo:
            print(f"{key} 无 GitHub 仓库，请人工核对 {url}")
            continue
        slug = repo[1]
        try:
            commit = github(f"{slug}/commits?per_page=1")[0]
            sha, timestamp = commit["sha"], commit["commit"]["committer"]["date"]
            pinned = re.match(rf"https://github\.com/{re.escape(slug)}/(?:tree|blob|commit)/([a-f0-9]{{40}})\b", url)
            if pinned:
                result = "与记录相同" if sha == pinned[1] else "与记录不同，需核对分支或标签"
            else:
                result = f"记录日期 {row.get('checked', '未核')}，未固定提交"
            print(f"{key} {slug} 默认分支 {sha[:12]} · {timestamp} · {result}")
            print(f"  https://github.com/{slug}/commit/{sha}")
            try:
                release = github(f"{slug}/releases/latest")
                print(f"  推荐发布版 {release['tag_name']} · https://github.com/{slug}/releases/latest")
            except HTTPError as exc:
                if exc.code != 404:
                    raise
                print("  未查到公开的 latest Release，请另核标签。")
        except (OSError, ValueError, KeyError, TypeError, IndexError) as exc:
            print(f"{key} 查询未完成 · {exc}", file=sys.stderr)
            failed.append(key)
    require(not failed, f"请人工复查 {', '.join(failed)}，离线目录未改动")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["recommend", "pattern", "find", "due", "build", "check", "updates"],
                        help="仅 updates 明确指定编号后联网查询 GitHub 公开元数据")
    parser.add_argument("terms", nargs="*", help="关键词取交集，支持编号和中文")
    parser.add_argument("--scene", choices=SCENES)
    parser.add_argument("--platform", choices=patterns.PLATFORMS)
    parser.add_argument("--product", choices=patterns.PRODUCTS)
    parser.add_argument("--input", choices=patterns.INPUTS, help="限定输入方式，推荐单项案例")
    parser.add_argument("--kind", choices=["pattern", "recipe"], help="推荐单项案例或页面组合")
    for key in ("task", "component", "interaction", "style"):
        parser.add_argument("--" + key, help="按设计条目的对应字段做包含匹配")
    parser.add_argument("--tag", default=[], action="append", help="精确标签，可多次指定")
    parser.add_argument("--days", type=int, default=90, help="due 复核间隔，默认 90 天")
    parser.add_argument("--limit", type=int)
    parser.add_argument("--json", action="store_true", help="含范围、限制和出处")
    parser.add_argument("--include-manual", action="store_true", help="find 包含人工参考和历史受限来源")
    args = parser.parse_intermixed_args()
    require(not (args.kind or args.input) or args.action == "recommend", "输入方式和类型仅用于 recommend")
    require(not (args.input and args.kind == "recipe"), "输入方式仅用于单项案例")
    require(not (args.platform or args.product) or args.action in ("recommend", "pattern"), "平台与产品用于 pattern 或 recommend")
    require(not any((args.component, args.interaction, args.style, args.task)) or args.action == "pattern",
            "按组件等字段精确筛选请用 pattern")
    rows = sorted(load(), key=lambda r: rank(r, args.scene))
    if args.action in ("check", "build"):
        return build(rows, args.action == "build")
    if args.action == "updates":
        return updates(rows, args.terms)
    require(args.days >= 0 and (args.limit is None or args.limit > 0), "间隔不得为负，条数应为正")
    cards, sources = load_cards(rows)
    if args.action == "recommend":
        require(not args.tag, "按标签筛选请用 pattern 或 find")
        require(any(t.strip() for t in args.terms) or args.product or args.scene or args.input,
                "请给出任务关键词、产品、场景或输入方式")
        recipes = guidance.validate(records("catalog/recipes"), cards, SCENES)
        result = guidance.recommend(cards, recipes, sources, args)
        if args.json:
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            print(result["note"])
            for hit in result["matches"] + result["transfer"]:
                print(f"{hit['id']}  {hit['title']}  [{patterns.labels(hit, 'platforms')}]")
                print("  命中 · " + " · ".join(hit["reasons"]))
                print("  " + hit["path"])
                print("  验收 · " + hit["test"])
        return
    if args.action == "pattern":
        matches = [c for c in cards if patterns.match(c, args.terms, args, sources)]
        results = [dict(c, path=f"patterns/cards/{c['id']}.md",
                        sources=[sources[k] for k in c["refs"]]) for c in matches[:args.limit]]
        if args.json:
            print(json.dumps(results, ensure_ascii=False, indent=2))
            return
        for card in results:
            print(f"{card['id']}  {card['title']}  [{patterns.labels(card, 'platforms')}]")
            print("  " + card["problem"])
            for i, step in enumerate(card["design"], 1):
                print(f"  {i}. {step}")
            print(f"  验收 · {card['test']}")
            print(f"  {card['path']}")
            for row in card["sources"]:
                print(f"  {row['id']}  {row['name']}  {row.get('reviewed_url', row['url'])}")
        print(f"共匹配 {len(matches)} 条，显示 {len(results)} 条。")
        return
    related = {key: [] for key in sources}
    for card in cards:
        for key in card["refs"]:
            related[key].append(card)
    cutoff = (date.today() - timedelta(days=args.days)).isoformat()
    matches = []
    for row in rows:
        if args.action == "find" and manual(row) and not args.include_manual:
            continue
        if args.action == "due" and row["id"] == BLOCKED:
            continue
        if args.scene and args.scene not in row["scenes"]:
            continue
        if not set(args.tag).issubset(row["tags"]):
            continue
        if args.action == "due" and row.get("checked", "") > cutoff:
            continue
        context = " ".join([row["id"], row["name"], row["use"], row["url"], *row["tags"],
                            *row["scenes"], *(SCENES[s] for s in row["scenes"])]).casefold()
        linked = related.get(row["id"], [])
        if args.action == "find":
            context += " " + " ".join(patterns.context(c) for c in linked)
        if all((term.upper() == row["id"] if re.fullmatch(r"[a-zA-Z]*\d{2,}", term)
                else term.casefold() in context) for term in args.terms):
            matches.append(dict(row, status=status(row), patterns=[c["id"] for c in linked]))
    if args.action == "due":
        matches.sort(key=lambda r: r.get("checked", ""))
    if args.json:
        print(json.dumps(matches[:args.limit], ensure_ascii=False, indent=2))
        return
    for r in matches[:args.limit]:
        print(f"{r['id']}  {r['name']}  [{' · '.join(r['tags'])}]  {r['status']}")
        print(f"  {r['use']}  {r.get('limits', '')}")
        source = r["source"]
        if r["patterns"]:
            print("  设计案例 · " + ", ".join(r["patterns"]))
        print(f"  {r['url']}  ← {r.get('review', source)}")
    print(f"共匹配 {len(matches)} 条，显示 {len(matches[:args.limit])} 条。")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError) as exc:
        sys.exit(f"索引异常 · {exc}")
