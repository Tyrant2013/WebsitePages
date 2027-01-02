# Xiaowei Dev 作品集与各 App 官网 SEO 关键词与页面规划

规划日期：2026-12-29；2026-12-30 新增四语 Vlog；2027-01-01 扩展到 Modii 4 篇指南与 7 个 App 站的 Vlog 栏目

适用范围：

- 根域名 `xiaoweidev.app` 的中英双语开发者作品集（2 个页面）；
- `modii/` 下的 English / 简体中文 / 繁體中文 / 日本語四语官网（164 个本地化页面，41 页 × 4 语）；
- 7 个独立 App 官网，按 `tools/appsite.py` 同一模式生成，共 344 个本地化页面；其中 HabitKit、PX Clock、TaSe、Music-list 各含 10 篇 Vlog。

当前正式域名为 `https://xiaoweidev.app`，canonical、hreflang、OG URL、JSON-LD 和 sitemap 已按该域名生成。以后如果更换域名，修改 `tools/config.json` 的 `origin`，重新运行 `python3 tools/build.py` 和 `python3 tools/check_site.py`，再提交推送。

## 1. 研究范围与结论

本轮采用定性关键词研究：查看同类的恢复、HRV、睡眠、准备度和健康趋势产品如何组织页面、解释概念和描述订阅，再回到 Modii 当前 App 功能与品牌语气，确定自己的页面角度。**没有使用付费关键词工具，因此没有搜索量、难度或 CPC 数据；本文件不提供虚构的搜索量。**

当前策略：

1. 六个功能落地页分别对应一个独立主题和搜索意图，不互相替换，也不做“同一关键词多城市/多型号”的 doorway pages。
2. 四个指南页承接信息型与操作型搜索：HRV 入门、recovery/readiness 区别、如何阅读恢复度分数、Apple Watch 睡眠阶段解读，再自然连接到产品页。
3. Vlog 是快读之外的另一条内容线：以更慢的叙事讲一条身体信号；Modii 现有 24 篇，HabitKit、PX Clock、TaSe、Music-list 各 10 篇，均按统一版式与结构化数据输出。
4. 首页承接品牌词与“recovery + sleep + daily rhythm”这一类组合认知，并作为全站链接中枢。
5. 根域名是“开发者 + 应用作品集”的品牌页，承接 Xiaowei Zhuang 个人品牌与各 App 名称；它不替代各应用的 App Store 页面。
6. Pricing、Support、Privacy、Terms 不当作关键词页，主要承担转化、信任和合规功能。
7. 多语不是英文页的机械复制：标题、H1、描述、FAQ 与正文按语言重写，但每个语言的页面职责、slug 和互链关系一致。
8. 不写“best / 最好 / 第一 / 最高”等排名声明，因为当前没有可验证的第三方排名依据。也不写精确价格、评级、评论数、用户数或免费试用。
9. 站点已进入内容密度较高的阶段：不再新增功能落地页，后续以每月 5–10 个新 URL 的节奏做信息型内容，并优先优化已有页（见第 12 节）。

## 2. 站点架构与搜索意图

| 页面 | 英文 URL | 主要意图 | 页面承诺 |
|---|---|---|---|
| Developer portfolio | `/` | 开发者品牌 / 作品集 | Xiaowei 的独立应用作品集，导览 8 款应用 |
| Developer portfolio (zh-Hans) | `/zh-hans/` | 中文开发者品牌 / 作品集 | 同一作品集的中文入口；应用名跟随当前中区商店 |
| Home | `/modii/` | 品牌、组合认知 | 一天里的恢复、睡眠与小节奏，以及 2.1 的每日目标详情、饮水和路线 |
| Recovery tracker | `/modii/recovery-tracker/` | 商业调查 / 功能理解 | 一个恢复分数，以及分数背后的信号和当天行动提示 |
| HRV tracker | `/modii/hrv-tracker/` | 商业调查 / 知识补充 | HRV 要与睡眠、静息心率和自身基线一起读 |
| Apple Watch sleep tracker | `/modii/apple-watch-sleep-tracker/` | 商业调查 / 设备场景 | 从时长和评分进入睡眠阶段、七晚节奏、夜间体征 |
| Readiness score | `/modii/readiness-score/` | 概念比较 / 商业调查 | readiness 是什么，以及 Modii 为什么把日读数叫作 Recovery |
| Health trends | `/modii/health-trends/` | 商业调查 / 功能理解 | 7 天看当下，Pro 看 30/90/365 天的更长节奏 |
| Daily health goals | `/modii/daily-health-goals/` | 习惯 / 功能理解 | 四件小事、Day Knot 与 Perfect Day |
| Guides | `/modii/guides/` | 信息入口 | 用更安静的方式理解身体信号 |
| What is HRV? | `/modii/guides/what-is-hrv/` | 信息型 | HRV 的定义、变化原因、基线与正确读法 |
| Recovery vs. readiness | `/modii/guides/recovery-vs-readiness/` | 信息型比较 | 两个标签的相同点、差异与比较对象 |
| Vlog | `/modii/vlog/` | 编辑型内容入口 | 慢读 HRV、恢复与日常节奏，先进入一期内容 |
| Reading HRV | `/modii/vlog/reading-hrv/` | 信息型 / 编辑型 | HRV 入门、为什么看自己的基线，以及如何在 Modii 查看 HRV |
| HRV and sleep | `/modii/vlog/hrv-and-sleep/` | 信息型 / 编辑型 | 睡眠如何影响 HRV，晨间读数为什么需要睡眠时长与规律作上下文 |
| HRV and training | `/modii/vlog/hrv-and-training/` | 信息型 / 编辑型 | 训练后的延迟反应，HRV、静息心率与睡眠如何辅助判断恢复 |
| HRV and stress | `/modii/vlog/hrv-and-stress/` | 信息型 / 编辑型 | HRV 与压力的关系，为什么单次读数不是压力评分或诊断 |
| How to measure HRV | `/modii/vlog/how-to-measure-hrv/` | 信息型 / 编辑型 | 测量时间、休息、姿势与设备差异，如何建立可重复的测量条件 |
| HRV baseline | `/modii/vlog/hrv-baseline/` | 信息型 / 编辑型 | 个人基线怎样形成，七天与 30/90/365 天窗口分别回答什么问题 |
| Four mornings | `/modii/vlog/four-kinds-of-morning/` | 信息型 / 编辑型 | 四个早晨与不同数值场景：同一个恢复快照能说明什么，又把什么留给上下文 |
| Body over time | `/modii/vlog/body-over-time/` | 信息型 / 编辑型 | 今天的活动圆环、最大摄氧量、心率恢复与 30 天体组成趋势 |
| What a week shows | `/modii/vlog/what-a-week-shows/` | 信息型 / 编辑型 | 七天恢复与睡眠形状，以及时间范围如何改变问题 |
| Four small things | `/modii/vlog/four-small-things/` | 信息型 / 编辑型 | 步数、活动、饮水、日照与 Day Knot / Perfect Day |
| On the wrist | `/modii/vlog/on-the-wrist/` | 信息型 / 编辑型 | Apple Watch 上的恢复度、HRV、睡眠与 Perfect Day |
| Steps and distance | `/modii/vlog/steps-and-distance/` | 信息型 / 编辑型 | 步数与距离：步数数次数、距离量路程，七天如何形成步行节奏 |
| Movement and exercise | `/modii/vlog/movement-and-exercise/` | 信息型 / 编辑型 | 活动分钟、锻炼分钟、站立小时与什么才算训练 |
| Health data and daily attention | `/modii/vlog/health-data-and-daily-attention/` | 信息型 / 编辑型 | 健康数据与每日关注：HRV、睡眠与步数、活动、饮水、日照如何构成一天的两半 |
| Pricing | `/modii/pricing/` | 导航 / 购买前确认 | 三种购买方式与完整订阅披露，不写死价格 |
| Support | `/modii/support/` | 导航 / 售后 | 邮箱、购买恢复、Apple Health 权限与常见问题 |
| Privacy / Terms | `/modii/privacy/`、`/modii/terms/` | 信任 / 合规 | App 法务原文 + 网站自身说明 |

