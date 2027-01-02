# WebsitePages

Xiaowei 的开发者作品集与 Modii 官网。根目录是 **Xiaowei's Indie Dev Studio** 中英双语作品集，收录 8 款应用；Modii 的独立四语官网位于 `modii/`。

当前正式地址：

- 开发者作品集（English）：<https://xiaoweidev.app/>
- 开发者作品集（简体中文）：<https://xiaoweidev.app/zh-hans/>
- Modii（English / 简体中文 / 繁體中文 / 日本語）：<https://xiaoweidev.app/modii/>

`xiaoweidev.app` 已接入 Cloudflare；`tools/config.json` 中的 `origin` 已是该地址，canonical、`og:url`、JSON-LD、sitemap 和 robots 均按正式域名生成。

![开发者作品集桌面预览](docs/preview/portfolio-desktop.jpg)

[查看作品集移动端预览](docs/preview/portfolio-mobile.jpg)

## 现在有什么

- 根目录是**双语开发者作品集**：English（`/`）与简体中文（`/zh-hans/`），共 2 个可收录页面。
- 作品集收录 **8 款应用**：Modii、TaSe、Music-list、HabitKit、HiFocos、PX Clock、MoAppDev、PickPix；每款都有图标、当前 App Store 名称、简介与跳转。
- Modii 在作品集中使用深绿色卡片，点击进入它的独立官网；其余应用直接前往 App Store。
- Modii 品牌官网：四语 **164 个本地化页面**（每语 41 页），位于 `/modii/` 下。
- 7 个独立 App 官网共 **344 个本地化页面**：HabitKit 80、PX Clock 95、TaSe 57、Music-list 51、HiFocos 28、PickPix 21、MoAppDev 12；其中 HabitKit、PX Clock、TaSe、Music-list 各含 10 篇 Vlog。
- 根 `sitemap.xml` 是索引，包含 `sitemap-hub.xml`（2 个作品集 URL）、`modii/sitemap.xml`（164 个 Modii URL）与 7 个独立 App 站点的 sitemap。
- 404 页面保持 `noindex`；作品集、Modii 与各 App 页面均可被检索。
- 图片、CSS、favicon、PWA 图标、Modii 四语 OG 图与作品集中英 OG 图均已生成并提交。
- 站点不设置广告或分析 JavaScript，也不加载第三方字体、CDN 或外部脚本。

当前全站共 **511 个 HTML 页面**（含 404），最近一次生成与校验：2027-01-01。作品集联系邮箱：`zhuangxiaowei_dev@163.com`。Modii 支持邮箱：`knowtimefeeback@163.com`。

## 开发者作品集

| App | 英文页面名称 | 中文页面名称 | 点击卡片前往 |
|---|---|---|---|
| Modii | Modii | Modii | `/modii/` / `/modii/zh-hans/` |
| TaSe | TaSe | TaSe记账 | App Store |
| Music-list | Music-list | Music-list | App Store |
| HabitKit | HabitKit | 随手点点 | App Store |
| HiFocos | HiFocos | HiFocus | App Store |
| PX Clock | PX Clock | 破晓时钟 | App Store |
| MoAppDev | MoAppDev | MoAppDev | App Store |
| PickPix | PickPix | 回声相册 | App Store |

说明：

- 作品集内容来自 `/Users/zhuangxiaowei/Projects/xiaoweidev-site`（2026-12-29 导入）。导入时按当前 App Store 核对了名称与链接：HiHabit → HabitKit、HiFocus → HiFocos、X Clock → PX Clock、Memory Gacha → PickPix、MoAppDev 的完整商店名称也有更新。
- **MoTip 已移除**：它的 App Store 链接返回 404，美区、中区、英区、日区均查不到。待它重新上架且有有效链接后再加回。
- 中文页在应用可于中区商店查到时使用当前中区品牌名；不在中区的应用保留国际名称。
- 作品集页 JSON-LD 使用各语言更完整的 App Store 名称；卡片显示简洁品牌名。
- 根页作品集使用当前 App Store 图标；Modii 使用 Quiet Instrument 项目里的新版图标。原始国内站目录未修改。

## Modii 官网页面

各语言使用相同 slug：

