# 微信小程序

[首页](../../README.md) · [平台索引](../../patterns/platforms.md) · [移动 App 与 H5](../mobile/README.md)

按一次触摸会触发什么来检查页面。表单提交、上传进度和交易结果分别记录状态，用户切换页面后仍能确认上一步是否完成。

| 任务 | 优先参考 | 真机验证 |
|---|---|---|
| 提交预约 | A01 | 弱网下连点两次，检查触摸事件与提交请求各发生几次 |
| 修改数量 | A02 | 在上下限反复加减，切换到键盘输入并清空 |
| 上传凭证 | A05 | 切后台后恢复，检查失败项是否可单独重试 |

<!-- catalog: 自动生成，编辑对应来源后运行 build -->

## 页面组合

- [微信小程序预约与查单](../../recipes/booking-flow.md)
- [小程序售后按订单可退数量补交凭证](../../recipes/claim-flow.md)

## 相关设计案例

- [预约提交时防止重复操作](../../patterns/cards/booking-submit.md)
- [购物车数量触及库存上限](../../patterns/cards/cart-quantity.md)
- [上传多张凭证时只重试失败项](../../patterns/cards/attachment-retry.md)
- [预约天数超限时，提示调整后的结束日](../../patterns/cards/booking-date-range.md)

## 可查来源

点名称打开原文，点编号查看记录。日期对应本条核对范围。历史状态见[初始资料](../../archive/README.md)。

| 编号 | 来源与标签 | 可以研究的任务 | 边界和证据 |
|---|---|---|---|
| [A01](../../catalog/sources/app.json) | [Vant Weapp · 提交按钮](<https://github.com/youzan/vant-weapp/blob/5856ed6b1bc4fc8e9cdac73e61ebbf0df0be134f/packages/button/README.md#L133-L166>) · [仓库](<https://github.com/youzan/vant-weapp>) · [MIT](<https://github.com/youzan/vant-weapp/blob/5856ed6b1bc4fc8e9cdac73e61ebbf0df0be134f/LICENSE>)<br>微信小程序 · 表单 · 预约 · 提交按钮 · 加载 · 防重复提交 · 重试 | 在请求发出后显示操作进度，避免一次预约触发多次提交。 | 2026-12-27 局部复核<br>只核对文档与许可。组件的点击限制只作用于对应事件，服务端仍需处理重复请求。 |
| [A02](../../catalog/sources/app.json) | [TDesign MiniProgram · 数量步进器](<https://github.com/Tencent/tdesign-miniprogram/blob/61158f0965cbc0568db78adfdddd7b8bdec8307f/packages/components/stepper/stepper.ts#L41-L160>) · [仓库](<https://github.com/Tencent/tdesign-miniprogram>) · [MIT](<https://github.com/Tencent/tdesign-miniprogram/blob/61158f0965cbc0568db78adfdddd7b8bdec8307f/LICENSE>)<br>微信小程序 · 电商 · 购物车 · 步进器 · 库存 · 边界反馈 · 失焦校验 | 点加减按钮时立即限制数量，手动输入时等用户离开输入框再校验。 | 2027-01-01 局部复核 · [记录](../../research/reviews/2027-01-01-stepper.json)<br>仅核对源码。清空后恢复上次数量需另行处理。单独禁用加号或减号的模板条件未出现在 isDisabled 中，业务层仍需校验。 |
| [A05](../../catalog/sources/app.json) | [Vant Weapp · 多文件上传](<https://github.com/youzan/vant-weapp/blob/5856ed6b1bc4fc8e9cdac73e61ebbf0df0be134f/packages/uploader/README.md#L109-L138>) · [仓库](<https://github.com/youzan/vant-weapp>) · [MIT](<https://github.com/youzan/vant-weapp/blob/5856ed6b1bc4fc8e9cdac73e61ebbf0df0be134f/LICENSE>)<br>微信小程序 · 上传 · 附件 · 缩略图 · 进度 · 失败重试 · 售后 | 给每个附件独立显示上传状态，让用户只处理失败项。 | 2026-12-27 局部复核<br>只核对文档与许可。实际传输、单项重试和服务端去重由接入方实现。 |
| [A06](../../catalog/sources/app.json) | [Vant Weapp · 日历区间超限](<https://github.com/youzan/vant-weapp/blob/5856ed6b1bc4fc8e9cdac73e61ebbf0df0be134f/packages/calendar/index.ts#L370-L430>) · [仓库](<https://github.com/youzan/vant-weapp>) · [MIT](<https://github.com/youzan/vant-weapp/blob/5856ed6b1bc4fc8e9cdac73e61ebbf0df0be134f/LICENSE>)<br>微信小程序 · 日历 · 预约 · 日期区间 · 边界反馈 · 确认 | 区分日历中暂选的日期和业务表单已确认的日期。 | 2026-12-29 局部复核<br>只核对源码与许可。隐藏确认按钮时，超限分支仍发出原区间的 select，随后直接返回。取消后还原旧值需由表单处理。 |
| [A09](../../catalog/sources/app.json) | [TDesign MiniProgram · 加减按钮的读屏标签](<https://github.com/Tencent/tdesign-miniprogram/blob/ff4319342777c9fb6b07850341af922f8b831bd1/packages/components/stepper/stepper.wxml#L7-L38>) · [仓库](<https://github.com/Tencent/tdesign-miniprogram>) · [MIT](<https://github.com/Tencent/tdesign-miniprogram/blob/ff4319342777c9fb6b07850341af922f8b831bd1/LICENSE>)<br>微信小程序 · 购物车 · 步进器 · 加减按钮 · 读屏 · 无障碍 | 让读屏用户知道每次加减几件、哪个方向已到上限或下限。 | 2027-01-01 局部复核<br>静态核对模板。标签未包含商品名，禁用标记本身不能阻止点击。商品行的上下文和微信真机播报需另验。 |
