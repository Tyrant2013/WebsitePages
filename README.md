# WebsitePages

Modii 官网与仓库根站点的静态网站项目。Modii 位于 `modii/`，根目录是网站索引入口。

当前正式地址：

- 网站索引：<https://xiaoweidev.app/>
- Modii：<https://xiaoweidev.app/modii/>

`xiaoweidev.app` 已接入 Cloudflare；`tools/config.json` 中的 `origin` 已是该地址，canonical、`og:url`、JSON-LD、sitemap 和 robots 均按正式域名生成。

![Modii 首页桌面预览](docs/preview/home-desktop.jpg)

## 现在有什么

- 四种语言：English、简体中文、繁體中文、日本語。
- 每种语言 14 个页面：首页、6 个关键词落地页、指南首页、2 篇指南、价格、支持、隐私、使用条款。
- 合计 **56 个本地化页面**，加上根目录站点索引与 404。
- `modii/` 为英文站，`modii/zh-hans/`、`modii/zh-hant/`、`modii/ja/` 为另外三种语言。
- 根目录 `index.html` 只列出站点（`noindex`）；根 `robots.txt` 指向 `sitemap.xml` 索引，`modii/sitemap.xml` 包含全部本地化页面和 hreflang 对应关系。
- 图片、CSS、favicon、PWA 图标、四张 1200×630 OG 图均已生成并随仓库提交。
- 站点不设置广告或分析 JavaScript，也不加载第三方字体、CDN 或外部脚本。

当前生成日期：2026-12-29。App Store ID：`6661028983`。联系邮箱：`knowtimefeeback@163.com`。

## 页面

各语言使用相同 slug：

| 页面 | 英文地址 | 说明 |
|---|---|---|
| Home | `/modii/` | 品牌首页，连接 6 个功能页与指南 |
| Recovery tracker | `/modii/recovery-tracker/` | 恢复分数、Apple Health 信号、个人基线 |
| HRV tracker | `/modii/hrv-tracker/` | HRV 与睡眠、静息心率、趋势的关系 |
| Apple Watch sleep tracker | `/modii/apple-watch-sleep-tracker/` | 睡眠时长、评分、阶段、夜间体征、七晚节奏 |
| Readiness score | `/modii/readiness-score/` | Readiness 与 Modii 的 Recovery 命名关系 |
| Health trends | `/modii/health-trends/` | 7 天视图与 Pro 的 30/90/365 天历史 |
| Daily health goals | `/modii/daily-health-goals/` | 步数、活动、饮水、日照，Perfect Day 与 Day Knot |
| Guides | `/modii/guides/` | 指南首页 |
| What is HRV? | `/modii/guides/what-is-hrv/` | HRV 入门指南 |
| Recovery vs. readiness | `/modii/guides/recovery-vs-readiness/` | 两个概念的区别 |
| Pricing | `/modii/pricing/` | Monthly / Annual / Lifetime，无硬编码价格 |
| Support | `/modii/support/` | 联系邮箱与常见问题 |
| Privacy | `/modii/privacy/` | App 内隐私政策原文 + 本网站说明 |
| Terms | `/modii/terms/` | App 内使用条款原文 + 本网站说明 |

其他语言把 `/modii/` 换成 `/modii/zh-hans/`、`/modii/zh-hant/` 或 `/modii/ja/`。根目录的 `index.html` 是另一个站点索引页，不属于 Modii 的 sitemap。

## 目录结构

```text
WebsitePages/
  index.html, 404.html       根站点索引与 404
  robots.txt, sitemap.xml    根 sitemap 索引
  _headers, _redirects       Cloudflare 头部与跳转
  assets/hub.css             根索引样式
  docs/
    SEO-KEYWORDS.md          关键词、意图映射与上线检查
    preview/                 README 用截图
  modii/
    index.html               英文首页
    ...                      其余语言与页面
    sitemap.xml              56 个页面的多语言 sitemap
    site.webmanifest
    assets/
      css/site.css
      img/screens/<locale>/  页面与画廊截图（WebP）
      img/hero/<locale>/     首页裁切设备图、Watch 卡片
      img/og/<locale>.jpg    OG 分享图
      icons/                 favicon、PWA、Apple Touch 图标
  tools/
    build.py                 静态站生成器
    check_site.py            链接、SEO、JSON-LD、sitemap 检查
    prepare_assets.py        从 Modii 上架图生成网页素材
    extract_legal.py         从 Swift 源提取八篇法务文案
    config.json              origin、base path、邮箱、四语配置
    content/                 四语内容（en / zh_hans / zh_hant / ja）
    legal/legal.json         四语隐私政策与使用条款原文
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

- `http://127.0.0.1:8099/modii/`
- `http://127.0.0.1:8099/modii/zh-hans/`
- `http://127.0.0.1:8099/modii/zh-hant/`
- `http://127.0.0.1:8099/modii/ja/`