| 页面 | 英文地址 | 说明 |
|---|---|---|
| Home | `/modii/` | 品牌首页，连接 6 个功能页、2.1 新功能、Vlog 与指南 |
| Recovery tracker | `/modii/recovery-tracker/` | 恢复分数、Apple Health 信号、个人基线 |
| HRV tracker | `/modii/hrv-tracker/` | HRV 与睡眠、静息心率、趋势的关系 |
| Apple Watch sleep tracker | `/modii/apple-watch-sleep-tracker/` | 睡眠时长、评分、阶段、夜间体征、七晚节奏 |
| Readiness score | `/modii/readiness-score/` | Readiness 与 Modii 的 Recovery 命名关系 |
| Health trends | `/modii/health-trends/` | 7 天视图与 Pro 的 30/90/365 天历史 |
| Daily health goals | `/modii/daily-health-goals/` | 步数、活动、饮水、日照，Perfect Day 与 Day Knot |
| Guides | `/modii/guides/` | 指南首页 |
| What is HRV? | `/modii/guides/what-is-hrv/` | HRV 入门指南 |
| Recovery vs. readiness | `/modii/guides/recovery-vs-readiness/` | 两个概念的区别 |
| How to read your recovery score | `/modii/guides/how-to-read-your-recovery-score/` | 恢复度分数的参照基线、信号明细与常见误读 |
| Apple Watch sleep stages, explained | `/modii/guides/apple-watch-sleep-stages-explained/` | 清醒/REM/核心/深睡与夜间体征的语境读法 |
| Vlog | `/modii/vlog/` | Vlog 列表，慢读身体信号 |
| Reading HRV | `/modii/vlog/reading-hrv/` | Vlog 首篇：HRV 入门、个人基线，以及如何在 Modii 查看 HRV |
| HRV and sleep | `/modii/vlog/hrv-and-sleep/` | 睡眠与 HRV：一夜没睡好如何影响晨间读数，睡眠时长与规律如何补上上下文 |
| HRV and training | `/modii/vlog/hrv-and-training/` | 训练与 HRV：高强度训练后的延迟反应，如何读训练后的第二天 |
| HRV and stress | `/modii/vlog/hrv-and-stress/` | 压力与 HRV：忙碌的一天不是诊断，如何把 HRV 当作文脉线索而非压力评分 |
| How to measure HRV | `/modii/vlog/how-to-measure-hrv/` | 测量 HRV：时间、休息、姿势与设备差异，为什么条件比单次数字更重要 |
| HRV baseline | `/modii/vlog/hrv-baseline/` | HRV 基线：一个数字、七天与更长的时间窗口，如何建立个人参照 |
| Four mornings | `/modii/vlog/four-kinds-of-morning/` | 四个早晨：同样的 HRV、静息心率与睡眠信号，不同的含义 |
| Body over time | `/modii/vlog/body-over-time/` | 身体，不只看今天：今天的活动与三十天视角 |
| What a week shows | `/modii/vlog/what-a-week-shows/` | 一周能看见什么：七天的恢复与睡眠形状 |
| Four small things | `/modii/vlog/four-small-things/` | 四件小事：Perfect Day、Day Knot 与安静的日常节律 |
| On the wrist | `/modii/vlog/on-the-wrist/` | 手腕上：Apple Watch 上的恢复度、睡眠与 Perfect Day |
| Steps and distance | `/modii/vlog/steps-and-distance/` | 步数与距离：步数、距离与七天的步行节奏 |
| Movement and exercise | `/modii/vlog/movement-and-exercise/` | 活动与锻炼：活动分钟、锻炼分钟与什么才算训练 |
| Health data and daily attention | `/modii/vlog/health-data-and-daily-attention/` | 健康数据与每日关注：健康信号和每日目标如何构成一天的两半 |
| Resting heart rate and recovery | `/modii/vlog/resting-heart-rate-and-recovery/` | 静息心率与恢复读数的关系 |
| Sleep score and stages | `/modii/vlog/sleep-score-and-stages/` | 睡眠评分与阶段在一天中的读法 |
| Sleep consistency | `/modii/vlog/sleep-consistency/` | 作息一致性比单晚时长更能说明什么 |
| What moves your recovery score | `/modii/vlog/what-moves-your-recovery-score/` | 哪些日常因素会推动恢复度分数 |
| Score vs. how you feel | `/modii/vlog/score-vs-how-you-feel/` | 分数与自我感受不一致时如何理解 |
| Apple Health privacy | `/modii/vlog/apple-health-privacy/` | 健康数据留在设备、不上传的边界说明 |
| Water logging habit | `/modii/vlog/water-logging-habit/` | 饮水记录与提醒如何融入每日目标 |
| Perfect Day, streaks and awards | `/modii/vlog/perfect-day-streaks-and-awards/` | Perfect Day、连续与徽章的奖励逻辑 |
| Outdoor route recording | `/modii/vlog/outdoor-route-recording/` | iPhone 户外路线记录与 Pro 入口 |
| Night vitals explained | `/modii/vlog/night-vitals-explained/` | 夜间呼吸率、手腕温度、血氧等体征解读 |
| Pricing | `/modii/pricing/` | Monthly / Annual / Lifetime，无硬编码价格 |
| Support | `/modii/support/` | 联系邮箱与常见问题 |
| Privacy | `/modii/privacy/` | App 内隐私政策原文 + 本网站说明 |
| Terms | `/modii/terms/` | App 内使用条款原文 + 本网站说明 |