根作品集当前为 `index,follow`，并进入 `sitemap-hub.xml`；404 页面仍为 `noindex`。

## 3. 关键词映射

以下关键词是“目标方向”，不是搜索量报告。真实搜索词和语言差异应在上线后通过 Search Console、Bing Webmaster Tools 和站点搜索数据再校正。

### Developer portfolio（根域名）

- 主方向：Xiaowei Zhuang、Xiaowei Dev、indie iOS developer、iOS app portfolio、独立开发者、iOS 应用作品集、独立开发小站。
- 应用词：Modii、TaSe、Music-list、HabitKit、HiFocos、PX Clock、MoAppDev、PickPix，以及中文名 TaSe记账、随手点点、HiFocus、破晓时钟、回声相册。
- 页面事实：8 款应用卡片、每款当前名称与图标、App Store 链接、Modii 独立官网链接；中文页在可查到时使用中区商店品牌名。
- 内容边界：只列当前有效且可核实的 App；MoTip 的 App Store 页面 404，因此不列入，也不在结构化数据中出现。
- 结构化数据：`WebSite` + `Person` + `WebPage` + 带 8 个 `SoftwareApplication` 的 `ItemList`。

### Home（Modii）

- 品牌词：`Modii`、`Modii app`、`Modii recovery`、`Modii Apple Watch`。
- 组合方向：recovery and sleep app、daily health rhythm、Apple Health daily readiness。
- 页面角度：不是再做一个仪表盘，而是把 Apple Health 里已有的信号读成今天用得上的一句话。
- 标题方向：`Modii — Recovery, sleep and daily rhythm`。

### Recovery tracker

- 主方向：recovery tracker app、recovery score app。
- 次方向：Apple Health recovery score、morning recovery score、HRV recovery tracker、Apple Watch recovery。
- 页内回答：分数由什么组成、为什么不是越高越好、没有 Apple Watch 能不能用、是不是医疗建议。
- 差异化信息：把六大信号、个人基线、Tapp 上的“一眼读数”和 iPhone 的完整读数放在同一页。

### HRV tracker

- 主方向：HRV tracker app、heart rate variability tracker。
- 次方向：HRV Apple Watch、HRV and sleep、HRV baseline、HRV trends。
- 页内回答：HRV 到底是什么、单次读数为什么不够、Modii 如何把 HRV 放进 Recovery、Pro 的更长历史有什么用。
- 与指南分工：产品页解决“Modii 怎么读 HRV”；指南解决“HRV 是什么”。

### Apple Watch sleep tracker

- 主方向：sleep tracker for Apple Watch、Apple Watch sleep tracker。
- 次方向：Apple Watch sleep stages、sleep score app、sleep stages and night vitals、seven-night sleep rhythm。
- 页内回答：总时长、评分、深睡/核心/REM、夜间心率、呼吸率、血氧、手腕温度；哪些数据取决于设备；不是医疗诊断。
- 设备限定：不把 Apple Watch 写成必需设备；只说睡眠阶段与夜间体征依赖 Apple Watch 和 Apple Health 的数据。

### Readiness score

- 主方向：readiness score app、daily readiness score。
- 次方向：readiness vs recovery、readiness score Apple Watch、personal baseline readiness。
- 页内回答：readiness 的常见含义、与 recovery 的重叠、Modii 为什么使用 “Recovery” 命名、评分为何不承诺表现。
- 防 cannibalization：不把本页写成另一篇“恢复分数”页面，而是解释概念、命名与比较对象，再把实际产品读数引回 Recovery。

### Health trends

- 主方向：health trends app、HRV and sleep trends。
- 次方向：sleep trend app、recovery history、Apple Health trends、longer personal baseline。
- 页内回答：7 天能看到什么、什么时候需要 30/90/365 天、如何读趋势而不把它当预测、Pro 增加了哪些历史能力。
- 付费边界：不写价格；只说明 Pro 是可选升级，以及三种购买方式解锁相同功能。

### Daily health goals

- 主方向：daily health goals app、steps water daylight app。
- 次方向：daily habits app、Perfect Day、Day Knot、badge shelf、Apple Watch water logging。
- 页内回答：四个目标是什么、Perfect Day 怎么得到、Day Knot 与 Awards 是什么、没有完成一天是否算失败。
- 语气：健康习惯，不是自律考试；不承诺减重、疗效或行为改变结果。

### What is HRV?

