# AI 对话与生成式界面

[首页](../../README.md) · [办公工作台](../dashboard/README.md) · [设计系统](../design-system/README.md)

把输入草稿、当前请求和已生成内容分开处理。等待首字时用户可以中止请求，阅读历史消息时新内容可以继续到达。明确当前操作影响哪一轮回复。

- **消息区**　先确定用户正在跟随最新输出还是回看旧内容。长文本、代码块和延迟图片都可能改变页面高度。
- **输入区**　逐一检查等待、输出、停止、失败与再次发送。明确停止是中止远端请求还是仅停止本地显示。
- **验收**　在上一轮未结束时编辑下一句话，停止并重试，核对草稿、回复归属和滚动位置。

<!-- catalog: 自动生成，编辑对应来源后运行 build -->

## 页面组合

- [上传附件并生成摘要](../../recipes/document-summary.md)
- [回看历史时控制生成](../../recipes/chat-workspace.md)
- [中文输入与命令菜单](../../recipes/chat-compose.md)

## 相关设计案例

- [AI 回复持续生成时保留用户的阅读位置](../../patterns/cards/chat-scroll.md)
- [发送后可以停止生成并继续编辑](../../patterns/cards/chat-stop.md)
- [用回车确认拼音时避免误发消息](../../patterns/cards/chat-ime-enter.md)
- [逐项确认 AI 工具调用，分清已允许和已执行](../../patterns/cards/tool-approval.md)
- [命令面板里，退格先删字再返回上层](../../patterns/cards/command-menu-back.md)
- [上传前分开显示可用文件和拒收原因](../../patterns/cards/file-intake.md)
- [上传中断后只重试失败文件](../../patterns/cards/upload-recovery.md)

## 可查来源

点名称打开原文，点编号查看记录。日期对应本条核对范围。历史状态见[初始资料](../../archive/README.md)。