其他语言把 `/modii/` 换成 `/modii/zh-hans/`、`/modii/zh-hant/` 或 `/modii/ja/`。根目录的作品集是另一组页面，不属于 Modii 的 sitemap。

Modii 首页的“2.1 新功能”区展示四语每日目标详情、饮水记录与提醒、步数与路线截图；首页文案与 Pro 列表同步加入 iPhone 户外路线记录。

Vlog 的 HRV 系列把主题与产品串联起来：首篇是入门，之后分别从睡眠、训练、压力、测量条件与个人基线五个角度展开。Issue 02 再从四个早晨、身体长期视角、一周形状、每日四件小事、Apple Watch、步数与距离、活动与锻炼，以及健康数据与每日关注八个角度写作。Issue 03 再补十条：静息心率、睡眠评分与阶段、作息一致性、恢复度分数成因、分数与感受、Apple Health 隐私、饮水记录、Perfect Day 与徽章、户外路线记录、夜间体征。每篇正文都链接到 HRV 与恢复度页面，结尾提供 FAQ、相关阅读和 App Store 下载；HRV 追踪页的 FAQ 也回链到 Vlog 文章。所有 Modii 页面的 `SoftwareApplication` 结构化数据列出 Recovery、HRV、Sleep、Readiness、Insights、Daily goals，`description` 明确包含 HRV、静息心率与睡眠；文章使用 `BlogPosting`，并关联 Modii 应用与关键词。

指南现有 4 篇：HRV 入门、恢复度与准备度之辨，以及 2027-01-01 新增的「如何阅读恢复度分数」与「Apple Watch 睡眠阶段解读」。指南是操作型参考，与 Vlog 的叙事角度区分；Guides 列表由 `GUIDE_KEYS` 自动列举，使用 `Article` 结构化数据。

Vlog 配图素材库位于 `modii/assets/img/library/`：完整界面已按现有命名放入 `screens/<locale>/`，可直接作为文章 `hero_screen`；局部特写、四语 alt 文本、数值场景与尺寸说明见该目录的 `README.md` 和 `manifest.json`。

Vlog 文章正文支持可选的 `figures` 列表：内容模块只写 `image`（素材名）、`caption` 与可选 `layout`，构建器从 `manifest.json` 读取路径、宽高与四语 alt，并输出 `<figure class="article-figure">`。现有文章已经用 `partial-*` 局部截图作为正文插图。

![Modii 官网桌面预览](docs/preview/home-desktop.jpg)

![Modii Vlog 桌面预览](docs/preview/vlog-desktop.jpg)

![Modii Vlog Issue 02](docs/preview/vlog-issue-02.jpg)

## 目录结构