`tools/check_site.py` 需要 `lxml`。如果环境里没有：

```bash
python3 -m pip install --user lxml
```

检查范围包括 58 个 HTML 文件、内部链接和资源、图片宽高与 alt、标题与描述、hreflang、JSON-LD、FAQ、sitemap、法务原文一致性和根文件。当前版本通过；另外在 Chrome 引擎中按 390 / 768 / 1440 px 宽度实测全部 56 个页面，无横向溢出。

## 更换域名（以后）

1. 打开 `tools/config.json`，把 `origin` 改为新地址，例如 `https://newdomain.com`。不要加路径，不要以 `/` 结尾。
2. 保留 `"base_path": "/modii/"`；站点结构就是按 Modii 子目录设计的。
3. 重新生成并检查：

```bash
python3 tools/build.py
python3 tools/check_site.py
```

4. 提交并推送：

```bash
git add -A
git commit -m "Configure Modii website origin"
git push origin main
```

5. 在 Cloudflare 自定义域名中绑定新域名，并确认 `websitepages` 项目使用的是 `main` 分支。

域名改变后，至少需要更新的是：页面 canonical、hreflang、`og:url`、JSON-LD 内的绝对 URL、`modii/sitemap.xml`、根 `sitemap.xml`、`robots.txt`。这些都由构建器从 `origin` 重新生成，不要手动改 HTML。

## 修改与维护

### 四语内容

- `tools/content/en.py`
- `tools/content/zh_hans.py`
- `tools/content/zh_hant.py`
- `tools/content/ja.py`

每个模块包含：

- `UI`：全站共享的按钮、导航、页脚、无障碍与提示文案。
- `PAGES`：14 个页面的 title、description、H1、正文、FAQ、关联页面等。

`tools/build.py` 会检查四个文件拥有相同的 UI keys 与页面集合。修改文案时不要只改一种语言。若需要新增页面，要同时修改 `tools/build.py` 的 `PAGE_META`、四份内容模块，并在 `docs/SEO-KEYWORDS.md` 补充关键词与链接计划。

内容护栏：

- Modii 是 wellness 工具，不是医疗器械；不写诊断、治疗或医疗效果。
- 不写未验证的 App Store 评分、评论数、用户数、精确价格、免费试用或“最好/第一”等说法。
- 当前版本**没有免费试用**；有关订阅和一次性购买的说明必须保留月订阅、年订阅、终身版、自动续订、取消、删除 App 不影响订阅、恢复购买以及“价格以 App Store 购买页为准”。
- 当前版本不要求账号，健康数据在本机处理，不上传到 Modii 服务器；涉及隐私的表述必须以 `tools/legal/legal.json` 为准。
- 不使用真实用户数据、伪造证言或未经授权的品牌素材。

### 法务页面

隐私政策与使用条款的正文来自 Modii App 的 `QuietLegalView.swift`，不是网站另写的版本。重新提取：

```bash
python3 tools/extract_legal.py /path/to/Modii/Quiet/Paywall/QuietLegalView.swift
python3 tools/build.py
python3 tools/check_site.py
```

网站专属的“关于本网站”说明位于各语言 `PAGES["privacy"]` / `PAGES["terms"]` 的 `website_notice` 中；法务正文不要手改 HTML。数据更新后，`tools/check_site.py` 会逐段比对 HTML 与 `legal.json`。

### 图片

已生成的 WebP/PNG/JPG 都提交在 `modii/assets/`。原始 App Store PNG 体积约 149 MB，不应加入仓库。

如需从上架图重新生成页面图片：

