# 资料取舍与验收

[首页](../README.md) · [原始资料](../archive/README.md) · [维护方法](../catalog/README.md)

第一轮的基线为 [df393a3](https://github.com/Carlosxiaoqing/ui-design-foundation/commit/df393a37e19015dff3d41e7caa259fd0806c21a7)。当时核对了 [jackluos 的短片](https://x.com/jackluos3lpo/status/2137803210048110672) 和对应仓库的具体文档或源码。来源 D01–D12 在 [记录](../catalog/sources/web.json) 中固定了提交、行号、许可及阅读边界。X09 记录视频观察。上游未安装运行。

## 从项目提取的行为

| 来源 | 采用的部分 | 留给目标产品验证 |
|---|---|---|
| Magic UI · D01、D02 | [按距离突出工具](../patterns/cards/dock-focus.md)，[官网只强调主要行动](../patterns/cards/site-hero.md) | 固定命中区，触屏不依赖悬停，主操作不能等动画结束 |
| Radix · D03 | [导航打开和关闭计时分开](../patterns/cards/nav-disclosure.md) | 斜移路径、键盘退出、较大间隙 |
| Motion · D04、D05 | [退出次序和静态替代](../patterns/cards/auth-switch.md) | 旧表单是否仍能提交，动态更改系统偏好 |
| React Dropzone · D06 与 Uppy · D07 | [接收文件](../patterns/cards/file-intake.md) 与 [单项重传](../patterns/cards/upload-recovery.md) 分开 | 服务端确认、同名文件、真实进度、迟到回调 |
| ECharts · D08 | [提示框边界](../patterns/cards/chart-probe.md) | 用 D14 的等价数据说明补充键盘入口和缺值表达 |
| Anime.js · D09 | [记录布局再改变并执行过渡](../patterns/cards/gallery-return.md) | 弹层语义、图像加载和关闭焦点另验 |
| cmdk · W03、D10 | [输入法与退格返回](../patterns/cards/command-menu-back.md) | 旧链接已迁到 dip/cmdk，沿用原编号。全局快捷键也需避开组词 |
| React Toggle Dark Mode · D11 与 next-themes · D12 | [布尔开关和系统偏好分开](../patterns/cards/theme-choice.md) | 初次渲染、存储失败、不同窗口和图表配色 |

## 已从默认路径移除

- 历史记录 043–047 当时只能有限访问。撤下场景表和常规来源检索中的入口，用 [审批](../recipes/approval-flow.md)、[命令设置](../recipes/command-settings.md) 等可复核流程替换后台导读中的泛化引用。新复核有明确行为证据后可恢复。未判断这些站点今天是否可用。
- 009、021、035 属于影片或数字艺术，068 适合历史网页风格研究。它们与可用性依据有明显距离，改为显式查阅。原始索引保留，运行 `python3 -B scripts/catalog.py find 068 --include-manual` 即可查到。058 保持原有人工限制。
- 原有 27 个任务保留稳定链接。「游戏菜单」里过宽的「按钮」改为「菜单项」，避免把查普通按钮的人引向游戏暂停。按压动作、刻度尺与侧滑归档中重复的替代说明已合并。

## 存量复核

以 [4df0a76](https://github.com/Carlosxiaoqing/ui-design-foundation/commit/4df0a762f3a87ff0b256bcac03de87e6fc71cc89) 为基线，保留原有 45 个案例、20 个组合的链接和 100 条原始索引。分类调整见 [场景与标签](../catalog/stations.csv)。

### 收紧动效来源，补全案例检索

[界面动效](../scenes/motion/README.md) 的默认来源从 51 条减到 26 条。移出的 25 条仍可按编号查阅。

| 去向 | 编号 | 用途 |
|---|---|---|
| [品牌](../scenes/brand/README.md) | 005、011、013–015、017、022、024、025、036–038、040、041 | 叙事、分镜、构图和视觉定调。片头节奏无法决定控件响应时间 |
| [图形](../scenes/graphics/README.md) | 023、031、032 | 三维和视效制作 |
| [游戏](../scenes/game-ui/README.md) | 020 | 角色动作研究。按键反馈另查操作案例 |
| 仅供风格研究 | 012、016、018、019、039、042 | 摄影、导演与影视制作，按需加 `--include-manual` 查阅 |
| 摘要待复核 | 026 | 资料疑似错位，登记复核后再开放 |

按动效查案例时，同时检查案例自身的动效说明和来源分类。命令行检索、推荐和场景页使用同一规则，原有的 35 个动效案例全部可查，修复前按场景只能查到 9 个。案例中的设计建议仍需在目标产品验证。

### 调整引用和页面组合

- [抽屉](../patterns/cards/drawer-scroll.md) 移除 X01，[聊天跟随](../patterns/cards/chat-scroll.md) 与 [停止生成](../patterns/cards/chat-stop.md) 移除 X03。发布消息和项目简介无法证明操作条件。[任务排序](../patterns/cards/task-reorder-preview.md) 保留 X07 作为画面参考，交互依据见 W06、W07、I08。
- [报表空状态](../patterns/cards/report-empty.md) 移除 D08，提示框定位仍见 [图表读数](../patterns/cards/chart-probe.md)。新增的 [D17–D19](../catalog/sources/dashboard.json) 分别记录 TanStack Query 的请求状态、查询标识与 ECharts 的 K 线字段映射。空值和零的含义由业务接口定义。
- [报表看板](../recipes/dashboard-read.md) 聚焦筛选和读数。新增 [自选股行情](../recipes/watchlist-quotes.md) 和 [切换标的案例](../patterns/cards/quote-candles.md)，单独验证迟到报价、断线提示及四价映射。此处只提供设计与验收步骤，未接入真实行情。
- [跨页审批](../recipes/approval-flow.md) 按权限和时限决定能否撤回。[小程序售后](../recipes/claim-flow.md) 使用订单可退数量。[Android 阅读设置](../recipes/mobile-settings.md) 统一刻度、按钮和读屏调整步长。

## 复测边界

- 本次复核后共 46 个案例、21 个组合和 179 条来源，来源总数包含人工查阅项。[推荐清单](../scripts/recommendations.tsv) 的 136 组固定查询覆盖所有案例与组合，检查目标是否排入前三。多词取交集，仅对配置过的别名扩展。结果不能代表自由语言查询的准确率。
- [浏览器回归](../scripts/test_demos.cjs) 使用独立 Chrome 会话，在 1280 像素鼠标环境和 360 像素触屏模拟、减少动效环境走完 [12 个示例](../demos/README.md)。包括上传拒收、超时查单、缺值、模拟组词事件、焦点恢复、按键移出取消等。脚本断言无外部页面请求。
- 浏览器示意不覆盖微信宿主、原生 App、物理手柄、真实读屏软件、真实输入法、服务器去重或上游运行时。移植后在目标平台按卡片中的步骤重测。
