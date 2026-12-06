# 百站能力总结与 UI 选型指南

整理日期：2026-12-06。依据：[用户提供的原始索引](./100设计站-原始链接与能力索引-2026-12-06.md)。名单出处按原文记载为 [Eian 的百站原帖](https://x.com/EianLu/status/2121219503988113557)，本轮未独立核验原帖。

**本总结是对已有文档的归纳与项目适配推理，没有逐站重新浏览。下文的研究方向是候选路由，不是对站点当前功能、价格、许可或具体案例的保证。** 原始编号保持 001–100，便于查回完整条目。

## 1. 阅读后的主要结论

这 100 站承担不同职责：有的帮助确定用户流程，有的提供平台和组件规范，有的研究页面构图，有的用于实现动效，还有大量站点面向影片、3D 与品牌。它们适合组成一条设计研究链，但不应在每个项目中平均使用。

一套可落地方案通常需要四层：**任务与流程 → 页面与组件 → 视觉系统 → 实现与验收**。先选出最需要解决的一层，再补齐其余层。后台效率问题不能靠电影配色解决，营销叙事问题也不能只靠组件库解决。

选择参考时要分清两个对象：①参考站本身的导航、筛选和展示方式；②它收录的真实产品、案例或源码。比如某图库公开首页的定价卡不能证明其主库中某个产品的表单结构；组件目录也不是可以直接安装的组件包。

“最适合”取决于人群、任务、平台、数据密度和工期。当前项目已有完整设计系统时，先保持系统一致；任何新增视觉表达都要说明解决了什么问题。

## 2. 按项目需求找参考

以下组合均为基于原文的研究路线，本轮未核验。编号见后文百站表；实际推荐前查回原文完整条目。

| 项目或问题 | 优先候选 | 研究重点 | 控制条件 |
| --- | --- | --- | --- |
| B 端后台、运营工具、SaaS 工作台 | 046 / 047 → 053 → 051 → 093 | 真实任务、表格/表单、组件语义、筛选状态、语义色 | 046/047 主库有历史访问限制；优先效率和密度 |
| 消费级手机应用 | 043 / 044 → 按平台选 049 或 050 → 054 | 单屏与完整流程、平台导航、操作反馈 | 不混搭平台规范；054 的历史笔记没有观看视频 |
| 工具首页、产品官网、商业落地页 | 061 / 062 / 064 → 060 → 092 | 价值主张、内容顺序、CTA、移动版与颜色角色 | 营销页面与实际产品工作区分开设计 |
| 注册、引导、付费、邀请、留存 | 044 / 043 → 056 → 051 | 步骤、信息负担、错误恢复和信任 | 案例观点不是因果证明，不采用欺骗性模式 |
| 组件选择与设计系统 | 053 → 049 或 050 → 081 / 094 | 命名、用途、状态、token 与现有技术栈 | 081/094 是待核验候选，不因它们重写已有架构 |
| 中文内容站、知识库、阅读工具 | 060 / 065 → 089 / 090 → 087 | 阅读宽度、字号节奏、正文层级、中文覆盖 | 英文字体案例需验证汉字、标点及数字混排 |
| 深色专业工具 | 066 → 093 → 051 | 背景/表面/边界层次、文字与状态对比 | 深色并非必然更专业，需验证长期阅读 |
| 轻量活动页、个人主页 | 064 / 065 / 078 → 085 / 090 | 单页叙事、少量导航、响应式排版 | 避免为了填版面虚构产品功能 |
| 创意品牌、实验性网站 | 002 / 004 / 067 → 069 / 071 | 艺术方向与关键交互的实现 | 设置性能、键盘操作和减少动态效果的替代路径 |
| 产品 3D 展示或交互展览 | 072 → 034 → 029 / 074 | 模型、灯光、材质与渲染成本 | 只在 3D 能解释产品时使用，提供静态降级 |
| 游戏或具有复杂资源/成长体系的工具 | 053、平台规范、自有任务拆解 | 分组、状态、背包/成长等任务结构 | 058 原文记录 AI 用途限制，默认排除其机器读取 |
| 插画、品牌气质、情绪板 | 024 / 099 / 096 / 098 | 内容风格、色调和视觉叙事 | 用作次级表达参考，不替代核心任务研究 |

## 3. 原文 13 站详细笔记能提供什么

这些条目的历史笔记比摘要更详细，适合优先回读；这不代表本轮已核验。

| 编号 | 可转化的知识 | 适合形成的交付 | 原文记录的边界 |
| --- | --- | --- | --- |
| 029 | 把形体、材质、灯光分开研究 | 3D 视觉实现清单 | 仅抽查部分文章，未逐篇看新稿与视频 |
| 034 | 资产类型、环境光与 PBR 表面参数的选择方法 | 原创场景的资产/灯光计划 | 未下载或渲染；具体资源许可需核对，站点其他内容不等同资产 |
| 049 | 平台惯例、导航、输入、组件用途与任务层级 | 苹果平台页面与交互规范 | 不能照搬到所有 Web/Android；原文平台新特性等细节须再核 |
| 050 | token、颜色角色、交互状态与自适应布局 | 项目设计系统草案 | 历史笔记包含时效性功能/版本描述，需核验 |
| 051 | 键盘、表单、状态反馈、布局稳定和性能 | Web 验收清单 | 品牌文案偏好不能当成通用规则 |
| 052 | 以用户和设计系统审查 AI 默认排版、层级、文案与装饰 | 方案自查与打磨列表 | 未安装工具；不把审美建议变成无条件禁令 |
| 053 | 同一组件的名称、用途与不同系统的分工 | 组件决策表、别名与采用理由 | 仅抽查 Toggle/Alert；目录不等于组件实现库 |
| 054 | 按手势、模式、效果和元素拆解微交互 | 动效触发、对象、反馈与降级说明 | 未看视频，仅读目录与一条文字分解；文字分解可能有误 |
| 056 | 以场景和动机分析引导、触发、留存与信任 | 用户路径及流程设计理由 | 仅通读一篇 Duolingo 文字案例，其他目录未全文研读 |
| 057 | 用任务复杂度、目标可达性与认知分组解释取舍 | 有依据的交互假设 | 不机械使用“7±2”；许可和可引用范围需核对 |
| 058 | 原文介绍了按功能、平台、状态交叉分类的方式 | 仅作为人工研究线索 | 原文记录 AI 相关用途限制；默认不作机器读取或输入源 |
| 072 | 用示例 ID 定位灯光、材质、后期技术 | 3D 技术验证计划 | 未运行画布；不能描述成片效果，示例资产另核许可 |
| 074 | 从算法绘图到噪声、表面与光照的学习路径 | 着色器学习与试验计划 | 仅看目录等，未逐章运行；正文和代码权限不可推断 |

## 4. 把推荐转换为方案：三个示例

### 示例 A：给运营人员每天使用的订单后台

假设桌面为主、频繁筛选和批量处理、工期两周。主推紧凑清晰的工作台：左侧按任务导航，上方展示待处理数量，主区域是可保存筛选和批量操作的订单表，详情按任务复杂度选择侧栏或独立页。失败要保留输入，重要状态变化要有可追踪反馈。

候选组合：046 研究真实 SaaS 任务（无主库权限时仅作研究入口），053 决定筛选器/菜单/提示的职责，051 形成交互验收表，093 设计状态颜色角色（待核验）。原创页面结构来自需求推理，不是声称在这些站点看到了同一套订单后台。不优先选 075 或 076，因为漫游和重型动效会增加高频处理的成本。

### 示例 B：面向新手的手机习惯记录工具

假设每天一次短任务，核心目标是快速完成记录。主推单一突出操作、清楚的当天状态、低负担引导、可以撤销的记录和不过度施压的反馈。按实际平台选择 049 或 050；044 作为流程研究入口；056 帮助检验提醒与用户动机；054 只在实际观看后再确定完成反馈的运动细节。不能用心理学术语替代用户访谈，也不能从原文生成不存在的动效参数。

### 示例 C：独立开发工具的产品官网

假设目的为让访客理解价值并试用，手机和桌面都重要。主推首屏明确对象与结果，紧接真实工作流演示、功能证据、适用场景和清楚的试用入口。061 或 064 研究整页叙事，062 研究区块，090 建立响应式字号/间距，092 检查颜色在真实内容中的角色，051 做发布检查。首轮可从上述候选中选 3–5 个，按内容量删减；不因为 002 的获奖案例炫目就默认增加 WebGL。

## 5. 需要修正或核对的来源问题

- **026 Ordinary Folk**：原文摘要实际是“三维社区学习”的泛论，与站名没有明确对应，疑似段落错位。保留原文，能力表只按“工作室官网”记录，不补写未经证实的风格。
- **历史状态不是本轮状态**：13/82/5 是原文快照；付费不可访问不表示今天没有公开内容，已核也不表示今天规则相同。
- **旧环境文件没有随附**：原文引用的 coverage、独立条目和抓取缓存不能当作本仓库已拥有的额外证据。
- **时效与可靠性**：价格、计数、人员任职、站点改名、平台新特性和 API 都需按实际用途核验；不把原文独特或可疑的平台描述写入项目硬性规范。
- **许可表述不可直接照用**：免费、开源、CC0、CC BY-NC-ND 等需对应到实际文件。尤其不能从“可以意译原则”推断所有改编或商业使用都获准。

## 6. 百站能力速查

表中的状态均来自原文：**历史已核**表示原文标“已核/已掌握”，仍受上文阅读范围限制；**待验证**表示主要有摘要；**历史受限**表示原文当时无法访问主库。研究用途列是本次归纳的项目适配方向。本表未增加任何新站点。


### 大赛与奖项

| 编号 | 站点 | 适合研究什么 / 适配提醒 | 来源状态 |
| --- | --- | --- | --- |
| 001 | [Pwnisher 3D 渲染挑战赛](https://www.youtube.com/@pwnisher) | 统一约束下的 3D 构图与灯光比较；偏视觉扩展 | 待验证 |
| 002 | [Awwwards](https://www.awwwards.com/) | 获奖网页的内容编排与创意表达；关注可用性取舍 | 待验证 |
| 003 | [CSS Design Awards](https://www.cssdesignawards.com/) | 网页 UI、UX 与创新方向对照；候选需实看 | 待验证 |
| 004 | [The FWA](https://thefwa.com/) | 实验交互、声音与 WebGL 方向；评估实现成本 | 待验证 |
| 005 | [The Motion Awards](https://motionawards.com/) | 品牌动效、片头与动态表达；偏宣传视觉 | 待验证 |
| 006 | [Apple Design Awards](https://developer.apple.com/design/awards/) | 苹果平台获奖产品；研究平台特性与体验理由 | 待验证 |
| 007 | [D&AD](https://www.dandad.org/) | 品牌、广告与平面创意；适合作为艺术方向线索 | 待验证 |
| 008 | [The One Show & ADC](https://www.oneclub.org/) | 广告创意与视觉工艺；辅助品牌表达 | 待验证 |
| 009 | [Runway AI Film Festival](https://aif.runwayml.com/) | AI 影像与新媒体叙事；非通用 UI 依据 | 待验证 |
| 010 | [Tokyo TDC](https://tokyotypedirectorsclub.org/) | 实验字体与视觉排版；需验证屏幕可读性 | 待验证 |
| 011 | [Annecy 安纳西国际动画节](https://www.annecyfestival.com/) | 动画美术和叙事节奏；用于插画及内容表达 | 待验证 |
| 012 | [Ciclope Festival](https://www.ciclopefestival.com/) | 按导演、摄影、剪辑等工种研究表达；非组件参考 | 待验证 |

### 动态设计与视频

| 编号 | 站点 | 适合研究什么 / 适配提醒 | 来源状态 |
| --- | --- | --- | --- |
| 013 | [Motionographer](https://motionographer.com/) | 动态作品与幕后思路；适合品牌运动语言 | 待验证 |
| 014 | [STASH](https://www.stashmedia.tv/) | 商业动态片库及幕后；有历史付费标记 | 待验证 |
| 015 | [Art of the Title](https://www.artofthetitle.com/) | 片头设计与创作过程；可借叙事分拍 | 待验证 |
| 016 | [Vimeo Staff Picks](https://vimeo.com/channels/staffpicks) | 精选短片的镜头和节奏；偏内容表达 | 待验证 |
| 017 | [Behance 动态设计专区](https://www.behance.net/galleries/motion) | 情绪板、风格帧、分镜到成片的组织方法 | 待验证 |
| 018 | [Short of the Week](https://www.shortoftheweek.com/) | 独立短片叙事；辅助解释复杂内容 | 待验证 |
| 019 | [Directors Notes](https://directorsnotes.com/) | 导演访谈与制作约束；偏影像生产参考 | 待验证 |
| 020 | [Sakugabooru](https://www.sakugabooru.com/) | 动作片段与节奏；只在角色动画需求时研究 | 待验证 |
| 021 | [Promonews](https://www.promonews.tv/) | MV/广告的视觉风格与转场；不直接套用到操作 UI | 待验证 |
| 022 | [BUCK](https://buck.co/) | 工作室作品集；候选品牌与动态表达研究 | 待验证 |
| 023 | [ManvsMachine](https://mvsm.com/) | 工作室作品集；候选三维动态视觉研究 | 待验证 |
| 024 | [Oddfellows](https://oddfellows.tv/) | 原文称插画与 2D 角色动画方向；需实看 | 待验证 |
| 025 | [Golden Wolf](https://www.goldenwolf.tv/) | 原文称高饱和街头卡通方向；需实看 | 待验证 |
| 026 | [Ordinary Folk](https://www.ordinaryfolk.co/) | 工作室官网；原文摘要疑似错位，能力待补核 | 待验证 |

### 3D 与渲染

| 编号 | 站点 | 适合研究什么 / 适配提醒 | 来源状态 |
| --- | --- | --- | --- |
| 027 | [ArtStation](https://www.artstation.com/) | CG、概念与游戏美术；适合视觉资产方向 | 待验证 |
| 028 | [The Rookies](https://www.therookies.co/) | 新人作品与制作水平对照；偏美术研究 | 待验证 |
| 029 | [80 Level](https://80.lv/) | 材质、建模和灯光拆解；见详细范围表 | 历史已核 |
| 030 | [Sketchfab](https://sketchfab.com/) | 三维模型查看与结构研究；模型许可逐项核对 | 待验证 |
| 031 | [befores & afters](https://beforesandafters.com/) | 视效前后对照与幕后；偏效果解释 | 待验证 |
| 032 | [fxguide](https://www.fxguide.com/) | 视效技术与生产管线；面向专业实现 | 待验证 |
| 033 | [Blender Studio](https://studio.blender.org/) | Blender 制作与工程学习；有历史付费标记 | 待验证 |
| 034 | [Poly Haven](https://polyhaven.com/) | HDRI、纹理、模型资源；资产与站点内容分开核许可 | 历史已核 |
| 035 | [Beeple Everydays](https://beeple-crap.com/everydays) | 持续创作与数字艺术方向；非通用组件库 | 待验证 |

### 电影画面与镜头参考

| 编号 | 站点 | 适合研究什么 / 适配提醒 | 来源状态 |
| --- | --- | --- | --- |
| 036 | [ShotDeck](https://shotdeck.com/) | 按场景条件查影视画面；有历史付费标记 | 待验证 |
| 037 | [FILMGRAB](https://film-grab.com/) | 单片关键帧的色彩、光线和构图研究 | 待验证 |
| 038 | [StillsLab](https://stillslab.com/) | 影视画面条件检索；用于视觉情绪板 | 待验证 |
| 039 | [Flim](https://flim.ai/) | 语义检索影视画面；不替代产品流程依据 | 待验证 |
| 040 | [EyeCannndy](https://eyecannndy.com/) | 镜头与剪辑手法词汇；用于宣传或动效沟通 | 待验证 |
| 041 | [StudioBinder 镜头语言指南](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots/) | 景别、机位和运镜概念；非页面组件规范 | 待验证 |
| 042 | [American Cinematographer](https://theasc.com/) | 摄影与灯光决策访谈；适合影像视觉研究 | 待验证 |

### UI 设计

| 编号 | 站点 | 适合研究什么 / 适配提醒 | 来源状态 |
| --- | --- | --- | --- |
| 043 | [Mobbin](https://mobbin.com/) | 真实产品单屏与流程研究入口；不能虚构主库案例 | 历史受限 |
| 044 | [Page Flows](https://pageflows.com/) | 端到端用户流程研究入口；需要实际观看录屏 | 历史受限 |
| 045 | [Refero](https://refero.design/) | 页面/组件分类与 DESIGN.md 线索；主库及子站分别核验 | 历史受限 |
| 046 | [Nicelydone](https://nicelydone.club/) | SaaS 工作台、设置和团队任务研究入口 | 历史受限 |
| 047 | [SaaSFrame](https://www.saasframe.io/) | SaaS 营销页与产品内模式；两类场景分别选择 | 历史受限 |
| 048 | [Figma Community](https://www.figma.com/community) | 设计套件、模板与源文件；需打开文件核结构与许可 | 待验证 |
| 049 | [Apple 人机界面指南（HIG）](https://developer.apple.com/design/human-interface-guidelines/) | 苹果平台惯例、导航与组件用途；按实际平台核验 | 历史已核 |
| 050 | [Material Design 3](https://m3.material.io/) | 颜色角色、token、组件状态与自适应体系 | 历史已核 |
| 051 | [Vercel Web Interface Guidelines](https://vercel.com/design/guidelines) | Web 交互、表单、可访问性与性能检查 | 历史已核 |
| 052 | [Impeccable](https://impeccable.style/) | 以产品与系统约束打磨 AI 生成的界面 | 历史已核 |
| 053 | [The Component Gallery](https://component.gallery/) | 跨系统组件命名、用途和无障碍文档对照 | 历史已核 |
| 054 | [60fps](https://60fps.design/) | 按手势、模式、效果和元素研究微交互；视频另看 | 历史已核 |
| 055 | [Spotted in Prod](https://www.spottedinprod.com/) | iOS 真实交互片段候选；原文未实际播放 | 待验证 |
| 056 | [Growth.Design](https://growth.design/) | 按用户动机与情境分析引导、留存、信任 | 历史已核 |
| 057 | [Laws of UX](https://lawsofux.com/) | 交互心理与认知分组的解释线索；条款须核 | 历史已核 |
| 058 | [Game UI Database](https://www.gameuidatabase.com/) | 游戏功能与状态分类的人工线索；默认排除 AI 内容读取 | 历史已核 |

### 网页灵感

| 编号 | 站点 | 适合研究什么 / 适配提醒 | 来源状态 |
| --- | --- | --- | --- |
| 059 | [Recent（原 Godly）](https://recent.design/) | 网页与视觉趋势线索；原文改名记录需再核 | 待验证 |
| 060 | [Siteinspire](https://www.siteinspire.com/) | 按风格、类型和行业交叉研究网页编排 | 待验证 |
| 061 | [Land-book](https://land-book.com/) | 落地页、定价与常规商业网站结构 | 待验证 |
| 062 | [Landingfolio](https://www.landingfolio.com/) | 落地页区块研究与实现资源线索；部分付费 | 待验证 |
| 063 | [awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | 以 Markdown 表达设计规则；参考需改写为自有系统 | 待验证 |
| 064 | [One Page Love](https://onepagelove.com/) | 单页产品、活动与个人主页的内容节奏 | 待验证 |
| 065 | [Minimal Gallery](https://minimal.gallery/) | 留白、文字和极简页面层级；防止内容不足 | 待验证 |
| 066 | [Dark Mode Design](https://www.darkmodedesign.com/) | 深色页面表面、边界与文字层级 | 待验证 |
| 067 | [Hoverstat.es](https://www.hoverstat.es/) | 实验网站与非常规表达；评估导航可发现性 | 待验证 |
| 068 | [Web Design Museum](https://www.webdesignmuseum.org/) | 历史网页与复古方向；避免复用过时操作模式 | 待验证 |

### 前端与交互

| 编号 | 站点 | 适合研究什么 / 适配提醒 | 来源状态 |
| --- | --- | --- | --- |
| 069 | [Codrops](https://tympanus.net/codrops/) | 创意前端教程、演示和源码线索 | 待验证 |
| 070 | [CodePen Spark](https://codepen.io/spark) | 可编辑 HTML/CSS/JS 小型实验；逐例核许可 | 待验证 |
| 071 | [GSAP 官方 Demo 库](https://demos.gsap.com/) | 滚动、文字与交互动画实现线索；许可版本再核 | 待验证 |
| 072 | [Three.js 官方示例](https://threejs.org/examples/) | 灯光、材质、后期与 Web 3D 技术示例；需运行 | 历史已核 |
| 073 | [Shadertoy](https://www.shadertoy.com/) | 着色器效果及图形原理；逐例核性能与许可 | 待验证 |
| 074 | [The Book of Shaders](https://thebookofshaders.com/) | 着色器学习路径；未读章节不可假称掌握 | 历史已核 |
| 075 | [Bruno Simon](https://bruno-simon.com/) | 游戏化三维作品集；适合展览型体验线索 | 待验证 |
| 076 | [Lusion](https://lusion.co/) | 创意 WebGL 工作室；设性能与降级要求 | 待验证 |
| 077 | [Active Theory](https://activetheory.net/) | 互动体验与技术营销；适合特殊品牌项目 | 待验证 |
| 078 | [Framer Gallery](https://www.framer.com/gallery/) | Framer 网站与响应式表达的候选研究 | 待验证 |
| 079 | [Motion 官方示例](https://motion.dev/examples) | 界面动效实现示例；部分源码历史标为付费 | 待验证 |
| 080 | [React Bits](https://reactbits.dev/) | React 视觉动画组件线索；只选有任务价值的效果 | 待验证 |
| 081 | [coss ui](https://coss.com/ui) | 克制的产品组件与模块线索；兼容性及许可需核 | 待验证 |
| 082 | [Josh W. Comeau](https://www.joshwcomeau.com/) | CSS、布局与动效原理的交互式学习 | 待验证 |
| 083 | [Rauno Freiberg](https://rauno.me/) | 细微交互、指针与手势行为研究 | 待验证 |
| 084 | [Emil Kowalski](https://emilkowal.ski/) | 克制、跟手的动效与工程实现思路 | 待验证 |

### 字体与配色

| 编号 | 站点 | 适合研究什么 / 适配提醒 | 来源状态 |
| --- | --- | --- | --- |
| 085 | [Typewolf](https://www.typewolf.com/) | 英文字体搭配及网页实例；中文与更新情况另核 | 待验证 |
| 086 | [Fonts In Use](https://fontsinuse.com/) | 字体在真实媒介中的应用；不是字体授权来源 | 待验证 |
| 087 | [Google Fonts](https://fonts.google.com/) | 字体选择与中文覆盖；具体字体许可与加载成本需核 | 待验证 |
| 088 | [Fontshare](https://www.fontshare.com/) | 字体选择与搭配；逐字体核当前使用条款 | 待验证 |
| 089 | [Butterick's Practical Typography](https://practicaltypography.com/) | 阅读宽度、行高与排印原则；适配中文 | 待验证 |
| 090 | [Utopia](https://utopia.fyi/) | 流式字号与间距比例；以内容检验缩放范围 | 待验证 |
| 091 | [Coolors](https://coolors.co/) | 调色和色板探索；仍需转成语义角色并验对比 | 待验证 |
| 092 | [Realtime Colors](https://www.realtimecolors.com/) | 在实际页面中预览文字、背景与强调色 | 待验证 |
| 093 | [Radix Colors](https://www.radix-ui.com/colors) | 按用途分层的浅深色阶；组件状态逐项检查 | 待验证 |
| 094 | [tweakcn](https://tweakcn.com/) | shadcn 主题调整线索；先看现有技术栈 | 待验证 |

### 日常收集灵感

| 编号 | 站点 | 适合研究什么 / 适配提醒 | 来源状态 |
| --- | --- | --- | --- |
| 095 | [Pinterest](https://www.pinterest.com/) | 情绪板和相似图探索；查清原始出处 | 待验证 |
| 096 | [Are.na](https://www.are.na/) | 按课题串联图片、文献、链接与文字 | 待验证 |
| 097 | [Cosmos](https://www.cosmos.so/) | 视觉收藏与公开灵感集合；不作素材授权依据 | 待验证 |
| 098 | [Savee](https://savee.com/) | 平面、字体、摄影与品牌情绪板 | 待验证 |
| 099 | [It's Nice That](https://www.itsnicethat.com/) | 创作者故事与项目背景；补充艺术方向 | 待验证 |
| 100 | [Brand New](https://www.underconsideration.com/brandnew/) | 品牌重塑前后对照与延展逻辑；有历史付费标记 | 待验证 |

## 7. 最终检查

交付前检查：能否用一句话解释产品和人群；每个参考是否对应真实任务；每个具体案例是否有看过的证据；主推方向能否覆盖正常与异常状态；颜色、排版、组件与技术栈是否能形成同一套系统；预算和性能是否可承受；未核验内容是否在对应位置标明。完整步骤和输出格式见 [AI_HANDOFF.md](./AI_HANDOFF.md)。
