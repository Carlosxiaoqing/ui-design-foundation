# 离线交互实验室

下载完整仓库后用浏览器打开 [index.html](index.html)，保留同目录的 CSS 和 JS。GitHub 文件页只显示源码。直接打开 HTML 即可，无需安装依赖。示例为原创交互示意，未加载上游组件。不会上传文件或发起真实业务请求，外观偏好使用浏览器本地存储，受限时仅本次有效。

| 演示 | 可以试什么 | 案例 |
|---|---|---|
| [附件与生成](index.html#upload) | 载入异常样本，移除超限项，重试失败项，再生成并停止。实际选文件只检查扩展名和大小 | [传输恢复](../patterns/cards/upload-recovery.md) |
| [提交按钮](index.html#submit) | 成功、明确失败、超时查单、连点与回车 | [阻止重复提交](../patterns/cards/submit-once.md) |
| [图表读数](index.html#chart) | 移动、点选锁定与再次点击解锁，方向键、零值、缺失和表格 | [折线图](../patterns/cards/chart-probe.md) |
| [命令面板](index.html#command) | 搜索、方向键、进入工作区、退格、Esc | [命令返回](../patterns/cards/command-menu-back.md) |
| [外观偏好](index.html#theme) | 三态、局部深色、保存后刷新 | [外观](../patterns/cards/theme-choice.md) |
| [登录与注册](index.html#auth) | 快速切换后检查提交字段。只使用示例信息 | [表单切换](../patterns/cards/auth-switch.md) |
| [下拉导航](index.html#nav) | 悬停、点按、键盘进入、退出和焦点 | [导航](../patterns/cards/nav-disclosure.md) |
| [工具栏反馈](index.html#dock) | 对照内部图形放大、选中与固定命中区 | [工具栏](../patterns/cards/dock-focus.md) |
| [图片预览](index.html#gallery) | 打开、关闭和焦点恢复，使用本地 CSS 图形 | [图库](../patterns/cards/gallery-return.md) |
| [滑块与数值](index.html#range) | 键入、越界、方向键和保存 | [滑块](../patterns/cards/range-input.md) |
| [技能按键](index.html#skill) | 按住预览、拖出取消、移回施放与冷却 | [技能](../patterns/cards/game-skill-release.md) |
| [预约查单](index.html#booking) | 选择时段，模拟丢失响应后按原编号核对 | [预约](../patterns/cards/booking-submit.md) |

右上角可减少动效。系统已启用该偏好时，开关保持开启。重置会重载整个实验室，在外观示例中重置还会清除本示例的主题偏好。示例只覆盖表中列出的状态，仍需在目标产品验证真实网络、输入法、设备和辅助技术。
