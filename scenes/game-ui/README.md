# 游戏界面与输入反馈

[首页](../../README.md) · [游戏引擎](../game-engine/README.md) · [移动端](../mobile/README.md)

从玩家专注的动作出发。屏幕上持续显示的信息、临时浮层和设置菜单各有不同的输入优先级。

| 动作 | 设计重点 | 验证方式 |
|---|---|---|
| 暂停与返回 | 菜单接管输入，退出时焦点有去向 | 手柄全程操作，嵌套打开设置后返回 |
| 修改键位 | 展示原键、新键和冲突的动作 | 按已占用键、取消并模拟保存失败 |
| 移动与施放 | 触点分别归属摇杆和技能按钮 | 一指持续移动，另一指拖出后松手 |
| 轮流计分 | 显示当前队、剩余时间和上一步 | 连按、撤销、写入失败后重试 |

<!-- catalog: 自动生成，编辑对应来源后运行 build -->

## 页面组合

- [触屏游戏移动与施放](../../recipes/touch-play.md)
- [手柄暂停和返回](../../recipes/controller-menu.md)
- [桌面游戏改键与恢复](../../recipes/key-settings.md)
- [聚会问答与回合计分](../../recipes/party-round.md)

## 相关设计案例

- [用手柄进入菜单，返回时找回原焦点](../../patterns/cards/game-menu-focus.md)
- [修改键位时保留原绑定，确认后再替换](../../patterns/cards/game-key-rebinding.md)
- [双指操作时保持摇杆连续移动](../../patterns/cards/game-joystick-multitouch.md)
- [按住预览技能，拖出松手取消](../../patterns/cards/game-skill-release.md)
- [打开暂停菜单时同时冻结单机对局](../../patterns/cards/game-pause-overlay.md)
- [切换键鼠和手柄时，按最近的操作更新按键提示](../../patterns/cards/game-input-prompts.md)
- [倒计时暂停后保留本轮剩余时间](../../patterns/cards/round-clock.md)
- [换人前确认本轮分数已保存](../../patterns/cards/score-save.md)
- [一屏一题，返回时保持题目顺序](../../patterns/cards/question-history.md)

## 可查来源

点名称打开原文，点编号查看记录。日期对应本条核对范围。历史状态见[初始资料](../../archive/README.md)。

