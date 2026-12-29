# Xiaowei Dev 作品集与 Modii 官网 SEO 关键词与页面规划

规划日期：2026-12-29

适用范围：

- 根域名 `xiaoweidev.app` 的中英双语开发者作品集（2 个页面）；
- `modii/` 下的 English / 简体中文 / 繁體中文 / 日本語四语官网（56 个本地化页面）。

当前正式域名为 `https://xiaoweidev.app`，canonical、hreflang、OG URL、JSON-LD 和 sitemap 已按该域名生成。以后如果更换域名，修改 `tools/config.json` 的 `origin`，重新运行 `python3 tools/build.py` 和 `python3 tools/check_site.py`，再提交推送。

## 1. 研究范围与结论

本轮采用定性关键词研究：查看同类的恢复、HRV、睡眠、准备度和健康趋势产品如何组织页面、解释概念和描述订阅，再回到 Modii 当前 App 功能与品牌语气，确定自己的页面角度。**没有使用付费关键词工具，因此没有搜索量、难度或 CPC 数据；本文件不提供虚构的搜索量。**

当前策略：

1. 六个功能落地页分别对应一个独立主题和搜索意图，不互相替换，也不做“同一关键词多城市/多型号”的 doorway pages。
2. 两个指南页承接信息型搜索，分别解释 HRV 和 recovery/readiness 的区别，再自然连接到产品页。
3. 首页承接品牌词与“recovery + sleep + daily rhythm”这一类组合认知，并作为全站链接中枢。
4. 根域名是“开发者 + 应用作品集”的品牌页，承接 Xiaowei Zhuang 个人品牌与各 App 名称；它不替代各应用的 App Store 页面。
5. Pricing、Support、Privacy、Terms 不当作关键词页，主要承担转化、信任和合规功能。
6. 四语不是英文页的机械复制：标题、H1、描述、FAQ 与正文按语言重写，但每个语言的页面职责、slug 和互链关系一致。
7. 不写“best / 最好 / 第一 / 最高”等排名声明，因为当前没有可验证的第三方排名依据。也不写精确价格、评级、评论数、用户数或免费试用。

## 2. 站点架构与搜索意图

| 页面 | 英文 URL | 主要意图 | 页面承诺 |
|---|---|---|---|
| Developer portfolio | `/` | 开发者品牌 / 作品集 | Xiaowei 的独立应用作品集，导览 8 款应用 |
| Developer portfolio (zh-Hans) | `/zh-hans/` | 中文开发者品牌 / 作品集 | 同一作品集的中文入口；应用名跟随当前中区商店 |
| Home | `/modii/` | 品牌、组合认知 | 一天里的恢复、睡眠和小节奏，被安静地读成一个整体 |
| Recovery tracker | `/modii/recovery-tracker/` | 商业调查 / 功能理解 | 一个恢复分数，以及分数背后的信号和当天行动提示 |
| HRV tracker | `/modii/hrv-tracker/` | 商业调查 / 知识补充 | HRV 要与睡眠、静息心率和自身基线一起读 |
| Apple Watch sleep tracker | `/modii/apple-watch-sleep-tracker/` | 商业调查 / 设备场景 | 从时长和评分进入睡眠阶段、七晚节奏、夜间体征 |
| Readiness score | `/modii/readiness-score/` | 概念比较 / 商业调查 | readiness 是什么，以及 Modii 为什么把日读数叫作 Recovery |
| Health trends | `/modii/health-trends/` | 商业调查 / 功能理解 | 7 天看当下，Pro 看 30/90/365 天的更长节奏 |
| Daily health goals | `/modii/daily-health-goals/` | 习惯 / 功能理解 | 四件小事、Day Knot 与 Perfect Day |
| Guides | `/modii/guides/` | 信息入口 | 用更安静的方式理解身体信号 |
| What is HRV? | `/modii/guides/what-is-hrv/` | 信息型 | HRV 的定义、变化原因、基线与正确读法 |
| Recovery vs. readiness | `/modii/guides/recovery-vs-readiness/` | 信息型比较 | 两个标签的相同点、差异与比较对象 |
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