- 主方向：what is HRV、heart rate variability meaning。
- 次方向：HRV normal range、HRV and sleep、HRV baseline、why HRV changes。
- 页内回答：定义、HRV 不是什么、日常变化原因、如何建立基线、Modii 的读法、什么时候该咨询专业人士。
- 与产品页分工：信息型内容不强行堆叠“下载”；CTA 在文中保持克制，作为理解后的下一步。

### Recovery vs. readiness

- 主方向：recovery vs readiness。
- 次方向：readiness vs recovery difference、recovery score vs readiness score、readiness and recovery Apple Watch。
- 页内回答：两个词的常用含义、相似点、标签和比较对象的区别、Modii 采用哪一种叫法。
- 与产品页分工：不写产品功能清单，重点是比较概念；在结尾落到 Modii 的用词和基线逻辑。

### 本地化关键词语气

四语 URL、页面职责和内部链接一致，但文案按目标语言重写：

- 简体中文：恢复度、准备度、心率变异性（HRV）、睡眠评分、睡眠阶段、静息心率、夜间生命体征；关键词方向如“恢复度追踪”“HRV 追踪”“Apple Watch 睡眠追踪”“准备度分数”“健康趋势”“每日健康目标”。
- 繁體中文：恢復度、準備度、心率變異性（HRV）、睡眠評分、睡眠階段、靜息心率、夜間生命徵象；用台灣網站語彙（資料、帳號、螢幕、設定）。
- 日本語：回復度、準備度／レディネス、心拍変動（HRV）、睡眠スコア、睡眠ステージ、安静時心拍数；日文文案不使用生硬直譯。
- English：recovery、readiness、HRV、sleep stages、night-time vitals、personal baseline；标题和描述不堆叠关键词。

## 4. 指南与后续选题

当前四篇指南（四语同 slug，Guides 列表由 `GUIDE_KEYS` 自动列举）：

1. `guides/what-is-hrv/` — What is HRV? A calm guide to heart rate variability.
2. `guides/recovery-vs-readiness/` — Recovery vs. readiness: what’s the difference?
3. `guides/how-to-read-your-recovery-score/` — How to read your recovery score, without over-reading it.（2027-01-01；面向已下载但不确定如何理解分数的用户，讲清个人基线、信号明细、分数与感受不一致及常见误读）
4. `guides/apple-watch-sleep-stages-explained/` — Apple Watch sleep stages, explained without the pressure.（2027-01-01；解释清醒/REM/核心/深睡、夜间体征与设备依赖，链接到睡眠产品页与 `night-vitals-explained`）

两篇新指南均为 6 节正文、5 条要点、4 条 FAQ、3 张素材库局部图，输出 `Article` + `FAQPage` + `BreadcrumbList`，并带 `keywords`。与 Vlog 的分工：指南是操作型参考，Vlog 是叙事型阅读。

后续指南选题池（需先查 GSC 真实查询词，并确认与现有 24 篇 Vlog 不撞意图）：

- “What a personal health baseline means” — 承接个人基线、长期趋势与 Pro 的 30/90/365 天历史。
- “Apple Health permissions, explained” — 承接数据权限与隐私边界，与 `apple-health-privacy` 分工。

新增指南前先确认：

- 与现有页面有独立的搜索意图和独有正文，不重写同一篇内容；
- 至少提供一个新的解释角度或具体例子；
- 在四语中同步新增，更新 sitemap、hreflang、指南首页与相关页面；
- 更新 `PAGE_META`、四份内容文件和内部链接；
- 不把指南 hub 当作关键词堆砌页。

### Vlog 与 HRV 系列

- Vlog hub：`/modii/vlog/`，四语同 slug；页面展示按发布时间倒序排列的 Vlog 列表（同日按添加顺序倒序，最新添加的在最上面），导航、面包屑与页脚均可达。
- 首篇：`/modii/vlog/reading-hrv/`，标题为 *慢读 HRV：心跳之间，身体在说什么*。它与 `guides/what-is-hrv/` 分工不同：指南是参考资料，Vlog 用更慢的第一人称阅读视角，把 HRV 放回睡眠、用力与日常情境。
- 后续五篇各取一个角度：睡眠、训练、压力、测量条件、个人基线。每篇只回答一个主要问题，避免把首篇的入门内容重写一遍，并在正文中互相链接。
- Issue 02 再增加八篇：四个早晨（不同数值场景）、身体长期视角、一周形状、Perfect Day / Day Knot、Apple Watch、步数与距离、活动与锻炼、健康数据与每日关注。它们分别使用 Today、Body、Activity、Insights、Perfect Day / Awards、Watch 截图作为 `hero_screen`，并从素材库选取局部图作为正文插图。
- 正文插图由内容模块的 `figures` 字段驱动：每项写 `image`（素材名）、`caption`、可选 `layout`；构建器按当前语言从 `modii/assets/img/library/manifest.json` 取路径、宽高和 alt。
- 文章结尾明确说明 Modii 可以查看 HRV（在「今天」页与恢复详情中），随后进入带 App Store 下载按钮的结尾区块。图中与页面都不写医疗诊断结论。
- SEO 结构：文章正文用描述性锚文本链接到 `hrv-tracker` 与 `recovery-tracker`，下方有 FAQ 与相关阅读；`hrv-tracker` 的 FAQ 再回链文章。文章输出 `BlogPosting`（`about` 指向 Modii 应用、带 `keywords`）和 `FAQPage`，列表页也增加相关阅读入口。
- Issue 03 再增加十篇：静息心率与恢复、睡眠评分与阶段、作息一致性、恢复度分数成因、分数与感受、Apple Health 隐私、饮水记录、Perfect Day 与徽章、户外路线记录、夜间体征；Modii Vlog 现共 24 篇（四语 96 页），其中最新十篇由 2027-01-01 的批量扩充加入。
- 以后新增 Vlog 时，在四语内容模块中增加 `vlog_post` 页面、更新 `PAGE_META`，列表会自动按 `published` 倒序生成；同一天的多篇按 `PAGE_META` 中的添加顺序倒序；`tools/check_site.py` 的 Modii 期望页数也会随 `PAGE_META` 自动更新。

## 5. 内部链接设计

当前内部链接路径：