```text
WebsitePages/
  index.html                 开发者作品集（English）
  zh-hans/index.html         开发者作品集（简体中文）
  404.html                   404，noindex
  robots.txt, sitemap.xml    根 sitemap 索引
  sitemap-hub.xml            作品集 sitemap
  _headers, _redirects       Cloudflare 头部与跳转
  assets/
    hub.css                  作品集样式
    hub-apps.css             由 tools/build.py 根据 hub.json 生成
    vlog.css                 各 App 站 Vlog 栏目的共享样式
    img/apps/                各 App 图标
    img/og/portfolio-*.jpg   作品集中英 OG 图
    img/favicon*、apple-touch-icon.png
  docs/
    SEO-KEYWORDS.md          关键词、意图映射、月度产出与上线检查
    preview/                 README 用截图
  modii/
    index.html               英文首页
    ...
    sitemap.xml              164 个 Modii 页面的多语言 sitemap
    guides/                  4 篇指南（每语一份，见上表）
    vlog/                    Vlog 列表 + 24 篇文章（每语一份，见上表）
    site.webmanifest
    assets/
      css/site.css
      img/screens/<locale>/  页面与画廊截图（WebP）
      img/library/           Modii Vlog 截图素材库（四语完整界面、局部特写、manifest 与总览）
      img/hero/<locale>/     首页裁切设备图、Watch 卡片
      img/og/<locale>.jpg    Modii OG 分享图
      icons/                 favicon、PWA、Apple Touch 图标
  <app-id>/                  7 个独立 App 官网与各自的 sitemap.xml
  tools/
    build.py                 静态站生成器（Modii 与作品集）
    appsite.py               独立 App 站生成器（含 vlog_hub / vlog_post）
    check_site.py            链接、SEO、JSON-LD、sitemap 检查
    prepare_assets.py        从 Modii 上架图生成网页素材
    prepare_app_assets.py    从各 App 上架图生成图标、截图与 OG 图
    extract_legal.py         从 Swift 源提取八篇法务文案
    config.json              Modii origin、base path、邮箱、四语配置
    hub.json                 作品集文案、应用列表、颜色、链接
    content/                 Modii 四语内容（en / zh_hans / zh_hant / ja）
    apps/<app-id>/           各独立 App 的 app.json、assets.json 与多语内容
    legal/legal.json         Modii 四语隐私政策与使用条款原文
```

`_redirects` 把 `/tools/*`、`/docs/*` 和 `/README.md` 指向 `/modii/`，避免部署后把生成器与说明当作页面直接浏览。它们仍可在 GitHub 仓库中查看。

## 本地预览

需要 Python 3.9+。生成 HTML 只用标准库。

```bash
python3 tools/build.py
python3 tools/check_site.py
python3 -m http.server 8099 --bind 127.0.0.1
```

然后打开：

- `http://127.0.0.1:8099/` — 作品集 English
- `http://127.0.0.1:8099/zh-hans/` — 作品集简体中文
- `http://127.0.0.1:8099/modii/`
- `http://127.0.0.1:8099/modii/zh-hans/`
- `http://127.0.0.1:8099/modii/zh-hant/`
- `http://127.0.0.1:8099/modii/ja/`

`tools/check_site.py` 需要 `lxml`。如果环境里没有：

```bash
python3 -m pip install --user lxml
```

检查范围包括 511 个 HTML 文件、内部链接和资源、图片宽高与 alt、标题与描述、hreflang、JSON-LD、FAQ、sitemap、法务原文一致性和根文件。Modii 的期望页数由 `build.PAGE_META` 动态读取，新增指南或 Vlog 不需再改 `check_site.py`。当前版本通过；首页导航与四语 Vlog 页面另在 Chrome 引擎中复核，390 / 768 / 1024 / 1440 px 下无横向溢出。

## 更换域名（以后）

1. 打开 `tools/config.json`，把 `origin` 改为新地址，例如 `https://newdomain.com`。不要加路径，不要以 `/` 结尾。
2. 保留 `"base_path": "/modii/"`；Modii 的路径结构按这个子目录设计；根作品集与域名根目录对应。
3. 重新生成并检查：

```bash
python3 tools/build.py
python3 tools/check_site.py
```

4. 提交并推送：

```bash
git add -A
git commit -m "Update website origin"
git push origin main
```

5. 在 Cloudflare 自定义域名中绑定新域名，并确认 `websitepages` 项目使用的是 `main` 分支。

