# UI Design Foundation

给设计师、开发者和 AI 助手用的 UI/UX 设计知识库。按用户要完成的动作查找页面、组件和交互方案，每条案例都附有**建议做法、验收步骤和可追溯的参考依据**。

[页面组合](recipes/README.md) · [视觉选型](scenes/design-system/visual.md) · [动效与中断](patterns/motion.md) · [离线交互实验室](demos/README.md) · [使用 Skill](SKILL.md)

按 [产品](patterns/README.md)、[平台](patterns/platforms.md)、[输入方式](patterns/inputs.md)、[组件](patterns/components.md)、[交互](patterns/interactions.md) 或 [视觉表现](patterns/styles.md) 查案例。可回查 [源码与原帖](patterns/sources.md) 和 [资料取舍](research/curation.md)。

## 从一个问题开始

| 你在设计什么 | 可以先看 | 接着看 |
|---|---|---|
| 文档生成 | [文件格式错误和传输失败怎么区分](patterns/cards/file-intake.md) | [上传、生成与停止](recipes/document-summary.md) |
| 产品官网 | [用户第一眼应该看到什么](patterns/cards/site-hero.md) | [从导航到试用](recipes/product-home.md) |
| 数据看板 | [怎样区分零、未采集和请求失败](patterns/cards/report-empty.md) | [筛选与明细同步](recipes/dashboard-read.md) |
| 自选股行情 | [切换股票后防止旧报价混入](patterns/cards/quote-candles.md) | [自选股、报价与 K 线联动](recipes/watchlist-quotes.md) |
| 游戏设置 | [手柄返回菜单后焦点去哪](patterns/cards/game-menu-focus.md) | [修改键位遇到冲突怎么办](patterns/cards/game-key-rebinding.md) |
| 触屏游戏 | [一边移动一边释放技能](patterns/cards/game-joystick-multitouch.md) | [按住预览，拖出取消](patterns/cards/game-skill-release.md) |
| Web 办公审批 | [勾选本页还是全部结果](patterns/cards/paged-selection.md) | [关闭弹窗后如何继续处理下一行](patterns/cards/dialog-focus-return.md) |
| 微信小程序 | [预约提交后等不到结果](patterns/cards/booking-submit.md) | [上传凭证时只重试失败项](patterns/cards/attachment-retry.md) |
| 手机 App | [Android 外观跟随系统](patterns/cards/appearance-preference.md) | [iOS 邮件侧滑归档失败](patterns/cards/swipe-archive.md) |
| 电商详情与购物车 | [加载中购买按钮移位](patterns/cards/stable-actions.md) | [购买数量超过库存](patterns/cards/cart-quantity.md) |
| AI 助手 | [回看时消息流自动滚动](patterns/cards/chat-scroll.md) | [停止生成后接着编辑](patterns/cards/chat-stop.md) |

## 交给 AI 使用

把仓库链接和下面的需求一起发给能读取 GitHub 的 AI。也可以将整个仓库作为一个 Skill 目录使用，入口是 [SKILL.md](SKILL.md)。

> 请读 https://github.com/Carlosxiaoqing/ui-design-foundation 的 SKILL.md。我在做一个 Web 审批页，每页 20 条，筛选后有 236 条。用户想一次批准全部，部分记录可能失败。请从库中选出相关案例，给出界面文案、操作顺序、失败恢复、验收步骤和来源链接。

例如，操作栏先写「已选本页 20 条」，再提供「选择全部 236 条匹配记录」。若只有两条失败，重试入口应显示这两条的原因与范围。[查看完整推导和实现参考](patterns/cards/paged-selection.md)

## 查设计规范和开源实现

| 方向 | 资料覆盖 |
|---|---|
| [网站](scenes/web/README.md) · [办公后台](scenes/dashboard/README.md) · [AI 对话](scenes/ai/README.md) | 内容层级、工作台、表格筛选、对话输入与输出 |
| [移动端](scenes/mobile/README.md) · [微信小程序](scenes/miniapp/README.md) | 原生设置、触控手势、表单、上传反馈 |
| [游戏界面](scenes/game-ui/README.md) · [游戏引擎](scenes/game-engine/README.md) | HUD、按键、菜单、计时和暂停恢复 |
| [设计系统](scenes/design-system/README.md) · [动效](scenes/motion/README.md) | 控件语义、主题、字体、输入反馈和无障碍 |
| [图形](scenes/graphics/README.md) · [品牌](scenes/brand/README.md) | 渲染、材质、视觉方向与品牌表达 |

## 本地检索

在仓库根目录使用 Python 3.10 或更高版本，以下命令均可离线运行，仅依赖标准库。

```sh
python3 scripts/catalog.py recommend --platform web 提交按钮
python3 scripts/catalog.py recommend --scene motion --platform h5 技能
python3 scripts/catalog.py recommend --platform web --kind recipe 行情
python3 scripts/catalog.py recommend --platform h5 --kind recipe 触屏游戏 --json
python3 scripts/catalog.py recommend --platform desktop --input gamepad 手柄
python3 scripts/catalog.py pattern --platform web --product office 跨页
python3 scripts/catalog.py pattern --component 按钮 --interaction 取消
python3 scripts/catalog.py pattern --platform miniapp 预约 --json
python3 scripts/catalog.py find --scene game-ui 手柄
```

`recommend` 给出匹配理由并区分直接适用和跨平台借鉴。`pattern` 按原条件筛选设计案例，`find` 查参考来源。`--json` 可让 AI 读取组合步骤、案例依据、核对日期与适用范围。

[如何添加设计条目](catalog/README.md) · [初始资料索引与出处](archive/README.md)