- 根作品集：顶部导航的 Apps / Modii / Contact；Modii 深绿色卡片指向 `/modii/`（中文页指向 `/modii/zh-hans/`）；其余卡片指向 App Store；中文/英文切换。
- 根作品集与 Modii 之间目前是作品集 → Modii 的单向入口；未来如果希望从 Modii 页面回到作品集，可在 Modii 全站导航增加 “Studio” 链接。
- Modii 全站 header：Features（首页功能区）、Vlog、Guides、Pricing、Support。
- 全站 footer：6 个功能页、Vlog、Guides、Pricing、Support、App Store、Privacy、Terms。
- 首页功能卡片：分别指向 6 个功能页。
- 首页 2.1 新功能区：每日目标详情、饮水记录与提醒、步数与路线三张卡片；路线 Pro 入口指向 Pricing。
- 首页 FAQ、Pro 区块、隐私区块：分别指向 Pricing、Privacy 等信任页面。
- 每个功能页底部有 3 个相关页面卡片，包含 HRV、Readiness、Trends、Sleep、Goals 及指南之间的交叉链接。
- 每篇指南有目录、3 个相关页面卡片、指南 hub 面包屑和全站 footer。
- Vlog hub 展示 Vlog 列表与首篇内容卡片；Vlog 文章有目录、面包屑、健康提示与结尾 App Store CTA。
- 主题集群：Vlog 文章正文 → HRV tracker / Recovery tracker；HRV tracker FAQ → Vlog 文章；全站导航与页脚 → Vlog hub。既有信息型入口，也有商业调查入口。
- 指南集群：Guides hub 按 `GUIDE_KEYS` 自动列出 4 篇指南；新指南正文用描述性锚文本回链到 `recovery-tracker`、`apple-watch-sleep-tracker`、`health-trends` 及相关 Vlog（如 `four-kinds-of-morning`、`night-vitals-explained`），并在 `related` 中补足 3 个相关页。
- 独立 App 站（HabitKit、PX Clock、TaSe、Music-list）：顶部导航、页脚与首页最新 3 篇预览均指向 `/vlog/` 列表；每篇 Vlog 回链核心功能页，页脚列出全部落地页。`tools/appsite.py` 提供 `vlog_hub` / `vlog_post` 两类页面，共享 `assets/vlog.css`。
- 注意：相关卡片和功能卡片是“补充路径”，正文仍然必须独立回答本页问题，不能只靠链接堆词。

当前锚文本是描述性的，避免全站重复同一个 “click here”。四语各自本地化，不把英文页的导航词直接复制到中日文页面。

## 6. 页面与结构化数据

Modii 的 164 个页面、7 个独立 App 站的 344 个页面与根作品集的 2 个页面均已输出：

- 唯一 `<title>` 与 meta description；
- 单一 H1，以及按内容层级组织的 H2/H3；
- 自引用 canonical；
- Modii：4 个语言 alternate + `x-default`；作品集：`en`、`zh-Hans` + `x-default`；
- Modii 页面：WebPage / Organization / WebSite / SoftwareApplication 基础结构化数据；
- Modii 的 `SoftwareApplication` 带 `featureList`（Recovery、HRV、Sleep、Readiness、Insights、Daily goals）；`app_description` 同时写清 HRV、静息心率与睡眠，让应用实体与健康主题在站内多处一致出现；
- 作品集：WebSite / Person / WebPage / ItemList（8 个 SoftwareApplication）；
- 有 FAQ 的页面输出 FAQPage；
- 面包屑 URL、BreadcrumbList（Modii）；作品集通过顶部导航与卡片链接导览；
- 指南页额外输出 Article（带 `keywords`），Vlog 文章额外输出 BlogPosting（`about` 指向 Modii 应用、带 `keywords`），均带发布日期与修改日期；各 App 站的 Vlog 文章同样输出 BlogPosting / FAQPage / BreadcrumbList；
- 图片有 alt、显式宽高；
- Modii sitemap 每个 URL 包含 5 个 alternate；作品集每个 URL 包含 3 个。

有意不输出：

- `aggregateRating` 与评论；
- 精确 Offer 价格（域名备好前价格会变化，且会导致信息过期）；
- 未核实的“免费试用”、优惠或排名；
- 虚构组织地址、电话或社交账号。

## 7. 技术 SEO 与索引

- Modii 英文站为 `/modii/`；简体 `/modii/zh-hans/`；繁體 `/modii/zh-hant/`；日文 `/modii/ja/`。
- 根作品集：英文 `/`，简体 `/zh-hans/`。
- 每种语言自引用 canonical，不同语言通过 hreflang 互指，`x-default` 指英文。
- `modii/sitemap.xml` 有 164 个 URL；`sitemap-hub.xml` 有 2 个 URL；根 `sitemap.xml` 是包含作品集、Modii 与各 App sitemap 的索引（共 9 个子 sitemap）；根 `robots.txt` 指向根索引。
- 每个 App 站点输出自己的 `/<id>/sitemap.xml`，每条 URL 带该 App 语言集合的 alternates 与 `x-default`：HabitKit 80、PX Clock 95、TaSe 57、Music-list 51、HiFocos 28、PickPix 21、MoAppDev 12。
- `tools/check_site.py` 对 511 个 HTML 文件、23,848 个内部链接/资源、2,096 张图片、510 个 JSON-LD 块与全部 sitemap 做校验；Modii 期望页数由 `build.PAGE_META` 动态读取。
- 404 不进入 sitemap，且标记 `noindex`；作品集的两个页面均可收录。
- 未设置基于 IP 或浏览器语言的强制跳转；语言切换由用户选择。
- 页面默认不加载 JavaScript；不依赖客户端渲染。内容在 HTML 源码中即可读取。
- 站点无广告/分析 Cookie；隐私声明已说明托管服务商可能处理普通技术日志。
- CSP、`X-Content-Type-Options`、`Referrer-Policy`、`X-Frame-Options` 等位于根 `_headers`。
- 缓存：HTML 每次重新验证；资产 1 天 + stale-while-revalidate。

## 8. 内容护栏