| 编号 | 来源与标签 | 可以研究的任务 | 边界和证据 |
|---|---|---|---|
| [C01](../../catalog/sources/conversation.json) | [AI Elements · 会话滚动](<https://github.com/vercel/ai-elements/blob/3f8282d135ca36a51120a3400c9ff5e12bc1dc51/packages/elements/src/conversation.tsx#L74-L101>) · [仓库](<https://github.com/vercel/ai-elements>) · [Apache-2.0](<https://github.com/vercel/ai-elements/blob/3f8282d135ca36a51120a3400c9ff5e12bc1dc51/LICENSE>)<br>AI · 对话 · 聊天 · 滚动 · 新消息 · 阅读位置 | 用户回看上文时提供回到底部的入口，到达最新消息后隐藏。 | 2026-12-27 局部复核<br>只读此版源码与许可。上滑中断跟随、流式输出和图片加载的组合需要实测。 |
| [C02](../../catalog/sources/conversation.json) | [AI Elements · 发送与停止](<https://github.com/vercel/ai-elements/blob/3f8282d135ca36a51120a3400c9ff5e12bc1dc51/packages/elements/src/prompt-input.tsx#L1211-L1263>) · [仓库](<https://github.com/vercel/ai-elements>) · [Apache-2.0](<https://github.com/vercel/ai-elements/blob/3f8282d135ca36a51120a3400c9ff5e12bc1dc51/LICENSE>)<br>AI · 输入框 · 发送按钮 · 停止生成 · 流式输出 | 将等待首字、持续输出和可再次发送区分开，明确停止动作的作用对象。 | 2026-12-28 局部复核 · [记录](../../research/reviews/2026-12-28-prompt-input.json)<br>只核对源码与许可。停止按钮的点击处理无法单独保证回车也被拦截。需另测表单提交、真实输入法事件顺序和中止后的草稿。 |
| [C03](../../catalog/sources/conversation.json) | [Pi Roam IME Fix · 拼音上屏时保留草稿](<https://github.com/xingkaixin/pi-roam-plugins/blob/aa079242a010a93fad95b2e970c3564f5c0ecff4/pi-roam-ime-fix/guard.ts#L1-L14>) · [仓库](<https://github.com/xingkaixin/pi-roam-plugins>) · [MIT](<https://github.com/xingkaixin/pi-roam-plugins/blob/aa079242a010a93fad95b2e970c3564f5c0ecff4/LICENSE>)<br>输入法 · 拼音 · 回车 · 误发送 · WebKit | 区分确认输入与发送消息，让输入法完成上屏。 | 2026-12-28 局部复核<br>只读源码、说明与许可。判断依赖特定页面结构和旧键码。作者说明 Mac 客户端已验证，Safari 安装后效果仍待确认。 |
| [C04](../../catalog/sources/conversation.json) | [Pi Roam Guard · 收起审批卡与窄屏查看](<https://github.com/JupiterD/pi-roam-guard/blob/359ca01e27a276e16a0cdc915a330a2ea4e864ef/web.tsx#L1002-L1079>) · [仓库](<https://github.com/JupiterD/pi-roam-guard>) · [MIT](<https://github.com/JupiterD/pi-roam-guard/blob/359ca01e27a276e16a0cdc915a330a2ea4e864ef/LICENSE>)<br>工具审批 · 对话 · 展开 · 收起 · 弹窗 | 保留待审批入口，给长参数留出独立阅读空间。 | 2026-12-31 局部复核<br>该文件与 v0.2.0 一致。只读源码，未实测软键盘遮挡和关闭后的焦点。 |
| [C05](../../catalog/sources/conversation.json) | [Pi Roam Guard · 停止任务后取消审批等待](<https://github.com/JupiterD/pi-roam-guard/blob/359ca01e27a276e16a0cdc915a330a2ea4e864ef/worker.ts#L73-L117>) · [仓库](<https://github.com/JupiterD/pi-roam-guard>) · [MIT](<https://github.com/JupiterD/pi-roam-guard/blob/359ca01e27a276e16a0cdc915a330a2ea4e864ef/LICENSE>)<br>工具审批 · 停止生成 · 并发 · 取消 | 按任务和请求识别迟到的答复，分别说明停止等待和已经执行的操作。 | 2026-12-31 局部复核<br>只读任务逻辑，不能据此推断收件箱会清除旧卡片、已完成的操作会回滚，或其他产品也按整批拦截。 |
| [C06](../../catalog/sources/conversation.json) | [Folio AI Notes · 分别处理每条写入请求](<https://github.com/rafael-fu2025/folio-ai-notes/blob/199fd242cd41d59b33b9f5bb08086a800be078f3/src/components/workspace/chat/AgentToolSteps.tsx#L248-L286>) · [仓库](<https://github.com/rafael-fu2025/folio-ai-notes>) · [Apache-2.0](<https://github.com/rafael-fu2025/folio-ai-notes/blob/199fd242cd41d59b33b9f5bb08086a800be078f3/LICENSE>)<br>工具审批 · 预览 · 异步反馈 · 失败恢复 | 把正在处理的决定和错误提示放回对应的笔记旁。 | 2026-12-31 局部复核<br>只读此提交的前端实现，未见 GitHub 发布版本。并发去重、超时后查结果需另验服务端。 |
| [C07](../../catalog/sources/conversation.json) | [AI Elements · 待审批操作与决定回显](<https://github.com/vercel/ai-elements/blob/3f8282d135ca36a51120a3400c9ff5e12bc1dc51/packages/elements/src/confirmation.tsx#L89-L162>) · [仓库](<https://github.com/vercel/ai-elements>) · [Apache-2.0](<https://github.com/vercel/ai-elements/blob/3f8282d135ca36a51120a3400c9ff5e12bc1dc51/LICENSE>)<br>工具调用 · 确认操作 · 状态标签 | 分开显示用户决定与工具执行结果。 | 2026-12-31 局部复核<br>该文件与 ai-elements@1.9.1 一致。只核对组件显示条件，执行成败和提示文案由应用提供。 |
| [X03](../../catalog/sources/x.json) | [歸藏 · AI 对话组件选型](<https://x.com/op7418/status/2018877411904077913>)<br>X · AI · 对话 · 输入框 · 消息 · AI-Elements | 先按输入、消息、会话定位组件，再查对应状态的处理方法。 | 2026-12-27 局部复核<br>仅核对原帖可见文字。交互细节见同条设计案例的实现或指南。 |
| [X05](../../catalog/sources/x.json) | [XingKaiXin · Pi Roam 回车误发](<https://x.com/xingkaixin/status/2135223580866801905>)<br>X · 输入法 · 拼音 · 回车 · 误发送 | 把中文拼音回车上屏列入消息输入框的回归检查。 | 2026-12-28 局部复核<br>原帖描述了问题和修复目标，未展示各浏览器修复后的测试结果。 |
| [D06](../../catalog/sources/web.json) | [React Dropzone · 拖放、点选与拒收](<https://github.com/react-dropzone/react-dropzone/blob/d1d4a6e9df6705475fd60af5dee8a8d0db7addf3/README.md#L40-L120>) · [仓库](<https://github.com/react-dropzone/react-dropzone>) · [MIT](<https://github.com/react-dropzone/react-dropzone/blob/d1d4a6e9df6705475fd60af5dee8a8d0db7addf3/LICENSE>)<br>附件 · 拖放 · 文件选择 | 同时提供拖入和点选，分开显示不合格文件。 | 2026-12-30 局部复核<br>仅核对文档。服务器复核、网络进度和重试均需另外实现。 |
| [D07](../../catalog/sources/web.json) | [Uppy · 按文件 ID 重试传输](<https://github.com/transloadit/uppy/blob/d3f3026e5c3924962b5bb64410e06d648fd5775a/packages/@uppy/core/src/Uppy.ts#L1631-L1658>) · [仓库](<https://github.com/transloadit/uppy>) · [MIT](<https://github.com/transloadit/uppy/blob/d3f3026e5c3924962b5bb64410e06d648fd5775a/LICENSE>)<br>上传 · 重试 · 文件进度 | 独立标明每个文件的传输状态，按 ID 重试。 | 2026-12-30 局部复核<br>仅核对核心源码。去重、取消后的迟到回调与服务端最终状态需在目标产品验证。 |
| [D10](../../catalog/sources/web.json) | [cmdk · 组合输入期间跳过快捷操作](<https://github.com/dip/cmdk/blob/dd2250ed608443e8f32bafc5fa2d1d07a3746aa3/cmdk/src/index.tsx#L580-L638>) · [仓库](<https://github.com/dip/cmdk>) · [MIT](<https://github.com/dip/cmdk/blob/dd2250ed608443e8f32bafc5fa2d1d07a3746aa3/LICENSE.md>)<br>命令面板 · 回车 · 输入法 | 中文候选确认与执行命令分开。 | 2026-12-30 局部复核<br>源码不能保证外部全局快捷键同样防护。仍需真实输入法测试。 |