域名改变后，至少需要更新的是：根作品集与 Modii 页面的 canonical、hreflang、`og:url`、JSON-LD 内的绝对 URL、`sitemap-hub.xml`、`modii/sitemap.xml`、根 `sitemap.xml`、`robots.txt`。这些都由构建器从 `origin` 重新生成，不要手动改 HTML。

## 修改与维护

### 开发者作品集

唯一数据源是 [`tools/hub.json`](tools/hub.json)：

- `site`：作品集名称、文案、导航、联系邮箱、两种语言的 title/description、语言切换。
- `apps`：8 款应用的 `id`、显示名称、完整商店名称、简介、App Store 链接、本地路径、图标、主题与品牌色。
- 修改后运行 `python3 tools/build.py`，会重新生成：
  - `/index.html` 与 `/zh-hans/index.html`
  - `/assets/hub-apps.css`
  - `/sitemap-hub.xml`
  - 根 `sitemap.xml` 的子 sitemap 列表
  - `_headers` 等根文件

新增或移除应用时：

- 把图标放到 `assets/img/apps/`，并核对 `icon` 字段；
- 确认 App Store 链接当前有效，名称是海外商店的当前名称；
- `MoTip` 目前没有有效商店页，不要在没有新链接的情况下加回；
- 修改后重新生成、检查、提交推送。卡片名称、颜色、跳转与 JSON-LD 都会从数据生成。

注意：

- App Store 名称、价格、可用地区会变化；每次更新作品集前应重新核对。当前文案与图标按 2026-12-29 的商店信息更新。
- 若 `xiaoweidev.cn` 继续以相同语言内容在线，两个域名会产生重复作品集页面。若希望 `.cn` 继续作为中文主站、`.app` 只做海外入口，建议后续在 Cloudflare 或 `.cn` 侧设置 canonical / 301 或跨域 hreflang，避免两边抢同一批词。
- 根作品集当前是 `index,follow`，并且已加入 `sitemap-hub.xml`。如果之后只希望它做导航入口，可把它改成 `noindex` 并从 sitemap 移除。

### Modii 四语内容

- `tools/content/en.py`
- `tools/content/zh_hans.py`
- `tools/content/zh_hant.py`
- `tools/content/ja.py`

每个模块包含：

- `UI`：Modii 全站共享的按钮、导航、页脚、无障碍与提示文案。
- `PAGES`：16 个页面的 title、description、H1、正文、FAQ、关联页面等。

`tools/build.py` 会检查四个文件拥有相同的 UI keys 与页面集合。修改文案时不要只改一种语言。若需要新增 Modii 页面，要同时修改 `tools/build.py` 的 `PAGE_META`、四份内容模块，并在 `docs/SEO-KEYWORDS.md` 补充关键词与链接计划。

正文支持 `*斜体*`，也支持 `[页面名](page:key)` 形式的内部链接；`key` 必须是 `PAGE_META` 中已有的页面。构建器会按照当前语言生成正确前缀的 URL，例如 `[HRV 追踪](page:hrv-tracker)`。

内容护栏：

- Modii 是 wellness 工具，不是医疗器械；不写诊断、治疗或医疗效果。
- 不写未验证的 App Store 评分、评论数、用户数、精确价格、免费试用或“最好/第一”等说法。
- 当前 Modii 版本**没有免费试用**；有关订阅和一次性购买的说明必须保留月订阅、年订阅、终身版、自动续订、取消、删除 App 不影响订阅、恢复购买以及“价格以 App Store 购买页为准”。
- 当前版本不要求账号，健康数据在本机处理，不上传到 Modii 服务器；涉及隐私的表述必须以 `tools/legal/legal.json` 为准。
- 作品集只列出有有效链接的应用；不要加入已下架或不存在的 App。

### Modii 法务页面

隐私政策与使用条款的正文来自 Modii App 的 `QuietLegalView.swift`，不是网站另写的版本。重新提取：

```bash
python3 tools/extract_legal.py /path/to/Modii/Quiet/Paywall/QuietLegalView.swift
python3 tools/build.py
python3 tools/check_site.py
```

网站专属的“关于本网站”说明位于各语言 `PAGES["privacy"]` / `PAGES["terms"]` 的 `website_notice` 中；法务正文不要手改 HTML。数据更新后，`tools/check_site.py` 会逐段比对 HTML 与 `legal.json`。