- 不写“治愈、预防、治疗、诊断、替代医疗建议”等医疗结论；明确 Modii 是 wellness 工具，不是医疗器械。
- 不把睡眠、HRV 或恢复度包装成医疗检测或表现保证。
- 不写 App Store 星级、评论数、下载量、用户数、媒体背书或“最好”。
- 不写固定价格、折扣、免费试用或“限时”；价格与条款始终交给 App Store 购买页。
- 不在网站正文重新发明法务条款；Privacy / Terms 的 App 部分来自源码提取并逐段校验。
- 不用同一个模板批量生成不同关键词页面。六个功能页在 H1、主体段落、FAQ、截图组合与数据信号上均不同。
- 与 Modii 的关联通过真实的正文、FAQ 和产品功能发生，不用隐藏文字、关键词堆砌或无关的站群链接；Vlog 文章也保留「不是医疗设备」的边界说明。
- 不在 Page title、H1、FAQ 或正文中强行重复主关键词；以解释清楚问题为先。
- 作品集只使用当前有效的 App Store 名称与链接；MoTip 因商店页 404 移除。名称、价格和可用地区会变化，更新前重新核对。
- 如果 `xiaoweidev.cn` 继续以相同语言内容在线，需要决定两个域名的 canonical / 301 或跨域整合，避免重复作品集互相竞争。

## 9. 上线检查清单

### 必须

- [x] `tools/config.json` 的 `origin` 已改为 `https://xiaoweidev.app`。
- [x] 保留 `base_path` 为 `/modii/`。
- [x] 运行 `python3 tools/build.py`。
- [x] 运行 `python3 tools/check_site.py`，确认 0 error。
- [x] 提交并推送 `main`。
- [x] 已接入 `https://xiaoweidev.app`；在 Cloudflare 的 `websitepages` 项目确认生产分支与构建输出目录。
- [ ] 打开生产域名，检查 `view-source:` 中 canonical、hreflang、OG URL 已经是正式域名。
- [ ] 访问 `/robots.txt`、`/sitemap.xml`、`/sitemap-hub.xml`、`/modii/sitemap.xml`，确认地址与内容正确。

### 发布后

- [ ] 在 Google Search Console 添加并验证正式域名，提交根 sitemap index。
- [ ] 在 Bing Webmaster Tools 添加并验证，提交同一 sitemap。
- [ ] 检查 Site Map、hreflang、FAQ 与 Article 的索引/富媒体结果报告。
- [ ] 把 App Store Connect 的 Support URL、Privacy Policy URL 与 Marketing URL 更新为正式域名下的页面（当前线上可能还是旧地址）。
- [ ] 检查 Search Console 的查询词、展示页面和国家/语言分布，再调整标题与 FAQ。
- [ ] 若有新的定价、功能或订阅条款，同步修改 App、网站和 App Store 描述，避免信息不一致。

### 持续维护

- 功能/版本变化时，优先更新功能页与 Pricing 的披露；再更新 App Store 文案。
- 法务更新时重新提取 `legal.json`，不要手改生成的 HTML。
- 新指南上线后由 `GUIDE_KEYS` 自动更新指南 hub，并在相关页面补内链；sitemap 与 hreflang 由构建器重建。
- 若修改 slug，必须补 301 重定向并重建 sitemap/hreflang；不要静默改地址。
- 若引入分析、广告、客服或外部嵌入，同步更新隐私声明、CSP、Cookie 说明与这项清单。
- 日常内容产出与止损阈值见第 12 节；不以「每天更新」为目标，只在有真实信息增量或事件触发时改动网页。

## 10. 研究来源（仅作结构与意图参考）

以下公开页面用于理解同类产品如何解释 readiness、HRV、睡眠和订阅披露。网站文案为原创，没有复制原文。

- Oura — Readiness Contributors：<https://support.ouraring.com/hc/en-us/articles/360057791533-Readiness-Contributors>
- Welltory — best HRV apps（仅参考主题与阅读意图）：<https://welltory.com/blog/best-hrv-apps>
- Welltory vs Bevel（仅参考 HRV 与恢复读数语境）：<https://welltory.com/blog/welltory-vs-bevel>
- Pillow Sleep Tracker 页面（仅参考睡眠追踪功能语义）：<https://apps.appfollow.io/ios/pillow-sleep-tracker/878691772?country=sg>

当前站内内容的可信度边界：

- 功能事实来自 Modii 当前项目资料与 App Store 元数据；
- 法务事实来自 App 的 `QuietLegalView.swift`；
- 没有把竞品功能、价格或评分写进 Modii 页面；
- 没有制作搜索量、难度、流量或排名预测。

## 11. 独立 App 站点（多 App 生成器）

从 TaSe 开始，App 官网不再复制 Modii 的生成脚本，而是共用 `tools/appsite.py`：

- `tools/apps/<id>/app.json` 定义 App 元信息、语言集合、路径前缀、页面清单、主题色与截图尺寸；
- `tools/apps/<id>/content/<locale>.py` 提供该语言的 UI 文案与每页文案；
- `tools/apps/<id>/assets.json` 记录图标、截屏来源与 OG 底色；
- `python3 tools/prepare_app_assets.py <id>` 生成图标、WebP 截图与 1200×630 OG 图；
- `python3 tools/build.py` 生成 `/<id>/` 全站与 `/<id>/sitemap.xml`；`tools/check_site.py` 自动发现所有 App，不再写死页面数。

页面结构固定为一页首页、每个关键词一页落地页、Support 与 Privacy；HabitKit、PX Clock、TaSe、Music-list 另有 `/vlog/` 列表与 10 篇 Vlog 文章。落地页之间互相链接，首页功能区分别指向五/六个落地页，页脚列出全部落地页与 Vlog 入口。Vlog 版式复用 Modii 的封面卡片、quick answer、TOC、5 节正文、FAQ、相关推荐与最终 CTA，共享 `assets/vlog.css`；`tools/appsite.py` 支持 `vlog_hub` / `vlog_post` 两种页面类型。

### TaSe（`/tase/`）

- 语言：English `/tase/`、简体 `/tase/zh-hans/`、繁體 `/tase/zh-hant/`；共 57 页（19 页 × 3 语，含 10 篇 Vlog）。
- 关键词页：`expense-tracker`、`budget-tracker`、`spending-statistics`、`bookkeeping-widget`、`periodic-bookkeeping`。
- Vlog（2027-01-01，10 篇 × 3 语）：每日记账习惯、月预算拆每日额度、订阅与分期、三种小组件、分类统计、日历回查、CSV 导出与换机、无账号隐私、钱包备注小票、周/月/年复盘；繁中术语统一「記帳/帳本」「小工具」。

### PX Clock / 破晓时钟（`/px-clock/`）

