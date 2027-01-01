# 移动 App 与 H5

[首页](../../README.md) · [平台索引](../../patterns/platforms.md) · [微信小程序](../miniapp/README.md)

把最常用的动作放在单手可达的位置。用长中文、大字号、短横屏和软键盘逐个检查输入、主操作和正文末行。

| 操作 | 设计重点 | 验证方式 |
|---|---|---|
| 修改偏好 | 选中状态对应用户保存的偏好 | 切换系统主题，关闭后重新打开设置 |
| 处理列表 | 保留列表行的标识和滚动位置 | 在侧滑请求期间插入新行，再模拟失败 |
| 选择条件 | 明确默认值，区分已选与不可用项 | 单手滚动长列表，随后拖动面板 |
| 开启倒计时 | 区分开始、暂停、结束与恢复 | 切到后台再返回，检查显示与实际状态 |

<!-- catalog: 自动生成，编辑对应来源后运行 build -->

## 页面组合

- [聚会问答与回合计分](../../recipes/party-round.md)
- [Android 阅读设置与每日阅读目标](../../recipes/mobile-settings.md)
- [移动商品筛选与详情返回](../../recipes/filter-store.md)
- [手机查看指标变化](../../recipes/mobile-trend.md)

## 相关设计案例

- [用单选组区分跟随系统和固定主题](../../patterns/cards/appearance-preference.md)
- [邮件侧滑归档失败后恢复原行](../../patterns/cards/swipe-archive.md)
- [用刻度尺设置时长，让读屏值与显示值一致](../../patterns/cards/ruler-adjustment.md)
- [双指操作时保持摇杆连续移动](../../patterns/cards/game-joystick-multitouch.md)
- [按住预览技能，拖出松手取消](../../patterns/cards/game-skill-release.md)
- [滑动长列表时避免误关底部抽屉](../../patterns/cards/drawer-scroll.md)
- [图片和价格陆续加载时保持购买按钮稳定](../../patterns/cards/stable-actions.md)
- [筛选抽屉关闭前区分暂选和已应用](../../patterns/cards/filter-apply.md)
- [倒计时暂停后保留本轮剩余时间](../../patterns/cards/round-clock.md)
- [换人前确认本轮分数已保存](../../patterns/cards/score-save.md)
- [一屏一题，返回时保持题目顺序](../../patterns/cards/question-history.md)
- [官网首屏用一个主行动说明下一步](../../patterns/cards/site-hero.md)

## 可查来源

点名称打开原文，点编号查看记录。日期对应本条核对范围。历史状态见[初始资料](../../archive/README.md)。