### 图片

已生成的 WebP/PNG/JPG 都提交在仓库中。Modii 的原始 App Store PNG 体积约 149 MB，不应加入仓库。

Modii 图片如需从上架图重新生成：

```bash
python3 tools/prepare_assets.py \
  --screenshots /path/to/Modii/Docs/2026-12-28/app-store/screenshots \
  --icon /path/to/Modii/Modii/Assets.xcassets/AppIcon.appiconset/1024.png
```

依赖 `Pillow` 与 `numpy`。脚本会生成：

- 每语 5 张 iPhone 上架截图的 720px WebP；
- 每语 2 张 Duo 的 900px WebP；
- 每语 2 张 Watch 的 422×514 WebP；
- Modii 首页无标题 iPhone 裁切图（640 / 960px）与透明 Watch 卡片；
- Modii 1200×630 OG 图、favicon、PWA 图标。

作品集图片：

- `assets/img/apps/*.png`：从各 App 当前 App Store 条目下载的图标，已在网页中作为应用卡片图标使用；
- `assets/img/favicon.svg`、`apple-touch-icon.png`：来自 `xiaoweidev-site` 的 X 品牌图标；
- `assets/img/og/portfolio-en.jpg`、`portfolio-zh-hans.jpg`：作品集中英 OG 图。

`tools/prepare_assets.py` 只负责 Modii 图片，不重建作品集图标与 OG；替换这些文件后直接重新运行构建即可。

### 联系邮箱

- 作品集联系邮箱：`tools/hub.json` 的 `site.email`，当前为 `zhuangxiaowei_dev@163.com`。
- Modii 支持邮箱：`tools/config.json` 的 `email`，当前为 `knowtimefeeback@163.com`；它同时控制 Modii 支持按钮、隐私/条款里的 `{email}` token 等页面文本。

## SEO 与实现

- 每页独立 `<title>`、meta description、canonical 和唯一 H1。
- Modii：`en` / `zh-Hans` / `zh-Hant` / `ja` 四种 hreflang，`x-default` 指向英文。
- 开发者作品集：`en` / `zh-Hans` 两种 hreflang，`x-default` 指向英文。
- sitemap 同时为每个 URL 输出语言 alternate。
- Modii JSON-LD：`Organization`、`WebSite`、`SoftwareApplication`、`WebPage`、`BreadcrumbList`、`FAQPage`；指南再加 `Article`。
- 作品集 JSON-LD：`WebSite`、`Person`、`WebPage`、`ItemList`，其中按顺序列出 8 个 `SoftwareApplication`。
- 不输出 `aggregateRating`、评论、虚构报价或优惠。
- Open Graph 与 Twitter Card 使用对应的 1200×630 分享图。
- 根作品集与 Modii 页面均可收录；404 为 `noindex`。
- 页面无 JavaScript；语言切换、Modii 移动菜单与 FAQ 使用原生 `<details>`。
- Modii 图片使用 WebP；作品集使用 PNG 图标与原尺寸 OG JPG。图片均有显式宽高；作品集图标使用 lazy loading。
- CSS 包含系统字体、响应式布局、减少动效支持与较完整的键盘焦点样式。
- CSP、缓存与安全头在 `_headers`；`_redirects` 负责目录跳转。

更详细的关键词映射、内部链接和上线清单见 [docs/SEO-KEYWORDS.md](docs/SEO-KEYWORDS.md)。

## Cloudflare 构建与静态托管（Pages / Workers Static Assets）

这个仓库已经处于“生成后的静态文件可直接托管”的状态。

- Build command：留空即可；内容已提交。
- Build output directory：仓库根目录 `/`。
- 生产分支：`main`。
- 根 `_headers` / `_redirects` 会被 Cloudflare Pages 或 Workers Static Assets 识别。
- 如果之后改用构建命令，使用 `python3 tools/build.py`；该脚本只依赖 Python 标准库。`tools/check_site.py` 与 `tools/prepare_assets.py` 不参与构建，无需在 Cloudflare 构建环境中安装它们的依赖。

**本次没有操作 Cloudflare API、DNS 或项目设置。** `https://xiaoweidev.app` 域名由项目所有者接入；`Workers Builds: websitepages` 检查已运行成功。后续更换域名时仍需按上面的步骤更新配置文件并重新生成。

