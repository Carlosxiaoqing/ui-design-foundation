# 本轮取舍与验收

[首页](../README.md) · [原始资料](../archive/README.md) · [维护方法](../catalog/README.md)

基线为 [df393a3](https://github.com/Carlosxiaoqing/ui-design-foundation/commit/df393a37e19015dff3d41e7caa259fd0806c21a7)。本轮核对了 [jackluos 的短片](https://x.com/jackluos3lpo/status/2137803210048110672) 和对应仓库的具体文档或源码。来源 D01–D12 在 [记录](../catalog/sources/web.json) 中固定了提交、行号、许可及阅读边界。X09 记录视频观察。上游未安装运行。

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

## 可以考虑进一步精简的内容

| 候选 | 现有问题 | 建议与保留条件 |
|---|---|---|
| 015、017、041 在交互动效导读中的位置 | 标题设计、影片和镜头语言容易把高频操作引向演示效果 | 如后续只服务产品界面，可将这三个入口集中到品牌参考。仍需产品宣传片时保留 |
| X07 键盘排序预告 | 预告能证明画面，无法证明正式版快捷键和读屏效果 | 若不再需要视觉出处，可从排序卡移除预告引用，保留 W06、W07、I08 的交互依据 |
| 043–047 的历史记录 | 主库访问情况尚未重新核实 | 维持归档。若有可直接引用的具体流程，优先用它替换泛站链接 |

## 复测边界

- 从 27 个旧案例扩至 43 个任务，新增 20 个组合。基线 Web「登录」「官网」「上传」「图表」「主题」「提交按钮」未命中案例。本轮 [推荐清单](../scripts/recommendations.tsv) 用任务和组件约束验证目标排入前三。多词取交集，仅对配置过的别名扩展。清单验证固定问法，不能代表自由语言查询的准确率。
- [浏览器回归](../scripts/test_demos.cjs) 使用独立 Chrome 会话，在 1280 像素鼠标环境和 360 像素触屏模拟、减少动效环境走完 [12 个示例](../demos/README.md)。包括上传拒收、超时查单、缺值、模拟组词事件、焦点恢复、按键移出取消等。脚本断言无外部页面请求。
- 浏览器示意不覆盖微信宿主、原生 App、物理手柄、真实读屏软件、真实输入法、服务器去重或上游运行时。移植后在目标平台按卡片中的步骤重测。
