# 界面动效与操作反馈

[首页](../../README.md) · [游戏界面](../game-ui/README.md) · [图形](../graphics/README.md)

先按 [动效与中断](../../patterns/motion.md) 查动作和停止条件，再用 [交互实验室](../../demos/README.md) 对照静态路径。需要更多实现线索时查 054、079。宣传片与风格帧见 [品牌参考](../brand/README.md)。

| 用户正在做什么 | 观察什么 | 复测 |
|---|---|---|
| [按下按钮](../../patterns/cards/button-press.md) | 按下即时反馈，命中区不移位 | 拖出后松开，操作次数为零 |
| [预览技能](../../patterns/cards/game-skill-release.md) | 手指移出时让取消提示可见 | 移出再移回只施放一次 |
| [阅读报表](../../patterns/cards/chart-probe.md) | 指示线随目标日期变化 | 快速扫过时不重播整图入场 |
| [切换外观](../../patterns/cards/theme-choice.md) | 区分选中偏好和当前外观 | 关掉过渡仍能读出选中状态 |

本地演示用 160ms 调整按钮底色与图标，210ms 显示预览。它们是可调的示例值。导航的等待用于容错，计时器的剩余时间来自业务状态，两者都应独立于动画时长。用产品原有的时序与缓动替换示例值。

**查找范围**　案例包含动效建议或引用了动效来源即可入选。下方来源表只列动效资料。组件行为查源码，视觉表现可查短片，未测量的时长不作为通用参数。

<!-- catalog: 自动生成，编辑对应来源后运行 build -->

## 页面组合

- [工具栏打开图片预览](../../recipes/tool-desk.md)

## 相关设计案例

- [预约提交时防止重复操作](../../patterns/cards/booking-submit.md)
- [用单选组区分跟随系统和固定主题](../../patterns/cards/appearance-preference.md)
- [邮件侧滑归档失败后恢复原行](../../patterns/cards/swipe-archive.md)
- [上传多张凭证时只重试失败项](../../patterns/cards/attachment-retry.md)
- [用刻度尺设置时长，让读屏值与显示值一致](../../patterns/cards/ruler-adjustment.md)
- [AI 回复持续生成时保留用户的阅读位置](../../patterns/cards/chat-scroll.md)
- [发送后可以停止生成并继续编辑](../../patterns/cards/chat-stop.md)
- [用手柄进入菜单，返回时找回原焦点](../../patterns/cards/game-menu-focus.md)
- [双指操作时保持摇杆连续移动](../../patterns/cards/game-joystick-multitouch.md)
- [按住预览技能，拖出松手取消](../../patterns/cards/game-skill-release.md)
- [打开暂停菜单时同时冻结单机对局](../../patterns/cards/game-pause-overlay.md)
- [切换键鼠和手柄时，按最近的操作更新按键提示](../../patterns/cards/game-input-prompts.md)
- [滑动长列表时避免误关底部抽屉](../../patterns/cards/drawer-scroll.md)
- [按钮按下有反馈，移出松手可取消](../../patterns/cards/button-press.md)
- [图片和价格陆续加载时保持购买按钮稳定](../../patterns/cards/stable-actions.md)
- [浏览商品轮播时，焦点移出后仍保持暂停](../../patterns/cards/carousel-playback.md)
- [关闭编辑弹窗后，回到列表中的操作位置](../../patterns/cards/dialog-focus-return.md)
- [命令面板里，退格先删字再返回上层](../../patterns/cards/command-menu-back.md)
- [报表标签页先移动焦点，确认后再加载](../../patterns/cards/manual-report-tabs.md)
- [归档提示保留足够时间让用户撤销](../../patterns/cards/undo-toast-pause.md)
- [用键盘预览任务位置，确认或取消排序](../../patterns/cards/task-reorder-preview.md)
- [筛选抽屉关闭前区分暂选和已应用](../../patterns/cards/filter-apply.md)
- [倒计时暂停后保留本轮剩余时间](../../patterns/cards/round-clock.md)
- [一屏一题，返回时保持题目顺序](../../patterns/cards/question-history.md)
- [提交按钮在慢网下只执行一次](../../patterns/cards/submit-once.md)
- [上传前分开显示可用文件和拒收原因](../../patterns/cards/file-intake.md)
- [上传中断后只重试失败文件](../../patterns/cards/upload-recovery.md)
- [官网首屏用一个主行动说明下一步](../../patterns/cards/site-hero.md)
- [官网导航在标题和下拉面板间移动时保持展开](../../patterns/cards/nav-disclosure.md)
- [工具栏图标靠近时放大而点击区不跳动](../../patterns/cards/dock-focus.md)
- [登录和注册切换时只提交当前表单](../../patterns/cards/auth-switch.md)
- [折线图在边缘也能读出日期、数值和单位](../../patterns/cards/chart-probe.md)
- [从图库放大预览再返回原缩略图](../../patterns/cards/gallery-return.md)
- [外观设置分清固定主题和跟随系统](../../patterns/cards/theme-choice.md)
- [滑块设置精确值时允许直接输入](../../patterns/cards/range-input.md)

