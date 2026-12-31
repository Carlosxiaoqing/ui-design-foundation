# 游戏引擎与运行时

[首页](../../README.md) · [界面与 HUD](../game-ui/README.md) · [图形与资产](../graphics/README.md)

从已有技术栈和玩法约束选一行。普通 H5 记分器可以用原生事件和状态实现，无需为计时器迁移引擎。

| 已有项目 | 只查哪项 | 最小验证 |
|---|---|---|
| 回合制桌游 | G05，轮次和撤销边界 | 连续撤销不越过回合或暴露隐藏信息 |
| 浏览器场景游戏 | G06，场景切换、暂停和休眠 | 恢复时模拟不会时间跳变，事件不重复绑定 |
| Godot | G07，布局、焦点和输入传递 | 切换输入方式后能返回原焦点，菜单不点穿 |
| Flutter 游戏 | G08，覆盖层 | 显示、隐藏、销毁浮层后底层行为一致 |

**选型边界**　072–074 仅作渲染和着色器补充，不能替代输入、状态和存档。移动端嵌入场景还应验证输出格式、包体、运行环境和真机性能。

<!-- catalog: 自动生成，编辑对应来源后运行 build -->

## 页面组合

- [触屏游戏移动与施放](../../recipes/touch-play.md)

## 相关设计案例

- [用手柄进入菜单，返回时找回原焦点](../../patterns/cards/game-menu-focus.md)
- [修改键位时保留原绑定，确认后再替换](../../patterns/cards/game-key-rebinding.md)
- [按住预览技能，拖出松手取消](../../patterns/cards/game-skill-release.md)
- [打开暂停菜单时同时冻结单机对局](../../patterns/cards/game-pause-overlay.md)
- [切换键鼠和手柄时，按最近的操作更新按键提示](../../patterns/cards/game-input-prompts.md)

## 可查来源

点名称打开原文，点编号查看记录。日期对应本条核对范围。历史状态见[初始资料](../../archive/README.md)。