- 语言：English `/px-clock/`、简体 `/px-clock/zh-hans/`、繁體 `/px-clock/zh-hant/`、日本語 `/px-clock/ja/`、Deutsch `/px-clock/de/`；共 95 页（19 页 × 5 语，含 10 篇 Vlog）。
- 语言依据：项目内 `en`、`de`、`zh-Hans`、`zh-HK`、`ja` 五套本地化；App Store 当前 listings 列出英/德/简/繁，日语是 App 已支持但商店页尚未列出，因此站点保留 `/ja/`，并在文案中使用 App 内的日文名称。
- 页面映射：

| 页面 | 英文 URL | 主要意图 | 页面承诺 |
|---|---|---|---|
| Home | `/px-clock/` | 品牌 / 组合认知 | 手机变成全屏时钟：19 块表盘、小组件与三件时间小工具 |
| Full-screen clock | `/px-clock/full-screen-clock/` | 功能理解 / 桌面场景 | 表盘铺满屏幕、入口长在表盘里、常亮设置 |
| Clock faces | `/px-clock/clock-faces/` | 功能调查 / 风格选择 | 19 块表盘、6 个分组、面板切换与 Pro 锁定 |
| Clock widgets | `/px-clock/clock-widgets/` | 设备场景 / 桌面美化 | 多尺寸小组件、锁屏形态、24 小时制、透明背景与位置、待机版式 |
| Time tools | `/px-clock/time-tools/` | 功能调查 | 秒表（计次/最快最慢）、倒计时、倒数日提醒 |
| Nightstand clock | `/px-clock/standby-clock/` | 场景 / 横向与待机 | 横屏重排、待机与 CarPlay 布局、夜间设置 |
| Support | `/px-clock/support/` | 售后 / 购买恢复 | 邮件支持、Pro 恢复、小组件与表盘锁定说明 |
| Privacy | `/px-clock/privacy/` | 信任 / 合规 | 数据留在设备、无账号无广告、网络仅用于购买 |

- Vlog（2027-01-01，10 篇 × 5 语）：全屏桌面时钟、19 款表盘、时钟小组件、StandBy 床头横放、旧 iPad 当钟、秒表与倒计时、倒数日提醒、翻页设计、无账号隐私、常亮与供电；不承诺续航或计时精度。
- 内容边界：表盘数量与名称来自 `LCClockCatalog`；工具行为来自 `Shell/Tools`；小组件能力来自各 Widget 与 `DigitalConfiguration`；隐私段落改写自 App 内 `LegalPrivacy*` 文案。不写价格、评分或“最佳”。
- 作品集：`tools/hub.json` 的 `px-clock` 卡片已指向 `/px-clock/` 与 `/px-clock/zh-hans/`。

### HabitKit / 随手点点·隨手點點（`/habitkit/`）

- 语言：English `/habitkit/`、简体 `/habitkit/zh-hans/`、繁體 `/habitkit/zh-hant/`、日本語 `/habitkit/ja/`；共 80 页（20 页 × 4 语，含 10 篇 Vlog）。
- 语言依据：App 3.0.0 与小组件均为 13 套本地化，站点先覆盖英、简、繁、日四种；`site_names` 在简繁页面显示「随手点点 / 隨手點點」，其余显示 HabitKit。
- 页面映射：

| 页面 | 英文 URL | 主要意图 | 页面承诺 |
|---|---|---|---|
| Home | `/habitkit/` | 品牌 / 组合认知 | 习惯、待办、专注三合一：目标、连续、活力值、小组件 |
| Habit tracker | `/habitkit/habit-tracker/` | 功能调查 / 工具选型 | 每日目标、每天/工作日/周末/自选星期、标签、时段、暂停 |
| Habit widgets | `/habitkit/habit-widgets/` | 桌面场景 / 交互 | 单个习惯、今日待办（小中大、App Intent 直接勾选）、本周趋势、当天概览 |
| Habit statistics | `/habitkit/habit-statistics/` | 数据复盘 | 完成/失败天数、完成率、连续记录、当月日历与历史条 |
| Habit reminders | `/habitkit/habit-reminders/` | 提醒需求 | 一个习惯多个提醒时间、只在重复日触发、权限提示 |
| Streaks & badges | `/habitkit/habit-streaks/` | 动机 / 规则理解 | 四条计数规则、7/30/180/360 天徽章、暂停冻结 |
| Focus timer | `/habitkit/focus-timer/` | 专注场景 | 专注/短休/长休、背景音、简单/严格/许可名单模式 |
| Support | `/habitkit/support/` | 售后 / 恢复购买 | 邮件支持、专业版恢复、iCloud、提醒与小组件排查 |
| Privacy | `/habitkit/privacy/` | 信任 / 合规 | 数据在设备与 iCloud、无广告无账号、订阅状态服务说明 |

- Vlog（2027-01-01，10 篇 × 4 语）：目标与多次打卡、四种小组件、连胜四条规则与树徽章、暂停保护历史、完成率与月统计、多时段提醒、专注计时与模式、习惯与待办分工、活力值与奖励修复、本机隐私与 iCloud 同步；中文品牌沿用「随手点点/隨手點點」。
- 内容边界：目标次数与三类目标、重复星期、时段、提醒、暂停、连续规则、徽章名称、活力值与奖励、统计四指标、四种小组件与尺寸均来自 3.0.0 源码；隐私段落改写自 App 内 `PrivacyLocalizable.xcstrings`，并补充 RevenueCat 订阅状态、通知、照片、屏幕使用时间权限，不写价格与评分。
- 作品集：`tools/hub.json` 的 `habitkit` 卡片已指向 `/habitkit/` 与 `/habitkit/zh-hans/`。

### HiFocos / HiFocus（`/hifocus/`）

- 语言：English `/hifocus/`、简体 `/hifocus/zh-hans/`、繁體 `/hifocus/zh-hant/`、日本語 `/hifocus/ja/`；共 28 页。
- 语言依据：App 1.0.4 与小组件均提供英、简、繁、日四套本地化，与 App Store 语言列表一致；品牌名统一使用商店名 HiFocos。
- 页面映射：