| 编号 | 来源与标签 | 可以研究的任务 | 边界和证据 |
|---|---|---|---|
| [G01](../../catalog/sources/games.json) | [L’Escalier · 离线桌游计分](<https://github.com/mayerwin/Escalier-Oh-Hell-Score-Keeper/blob/1776046f4e94cb9a8bfdccfb1b78baf91e080221/src/store.js#L159-L212>) · [仓库](<https://github.com/mayerwin/Escalier-Oh-Hell-Score-Keeper>) · [MIT](<https://github.com/mayerwin/Escalier-Oh-Hell-Score-Keeper/blob/1776046f4e94cb9a8bfdccfb1b78baf91e080221/LICENSE>)<br>聚会 · 桌游 · 多人 · 计分 · 记分 · 离线 · 存档 · H5 · PWA | 手机传给下一人前，让主持人看见本轮得分是否存好。写入失败时持续提示，保留当前分数供重试。 | 2026-12-27 局部复核<br>研究存档处理。浏览器存储与多标签页冲突逻辑须适配宿主，内嵌页的离线能力需另测。 |
| [G02](../../catalog/sources/games.json) | [Score Tracker · 回合计时](<https://github.com/weclaw1/score-tracker/blob/c4d51b1c46e9634aa8e643a4107d5d08337a626e/src/timer.rs#L12-L60>) · [仓库](<https://github.com/weclaw1/score-tracker>) · [MIT](<https://github.com/weclaw1/score-tracker/blob/c4d51b1c46e9634aa8e643a4107d5d08337a626e/LICENSE>)<br>聚会 · 桌游 · 多人 · 计时器 · 倒计时 · 暂停 · 计分 · 换人 | 猜词或轮流答题时，运行中突出暂停，暂停后提供继续和重置。到时先锁定本轮结果，再交接手机。 | 2026-12-27 局部复核<br>Rust 和 GTK 应用。源码在倒计时结束后回到停止态，结算页和后台恢复需另行设计。 |
| [M03](../../catalog/sources/mobile.json) | [Icebreakers · 一屏一题](<https://github.com/rendall/icebreakers/blob/9e5cb784fb26ff040d206a303241b68ca30a0e1a/README.md#L9-L21>) · [仓库](<https://github.com/rendall/icebreakers>) · [MIT](<https://github.com/rendall/icebreakers/blob/9e5cb784fb26ff040d206a303241b68ca30a0e1a/LICENSE>)<br>移动端 · 单题 · 分页 · 问题卡 · 换题 | 每次展示一个问题，保留稳定的前后翻页入口，方便回看。 | 2026-12-27 局部复核<br>MIT 适用于代码，题目由各权利人持有。参考翻页逻辑，内容需独立准备。 |
| [G03](../../catalog/sources/games.json) | [PixiJS UI · FancyButton](<https://github.com/pixijs/ui/blob/ea0b66672e59abf1d087edcd0bbcdcbea28501fc/src/FancyButton.ts#L316-L365>) · [仓库](<https://github.com/pixijs/ui>) · [MIT](<https://github.com/pixijs/ui/blob/ea0b66672e59abf1d087edcd0bbcdcbea28501fc/LICENSE>)<br>H5 · PixiJS · 画布 · 游戏按钮 · 按下 · 禁用 · 反馈 | 给答题、加分等按钮区分默认、按下和禁用状态。测试连续点击是否重复计分，触屏反馈不依赖悬停。 | 2026-12-27 局部复核<br>面向已使用 PixiJS 的画布项目，依赖 pixi.js ^8.6.2。另测键盘和读屏操作，示例纹理需单独核权。 |
| [G04](../../catalog/sources/games.json) | [Godot Mobile Controls · 触屏摇杆](<https://github.com/HubbleCommand/mobile_controls/blob/614b7c944f49f964df837e4ef894be584c23ce64/addons/mobile_controls/components/virtual_joystick.gd#L116-L149>) · [仓库](<https://github.com/HubbleCommand/mobile_controls>) · [MIT](<https://github.com/HubbleCommand/mobile_controls/blob/614b7c944f49f964df837e4ef894be584c23ce64/LICENSE>)<br>Godot · 移动游戏 · 触控 · 摇杆 · 多指 · 拖拽 | 左手移动、右手按技能时，逐一测试拖出感应区、另一指先松开和摇杆回中。 | 2026-12-27 局部复核<br>Godot 4.x 插件。另一触点松开时会重置跟踪索引，多指冲突须真机检查。示例纹理另有来源，未核使用权。 |
| [G09](../../catalog/sources/games.json) | [Knight Lore Reimagined · 输入方式切换与断连判断](<https://github.com/AlistairIainJohnson/knightlore-reimagined/blob/71ec65528affcdb21cbe7f5c971c4808c04a0a07/game/ui/kl_gamepad_director.gd#L208-L220>) · [仓库](<https://github.com/AlistairIainJohnson/knightlore-reimagined>) · [MIT（原创 GDScript）](<https://github.com/AlistairIainJohnson/knightlore-reimagined/blob/71ec65528affcdb21cbe7f5c971c4808c04a0a07/LICENSE#L7-L32>)<br>Godot · 手柄 · 键盘 · 摇杆 · 暂停 · 断开连接 | 区分插入设备、切换输入方式和游玩中丢失控制。 | 2026-12-30 局部复核<br>只读核对。断连处理没有按设备编号区分多只手柄，不能据此判断断开的就是当前玩家的手柄。 |
| [G10](../../catalog/sources/games.json) | [Knight Lore Reimagined · 断连提示与暂停菜单](<https://github.com/AlistairIainJohnson/knightlore-reimagined/blob/71ec65528affcdb21cbe7f5c971c4808c04a0a07/game/knight_lore_game.gd#L695-L706>) · [仓库](<https://github.com/AlistairIainJohnson/knightlore-reimagined>) · [MIT（原创 GDScript）](<https://github.com/AlistairIainJohnson/knightlore-reimagined/blob/71ec65528affcdb21cbe7f5c971c4808c04a0a07/LICENSE#L7-L32>)<br>Godot · 手柄 · 暂停菜单 · 轻提示 · HUD · 暂停恢复 | 提示玩家暂停原因，避免再次触发切换把已有的暂停菜单关掉。 | 2026-12-30 局部复核<br>仅核对脚本与许可。未实测断连时的画面与计时，也未验证重连后的焦点。 |
| [G11](../../catalog/sources/games.json) | [Knight Lore Reimagined · 暂停与重玩的按键提示](<https://github.com/AlistairIainJohnson/knightlore-reimagined/blob/71ec65528affcdb21cbe7f5c971c4808c04a0a07/core/knight_lore/knight_lore_hud.gd#L699-L716>) · [仓库](<https://github.com/AlistairIainJohnson/knightlore-reimagined>) · [MIT（原创 GDScript）](<https://github.com/AlistairIainJohnson/knightlore-reimagined/blob/71ec65528affcdb21cbe7f5c971c4808c04a0a07/LICENSE#L7-L32>)<br>Godot · HUD · 键盘 · 手柄 · 按键提示 · 结算 | 切换输入设备时一并更新游戏中和结算页的操作提示。 | 2026-12-30 局部复核<br>仅核对 HUD 脚本与许可。按键名来自另一处映射，未验证多手柄混用或自定义键位。 |
| [K01](../../catalog/sources/controls.json) | [Godot 文档 · 键盘与手柄导航](<https://github.com/godotengine/godot-docs/blob/a272665d44635ec24da0d73835198b3273c58053/tutorials/ui/gui_navigation.rst#L27-L81>) · [仓库](<https://github.com/godotengine/godot-docs>) · [CC BY 3.0](<https://github.com/godotengine/godot-docs/blob/a272665d44635ec24da0d73835198b3273c58053/LICENSE.txt>)<br>Godot · 暂停菜单 · 手柄 · 十字键 · 键盘 · 焦点 · 方向键 · 无障碍 | 为菜单指定初始焦点，在多列布局中明确每个方向键会选中哪一项。关闭子菜单时优先回到打开它的按钮。 | 2026-12-27 局部复核<br>文档署名为 Juan Linietsky, Ariel Manzur and the Godot community。返回时选中哪一项取决于菜单层级，需用目标手柄验证。 |
| [K02](../../catalog/sources/controls.json) | [Godot 示例 · 自定义键位按钮](<https://github.com/godotengine/godot-demo-projects/blob/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/gui/input_mapping/ActionRemapButton.gd#L13-L50>) · [仓库](<https://github.com/godotengine/godot-demo-projects>) · [MIT](<https://github.com/godotengine/godot-demo-projects/blob/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/LICENSE.md>)<br>Godot · 设置 · 改键 · 按键 · 键位绑定 · 快捷键 · 键盘 · 焦点 | 在原按钮内提示玩家输入新按键。改键完成后更新键名并恢复焦点，方便继续修改下一项。 | 2026-12-27 局部复核<br>该示例针对键盘，回车键留给菜单导航。取消、冲突确认、写入失败以及手柄绑定需要另行设计。 |
| [K03](../../catalog/sources/controls.json) | [PixiJS · 按钮外松开的事件处理](<https://github.com/pixijs/pixijs/blob/6c08915bf8e585260852e92762c13fa557fd97bf/src/events/EventBoundary.ts#L952-L1025>) · [仓库](<https://github.com/pixijs/pixijs>) · [MIT](<https://github.com/pixijs/pixijs/blob/6c08915bf8e585260852e92762c13fa557fd97bf/LICENSE>)<br>PixiJS · H5 · 技能按钮 · 触控 · 按住 · 拖出取消 · 松开 · 误触 | 按住技能时预览效果，移出按钮显示取消提示，在外部松开时清除预览。父容器要区分取消与普通点击。 | 2026-12-27 局部复核<br>该段代码只说明事件分发。画布外松开、系统打断、技能消耗和冷却逻辑都需要在实际设备上验证。 |
| [K04](../../catalog/sources/controls.json) | [fn64 · 分开检查键盘与手柄的按键冲突](<https://github.com/fn64/fn64/blob/0b1229b60662cdbd89e69dfefcf7646d8641e318/crates/fn64-ui/src/controls/model.rs#L515-L561>) · [仓库](<https://github.com/fn64/fn64>) · [MIT OR Apache-2.0](<https://github.com/fn64/fn64/blob/0b1229b60662cdbd89e69dfefcf7646d8641e318/LICENSE-MIT>)<br>改键 · 键盘 · 手柄 · 键位冲突 | 只在正在编辑的设备内查重，跳过未绑定项。 | 2027-01-02 局部复核<br>仅核对该提交的 14 个按钮及许可。fn64-ui 继承仓库的 MIT 或 Apache-2.0 双许可，链接指向 MIT。三个动作共用一键时，首条匹配不足以列出全部影响。 |
| [K05](../../catalog/sources/controls.json) | [fn64 · 区分等待输入、取消与清除绑定](<https://github.com/fn64/fn64/blob/0b1229b60662cdbd89e69dfefcf7646d8641e318/crates/fn64-ui/src/controls/panel.rs#L1640-L1828>) · [仓库](<https://github.com/fn64/fn64>) · [MIT OR Apache-2.0](<https://github.com/fn64/fn64/blob/0b1229b60662cdbd89e69dfefcf7646d8641e318/LICENSE-MIT>)<br>改键 · 键位按钮 · 取消 · 手柄 · 键盘 | 等待输入时给出取消方式，冲突时在动作行写出另一项的名称。 | 2027-01-02 局部复核<br>仅核对界面代码，许可链接指向双许可中的 MIT。清除请求不能证明已保存，交换确认和失败恢复需另行设计。 |
| [X11](../../catalog/sources/x.json) | [ReaperPCS · 同一动作的键盘与手柄绑定](<https://x.com/Reaper_PCS/status/2138414345922977796>)<br>X · 改键 · 键盘 · 手柄 · 设置 | 让玩家按动作对照两套绑定，明确哪一列还未设置。 | 2027-01-02 局部复核<br>仅核对开发中的静态画面。无法确认重置影响哪些设备、冲突时如何处理或保存是否成功。 |
| [020](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L304) | [Sakugabooru](<https://www.sakugabooru.com/>)<br>角色动画 · 动作节奏 | 动作片段与节奏。只在角色动画需求时研究 | 原文 · 待验证 |
| [006](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L99) | [Apple Design Awards](<https://developer.apple.com/design/awards/>)<br>获奖 · iOS · 体验 · 触控 | 苹果平台获奖产品。研究平台特性与体验理由 | 原文 · 待验证 |
| [027](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L425) | [ArtStation](<https://www.artstation.com/>)<br>游戏美术 · 概念 · 角色 | CG、概念与游戏美术。适合视觉资产方向 | 原文 · 待验证 |
| [049](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L948) | [Apple 人机界面指南（HIG）](<https://developer.apple.com/design/human-interface-guidelines/>)<br>iOS · 触控 · 导航 · 输入 | 苹果平台惯例、导航与组件用途。按实际平台核验 | 原文 · 历史已核 |
| [050](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L999) | [Material Design 3](<https://m3.material.io/>)<br>Android · 组件 · token · 自适应 · 色彩 | 颜色角色、token、组件状态与自适应体系 | 原文 · 历史已核 |
| [051](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1049) | [Vercel Web Interface Guidelines](<https://vercel.com/design/guidelines>)<br>无障碍 · 表单 · 键盘 · 交互 · 性能 | Web 交互、表单、可访问性与性能检查 | 原文 · 历史已核 |
| [053](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1155) | [The Component Gallery](<https://component.gallery/>)<br>组件 · 状态 · 命名 · 无障碍 | 跨系统组件命名、用途和无障碍文档对照 | 原文 · 历史已核 |
| [054](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1204) | [60fps](<https://60fps.design/>)<br>手势 · 微交互 · 反馈 · 动效 | 按手势、模式、效果和元素研究微交互。视频另看 | 原文 · 历史已核 |
| [057](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1333) | [Laws of UX](<https://lawsofux.com/>)<br>认知 · 交互 · 任务 | 交互心理与认知分组的解释线索。条款须核 | 原文 · 历史已核 |
| [084](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1862) | [Emil Kowalski](<https://emilkowal.ski/>)<br>动效 · 反馈 · 操作 | 克制、跟手的动效与工程实现思路 | 原文 · 待验证 |
| [093](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1996) | [Radix Colors](<https://www.radix-ui.com/colors>)<br>深色 · 色阶 · 状态 · 对比度 | 按用途分层的浅深色阶。组件状态逐项检查 | 原文 · 待验证 |