## 可查来源

点名称打开原文，点编号查看记录。日期对应本条核对范围。历史状态见[初始资料](../../archive/README.md)。

| 编号 | 来源与标签 | 可以研究的任务 | 边界和证据 |
|---|---|---|---|
| [D01](../../catalog/sources/web.json) | [Magic UI · Dock 邻近放大](<https://github.com/magicuidesign/magicui/blob/2d92361b27c10137b4f130ca9e7fb0bbf2f0777e/apps/www/registry/magicui/dock.tsx#L134-L156>) · [仓库](<https://github.com/magicuidesign/magicui>) · [MIT](<https://github.com/magicuidesign/magicui/blob/2d92361b27c10137b4f130ca9e7fb0bbf2f0777e/LICENSE.md>)<br>工具栏 · 悬停 · Dock | 按指针到图标中心的距离调整强调幅度。 | 2026-12-30 局部复核<br>仅核对源码。图标名称、键盘导航、触屏替代和固定点击区需另做。 |
| [D04](../../catalog/sources/web.json) | [Motion · AnimatePresence 退出顺序](<https://github.com/motiondivision/motion/blob/4a149e2eb8cefef2336191655e98ad809673872d/packages/framer-motion/src/components/AnimatePresence/index.tsx#L150-L198>) · [仓库](<https://github.com/motiondivision/motion>) · [MIT](<https://github.com/motiondivision/motion/blob/4a149e2eb8cefef2336191655e98ad809673872d/LICENSE.md>)<br>表单 · 切换 · 退出 | 区分同时过渡和等待退场，避免两个表单一起接收输入。 | 2026-12-30 局部复核<br>源码只处理呈现时序。焦点、字段保留和提交锁由应用实现。 |
| [D05](../../catalog/sources/web.json) | [Motion · 减少动态效果偏好](<https://github.com/motiondivision/motion/blob/4a149e2eb8cefef2336191655e98ad809673872d/packages/framer-motion/src/utils/reduced-motion/use-reduced-motion.ts#L12-L57>) · [仓库](<https://github.com/motiondivision/motion>) · [MIT](<https://github.com/motiondivision/motion/blob/4a149e2eb8cefef2336191655e98ad809673872d/LICENSE.md>)<br>静态反馈 · 减少动态效果 | 提供直接切换或静态反馈路径。 | 2026-12-30 局部复核<br>未验证运行中更改系统设置能否实时更新，请分别测首次加载和切换。 |
| [D09](../../catalog/sources/web.json) | [Anime.js · 布局变化前后记录](<https://github.com/juliangarnier/anime/blob/271ec6787976305647d63cb4d406a8b3ca4fe447/src/layout/layout.js#L1779-L1785>) · [仓库](<https://github.com/juliangarnier/anime>) · [MIT](<https://github.com/juliangarnier/anime/blob/271ec6787976305647d63cb4d406a8b3ca4fe447/LICENSE.md>)<br>图片 · 预览 · 布局过渡 | 在缩略图和大图间保留空间关系。 | 2026-12-30 局部复核<br>仅核对布局实现。图库、遮罩、关闭焦点和加载错误需自行处理。 |
| [I02](../../catalog/sources/interaction.json) | [Motion · 按压与取消](<https://github.com/motiondivision/motion/blob/95c12c662dafdc03a923567d930a132b33e585f4/packages/framer-motion/src/gestures/press.ts#L9-L52>) · [仓库](<https://github.com/motiondivision/motion>) · [MIT](<https://github.com/motiondivision/motion/blob/95c12c662dafdc03a923567d930a132b33e585f4/LICENSE.md>)<br>Web · 动效 · 按钮 · 取消 · 按压 | 在按下时给出可逆的视觉反馈，区分完成与取消。 | 2026-12-27 局部复核<br>只读源码及许可。实际反馈幅度、时长与触控命中范围需按设备测试。 |
| [I10](../../catalog/sources/interaction.json) | [Material UI · 从手指松开的位置继续收起](<https://github.com/mui/material-ui/blob/595a6eb64f2c629d0bfaaad43aca86862e963d7c/packages/mui-material/src/Slide/Slide.js#L188-L224>) · [仓库](<https://github.com/mui/material-ui>) · [MIT](<https://github.com/mui/material-ui/blob/595a6eb64f2c629d0bfaaad43aca86862e963d7c/LICENSE>)<br>抽屉 · 拖拽 · 退出动效 · 减少动态效果 | 从手势结束的位置开始退出，避免抽屉先跳回展开位置。 | 2027-01-01 局部复核<br>只核对退出路径。重新按住正在回弹的抽屉能否平滑接手，以及自定义变换下的表现，需单独验证。 |
| [X02](../../catalog/sources/x.json) | [Emil Kowalski · 按钮按压反馈](<https://x.com/emilkowalski/status/1952354760637505541>)<br>X · 按压 · 动效 · 按钮 | 在触控按钮上比较轻微缩小和静态变色的辨识度。 | 2026-12-27 局部复核<br>仅核对原帖可见文字。交互细节见同条设计案例的实现或指南。 |
| [X06](../../catalog/sources/x.json) | [Duncan Faulkner · NgBracket 轮播起始状态](<https://x.com/duncanfaulkner/status/2130633632150933857>)<br>X · 轮播 · 自动播放 · 减少动态效果 · 无障碍 | 根据用户的动态效果偏好决定初始播放状态。 | 2026-12-28 局部复核<br>仅核对原帖文字，未验证焦点移出后的行为或实际过渡效果。 |
| [X09](../../catalog/sources/web.json) | [jackluos · 八个前端项目演示](<https://x.com/jackluos3lpo/status/2137803210048110672>)<br>短片 · 组件 · 微动效 | 从短片提取用户操作，再核对组件负责的范围。 | 2026-12-30 局部复核<br>分段观察画面，不能确定实际依赖、动画参数、网络状态或键盘行为。 |
| [A08](../../catalog/sources/app.json) | [Hevier · 刻度吸附与减少动态效果](<https://github.com/hamzaamry/hevier/blob/9def31f58f99680523fb6bdcbc8dc68336eff272/apps/mobile/hooks/useDragValue.ts#L69-L105>) · [仓库](<https://github.com/hamzaamry/hevier>) · [AGPL-3.0](<https://github.com/hamzaamry/hevier/blob/9def31f58f99680523fb6bdcbc8dc68336eff272/LICENSE>)<br>Android · 刻度尺 · 步长 · 边界反馈 · 触觉反馈 · 减少动态效果 | 区分轻微移动与跨格调整，减少动态效果时也保留明确的落点。 | 2026-12-30 局部复核<br>仅核对源码与许可。草稿更新不能证明已保存，未验证真机触感或动画流畅度。 |
| [I01](../../catalog/sources/interaction.json) | [Vaul · 底部抽屉与内容滚动](<https://github.com/emilkowalski/vaul/blob/3e97aac6a38e4481bade71d7233ed6002e80f9b0/src/index.tsx#L316-L397>) · [仓库](<https://github.com/emilkowalski/vaul>) · [MIT](<https://github.com/emilkowalski/vaul/blob/3e97aac6a38e4481bade71d7233ed6002e80f9b0/LICENSE.md>)<br>H5 · React · 抽屉 · 拖拽 · 列表 · 滚动 | 内容还可向上回看时优先滚动，回到顶部后再判断能否拖动抽屉。 | 2026-12-27 局部复核<br>只读源码及许可。不同方向、吸附点和嵌套滚动区需分别验证。 |
| [I06](../../catalog/sources/interaction.json) | [W3C APG · 轮播的播放控制与焦点](<https://www.w3.org/WAI/ARIA/apg/patterns/carousel/>)<br>轮播 · 无障碍 · 键盘焦点 · 自动播放 · 暂停 | 让键盘用户先找到播放开关，读完当前内容再决定何时继续。 | 2026-12-28 局部复核<br>核对模式说明，未测试具体产品的焦点顺序或读屏播报。 |
| [I07](../../catalog/sources/interaction.json) | [Splide · 临时暂停与手动停止](<https://github.com/Splidejs/splide/blob/d7e1f08e6b4f4b02a7c6ccbfbeb2d569d85715e6/src/js/components/Autoplay/Autoplay.ts#L76-L147>) · [仓库](<https://github.com/Splidejs/splide>) · [MIT](<https://github.com/Splidejs/splide/blob/d7e1f08e6b4f4b02a7c6ccbfbeb2d569d85715e6/LICENSE>)<br>轮播 · 自动播放 · 悬停 · 焦点 · 暂停恢复 | 分别记录指针悬停、焦点位置与用户的停止选择，防止移出后覆盖手动停止。 | 2026-12-28 局部复核<br>只读源码与许可。仅因聚焦暂停时，失焦且指针在外可自动恢复。若按 APG 要求等待用户重启，需另行处理焦点进入。 |
| [I09](../../catalog/sources/interaction.json) | [Material UI · 抽屉松手时关闭或回弹](<https://github.com/mui/material-ui/blob/595a6eb64f2c629d0bfaaad43aca86862e963d7c/packages/mui-material/src/SwipeableDrawer/SwipeableDrawer.js#L286-L307>) · [仓库](<https://github.com/mui/material-ui>) · [MIT](<https://github.com/mui/material-ui/blob/595a6eb64f2c629d0bfaaad43aca86862e963d7c/LICENSE>)<br>H5 · 抽屉 · 滚动 · 拖拽 · 手势取消 | 让列表先处理可滚动的方向。拖动抽屉再反向时，按松手位置和速度决定落点。 | 2027-01-01 局部复核<br>只读源码。反向后若位移仍超限，仍可能关闭。遮罩联动可关闭，实际手感和嵌套滚动需在目标设备验证。 |
| [X01](../../catalog/sources/x.json) | [Emil Kowalski · Vaul 1.0](<https://x.com/emilkowalski/status/1839340372327305536>)<br>X · 抽屉 · React · Vaul | 从作者发布记录追溯移动端抽屉的实现。 | 2026-12-27 局部复核<br>仅核对原帖可见文字。交互细节见同条设计案例的实现或指南。 |
| [X07](../../catalog/sources/x.json) | [Amir Salihefendić · Todoist 键盘排序预告](<https://x.com/amix3k/status/2123463985773396106>)<br>X · Todoist · 任务列表 · 排序 · 键盘导航 · 焦点描边 | 用行轮廓标出正在移动的任务，用插入线指明目标位置。 | 2026-12-29 局部复核<br>原帖是预告。画面只支持移动中的视觉反馈，无法确认正式版本的快捷键、取消逻辑或读屏效果。 |
| [X08](../../catalog/sources/x.json) | [Native Cook · 项目工时刻度尺](<https://x.com/nativecookdev/status/2128490332686070150>)<br>X · 刻度尺 · 时间选择 · 微动效 · 确认 | 让目标时长和单位固定在视线内，用相邻刻度提示增减方向。 | 2026-12-30 局部复核<br>只核对原帖文字与视频画面。无法确认箭头的步长、保存时机、读屏或减少动态效果的表现。 |
| [079](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1778) | [Motion 官方示例](<https://motion.dev/examples>)<br>动效 · 示例 · 交互 | 界面动效实现示例。部分源码历史标为付费 | 原文 · 待验证 |
| [080](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1797) | [React Bits](<https://reactbits.dev/>)<br>React · 动效 · 组件 | React 视觉动画组件线索。只选有任务价值的效果 | 原文 · 待验证 |
| [004](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L71) | [The FWA](<https://thefwa.com/>)<br>实验 · 互动 · WebGL · 声音 | 实验交互、声音与 WebGL 方向。评估实现成本 | 原文 · 待验证 |
| [054](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1204) | [60fps](<https://60fps.design/>)<br>手势 · 微交互 · 反馈 · 动效 | 按手势、模式、效果和元素研究微交互。视频另看 | 原文 · 历史已核 |
| [055](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1251) | [Spotted in Prod](<https://www.spottedinprod.com/>)<br>iOS · 手势 · 录屏 | iOS 真实交互片段候选。原文未实际播放 | 原文 · 待验证 |
| [069](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1591) | [Codrops](<https://tympanus.net/codrops/>)<br>实验 · 交互 · 源码 | 创意前端教程、演示和源码线索 | 原文 · 待验证 |
| [070](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1605) | [CodePen Spark](<https://codepen.io/spark>)<br>CSS · HTML · JS · 实验 | 可编辑 HTML/CSS/JS 小型实验。逐例核许可 | 原文 · 待验证 |
| [071](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1619) | [GSAP 官方 Demo 库](<https://demos.gsap.com/>)<br>动画 · 滚动 · GSAP | 滚动、文字与交互动画实现线索。许可版本再核 | 原文 · 待验证 |
| [082](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1829) | [Josh W. Comeau](<https://www.joshwcomeau.com/>)<br>CSS · 布局 · 动效 | CSS、布局与动效原理的交互式学习 | 原文 · 待验证 |
| [083](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1848) | [Rauno Freiberg](<https://rauno.me/>)<br>手势 · 微交互 · 指针 | 细微交互、指针与手势行为研究 | 原文 · 待验证 |
| [084](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1862) | [Emil Kowalski](<https://emilkowal.ski/>)<br>动效 · 反馈 · 操作 | 克制、跟手的动效与工程实现思路 | 原文 · 待验证 |