| 页面 | 英文 URL | 主要意图 | 页面承诺 |
|---|---|---|---|
| Home | `/hifocus/` | 品牌 / 组合认知 | 扣下开始、锁应用、三种模式、统计与月热力图组件 |
| Flip focus lock | `/hifocus/flip-focus-lock/` | 核心差异化 / 场景 | 运动传感器确认扣下姿态、屏幕使用时间锁、拿起记为失守 |
| Focus timer | `/hifocus/focus-timer/` | 计时 / 休息 | 每个标签自带时长、短休长休节奏、背景噪声与结束提示 |
| Focus modes | `/hifocus/focus-modes/` | 严格程度选择 | 简单可随时停止、困难不许离开应用、白名单仅保留选中的应用 |
| Focus statistics | `/hifocus/focus-statistics/` | 数据复盘 | 日/周/月/年、专注与放弃、拿起热力图、首次拿起前耐心 |
| Support | `/hifocus/support/` | 售后 / 恢复购买 | 邮件支持、运动与屏幕使用时间权限、iCloud、恢复买断 |
| Privacy | `/hifocus/privacy/` | 信任 / 合规 | 数据在应用与 iCloud、运动/屏幕时间/通知权限用途、无广告无账号 |

- 内容边界：扣机流程、1.5 秒稳定窗口、例外应用与系统应用不可锁、失守统计、三种模式说明、标签时长与提醒、短休 5 分钟/长休 30 分钟/4 次短休、白噪音与提示音、日/月/年统计与月热力大组件、免费 3 标签与 3 任务、买断解锁 iCloud 与白名单，均来自 1.0.4 源码；不写价格与评分。
- 截图：英文与简体为 App 真机界面截图（顶部语录区已裁掉），模式与统计取自官方 App Store 上架截图并裁去营销标题与设备边框；繁體与日文使用英文截图回退。
- 作品集：`tools/hub.json` 的 `hifocos` 卡片已指向 `/hifocus/` 与 `/hifocus/zh-hans/`。

### MoAppDev（`/moappdev/`）

- 语言：English `/moappdev/`、简体 `/moappdev/zh-hans/`；共 12 页。
- 语言依据：App 3.0.1 与 Mac 版仅提供英、简两套本地化（`Localizable.xcstrings` 的 en / zh-Hans），App Store 语言列表也仅 EN / ZH。
- 页面映射：

| 页面 | 英文 URL | 主要意图 | 页面承诺 |
|---|---|---|---|
| Home | `/moappdev/` | 品牌 / 工具认知 | API 密钥接 App Store Connect、每款应用一屏、趋势与小组件 |
| Sales overview | `/moappdev/sales-overview/` | 日常看数 | 一天/七天/30 天/本周/本月、日期切换、应用卡片与内购 |
| App detail | `/moappdev/app-detail/` | 单款应用复盘 | 总览/收入/下载/设备/趋势、上一区间变化、地区 TOP |
| Downloads and updates | `/moappdev/downloads-updates/` | 渠道与版本 | 首次下载/重新下载/更新拆分、日均、国家地图与排名 |
| Support | `/moappdev/support/` | 配置与排障 | API 密钥字段与角色、Vendor Number、报告为空、请求额度 |
| Privacy | `/moappdev/privacy/` | 信任 | 密钥存本机钥匙串、数据不上传、小组件读取本地摘要 |

- 内容边界：Issuer ID / Key ID / .p8 / Vendor Number 字段与 Admin、Sales and Reports 角色、五个区间、四个合计（收入/下载/更新/内购）、五个详情标签、地区摘要、趋势的日/周/月版本、下载页三视图与国家地图、small/medium 小组件、Mac 版，均来自 3.0.1 源码与官方上架截图；不写价格与评分。
- 截图：三张官方 App Store 上架截图裁去营销标题与设备边框；简体沿用英文截图。
- 作品集：`tools/hub.json` 的 `moappdev` 卡片已指向 `/moappdev/` 与 `/moappdev/zh-hans/`。

### Music-list（`/music-list/`）

- 语言：English `/music-list/`、简体 `/music-list/zh-hans/`、繁體 `/music-list/zh-hant/`；共 51 页（17 页 × 3 语，含 10 篇 Vlog）。
- 语言依据：App 1.1.2 的 `Localizable.xcstrings` 与 App Store 语言列表均为英、简、繁三套；无日文。
- 页面映射：

| 页面 | 英文 URL | 主要意图 | 页面承诺 |
|---|---|---|---|
| Home | `/music-list/` | 品牌 / 场景 | 大号数字时钟、Apple Music 播放、两种小组件与买断会员 |
| Flip clock | `/music-list/flip-clock/` | 时钟 / 桌面场景 | 日期星期、逐秒刷新、封面模糊背景、隐藏状态栏 |
| Music widget | `/music-list/music-widget/` | 小组件 / 桌面控制 | Default 与 Colorful、三种尺寸、小组件内播放控制 |
| Now playing | `/music-list/now-playing/` | 播放 / 歌单 | MusicKit 连接说明、上一首/播放暂停/下一首、喜欢、最近与推荐歌单 |
| Support | `/music-list/support/` | 排障 / 恢复购买 | 音乐权限、队列为空、试用结束、小组件刷新、恢复买断 |
| Privacy | `/music-list/privacy/` | 信任 | MusicKit 访问范围、系统播放器、无账号、购买经 Apple |

- Vlog（2027-01-01，10 篇 × 3 语）：翻牌时钟与 Apple Music、音乐小组件、正在播放、控件快捷操作、封面模糊背景、最近播放与推荐歌单、喜欢同步、小中大尺寸选择、MusicKit 权限隐私、桌面音乐工作流；严格区分系统播放器与 MusicKit 访问范围。
- 内容边界：内置数字时钟字体与逐秒刷新、日期与星期、封面模糊背景、隐藏状态栏、MusicKit 连接页文案、系统播放器、最近播放回退到个人推荐、心形走 Apple Music ratings 接口、Default/Colorful 小组件各支持 small/medium/large、MusicControlIntent、试用按收听次数与一次性买断 `com.indie.musicist.lifetime`，均来自 1.1.2 源码；不写价格与评分。
- 截图：取自 `2026-12-04/appstore-asc-final12/iPhone` 的三张 6.9 英寸界面图，裁去模拟设备边框；三种语言共用简体界面截图（`screen_fallback: zh-hans`）。
- 作品集：`tools/hub.json` 的 `music-list` 卡片已指向 `/music-list/` 与 `/music-list/zh-hans/`。

### PickPix 回声相册（`/pickpix/`）

- 语言：English `/pickpix/`、简体 `/pickpix/zh-hans/`、Tiếng Việt `/pickpix/vi/`；共 21 页。
- 语言依据：App 2.4.0 的 `knownRegions` 与两份 `xcstrings` 只有 en、zh-Hans、vi，App Store 语言列表亦为 EN / ZH / VI；不做繁体页面。
- 页面映射：

