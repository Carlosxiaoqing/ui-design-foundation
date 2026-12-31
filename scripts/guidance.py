"""组合页与透明的离线选型。精确筛选仍由 patterns.match 负责。"""
import re
import patterns

FIELDS = set("id title platforms products tasks scenes cards goal avoid layout narrow test".split())
ALIASES = {
    "按钮": ("主按钮", "图标按钮"), "button": ("按钮",), "cta": ("主按钮", "主行动"),
    "首页": ("首屏",), "弹窗": ("对话框",), "弹框": ("弹窗",), "暗黑": ("深色",),
    "暗色": ("深色",), "换肤": ("主题",), "拖放": ("拖入",), "附件": ("文件",),
    "数据看板": ("看板",), "行情": ("图表",), "游戏按键": ("按键提示", "键位"),
    "表单动效": ("切换表单",), "过渡动画": ("过渡",), "图表交互": ("读图",),
    "按键反馈": ("按压", "按键提示"), "按钮动画": ("按压",), "按钮动效": ("按压",),
    "按键": ("键位", "按键提示"), "防连点": ("重复提交",), "动画": ("动效",),
    "重传": ("重试",), "相册": ("图库",), "灯箱": ("大图",), "登录框": ("登录",),
    "快捷面板": ("命令面板",), "回退": ("返回",), "着陆页": ("官网",),
}


def validate(records, cards, scenes):
    by_id = {c["id"]: c for c in cards}
    used = set(by_id)
    recipes = []
    for r, path in records:
        if set(r) != FIELDS:
            raise ValueError(f"{path} 组合字段不符 {set(r) ^ FIELDS}")
        for k, v in r.items():
            if k in ("id", "title", "goal", "avoid", "narrow", "test"):
                ok = isinstance(v, str) and v.strip()
            else:
                ok = (isinstance(v, list) and v and all(isinstance(s, str) and s.strip() for s in v)
                      and len(set(v)) == len(v))
            if not ok:
                raise ValueError(f"{path} 组合字段无效 {k}")
        key = r["id"]
        if key in used or not re.fullmatch("[a-z][a-z0-9]*(-[a-z0-9]+)*", key):
            raise ValueError(f"{path} 组合编号冲突或格式错误 {key}")
        used.add(key)
        for field, vocab in (("platforms", patterns.PLATFORMS), ("products", patterns.PRODUCTS),
                             ("scenes", scenes), ("cards", by_id)):
            if set(r[field]) - set(vocab):
                raise ValueError(f"{key} 无效组合引用 {field}")
        if len(r["cards"]) < 2 or len(r["layout"]) < 2:
            raise ValueError(f"{key} 至少需要两个案例和两个区块")
        for cid in r["cards"]:
            if not set(r["platforms"]).issubset(by_id[cid]["platforms"]):
                raise ValueError(f"{key} 与 {cid} 平台不符")
        recipes.append(r)
    if not recipes:
        raise ValueError("缺少页面组合")
    return recipes


def pages(recipes, cards):
    titles = {c["id"]: c["title"] for c in cards}
    index = [patterns.GENERATED, "", "# 按任务组合页面", "",
             "[首页](../README.md) · [单项案例](../patterns/README.md) · [交互演示](../demos/README.md)", "",
             "组合是本库的设计建议。各组件的证据、限制和复测路径见对应案例。", "",
             "| 页面 | 平台 | 目标 |", "|---|---|---|"]
    for r in recipes:
        title, key = r["title"], r["id"]
        platforms = patterns.labels(r, "platforms")
        index.append(f"| [{title}]({key}.md) | {platforms} | {r['goal']} |")
        lines = [patterns.GENERATED, "", "# " + title, "",
                 "[全部组合](README.md) · " + platforms, "", r["goal"], "",
                 "**不适用场景**　" + r["avoid"], "", "## 页面顺序", ""]
        lines += [f"{i}. {step}" for i, step in enumerate(r["layout"], 1)]
        lines += ["", "## 窄屏与替代操作", "", r["narrow"], "", "## 联合验收", "", r["test"],
                  "", "## 组件案例与依据", ""]
        lines += [f"- [{titles[c]}](../patterns/cards/{c}.md)" for c in r["cards"]]
        yield f"recipes/{key}.md", "\n".join(lines) + "\n"
    yield "recipes/README.md", "\n".join(index) + "\n"


def relevance(item, term):
    """优先动作与标题。正文里的顺带提及不作为推荐依据。"""
    if term == item["id"]:
        return 100, "编号"
    fields = (("任务", item["tasks"], 12), ("标题", [item["title"]], 10),
              ("组件", item.get("components", []), 9), ("交互", item.get("interactions", []), 8),
              ("视觉", item.get("styles", []), 7),
              ("产品", [patterns.PRODUCTS[p] for p in item["products"]], 4))
    best = (0, "")
    for word in (term, *ALIASES.get(term, ())):
        for label, values, weight in fields:
            for value in values:
                if word in value.casefold():
                    score = weight + (4 if word == value.casefold() else 0) - (2 if word != term else 0)
                    if score > best[0]:
                        best = score, f"{label}「{value}」"
    if not best[0] and term in ("动画", "动效") and item.get("motion"):
        return 5, "包含动效与静态替代"
    return best


def recommend(cards, recipes, sources, args):
    terms = list(dict.fromkeys(t.casefold() for t in args.terms if t.strip()))
    by_id = {c["id"]: c for c in cards}
    candidates = []
    for item in [*cards, *recipes]:
        recipe = "cards" in item
        kind = "recipe" if recipe else "pattern"
        if args.kind and args.kind != kind:
            continue
        if args.product and args.product not in item["products"]:
            continue
        if args.scene and not (args.scene in item["scenes"] if recipe else
                               any(args.scene in sources[k]["scenes"] for k in item["refs"])):
            continue
        if args.input and (recipe or args.input not in item.get("inputs", [])):
            continue
        reasons = [relevance(item, t) for t in terms]
        if any(not score for score, _ in reasons):
            continue
        direct = not args.platform or args.platform in item["platforms"]
        why = [label for _, label in reasons]
        if args.input:
            why.append(patterns.INPUTS[args.input])
        if args.product:
            why.append(patterns.PRODUCTS[args.product])
        if args.scene:
            why.append(args.scene)
        path = ("recipes/" if recipe else "patterns/cards/") + item["id"] + ".md"
        hit = dict(item, kind=kind, path=path, reasons=list(dict.fromkeys(why)))
        if recipe:
            hit["steps"] = [dict(id=key, title=by_id[key]["title"], refs=by_id[key]["refs"],
                                 path=f"patterns/cards/{key}.md") for key in item["cards"]]
        else:
            hit["sources"] = [sources[k] for k in item["refs"]]
        hit["scope"] = "direct" if direct else "transfer"
        candidates.append((not direct, -sum(n for n, _ in reasons), item["id"], hit))
    ranked = [hit for _, _, _, hit in sorted(candidates)]
    direct = [h for h in ranked if h["scope"] == "direct"]
    return {"matches": direct[:args.limit or 3],
            "transfer": [] if direct or args.input else ranked[:args.limit or 3],
            "note": ("按适用范围匹配。实施前检查各条证据与限制。" if direct else
                     "当前平台无直接匹配。仅借鉴行为，需重选本地控件并验证输入方式。" if ranked and not args.input else
                     "无匹配。保留平台与输入，缩短任务关键词或用 find 查来源。")}