| 编号 | 来源与标签 | 可以研究的任务 | 边界和证据 |
|---|---|---|---|
| [M01](../../catalog/sources/mobile.json) | [Vant · CountDown 手动计时](<https://github.com/youzan/vant/blob/6deb2e944d956243729e56f895712a7f629ccf80/packages/vant/src/count-down/README.zh-CN.md#L94-L128>) · [仓库](<https://github.com/youzan/vant>) · [MIT](<https://github.com/youzan/vant/blob/6deb2e944d956243729e56f895712a7f629ccf80/LICENSE>)<br>触控 · 离线 · H5 · 暂停 · 倒计时 · 恢复 | 明确区分开始、暂停和结束。到时提示用户，保留当前内容和后续操作。 | 2026-12-27 局部复核<br>上游依赖 Vue。原生 H5 复用状态设计即可，定时器精度和退后台行为须另测。 |
| [M02](../../catalog/sources/mobile.json) | [Ant Design Mobile · Selector 分组选择](<https://github.com/ant-design/ant-design-mobile/blob/6b73acf340a02e1d0d94476c040e4f9007452dc0/src/components/selector/index.zh.md#L17-L35>) · [仓库](<https://github.com/ant-design/ant-design-mobile>) · [MIT](<https://github.com/ant-design/ant-design-mobile/blob/6b73acf340a02e1d0d94476c040e4f9007452dc0/LICENSE.txt>)<br>移动端 · 触控 · 单选 · 筛选 · 分组 · H5 | 将常用筛选项平铺，显示当前选项和不可选原因。 | 2026-12-27 局部复核<br>参考选择行为。React 组件不直接导入离线原生页面，窄屏需另测。 |
| [M03](../../catalog/sources/mobile.json) | [Icebreakers · 一屏一题](<https://github.com/rendall/icebreakers/blob/9e5cb784fb26ff040d206a303241b68ca30a0e1a/README.md#L9-L21>) · [仓库](<https://github.com/rendall/icebreakers>) · [MIT](<https://github.com/rendall/icebreakers/blob/9e5cb784fb26ff040d206a303241b68ca30a0e1a/LICENSE>)<br>移动端 · 单题 · 分页 · 问题卡 · 换题 | 每次展示一个问题，保留稳定的前后翻页入口，方便回看。 | 2026-12-27 局部复核<br>MIT 适用于代码，题目由各权利人持有。参考翻页逻辑，内容需独立准备。 |
| [G01](../../catalog/sources/games.json) | [L’Escalier · 离线桌游计分](<https://github.com/mayerwin/Escalier-Oh-Hell-Score-Keeper/blob/1776046f4e94cb9a8bfdccfb1b78baf91e080221/src/store.js#L159-L212>) · [仓库](<https://github.com/mayerwin/Escalier-Oh-Hell-Score-Keeper>) · [MIT](<https://github.com/mayerwin/Escalier-Oh-Hell-Score-Keeper/blob/1776046f4e94cb9a8bfdccfb1b78baf91e080221/LICENSE>)<br>聚会 · 桌游 · 多人 · 计分 · 记分 · 离线 · 存档 · H5 · PWA | 手机传给下一人前，让主持人看见本轮得分是否存好。写入失败时持续提示，保留当前分数供重试。 | 2026-12-27 局部复核<br>研究存档处理。浏览器存储与多标签页冲突逻辑须适配宿主，内嵌页的离线能力需另测。 |
| [A03](../../catalog/sources/app.json) | [Now in Android · 外观设置](<https://github.com/android/nowinandroid/blob/2982e63cb691ad49cd009aab43dc206fee6699c2/feature/settings/impl/src/main/kotlin/com/google/samples/apps/nowinandroid/feature/settings/impl/SettingsDialog.kt#L196-L249>) · [仓库](<https://github.com/android/nowinandroid>) · [Apache-2.0](<https://github.com/android/nowinandroid/blob/2982e63cb691ad49cd009aab43dc206fee6699c2/LICENSE>)<br>Android · App · 设置 · 主题 · 深色模式 · 跟随系统 · 单选按钮 | 在一个单选组中展示跟随系统、浅色和深色，点整行即可更改偏好。 | 2026-12-27 局部复核<br>只核对 Compose 设置界面源码与许可。偏好的持久化、切换效果和读屏行为需单独验证。 |
| [A04](../../catalog/sources/app.json) | [SwipeCellKit · 列表侧滑操作](<https://github.com/SwipeCellKit/SwipeCellKit/blob/6d632bdf1b7309505566b0248a00f61b67415a37/README.md#L218-L243>) · [仓库](<https://github.com/SwipeCellKit/SwipeCellKit>) · [MIT](<https://github.com/SwipeCellKit/SwipeCellKit/blob/6d632bdf1b7309505566b0248a00f61b67415a37/LICENSE>)<br>iOS · App · 邮件 · 列表 · 左滑 · 归档 · 删除 · 手势 · 错误恢复 | 按操作结果决定移除还是复原列表行，给异步操作留下失败恢复路径。 | 2026-12-27 局部复核<br>只核对文档与许可。适用于 UIKit 的交互参考，未在真机验证手势和动画。 |
| [A07](../../catalog/sources/app.json) | [Hevier · 刻度尺的拖动与读屏调节](<https://github.com/hamzaamry/hevier/blob/9def31f58f99680523fb6bdcbc8dc68336eff272/apps/mobile/components/measures/Scale.tsx#L47-L74>) · [仓库](<https://github.com/hamzaamry/hevier>) · [AGPL-3.0](<https://github.com/hamzaamry/hevier/blob/9def31f58f99680523fb6bdcbc8dc68336eff272/LICENSE>)<br>Android · React Native · 刻度尺 · 拖拽 · 读屏 · 无障碍 · 禁用反馈 | 让读屏用户按步长调节数值，锁定时同时停用拖动和增减操作。 | 2026-12-30 局部复核<br>核对 Android 项目源码与许可。该提交晚于 v1.1.1，未实测 TalkBack 播报或其他平台。 |
| [A08](../../catalog/sources/app.json) | [Hevier · 刻度吸附与减少动态效果](<https://github.com/hamzaamry/hevier/blob/9def31f58f99680523fb6bdcbc8dc68336eff272/apps/mobile/hooks/useDragValue.ts#L69-L105>) · [仓库](<https://github.com/hamzaamry/hevier>) · [AGPL-3.0](<https://github.com/hamzaamry/hevier/blob/9def31f58f99680523fb6bdcbc8dc68336eff272/LICENSE>)<br>Android · 刻度尺 · 步长 · 边界反馈 · 触觉反馈 · 减少动态效果 | 区分轻微移动与跨格调整，减少动态效果时也保留明确的落点。 | 2026-12-30 局部复核<br>仅核对源码与许可。草稿更新不能证明已保存，未验证真机触感或动画流畅度。 |
| [I01](../../catalog/sources/interaction.json) | [Vaul · 底部抽屉与内容滚动](<https://github.com/emilkowalski/vaul/blob/3e97aac6a38e4481bade71d7233ed6002e80f9b0/src/index.tsx#L316-L397>) · [仓库](<https://github.com/emilkowalski/vaul>) · [MIT](<https://github.com/emilkowalski/vaul/blob/3e97aac6a38e4481bade71d7233ed6002e80f9b0/LICENSE.md>)<br>H5 · React · 抽屉 · 拖拽 · 列表 · 滚动 | 内容还可向上回看时优先滚动，回到顶部后再判断能否拖动抽屉。 | 2026-12-27 局部复核<br>只读源码及许可。不同方向、吸附点和嵌套滚动区需分别验证。 |
| [I09](../../catalog/sources/interaction.json) | [Material UI · 抽屉松手时关闭或回弹](<https://github.com/mui/material-ui/blob/595a6eb64f2c629d0bfaaad43aca86862e963d7c/packages/mui-material/src/SwipeableDrawer/SwipeableDrawer.js#L286-L307>) · [仓库](<https://github.com/mui/material-ui>) · [MIT](<https://github.com/mui/material-ui/blob/595a6eb64f2c629d0bfaaad43aca86862e963d7c/LICENSE>)<br>H5 · 抽屉 · 滚动 · 拖拽 · 手势取消 | 让列表先处理可滚动的方向。拖动抽屉再反向时，按松手位置和速度决定落点。 | 2027-01-01 局部复核<br>只读源码。反向后若位移仍超限，仍可能关闭。遮罩联动可关闭，实际手感和嵌套滚动需在目标设备验证。 |
| [X01](../../catalog/sources/x.json) | [Emil Kowalski · Vaul 1.0](<https://x.com/emilkowalski/status/1839340372327305536>)<br>X · 抽屉 · React · Vaul | 从作者发布记录追溯移动端抽屉的实现。 | 2026-12-27 局部复核<br>仅核对原帖可见文字。交互细节见同条设计案例的实现或指南。 |
| [X08](../../catalog/sources/x.json) | [Native Cook · 项目工时刻度尺](<https://x.com/nativecookdev/status/2128490332686070150>)<br>X · 刻度尺 · 时间选择 · 微动效 · 确认 | 让目标时长和单位固定在视线内，用相邻刻度提示增减方向。 | 2026-12-30 局部复核<br>只核对原帖文字与视频画面。无法确认箭头的步长、保存时机、读屏或减少动态效果的表现。 |
| [G04](../../catalog/sources/games.json) | [Godot Mobile Controls · 触屏摇杆](<https://github.com/HubbleCommand/mobile_controls/blob/614b7c944f49f964df837e4ef894be584c23ce64/addons/mobile_controls/components/virtual_joystick.gd#L116-L149>) · [仓库](<https://github.com/HubbleCommand/mobile_controls>) · [MIT](<https://github.com/HubbleCommand/mobile_controls/blob/614b7c944f49f964df837e4ef894be584c23ce64/LICENSE>)<br>Godot · 移动游戏 · 触控 · 摇杆 · 多指 · 拖拽 | 左手移动、右手按技能时，逐一测试拖出感应区、另一指先松开和摇杆回中。 | 2026-12-27 局部复核<br>Godot 4.x 插件。另一触点松开时会重置跟踪索引，多指冲突须真机检查。示例纹理另有来源，未核使用权。 |
| [I03](../../catalog/sources/interaction.json) | [web.dev · 减少布局偏移](<https://web.dev/articles/optimize-cls>)<br>布局偏移 · 固定操作区 · 慢网 · 图片 · 加载 · CLS | 为图片和动态区块预留尺寸，避免延迟加载把操作按钮挤走。 | 2026-12-27 局部复核<br>只读文档。布局偏移指标与按钮在具体操作前是否移动需要分别验证。 |
| [I10](../../catalog/sources/interaction.json) | [Material UI · 从手指松开的位置继续收起](<https://github.com/mui/material-ui/blob/595a6eb64f2c629d0bfaaad43aca86862e963d7c/packages/mui-material/src/Slide/Slide.js#L188-L224>) · [仓库](<https://github.com/mui/material-ui>) · [MIT](<https://github.com/mui/material-ui/blob/595a6eb64f2c629d0bfaaad43aca86862e963d7c/LICENSE>)<br>抽屉 · 拖拽 · 退出动效 · 减少动态效果 | 从手势结束的位置开始退出，避免抽屉先跳回展开位置。 | 2027-01-01 局部复核<br>只核对退出路径。重新按住正在回弹的抽屉能否平滑接手，以及自定义变换下的表现，需单独验证。 |
| [K03](../../catalog/sources/controls.json) | [PixiJS · 按钮外松开的事件处理](<https://github.com/pixijs/pixijs/blob/6c08915bf8e585260852e92762c13fa557fd97bf/src/events/EventBoundary.ts#L952-L1025>) · [仓库](<https://github.com/pixijs/pixijs>) · [MIT](<https://github.com/pixijs/pixijs/blob/6c08915bf8e585260852e92762c13fa557fd97bf/LICENSE>)<br>PixiJS · H5 · 技能按钮 · 触控 · 按住 · 拖出取消 · 松开 · 误触 | 按住技能时预览效果，移出按钮显示取消提示，在外部松开时清除预览。父容器要区分取消与普通点击。 | 2026-12-27 局部复核<br>该段代码只说明事件分发。画布外松开、系统打断、技能消耗和冷却逻辑都需要在实际设备上验证。 |
| [X04](../../catalog/sources/x.json) | [Emil Kowalski · 慢网布局检查](<https://x.com/emilkowalski/status/2127799873571336547>)<br>X · 固定操作区 · 按钮 · 慢网 · 布局偏移 | 在窄屏和宽屏分别模拟慢网，记录资源抵达后按钮是否发生位移。 | 2026-12-27 局部复核<br>仅核对原帖可见文字。交互细节见同条设计案例的实现或指南。 |
| [006](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L99) | [Apple Design Awards](<https://developer.apple.com/design/awards/>)<br>获奖 · iOS · 体验 · 触控 | 苹果平台获奖产品。研究平台特性与体验理由 | 原文 · 待验证 |
| [049](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L948) | [Apple 人机界面指南（HIG）](<https://developer.apple.com/design/human-interface-guidelines/>)<br>iOS · 触控 · 导航 · 输入 | 苹果平台惯例、导航与组件用途。按实际平台核验 | 原文 · 历史已核 |
| [050](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L999) | [Material Design 3](<https://m3.material.io/>)<br>Android · 组件 · token · 自适应 · 色彩 | 颜色角色、token、组件状态与自适应体系 | 原文 · 历史已核 |
| [051](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1049) | [Vercel Web Interface Guidelines](<https://vercel.com/design/guidelines>)<br>无障碍 · 表单 · 键盘 · 交互 · 性能 | Web 交互、表单、可访问性与性能检查 | 原文 · 历史已核 |
| [052](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1101) | [Impeccable](<https://impeccable.style/>)<br>层级 · 文案 · 评审 · AI | 以产品与系统约束打磨 AI 生成的界面 | 原文 · 历史已核 |
| [053](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1155) | [The Component Gallery](<https://component.gallery/>)<br>组件 · 状态 · 命名 · 无障碍 | 跨系统组件命名、用途和无障碍文档对照 | 原文 · 历史已核 |
| [054](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1204) | [60fps](<https://60fps.design/>)<br>手势 · 微交互 · 反馈 · 动效 | 按手势、模式、效果和元素研究微交互。视频另看 | 原文 · 历史已核 |
| [055](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1251) | [Spotted in Prod](<https://www.spottedinprod.com/>)<br>iOS · 手势 · 录屏 | iOS 真实交互片段候选。原文未实际播放 | 原文 · 待验证 |
| [056](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1289) | [Growth.Design](<https://growth.design/>)<br>流程 · 引导 · 留存 · 信任 | 按用户动机与情境分析引导、留存、信任 | 原文 · 历史已核 |
| [057](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1333) | [Laws of UX](<https://lawsofux.com/>)<br>认知 · 交互 · 任务 | 交互心理与认知分组的解释线索。条款须核 | 原文 · 历史已核 |
| [083](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1848) | [Rauno Freiberg](<https://rauno.me/>)<br>手势 · 微交互 · 指针 | 细微交互、指针与手势行为研究 | 原文 · 待验证 |
| [084](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1862) | [Emil Kowalski](<https://emilkowal.ski/>)<br>动效 · 反馈 · 操作 | 克制、跟手的动效与工程实现思路 | 原文 · 待验证 |
| [079](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1778) | [Motion 官方示例](<https://motion.dev/examples>)<br>动效 · 示例 · 交互 | 界面动效实现示例。部分源码历史标为付费 | 原文 · 待验证 |
| [087](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1912) | [Google Fonts](<https://fonts.google.com/>)<br>字体 · 中文 · 加载 | 字体选择与中文覆盖。具体字体许可与加载成本需核 | 原文 · 待验证 |
| [089](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1940) | [Butterick's Practical Typography](<https://practicaltypography.com/>)<br>排版 · 行高 · 阅读 | 阅读宽度、行高与排印原则。适配中文 | 原文 · 待验证 |
| [090](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1954) | [Utopia](<https://utopia.fyi/>)<br>响应式 · 字号 · 间距 | 流式字号与间距比例。以内容检验缩放范围 | 原文 · 待验证 |
| [093](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1996) | [Radix Colors](<https://www.radix-ui.com/colors>)<br>深色 · 色阶 · 状态 · 对比度 | 按用途分层的浅深色阶。组件状态逐项检查 | 原文 · 待验证 |