| 编号 | 来源与标签 | 可以研究的任务 | 边界和证据 |
|---|---|---|---|
| [G05](../../catalog/sources/games.json) | [boardgame.io · 回合规则](<https://github.com/boardgameio/boardgame.io/blob/47adef2b46e375999931209ba7b41e9654c506e1/src/core/reducer.ts#L622-L667>) · [仓库](<https://github.com/boardgameio/boardgame.io>) · [MIT](<https://github.com/boardgameio/boardgame.io/blob/47adef2b46e375999931209ba7b41e9654c506e1/LICENSE>)<br>桌游 · 聚会 · 回合制 · 状态管理 · 撤销 · 误触 · 计分 · JavaScript | 主持人误记分时，标明将撤销谁的哪次操作。历史为空或当前回合无法撤销时，明确给出原因。 | 2026-12-27 局部复核<br>负责回合和状态，界面需另做。单机聚会可只采用撤销判定思路，联机权限与并发冲突需另外测试。 |
| [G06](../../catalog/sources/games.json) | [Phaser · H5 场景管理](<https://github.com/phaserjs/phaser/blob/f23171b8caf432b53c2600fe4bfdb40a608ea08e/src/scene/Systems.js#L410-L540>) · [仓库](<https://github.com/phaserjs/phaser>) · [MIT](<https://github.com/phaserjs/phaser/blob/f23171b8caf432b53c2600fe4bfdb40a608ea08e/LICENSE.md>)<br>H5 · HTML5 · 2D · 移动游戏 · 场景 · 暂停 · 休眠 · 渲染 · JavaScript | 暂停菜单需要保留背景画面时评估 pause。切换到不再展示对局的页面时评估 sleep。测试返回后是否重复结算。 | 2026-12-27 局部复核<br>适合依赖场景更新的 2D 游戏。场景暂停不保证外部计时器同步停止，嵌入宿主的包体和渲染兼容性要实测。 |
| [G07](../../catalog/sources/games.json) | [Godot Engine · Control 节点](<https://github.com/godotengine/godot/blob/6b1d9928daae3867beddb1110a99468b4b09cf34/doc/classes/Control.xml#L4-L17>) · [仓库](<https://github.com/godotengine/godot>) · [MIT](<https://github.com/godotengine/godot/blob/6b1d9928daae3867beddb1110a99468b4b09cf34/LICENSE.txt>)<br>Godot · 移动游戏 · HUD · 自适应 · 布局 · 焦点 · 输入 · 菜单 | 横竖屏切换后让分数贴住可见区域。装饰图标允许点击下方按钮，暂停菜单接收输入，关闭后恢复原焦点。 | 2026-12-27 局部复核<br>适用于 Godot 项目。另测安全区、手柄导航和底层游戏输入是否被拦截。引擎第三方依赖与游戏资产需分别核对。 |
| [G08](../../catalog/sources/games.json) | [Flame · Flutter 游戏浮层](<https://github.com/flame-engine/flame/blob/03ca24704cdbeb6f81141f1a676e849aeea65d14/doc/flame/overlays.md#L13-L57>) · [仓库](<https://github.com/flame-engine/flame>) · [MIT](<https://github.com/flame-engine/flame/blob/03ca24704cdbeb6f81141f1a676e849aeea65d14/LICENSE>)<br>Flutter · 移动游戏 · HUD · 浮层 · 暂停 · 菜单 · 结算 | 将分数、暂停和结算放入不同 Flutter 浮层。测试打开暂停时对局是否停止，恢复后菜单是否仍挡住触控。 | 2026-12-27 局部复核<br>适用于 Flutter 项目。此版要求 Flutter 3.41.0 或更高版本。浮层顺序、游戏循环暂停和触控拦截须分别验证。 |
| [G09](../../catalog/sources/games.json) | [Knight Lore Reimagined · 输入方式切换与断连判断](<https://github.com/AlistairIainJohnson/knightlore-reimagined/blob/71ec65528affcdb21cbe7f5c971c4808c04a0a07/game/ui/kl_gamepad_director.gd#L208-L220>) · [仓库](<https://github.com/AlistairIainJohnson/knightlore-reimagined>) · [MIT（原创 GDScript）](<https://github.com/AlistairIainJohnson/knightlore-reimagined/blob/71ec65528affcdb21cbe7f5c971c4808c04a0a07/LICENSE#L7-L32>)<br>Godot · 手柄 · 键盘 · 摇杆 · 暂停 · 断开连接 | 区分插入设备、切换输入方式和游玩中丢失控制。 | 2026-12-30 局部复核<br>只读核对。断连处理没有按设备编号区分多只手柄，不能据此判断断开的就是当前玩家的手柄。 |
| [G10](../../catalog/sources/games.json) | [Knight Lore Reimagined · 断连提示与暂停菜单](<https://github.com/AlistairIainJohnson/knightlore-reimagined/blob/71ec65528affcdb21cbe7f5c971c4808c04a0a07/game/knight_lore_game.gd#L695-L706>) · [仓库](<https://github.com/AlistairIainJohnson/knightlore-reimagined>) · [MIT（原创 GDScript）](<https://github.com/AlistairIainJohnson/knightlore-reimagined/blob/71ec65528affcdb21cbe7f5c971c4808c04a0a07/LICENSE#L7-L32>)<br>Godot · 手柄 · 暂停菜单 · 轻提示 · HUD · 暂停恢复 | 提示玩家暂停原因，避免再次触发切换把已有的暂停菜单关掉。 | 2026-12-30 局部复核<br>仅核对脚本与许可。未实测断连时的画面与计时，也未验证重连后的焦点。 |
| [K01](../../catalog/sources/controls.json) | [Godot 文档 · 键盘与手柄导航](<https://github.com/godotengine/godot-docs/blob/a272665d44635ec24da0d73835198b3273c58053/tutorials/ui/gui_navigation.rst#L27-L81>) · [仓库](<https://github.com/godotengine/godot-docs>) · [CC BY 3.0](<https://github.com/godotengine/godot-docs/blob/a272665d44635ec24da0d73835198b3273c58053/LICENSE.txt>)<br>Godot · 暂停菜单 · 手柄 · 十字键 · 键盘 · 焦点 · 方向键 · 无障碍 | 为菜单指定初始焦点，在多列布局中明确每个方向键会选中哪一项。关闭子菜单时优先回到打开它的按钮。 | 2026-12-27 局部复核<br>文档署名为 Juan Linietsky, Ariel Manzur and the Godot community。返回时选中哪一项取决于菜单层级，需用目标手柄验证。 |
| [K02](../../catalog/sources/controls.json) | [Godot 示例 · 自定义键位按钮](<https://github.com/godotengine/godot-demo-projects/blob/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/gui/input_mapping/ActionRemapButton.gd#L13-L50>) · [仓库](<https://github.com/godotengine/godot-demo-projects>) · [MIT](<https://github.com/godotengine/godot-demo-projects/blob/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/LICENSE.md>)<br>Godot · 设置 · 改键 · 按键 · 键位绑定 · 快捷键 · 键盘 · 焦点 | 在原按钮内提示玩家输入新按键。改键完成后更新键名并恢复焦点，方便继续修改下一项。 | 2026-12-27 局部复核<br>该示例针对键盘，回车键留给菜单导航。取消、冲突确认、写入失败以及手柄绑定需要另行设计。 |
| [K03](../../catalog/sources/controls.json) | [PixiJS · 按钮外松开的事件处理](<https://github.com/pixijs/pixijs/blob/6c08915bf8e585260852e92762c13fa557fd97bf/src/events/EventBoundary.ts#L952-L1025>) · [仓库](<https://github.com/pixijs/pixijs>) · [MIT](<https://github.com/pixijs/pixijs/blob/6c08915bf8e585260852e92762c13fa557fd97bf/LICENSE>)<br>PixiJS · H5 · 技能按钮 · 触控 · 按住 · 拖出取消 · 松开 · 误触 | 按住技能时预览效果，移出按钮显示取消提示，在外部松开时清除预览。父容器要区分取消与普通点击。 | 2026-12-27 局部复核<br>该段代码只说明事件分发。画布外松开、系统打断、技能消耗和冷却逻辑都需要在实际设备上验证。 |
| [072](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1633) | [Three.js 官方示例](<https://threejs.org/examples/>)<br>3D · WebGL · 渲染 · 性能 | 灯光、材质、后期与 Web 3D 技术示例。需运行 | 原文 · 历史已核 |
| [073](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1671) | [Shadertoy](<https://www.shadertoy.com/>)<br>着色器 · 特效 · 性能 | 着色器效果及图形原理。逐例核性能与许可 | 原文 · 待验证 |
| [074](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1685) | [The Book of Shaders](<https://thebookofshaders.com/>)<br>着色器 · 光照 · 噪声 | 着色器学习路径。未读章节不可假称掌握 | 原文 · 历史已核 |
