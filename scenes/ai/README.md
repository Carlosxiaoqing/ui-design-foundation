# AI 对话与生成式界面

[首页](../../README.md) · [办公工作台](../dashboard/README.md) · [设计系统](../design-system/README.md)

把输入草稿、当前请求和已生成内容分开处理。等待首字时用户可以中止请求，阅读历史消息时新内容可以继续到达。明确当前操作影响哪一轮回复。

- **消息区**　先确定用户正在跟随最新输出还是回看旧内容。长文本、代码块和延迟图片都可能改变页面高度。
- **输入区**　逐一检查等待、输出、停止、失败与再次发送。明确停止是中止远端请求还是仅停止本地显示。
- **验收**　在上一轮未结束时编辑下一句话，停止并重试，核对草稿、回复归属和滚动位置。

<!-- catalog: 自动生成，编辑对应来源后运行 build -->

## 相关设计案例

- [AI 回复持续生成时保留用户的阅读位置](../../patterns/cards/chat-scroll.md)
- [发送后可以停止生成并继续编辑](../../patterns/cards/chat-stop.md)

## 可查来源

点名称打开原文，点编号查看记录。日期对应本条核对范围。历史状态见[初始资料](../../archive/README.md)。

| 编号 | 来源与标签 | 可以研究的任务 | 边界和证据 |
|---|---|---|---|
| [C01](../../catalog/sources/conversation.json) | [AI Elements · 会话滚动](<https://github.com/vercel/ai-elements/blob/3f8282d135ca36a51120a3400c9ff5e12bc1dc51/packages/elements/src/conversation.tsx#L74-L101>) · [仓库](<https://github.com/vercel/ai-elements>) · [Apache-2.0](<https://github.com/vercel/ai-elements/blob/3f8282d135ca36a51120a3400c9ff5e12bc1dc51/LICENSE>)<br>AI · 对话 · 聊天 · 滚动 · 新消息 · 阅读位置 | 用户回看上文时提供回到底部的入口，到达最新消息后隐藏。 | 2026-12-27 局部复核<br>只读此版源码与许可。上滑中断跟随、流式输出和图片加载的组合需要实测。 |
| [C02](../../catalog/sources/conversation.json) | [AI Elements · 发送与停止](<https://github.com/vercel/ai-elements/blob/3f8282d135ca36a51120a3400c9ff5e12bc1dc51/packages/elements/src/prompt-input.tsx#L1211-L1263>) · [仓库](<https://github.com/vercel/ai-elements>) · [Apache-2.0](<https://github.com/vercel/ai-elements/blob/3f8282d135ca36a51120a3400c9ff5e12bc1dc51/LICENSE>)<br>AI · 输入框 · 发送按钮 · 停止生成 · 流式输出 | 将等待首字、持续输出和可再次发送区分开，明确停止动作的作用对象。 | 2026-12-27 局部复核<br>只读此版源码与许可。中止请求、保留已生成文字和恢复输入由应用实现。 |
| [X03](../../catalog/sources/x.json) | [歸藏 · AI 对话组件选型](<https://x.com/op7418/status/2018877411904077913>)<br>X · AI · 对话 · 输入框 · 消息 · AI-Elements | 先按输入、消息、会话定位组件，再查对应状态的处理方法。 | 2026-12-27 局部复核<br>仅核对原帖可见文字。交互细节见同条设计案例的实现或指南。 |
