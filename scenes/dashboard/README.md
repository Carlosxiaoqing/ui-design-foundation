# 后台、管理工具与 SaaS 工作台

[首页](../../README.md) · [设计系统](../design-system/README.md) · [对外网站](../web/README.md)

用一条真实任务做测试，例如找到失败订单，检查原因，重试选中项，返回原列表。先用自己的业务样本复现成功、失败和只读三条路径。053 拆分筛选、菜单、提示，051 看键盘与错误恢复，093 定告警颜色角色。

| 用户动作 | 设计交付 |
|---|---|
| 找到待处理项 | 区分空库、筛选无结果和加载失败。标明当前筛选及范围 |
| 批处理 | 写出本页选中与跨页全选差别，提交前提示影响范围，部分失败能仅重试失败项 |
| 返回队列 | 保留排序、筛选、滚动位置与焦点。窄屏优先保留识别和决策列 |
| 阅读报表 | 区分数值零、未采集、结果为空和请求失败，返回旧值时标出原来的范围 |
| 查看行情 | 同时核对市场、代码、周期与数据时间，断线和切换标的时防止新标题配旧报价 |

交付时至少展示普通角色、只读角色和请求失败三种状态。

<!-- catalog: 自动生成，编辑对应来源后运行 build -->

## 页面组合

- [报表看板的筛选与读数](../../recipes/dashboard-read.md)
- [自选股、实时行情与 K 线联动](../../recipes/watchlist-quotes.md)
- [手机查看指标变化](../../recipes/mobile-trend.md)
- [从命令面板进入外观设置](../../recipes/command-settings.md)
- [跨页审批与异常修复](../../recipes/approval-flow.md)
- [任务排序与撤销](../../recipes/task-board.md)

## 相关设计案例

- [批量审批时，明确全选的范围](../../patterns/cards/paged-selection.md)
- [关闭编辑弹窗后，回到列表中的操作位置](../../patterns/cards/dialog-focus-return.md)
- [命令面板里，退格先删字再返回上层](../../patterns/cards/command-menu-back.md)
- [报表标签页先移动焦点，确认后再加载](../../patterns/cards/manual-report-tabs.md)
- [归档提示保留足够时间让用户撤销](../../patterns/cards/undo-toast-pause.md)
- [用键盘预览任务位置，确认或取消排序](../../patterns/cards/task-reorder-preview.md)
- [部分退款时，单独确认有几件商品回库](../../patterns/cards/refund-restock.md)
- [区分看板的零值、未采集、空结果和请求失败](../../patterns/cards/report-empty.md)
- [自选股切换时让 K 线、报价与时间对应同一标的](../../patterns/cards/quote-candles.md)
- [折线图在边缘也能读出日期、数值和单位](../../patterns/cards/chart-probe.md)
- [从图库放大预览再返回原缩略图](../../patterns/cards/gallery-return.md)

## 可查来源

点名称打开原文，点编号查看记录。日期对应本条核对范围。历史状态见[初始资料](../../archive/README.md)。

