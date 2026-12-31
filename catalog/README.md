# 检索与收录

[首页](../README.md) · [设计案例](../patterns/README.md) · [Skill](../SKILL.md)

一条设计案例回答一个具体问题。一条来源记录能复核的事实。两者通过编号关联，所以同一篇文档可以支撑多个案例，多个案例也能出现在不同的分类里。

## 查案例和来源

在仓库根目录使用 Python 3.10 或更高版本。常用查询均可离线执行。

```sh
python3 scripts/catalog.py recommend --platform web --kind recipe 官网 --json
python3 scripts/catalog.py recommend --platform web --input keyboard 提交按钮 --json
python3 scripts/catalog.py pattern --platform web --product office 跨页
python3 scripts/catalog.py pattern --product game --task 改键
python3 scripts/catalog.py pattern --component 按钮 --interaction 取消
python3 scripts/catalog.py pattern --style 深色 --json
python3 scripts/catalog.py pattern X02
python3 scripts/catalog.py find --scene miniapp --tag 上传
python3 scripts/catalog.py find W01 --json
```

- `recommend` 按编号、任务、标题、组件、交互和视觉关键词排序，同义词见 [guidance.py](../scripts/guidance.py)。默认最多三项。仅在无同平台结果时单列 `transfer`。指定输入方式后只返回符合条件的案例，不能与组合模式并用。组合通过 `steps` 关联案例路径和依据编号。
- `pattern` 查案例。平台与产品使用英文分类名，可用 `--help` 查看。任务、组件、交互和视觉表现支持部分匹配。结果中的 `sources` 提供完整来源记录。
- `find` 查来源，也能通过关联案例的关键词命中。`--scene` 限定资料场景，`--tag` 精确匹配标签。结果中的 `patterns` 列出关联案例。
- `pattern --scene motion` 和 `recommend --kind pattern --scene motion` 包括有动效字段或关联动效来源的案例。组合按自身场景筛选，来源按自身分类筛选。给案例补动效时，无需给原始来源追加动效分类。
- 多个条件取交集。关键词用空格分隔，英文忽略大小写。`--limit 3` 限制输出条数，`--json` 便于程序读取。

## 收录一条新经验

1. **先查相近案例。** 把「这个按钮不错」拆成可观察的动作，例如「按住按钮后移出，松手是否会触发提交」。同一行为在不同产品里复用时，给原条目补分类和依据。
2. **记录来源。** 在 [sources](sources/) 的主题 JSON 数组中添加记录。可对照 [交互实现](sources/interaction.json) 和 [作者原帖](sources/x.json)。`id` 用大写字母加至少两位数字，`name`、`url` 指到具体原文，`scenes`、`tags` 指明场景和标签。用 `checked` 记录核对日期，`evidence` 写看到的行为，`use` 写可借鉴点，`limits` 交代未验证的范围。
3. **核对版本。** 引用开源实现时，填写 `repo`、`license` 和 `license_url`，优先使用同一提交的文件和行号。社交平台的介绍可与源码或官方指南分别登记。截图能说明布局，动画节奏与取消行为要结合录像、源码或实际操作确认。
4. **提炼案例。** 在 [patterns](patterns/) 里选一个主题文件，参考 [按钮与抽屉](patterns/interaction.json)。`id` 是稳定的英文短名，用于阅读页路径。`title` 和 `problem` 写用户任务与困境，`design` 按操作顺序写建议，`test` 写可重复的检查和预期，`refs` 指向来源编号。
5. **设置分类。** 为案例填写 `platforms`、`products`、`tasks`、`components`、`interactions`，涉及视觉规则时再加 `styles`。各字段都是数组。平台与产品词表见 [patterns.py](../scripts/patterns.py)，来源场景见 [catalog.py](../scripts/catalog.py) 的 `SCENES`。

## 补全组件与页面

- 为案例补 `inputs`，只列交互路径能支持的输入方式。可选的 `visual`、`states`、`motion`、`fallback` 都用非空文本列表。有动效就必须给出静态或替代路径。可选的 `demo` 指向 [演示页](../demos/index.html) 中对应的区段 ID。
- 在 [组合数据](recipes/) 中按产品维护 JSON。每条用 `goal`、`avoid` 说明目标与限制，`layout` 按顺序描述至少两个区块，`narrow` 写窄屏和替代路径，`test` 验证全流程。每条至少引用两个不同案例。所有平台必须被每个被引案例覆盖。跨平台扩展时先为缺失的控件补充依据。
- 修改前查重，同一动作优先修订同一编号。清理时同时检查反向引用、组合、演示、场景手写段落与检索回归。保留需讨论的原始记录及理由。详见 [本次取舍](../research/curation.md)。

## 更新阅读页

```sh
python3 scripts/catalog.py build
python3 scripts/catalog.py check
python3 -B -m unittest discover -s scripts
git diff --check
```

`build` 从数据生成案例、动效、组合、分类页和各场景中的参考表。再次构建应写入零页。场景页开头的导读可以直接编辑，生成范围由页内的 HTML 注释标识。`check` 只读校验编号、引用、分类、日期、历史清单和生成结果。修改条目短名时，同步调整阅读页文件名与手写链接。

[推荐回归清单](../scripts/recommendations.tsv) 每行包含平台、关键词、预期前三项中的编号和可选筛选条件。每个案例与组合至少覆盖一个实际问法。另测容易混淆的反例。已配好 Node、Playwright 和 Chromium 时，可另跑 `node scripts/test_demos.cjs`。使用已有 Chrome 时令环境变量 `CHROME_BIN` 指向可执行文件。浏览器测试独立于 Python 离线索引。

## 复查来源

```sh
python3 scripts/catalog.py due --days 90 --limit 5
python3 scripts/catalog.py updates W01 A01
```

`due` 列出待复核或达到指定间隔的来源。`updates` 联网查询指定 GitHub 仓库的默认分支和最新发布版本，每次可查 1–5 个编号。提交变化只提示需要复查，实际影响要对照相关文件判断。

在 `research/reviews/YYYY-MM-DD-topic.json` 用数组保存复核记录，每项包含 `id`、`checked`、`url`、`evidence` 和 `limits`。同一来源每天合并为一条。检索和案例页采用最近一次核对的依据，初始链接保留在原记录。若交互行为变化，同步修订关联案例。

[初始资料](../archive/README.md)的标签和场景维护在 [stations.csv](stations.csv)。人工参考、历史受限、摘要待复核和限定为风格研究的来源不参与常规检索和案例引用。用 `find --include-manual 026` 按编号查阅。026 的原始摘要疑似错位，完成复核并登记后才重新开放。058 继续仅供人工核对。