| 页面 | 英文 URL | 主要意图 | 页面承诺 |
|---|---|---|---|
| Home | `/pickpix/` | 品牌 / 场景 | 随机抽一组、滑动保留删除、空白相簿与连拍、相关照片 |
| Photo cleanup | `/pickpix/photo-cleanup/` | 核心整理动作 | 一组照片、两向滑动、保留撤销、收藏确认、空白与连拍清理 |
| Random review | `/pickpix/random-photo-review/` | 回顾入口 | 随机/今日/月份/类型/相簿五组、月份未回顾数量、回顾日历与年份进度 |
| Photo albums | `/pickpix/photo-albums/` | 相簿管理 | 全部/连拍/空白三入口、每个相簿的回顾进度、加入相簿或新建 |
| Related photos | `/pickpix/related-photos/` | 近重复清理 | 同一天或同一地点聚合、连拍留一删其余、地点在地图中打开 |
| Support | `/pickpix/support/` | 排障 | 相册权限、iCloud 下载、每日免费组数、恢复 Pro、最近删除 |
| Privacy | `/pickpix/privacy/` | 信任 | PhotoKit 读写范围、iCloud 按需下载、删除走系统、买断经 Apple |

- 内容边界：随机抽取与去重采样、每轮张数配置、左滑保留与滑动删除、收藏删除确认、震动反馈、五类回顾分组、按月份与相簿的未回顾数量、回顾日历与按拍摄年份进度、连拍组「留一删其余」、空白相簿批量删除、相簿搜索与新建、地点回顾与地图打开、每日免费组数与 `com.photoorganizer.pro.lifetime` 买断，均来自 2.4.0 源码与 `Localizable.xcstrings`；不写价格与评分。
- 截图：取自 `screenshots/6.9inch/{en,zh-Hans,vi}` 的真实界面；越南语缺 albums/albumDetail/albumsEmpty/unfiled 四张，按 `screen_fallback: en` 回退。
- 作品集：`tools/hub.json` 的 `pickpix` 卡片已指向 `/pickpix/` 与 `/pickpix/zh-hans/`。

### 新 App 接入清单

1. 在 `tools/apps/<id>/` 写 `app.json`、`assets.json` 与各语言 `content/*.py`，`base_path` 必须是 `/<id>/`；
2. 截图统一缩放到 720 宽并登记 `screens` 的宽高；所有 `img` 必须有 alt 与 width/height；
3. 运行 `prepare_app_assets.py`、`build.py`、`check_site.py`；
4. 在 `tools/hub.json` 增加 `localPath`（en / zh-hans）与 `cta`，并更新本文件的页面映射与语言范围；
5. 每个语言的 title 与 description 必须在该语言全站唯一，title ≤70 字符、description ≤180 字符。

## 12. 月度产出与维护节奏

站点已有 511 个 HTML 页面（含 404），功能落地页与主要 Vlog 栏目已覆盖完毕。**不再新增功能落地页**，后续产出以「信息型内容 + 已有页优化」为主，目标是把真实查询词转化为 App Store 下载，而不是靠页面数量堆流量。

### 口径与节奏

- **每月 5–10 个新 URL**：约 2 个独立选题 × 该站 3–5 种语言 = 6–8 页。若按「独立选题」计 5–10 个，对应 15–40 个 URL，属于加速档，需先确认收录率与转化。
- **为什么不是每天更新**：没有「更新频率」排名因子，sitemap 的 `lastmod` 只是抓取提示；站点 HTML 为 `max-age=0, must-revalidate`，频繁改动反而造成缓存与索引抖动。只在有真实信息增量或事件触发时改动。
- **事件驱动当天改**：App 版本功能、App Store 名称/链接/地区、价格与订阅披露、法务原文、域名或 canonical 有变化，以及发现 404 或索引异常。

### 已完成与后续选题池

| 月份 | 站点 | 内容 | 新增 URL |
|---|---|---|---|
| M1（2027-01-01 已完成） | Modii | `guides/how-to-read-your-recovery-score/`、`guides/apple-watch-sleep-stages-explained/` | 2 × 4 语 = 8 页 |
| M2（待 GSC 数据校正） | HiFocos | 首次建 Vlog 栏目：flip-lock 如何判定失守、三种专注模式怎么选 | 2 × 4 语 = 8 页 |
| M3（待 GSC 数据校正） | HabitKit 或 PX Clock | HabitKit：周末节律与暂停不断连续 / 活力值规则；PX Clock：锁屏时钟组件 / 24 小时制与待机布局 | 4 语 × 2 = 8 页，或 5 语 × 1 = 5 页 |

M2 起所有选题以 Search Console 的真实查询词为准；优先级按「搜索需求确定性 × 主题集群完整度 × 到 App Store 的转化潜力」，不按 App 数量平均分配。HiFocos、PickPix、MoAppDev 目前尚无 Vlog 栏目，是后续可补齐的内容缺口。

### 每月固定动作（不占新页配额）

1. **每周一次**：看 GSC 的查询词、展示、点击、平均排名、索引覆盖率。
2. **每月优化 2–3 个已有页**：只挑平均排名 11–30 且 CTR 偏低的词，改 title / description / FAQ，优先改旧页而非造新页。
3. **核对一次商店事实**：App 名称、链接、上架地区、订阅披露与法务原文；有变化才同步对应页面。
4. **跑一次全量检查**：`python3 tools/build.py` + `python3 tools/check_site.py`，要求 0 error，再提交推送。

### 准入、验收与止损阈值

- **准入**：每页独立回答一个具体问题，有真实功能细节和真机截图、四语同步、带 FAQ 与指向对应产品页的描述性内链，不触碰第 8 节内容护栏。
- **放量信号**：新页上线 4–8 周后收录率 ≥ 70%，且至少 1 个选题进入前 30 名 → 下月维持或小幅加量。
- **止损信号**：新页收录率 < 70%，或上线 90 天 0 展示的页面占比 > 50% → 停止加页，回头收缩、合并或重写已有页。
- **单页诊断**：某页连续 3 个月 0 展示 → 先查收录与搜索意图匹配，不要机械改标题；某词平均排名 11–30 且 CTR 偏低 → 优先改现有页。
- **禁止**：改 slug 不做 301、只改一种语言、同一篇内容换词批量复制。