```bash
python3 tools/prepare_assets.py \
  --screenshots /path/to/Modii/Docs/2026-12-28/app-store/screenshots \
  --icon /path/to/Modii/Modii/Assets.xcassets/AppIcon.appiconset/1024.png
```

依赖 `Pillow` 与 `numpy`。脚本会生成：

- 每语 5 张 iPhone 上架截图的 720px WebP；
- 每语 2 张 Duo 的 900px WebP；
- 每语 2 张 Watch 的 422×514 WebP；
- 首页无标题 iPhone 裁切图（640 / 960px）与透明 Watch 卡片；
- 1200×630 OG 图、favicon、PWA 图标。

`tools/prepare_assets.py` 里的默认路径指向本机的 Modii 仓库，仅用于方便重跑；图片已在仓库中，正常构建不需要这些源文件。

### 支持邮箱

`tools/config.json` 的 `email` 统一控制支持按钮、联系邮箱、隐私/条款里的 `{email}` token 以及结构化数据外的页面文本。当前为 `knowtimefeeback@163.com`。

## SEO 与实现

- 每页独立 `<title>`、meta description、canonical 和唯一 H1。
- `en` / `zh-Hans` / `zh-Hant` / `ja` 四种 hreflang，并设置 `x-default` 指向英文。
- sitemap 同时为每个 URL 输出语言 alternate。
- JSON-LD：`Organization`、`WebSite`、`SoftwareApplication`、`WebPage`、`BreadcrumbList`、`FAQPage`；指南再加 `Article`。
- 不输出 `aggregateRating`、评论、虚构报价或优惠。
- Open Graph 与 Twitter Card 使用每语 1200×630 图。
- 根索引 `noindex`；404 `noindex`；两者都不进入 sitemap。
- 页面无 JavaScript；语言菜单、移动菜单与 FAQ 使用原生 `<details>`。
- 图片使用 WebP、显式宽高、首屏图片 eager、其余 lazy；不使用第三方请求。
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

**本次没有操作 Cloudflare API、DNS 或项目设置。** `https://xiaoweidev.app` 域名由项目所有者接入；2026-12-29 首次推送后的 `Workers Builds: websitepages` 检查成功，正式域名已能返回站点。后续更换域名时仍需按上面的步骤更新配置文件并重新生成。

当前缓存策略：

- HTML / JSON / sitemap：`max-age=0, must-revalidate`。
- 资产路径：`max-age=86400`，带 `stale-while-revalidate`。
- CSS 与图片文件名不含哈希；替换同名资产后，如果浏览器或边缘节点仍在使用旧缓存，需要清理 Cloudflare 缓存或等待 TTL。

## 检查与验收

```bash
python3 tools/build.py
python3 tools/check_site.py
```

当前检查结果（2026-12-29）：

- 58 个 HTML 文件：56 个本地化页面 + 根索引 + 404。
- 2,880 个内部链接/资源引用，无缺失。
- 101 张页面图片，均有 alt 与宽高。
- 56 个 JSON-LD 块，类型完整。
- 56 个 sitemap URL，每 URL 5 个 hreflang（含 x-default）。
- 4 种语言的隐私/条款正文与 `legal.json` 逐段一致。
- 每语唯一 title / description；无横向溢出（Chrome，390 / 768 / 1440 px 实测）。

## 已知待办

- App Store Connect 里旧的 Support / Privacy 链接仍可能指向旧地址；可把 App Store 的 Support URL、Privacy Policy URL 和 Marketing URL 更新为：
  - `https://xiaoweidev.app/modii/support/`
  - `https://xiaoweidev.app/modii/privacy/`
  - `https://xiaoweidev.app/modii/`
- 在 Google Search Console 和 Bing Webmaster Tools 验证正式域名，并提交 `https://xiaoweidev.app/sitemap.xml`。
- 目前指南为 2 篇；内容规划建议可继续增加到 2–4 篇，但新增页面需要先补关键词与内部链接。
- 若未来加入分析、广告或客服工具，需要同步修改隐私声明、CSP 和相关 Cookie 行为。
- Modii App 本身不在本仓库中；这里只负责官网内容。

## 联系

支持与隐私问题：`knowtimefeeback@163.com`。<br>
App Store：[Modii](https://apps.apple.com/app/id6661028983)