当前缓存策略：

- HTML / JSON / sitemap：`max-age=0, must-revalidate`。
- 资产路径：`max-age=86400`，带 `stale-while-revalidate`。
- CSS 与图片文件名不含哈希；替换同名资产后，如果浏览器或边缘节点仍在使用旧缓存，需要清理 Cloudflare 缓存或等待 TTL。

## 检查与验收

```bash
python3 tools/build.py
python3 tools/check_site.py
```

当前检查结果（2027-01-01）：

- 511 个 HTML 文件：164 个 Modii 本地化页面（41 页 × 4 语）、344 个独立 App 官网页面（HabitKit 80、PX Clock 95、TaSe 57、Music-list 51、HiFocos 28、PickPix 21、MoAppDev 12）、2 个作品集页面与 404。
- 23,848 个内部链接/资源引用，无缺失。
- 2,096 张页面图片，均有 alt 与宽高。
- 510 个 JSON-LD 块，类型完整。
- 根 sitemap 为索引，包含作品集、Modii 与 7 个独立 App 站点的 sitemap（9 个子 sitemap）。
- 作品集 sitemap：2 个 URL，各 3 个 hreflang。
- Modii sitemap：164 个 URL，每 URL 5 个 hreflang（含 x-default）。
- 各 App sitemap：与对应本地化页面数一致，每条 URL 带该 App 语言集合的 alternates 与 x-default。
- 4 种语言的 Modii 隐私/条款正文与 `legal.json` 逐段一致。
- 每语唯一 title / description；首页与四语 Vlog 页面在 390 / 768 / 1024 / 1440 px 下无横向溢出（Chrome 引擎复核）。
- 根作品集页检查：8 张应用卡片、正确目标、应用名称与 `hub.json` 一致、JSON-LD 应用数量一致。

## 内容规模与维护节奏

站点已覆盖 8 款应用的功能落地页与多语内容，不再新增功能页。后续 SEO 产出以「信息型内容 + 已有页优化」为主：

- **产出节奏**：每月 5–10 个新 URL（约 2 个独立选题 × 该站 3–5 种语言），四语同步；按站点轮转，不以单月批量堆页为目标。选题、验收与止损阈值见 [`docs/SEO-KEYWORDS.md`](docs/SEO-KEYWORDS.md) 第 12 节。
- **固定动作**：每周看一次 Search Console 的查询/点击/索引覆盖率；每月优化 2–3 个已有页（优先平均排名 11–30 的词）；核对一次 App Store 名称、链接、地区与订阅披露。
- **事件驱动更新**：App 版本功能、商店信息、法务原文、域名或 canonical 有变化时当天同步；没有变化时不动网页。
- **新增 Modii 页面**：在 `tools/build.py` 的 `PAGE_META` 注册、四份内容模块补齐同 key 文案、更新 `docs/SEO-KEYWORDS.md`，然后重新 `build.py` + `check_site.py`。`check_site.py` 会自动按 `PAGE_META` 校验页数。

## 已知待办

- App Store Connect 里旧的 Support / Privacy 链接仍可能指向旧地址；可把 Modii 的 Support URL、Privacy Policy URL 和 Marketing URL 更新为：
  - `https://xiaoweidev.app/modii/support/`
  - `https://xiaoweidev.app/modii/privacy/`
  - `https://xiaoweidev.app/modii/`
- 在 Google Search Console 和 Bing Webmaster Tools 验证正式域名，并提交 `https://xiaoweidev.app/sitemap.xml`；上线后以真实查询词校正后续选题。
- 如果 `xiaoweidev.cn` 以同样内容继续在线，需要处理它与 `xiaoweidev.app` 作品集的重复内容关系。
- 若未来加入分析、广告或客服工具，需要同步修改隐私声明、CSP 和相关 Cookie 行为。
- Modii App 本身不在本仓库中；这里只负责官网内容。

## 联系

开发者 / 作品集：`zhuangxiaowei_dev@163.com`<br>
Modii 支持与隐私：`knowtimefeeback@163.com`<br>
App Store：[Modii](https://apps.apple.com/app/id6661028983)