当前两篇指南：

1. `guides/what-is-hrv/` — What is HRV? A calm guide to heart rate variability.
2. `guides/recovery-vs-readiness/` — Recovery vs. readiness: what’s the difference?

后续若要扩到 2–4 篇，优先考虑以下信息型主题：

- “How to read your recovery score” — 面向已经下载但还不确定如何理解分数的用户。
- “Apple Watch sleep stages, explained calmly” — 承接睡眠阶段与夜间体征的问题，链接到睡眠产品页。
- “What a personal health baseline means” — 承接个人基线、长期趋势与 Pro 的 30/90/365 天历史。

新增指南前先确认：

- 与现有页面有独立的搜索意图和独有正文，不重写同一篇内容；
- 至少提供一个新的解释角度或具体例子；
- 在四语中同步新增，更新 sitemap、hreflang、指南首页与相关页面；
- 更新 `PAGE_META`、四份内容文件和内部链接；
- 不把指南 hub 当作关键词堆砌页。

## 5. 内部链接设计

当前内部链接路径：

- 根作品集：顶部导航的 Apps / Modii / Contact；Modii 深绿色卡片指向 `/modii/`（中文页指向 `/modii/zh-hans/`）；其余卡片指向 App Store；中文/英文切换。
- 根作品集与 Modii 之间目前是作品集 → Modii 的单向入口；未来如果希望从 Modii 页面回到作品集，可在 Modii 全站导航增加 “Studio” 链接。
- Modii 全站 header：Features（首页功能区）、Guides、Pricing、Support。
- 全站 footer：6 个功能页、Guides、Pricing、Support、App Store、Privacy、Terms。
- 首页功能卡片：分别指向 6 个功能页。
- 首页 FAQ、Pro 区块、隐私区块：分别指向 Pricing、Privacy 等信任页面。
- 每个功能页底部有 3 个相关页面卡片，包含 HRV、Readiness、Trends、Sleep、Goals 及指南之间的交叉链接。
- 每篇指南有目录、3 个相关页面卡片、指南 hub 面包屑和全站 footer。
- 注意：相关卡片和功能卡片是“补充路径”，正文仍然必须独立回答本页问题，不能只靠链接堆词。

当前锚文本是描述性的，避免全站重复同一个 “click here”。四语各自本地化，不把英文页的导航词直接复制到中日文页面。

## 6. 页面与结构化数据

Modii 的 56 个页面与根作品集的 2 个页面均已输出：

- 唯一 `<title>` 与 meta description；
- 单一 H1，以及按内容层级组织的 H2/H3；
- 自引用 canonical；
- Modii：4 个语言 alternate + `x-default`；作品集：`en`、`zh-Hans` + `x-default`；
- Modii 页面：WebPage / Organization / WebSite / SoftwareApplication 基础结构化数据；
- 作品集：WebSite / Person / WebPage / ItemList（8 个 SoftwareApplication）；
- 有 FAQ 的页面输出 FAQPage；
- 面包屑 URL、BreadcrumbList（Modii）；作品集通过顶部导航与卡片链接导览；
- 指南页额外输出 Article，带发布日期与修改日期；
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
- `modii/sitemap.xml` 有 56 个 URL；`sitemap-hub.xml` 有 2 个 URL；根 `sitemap.xml` 是包含这两份子 sitemap 的索引；根 `robots.txt` 指向根索引。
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
- 新指南上线后更新指南 hub、相关页面和 sitemap。
- 若修改 slug，必须补 301 重定向并重建 sitemap/hreflang；不要静默改地址。
- 若引入分析、广告、客服或外部嵌入，同步更新隐私声明、CSP、Cookie 说明与这项清单。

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