| 编号 | 来源与标签 | 可以研究的任务 | 边界和证据 |
|---|---|---|---|
| [D08](../../catalog/sources/web.json) | [Apache ECharts · 轴提示定位](<https://github.com/apache/echarts/blob/61b75dc7795a78056ba6296446084fafa0b82665/src/component/tooltip/TooltipView.ts#L955-L978>) · [仓库](<https://github.com/apache/echarts>) · [Apache-2.0](<https://github.com/apache/echarts/blob/61b75dc7795a78056ba6296446084fafa0b82665/LICENSE>)<br>图表 · 折线图 · 提示框 | 读出日期和数值时避免提示框被边缘截断。 | 2026-12-30 局部复核<br>未实测渲染。缺失值、单位、触屏入口和可读的数据表由接入方核对。 |
| [D10](../../catalog/sources/web.json) | [cmdk · 组合输入期间跳过快捷操作](<https://github.com/dip/cmdk/blob/dd2250ed608443e8f32bafc5fa2d1d07a3746aa3/cmdk/src/index.tsx#L580-L638>) · [仓库](<https://github.com/dip/cmdk>) · [MIT](<https://github.com/dip/cmdk/blob/dd2250ed608443e8f32bafc5fa2d1d07a3746aa3/LICENSE.md>)<br>命令面板 · 回车 · 输入法 | 中文候选确认与执行命令分开。 | 2026-12-30 局部复核<br>源码不能保证外部全局快捷键同样防护。仍需真实输入法测试。 |
| [D14](../../catalog/sources/web-guides.json) | [W3C WAI · 图表等价数据](<https://www.w3.org/WAI/tutorials/images/complex/>)<br>图表 · 数据表 · 读屏 | 在图形旁提供结构化数据入口。 | 2026-12-30 局部复核<br>页面展示的是复杂图像说明。动态筛选与同步需要单独验证。 |
| [D17](../../catalog/sources/dashboard.json) | [TanStack Query · 请求结果和后台刷新](<https://github.com/TanStack/query/blob/294671ddd0ec85a935279821775d6e055ba1db2c/docs/framework/react/guides/queries.md#L45-L57>) · [仓库](<https://github.com/TanStack/query>) · [MIT](<https://github.com/TanStack/query/blob/294671ddd0ec85a935279821775d6e055ba1db2c/LICENSE>)<br>查询状态 · 空状态 · 失败重试 · 后台刷新 | 把首次等待、失败、有结果和后台刷新分开显示。 | 2026-12-31 局部复核<br>只核对文档。成功返回的空数组和数值零需要按接口含义区分。 |
| [D18](../../catalog/sources/dashboard.json) | [TanStack Query · 随条件变化区分查询](<https://github.com/TanStack/query/blob/294671ddd0ec85a935279821775d6e055ba1db2c/docs/framework/react/guides/query-keys.md#L77-L94>) · [仓库](<https://github.com/TanStack/query>) · [MIT](<https://github.com/TanStack/query/blob/294671ddd0ec85a935279821775d6e055ba1db2c/LICENSE>)<br>查询标识 · 筛选 · 切换标的 | 把影响结果的条件纳入查询标识，避免混用不同筛选的结果。 | 2026-12-31 局部复核<br>只核对文档。查询键不能替代实时订阅管理，迟到消息、断线和恢复需另测。 |
| [D19](../../catalog/sources/dashboard.json) | [Apache ECharts · K 线四价与影线](<https://github.com/apache/echarts/blob/4988b61e378a33f7f754a838fc2e5af63f79c7a8/src/chart/candlestick/candlestickLayout.ts#L72-L120>) · [仓库](<https://github.com/apache/echarts>) · [Apache-2.0](<https://github.com/apache/echarts/blob/4988b61e378a33f7f754a838fc2e5af63f79c7a8/LICENSE>)<br>行情 · K线 · 自选股 · 图表 | 用四个不同的值验证提示、实体、上下影线和明细的映射。 | 2026-12-31 局部复核<br>只读该版本源码。映射顺序不代表业务接口返回顺序。行情时效、断线和跨标的更新由接入方验证。 |
| [D20](../../catalog/sources/dashboard.json) | [Recharts · 缩放后用方向键找回图内读数](<https://github.com/recharts/recharts/blob/c4491f11774a0d1272df4e6adb5fd3c3fb15d658/src/state/keyboardEventsMiddleware.ts#L59-L154>) · [仓库](<https://github.com/recharts/recharts>) · [MIT](<https://github.com/recharts/recharts/blob/c4491f11774a0d1272df4e6adb5fd3c3fb15d658/LICENSE>)<br>折线图 · 数据提示 · 方向键 · 键盘读数 | 原选中点移出视野后，让下一次按键直接选中可见数据。 | 2027-01-02 局部复核<br>仅核对源码。按数据顺序查找，需先确认时间排序与轴方向。未验证读屏播报或触摸操作。 |
| [D21](../../catalog/sources/dashboard.json) | [Recharts · 折线图缩放后的键盘测试](<https://github.com/recharts/recharts/blob/c4491f11774a0d1272df4e6adb5fd3c3fb15d658/test/chart/AccessibilityLayer.spec.tsx#L461-L535>) · [仓库](<https://github.com/recharts/recharts>) · [MIT](<https://github.com/recharts/recharts/blob/c4491f11774a0d1272df4e6adb5fd3c3fb15d658/LICENSE>)<br>折线图 · 方向键 · 数据提示 | 复测时先选中即将移出范围的点，分别检查两个方向的首次落点和后续移动。 | 2027-01-02 局部复核<br>只读测试，未执行。断言允许区间内的任一值，无法单凭测试名称确认具体落点。 |
| [W01](../../catalog/sources/office.json) | [TanStack Table · 分页表格的选择范围](<https://github.com/TanStack/table/blob/1c9b27536fba1a39c809392a47a0554dbcabbf9e/docs/framework/react/guide/row-selection.md#L37-L54>) · [仓库](<https://github.com/TanStack/table>) · [MIT](<https://github.com/TanStack/table/blob/1c9b27536fba1a39c809392a47a0554dbcabbf9e/LICENSE>)<br>Web · 办公 · 审批 · 表格 · 复选框 · 跨页全选 · 批量操作 · 筛选 | 为批量审批区分当前页、手动勾选项和全部筛选结果。翻页后仍显示所选总数。 | 2026-12-27 局部复核<br>全表操作受已加载数据限制。处理全部筛选结果需要服务端支持筛选条件、排除项和权限复核。 |
| [W03](../../catalog/sources/office.json) | [cmdk · 多级命令菜单](<https://github.com/dip/cmdk/blob/dd2250ed608443e8f32bafc5fa2d1d07a3746aa3/README.md#L289-L333>) · [仓库](<https://github.com/dip/cmdk>) · [MIT](<https://github.com/dip/cmdk/blob/dd2250ed608443e8f32bafc5fa2d1d07a3746aa3/LICENSE.md>)<br>Web · 办公 · 搜索 · 命令面板 · 快捷键 · 键盘 · 返回 · 空状态 | 在命令面板里先选操作，再搜对象。输入有内容时退格删字，输入为空时再退回上层。 | 2026-12-27 局部复核<br>示例展示了可自定义的按键逻辑。根层退出、中文输入法、各层搜索词恢复及异步请求需要单独处理。 |
| [W10](../../catalog/sources/office.json) | [WooCommerce · 按可回库数量启用复选框](<https://github.com/woocommerce/woocommerce/blob/d162c360ff0310cccc439d6d4a6f246951e6a2dc/plugins/woocommerce/client/legacy/js/admin/meta-boxes-order.js#L1355-L1423>) · [仓库](<https://github.com/woocommerce/woocommerce>) · [GPL-3.0-or-later](<https://github.com/woocommerce/woocommerce/blob/d162c360ff0310cccc439d6d4a6f246951e6a2dc/plugins/woocommerce/license.txt>)<br>电商 · 售后 · 退款 · 库存 · 复选框 | 办理部分退款时，单列库存变化和不可回库的原因。 | 2026-12-31 局部复核<br>这段逻辑与 11.4.2 一致。只读后台脚本，未验证实际库存变更、退款结果或跨订单保存。 |
| [W11](../../catalog/sources/office.json) | [WooCommerce · 混合商品退款与清空重填](<https://github.com/woocommerce/woocommerce/blob/d162c360ff0310cccc439d6d4a6f246951e6a2dc/plugins/woocommerce/client/legacy/js/admin/test/meta-boxes-order-restock.test.js#L109-L249>) · [仓库](<https://github.com/woocommerce/woocommerce>) · [GPL-3.0-or-later](<https://github.com/woocommerce/woocommerce/blob/d162c360ff0310cccc439d6d4a6f246951e6a2dc/plugins/woocommerce/license.txt>)<br>售后 · 退款 · 库存 · 清空 · 禁用反馈 | 用已扣库存和未扣库存的两行商品一起核对预告件数。 | 2026-12-31 局部复核<br>只读测试断言，未运行上游测试。示例使用模拟订单行，不能证明真实订单数据正确。 |
| [I05](../../catalog/sources/interaction.json) | [W3C APG · 模态窗口](<https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/>)<br>对话框 · 弹窗 · 焦点 · 键盘 | 让焦点留在当前模态窗口，关闭时有明确去向。 | 2026-12-27 局部复核<br>只读模式说明。初始位置应结合内容长度、风险和用户下一步动作。 |
| [W02](../../catalog/sources/office.json) | [Radix Dialog · 模态对话框的焦点归还](<https://github.com/radix-ui/primitives/blob/ec476796b2129e7f0de36c0cebcb8ca45b9c11f7/packages/react/dialog/src/dialog.tsx#L515-L541>) · [仓库](<https://github.com/radix-ui/primitives>) · [MIT](<https://github.com/radix-ui/primitives/blob/ec476796b2129e7f0de36c0cebcb8ca45b9c11f7/LICENSE>)<br>Web · 办公 · 对话框 · 弹窗 · 键盘 · 焦点恢复 · 无障碍 | 从列表进入弹窗时记录触发项。关闭时根据该项是否仍存在，返回原位置或移到下一项。 | 2026-12-27 局部复核<br>仅适用模态分支。原触发项被删除或列表滚动后卸载时，需要应用另选可见的焦点目标。 |
| [W04](../../catalog/sources/office.json) | [Radix Tabs · 手动激活标签页](<https://github.com/radix-ui/primitives/blob/ec476796b2129e7f0de36c0cebcb8ca45b9c11f7/packages/react/tabs/src/tabs.tsx#L186-L208>) · [仓库](<https://github.com/radix-ui/primitives>) · [MIT](<https://github.com/radix-ui/primitives/blob/ec476796b2129e7f0de36c0cebcb8ca45b9c11f7/LICENSE>)<br>Web · 办公 · 报表 · 标签页 · 键盘 · 手动激活 · 按需加载 | 报表切换需要等待数据时，让方向键只移动焦点，按确认键或点击后再切换内容。 | 2026-12-27 局部复核<br>组件默认自动激活。手动模式需要显式配置，加载、失败重试及旧请求处理由应用负责。 |
| [W05](../../catalog/sources/office.json) | [Radix Toast · 操作提示的暂停与恢复](<https://github.com/radix-ui/primitives/blob/ec476796b2129e7f0de36c0cebcb8ca45b9c11f7/packages/react/toast/src/toast.tsx#L257-L290>) · [仓库](<https://github.com/radix-ui/primitives>) · [MIT](<https://github.com/radix-ui/primitives/blob/ec476796b2129e7f0de36c0cebcb8ca45b9c11f7/LICENSE>)<br>Web · 办公 · 通知 · 轻提示 · 撤销 · 焦点 · 悬停 · 倒计时 | 可撤销操作完成后，用短提示提供快捷入口。用户正在阅读或操作提示时保留入口。 | 2026-12-27 局部复核<br>暂停只改变提示的显示时长。服务端能否撤销与撤销时限由业务决定。 |
| [W06](../../catalog/sources/office.json) | [Hello Pangea DnD · 键盘移动与取消](<https://github.com/hello-pangea/dnd/blob/28c47a7a0139a09b1bf0a77a010e7121c39246d4/src/view/use-sensor-marshal/sensors/use-keyboard-sensor.ts#L50-L78>) · [仓库](<https://github.com/hello-pangea/dnd>) · [Apache-2.0](<https://github.com/hello-pangea/dnd/blob/28c47a7a0139a09b1bf0a77a010e7121c39246d4/LICENSE>)<br>列表 · 排序 · 拖动手柄 · 键盘导航 · 方向键 · 取消 | 把浏览列表和调整位置分开，让用户可以放弃本次移动。 | 2026-12-29 局部复核<br>只核对源码与许可。按键处理不负责保存列表顺序，焦点恢复和实际快捷键冲突需在接入页面验证。 |
| [081](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1811) | [coss ui](<https://coss.com/ui>)<br>组件 · 模块 · 兼容 | 克制的产品组件与模块线索。兼容性及许可需核 | 原文 · 待验证 |
| [050](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L999) | [Material Design 3](<https://m3.material.io/>)<br>Android · 组件 · token · 自适应 · 色彩 | 颜色角色、token、组件状态与自适应体系 | 原文 · 历史已核 |
| [051](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1049) | [Vercel Web Interface Guidelines](<https://vercel.com/design/guidelines>)<br>无障碍 · 表单 · 键盘 · 交互 · 性能 | Web 交互、表单、可访问性与性能检查 | 原文 · 历史已核 |
| [052](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1101) | [Impeccable](<https://impeccable.style/>)<br>层级 · 文案 · 评审 · AI | 以产品与系统约束打磨 AI 生成的界面 | 原文 · 历史已核 |
| [053](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1155) | [The Component Gallery](<https://component.gallery/>)<br>组件 · 状态 · 命名 · 无障碍 | 跨系统组件命名、用途和无障碍文档对照 | 原文 · 历史已核 |
| [056](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1289) | [Growth.Design](<https://growth.design/>)<br>流程 · 引导 · 留存 · 信任 | 按用户动机与情境分析引导、留存、信任 | 原文 · 历史已核 |
| [057](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1333) | [Laws of UX](<https://lawsofux.com/>)<br>认知 · 交互 · 任务 | 交互心理与认知分组的解释线索。条款须核 | 原文 · 历史已核 |
| [066](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1545) | [Dark Mode Design](<https://www.darkmodedesign.com/>)<br>深色 · 边界 · 对比度 | 深色页面表面、边界与文字层级 | 原文 · 待验证 |
| [090](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1954) | [Utopia](<https://utopia.fyi/>)<br>响应式 · 字号 · 间距 | 流式字号与间距比例。以内容检验缩放范围 | 原文 · 待验证 |
| [093](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L1996) | [Radix Colors](<https://www.radix-ui.com/colors>)<br>深色 · 色阶 · 状态 · 对比度 | 按用途分层的浅深色阶。组件状态逐项检查 | 原文 · 待验证 |
| [094](https://github.com/Carlosxiaoqing/ui-design-foundation/blob/15c8869721a4b9fabb1abbd61810223bdc640cc7/100%E8%AE%BE%E8%AE%A1%E7%AB%99-%E5%8E%9F%E5%A7%8B%E9%93%BE%E6%8E%A5%E4%B8%8E%E8%83%BD%E5%8A%9B%E7%B4%A2%E5%BC%95-2026-12-06.md?plain=1#L2010) | [tweakcn](<https://tweakcn.com/>)<br>shadcn · 主题 | shadcn 主题调整线索。先看现有技术栈 | 原文 · 待验证 |
