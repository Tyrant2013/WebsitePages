# -*- coding: utf-8 -*-
"""MoAppDev 官网简体中文文案。

事实来自 MoAppDev 3.0.1：App Store Connect API 密钥配置、销售报告总览、
单款应用详情标签、下载/重新下载/更新拆分、地区视图、趋势图与小组件。
不写价格与评分。
"""

UI = {
    "skip": "跳到正文",
    "brand_home": "MoAppDev 首页",
    "primary_nav": "主导航",
    "language": "语言",
    "home": "首页",
    "features": "功能",
    "support": "支持",
    "privacy": "隐私",
    "store_kicker": "下载于",
    "store_label": "App Store",
    "learn_more": "了解更多",
    "quick_answer": "一句话概括",
    "faq_eyebrow": "常见问题",
    "faq_title": "你可能想知道",
    "related_title": "继续了解",
    "final_eyebrow": "打开报告",
    "final_title": "销售数据，不用再翻表格。",
    "final_text": "下载 MoAppDev，添加 App Store Connect 密钥，一屏读完这一天。",
    "footer_tagline": "面向 iPhone、iPad 与 Mac 的 App Store Connect 销售阅读器：收入、下载、更新、内购，以及背后的趋势。",
    "footer_explore": "浏览",
    "footer_legal": "帮助",
    "rights": "© 2026 MoAppDev. 保留所有权利。",
    "breadcrumb": "面包屑导航",
    "updated_label": "更新于",
}

PAGES = {}

PAGES["home"] = {
    "title": "MoAppDev — 读懂 App Store Connect 销售报告",
    "description": "在 iPhone、iPad 与 Mac 上读取 App Store Connect 销售报告：每款应用的收入、下载、更新与内购，还有趋势、地区与每日小组件。",
    "keywords": "MoAppDev, App Store Connect 应用, 销售报告, 应用收入, 应用下载量, App Store Connect API, 开发者小组件",
    "eyebrow": "开发者工具",
    "h1": "你的销售报告，\n*一眼读完。*",
    "lede": "MoAppDev 用你自己的 API 密钥连接 App Store Connect，拉取 Apple 已经生成的销售报告，把每款应用的收入、下载、更新与内购摊在同一处。",
    "hero_points": [
        "对接 App Store Connect API",
        "报告里的每款应用，放在同一屏",
        "按天、按周、按月查看",
        "趋势、地区与主屏幕小组件",
    ],
    "hero_secondary": "看看 MoAppDev 能显示什么",
    "hero_screen": "overview",
    "hero_alt": "MoAppDev 总览：近七天总收入、下载、更新，以及每款应用的数据卡片。",
    "hero_badge": "销售一眼可见",
    "hero_icon": "chart",
    "strip": ["收入", "下载", "更新", "内购", "地区", "小组件"],
    "features_intro": {
        "eyebrow": "走进 MoAppDev",
        "title": "同一份报告，三种读法。",
        "text": "总览回答今天发生了什么，应用详情回答某一款应用发生了什么，下载页回答它发生在哪些地方。",
    },
    "features": [
        {
            "icon": "chart",
            "kicker": "01 · 总览",
            "title": "整个账号，一屏看完",
            "text": "所选区间的总收入、下载与更新，随后是每款应用自己的卡片与变化。",
            "link": "sales-overview",
            "link_label": "了解总览",
        },
        {
            "icon": "wallet",
            "kicker": "02 · 应用详情",
            "title": "一款应用，所有角度",
            "text": "收入、下载、更新、内购与地区，用标签切换总览、各项指标、设备与趋势。",
            "link": "app-detail",
            "link_label": "了解应用详情",
        },
        {
            "icon": "grid",
            "kicker": "03 · 下载与更新",
            "title": "安装来自哪里",
            "text": "首次下载、重新下载与更新分开统计，下方配一张国家地图与排名列表。",
            "link": "downloads-updates",
            "link_label": "了解下载",
        },
    ],
    "gallery": {
        "eyebrow": "界面一览",
        "title": "总览、应用详情、下载。",
        "text": "来自应用的真实界面：七天总览、单款应用摘要，以及它的下载拆分。",
        "items": [
            {"screen": "overview", "kicker": "总览", "title": "七天，每款应用。", "alt": "MoAppDev 七天总览：总收入、下载、更新，以及每款应用卡片。"},
            {"screen": "app-detail", "kicker": "应用详情", "title": "一款应用的合计与地区。", "alt": "MoAppDev 应用详情：总收入、下载、更新、内购笔数与地区。"},
            {"screen": "downloads", "kicker": "下载", "title": "一张落点地图。", "alt": "MoAppDev 下载页：总下载、日均、国家数，以及国家排名列表。"},
        ],
    },
    "values": {
        "eyebrow": "设计取舍",
        "title": "它读报告，而不是再造一个仪表盘。",
        "text": "数字本来就由 Apple 生成。MoAppDev 负责取回来、按应用归拢，然后尽量不打扰。",
        "items": [
            {"title": "数据源是 Apple", "text": "应用读取 App Store Connect 生成的销售报告，所以数字与开发者后台看到的一致。"},
            {"title": "密钥留在本机", "text": "Issuer ID、Key ID、私钥与 Vendor Number 保存在本机钥匙串，销售数据也留在设备上。"},
            {"title": "为快速一瞥而做", "text": "一个区间选择器、一组日期箭头、一个刷新按钮，答案通常一眼就能看到。"},
        ],
    },
    "trust": {
        "eyebrow": "你的数据",
        "title": "密钥留在钥匙串里。",
        "text": "MoAppDev 用你创建的 API 密钥与 App Store Connect 通信，密钥和下载的报告都放在你的设备上，而不是开发者的服务器。",
        "points": [
            {"title": "保存在本机", "text": "Issuer ID、Key ID、私钥与 Vendor Number 保存在本机钥匙串，不写入 iCloud。"},
            {"title": "请求直接发给 Apple", "text": "销售报告直接向 App Store Connect 请求；当天请求额度用完时，应用会给出提示。"},
            {"title": "不需要账号", "text": "没有 MoAppDev 登录。唯一涉及的账号就是你已有的 Apple 开发者账号。"},
        ],
        "link_label": "阅读隐私政策",
    },
    "faq": [
        {
            "q": "报告从哪里来？",
            "a": "来自 App Store Connect API，也就是 Apple 为你的开发者账号生成的销售报告。应用不做估算，也不另建模型。",
        },
        {
            "q": "需要准备什么？",
            "a": "一个具备 Admin 或 Sales and Reports 角色的 App Store Connect API 密钥，以及「付款与财务报告」里的 Vendor Number。",
        },
        {
            "q": "密钥会被上传吗？",
            "a": "不会。Issuer ID、Key ID、私钥与 Vendor Number 保存在本机钥匙串，销售数据也留在设备上。",
        },
        {
            "q": "有小组件吗？",
            "a": "有。主屏幕小组件显示每日销售摘要，Mac 版把同一批报告带到桌面。",
        },
    ],
    "faq_title": "几个实际问题",
    "final": {
        "eyebrow": "从一个密钥开始",
        "title": "一屏看完这一天。",
        "text": "下载 MoAppDev，填入 API 密钥与 Vendor Number，拉取第一份报告。",
    },
}

PAGES["sales-overview"] = {
    "title": "按天查看 App Store Connect 销售总览 | MoAppDev",
    "description": "查看一天、七天、30 天、本周或本月的总收入、下载与更新，并在同一屏看到每款应用自己的数字。",
    "keywords": "App Store Connect 销售总览, 应用销售报告, 每日收入, 应用下载报告, MoAppDev",
    "eyebrow": "销售总览",
    "h1": "一天、一周、一月，都在一屏。",
    "lede": "总览是刷新后的第一屏：先给出整个区间的合计，再把同一区间按应用拆开，让账号与它的组成部分放在一起。",
    "quick": [
        "一天、七天、30 天、本周或本月。",
        "所选区间的总收入、下载与更新。",
        "每款应用一张卡片：收入、下载、更新与内购。",
    ],
    "hero_screen": "overview",
    "hero_alt": "MoAppDev 总览：区间标签、总收入、下载与更新，以及每款应用卡片。",
    "section_screen": "app-detail",
    "section_alt": "MoAppDev 应用详情：总收入、下载、更新、内购笔数与地区。",
    "section_caption": "点开一张卡片，就是同一区间的单款应用。",
    "sections": [
        {
            "eyebrow": "数据来源",
            "h2": "Apple 的报告，原样读取。",
            "paragraphs": [
                "MoAppDev 通过 App Store Connect API 请求 Apple 已为开发者账号生成的销售报告。密钥在 App Store Connect 的「用户和访问」中创建，角色为 Admin 或 Sales and Reports；Vendor Number 来自财务报告。",
                "因为数据源就是报告本身，合计与账号里显示的保持一致。应用只负责归拢，不做估算。",
            ],
        },
        {
            "eyebrow": "时间区间",
            "h2": "五个区间，两个箭头。",
            "paragraphs": [
                "区间选择器提供一天、七天、30 天、本周与本月。箭头切换到前一天或后一天，刷新按钮拉取最新报告。",
                "每张卡片都带有与上一区间的变化，所以「平淡的一天」和「下滑的一周」不用打开图表也能分清。",
            ],
        },
        {
            "eyebrow": "应用卡片",
            "h2": "每款应用，同样的四个数字。",
            "paragraphs": [
                "每张应用卡片按相同顺序排列收入、下载、更新与内购笔数。这样的排布让一款应用与自己的上周、与账号里的其他应用都能直接比较。",
                "内购单独计数，因为下载与购买说明的是两件事。在打开应用详情之前，两者都已在总览里可见。",
            ],
            "bullets": [
                "整个账号的区间合计。",
                "报告中的每款应用使用同一套卡片。",
                "内购与下载、更新并排呈现。",
            ],
        },
    ],
    "faq": [
        {
            "q": "默认选中哪个区间？",
            "a": "打开时显示近期数据。可用区间选择器切换到一天、七天、30 天、本周或本月。",
        },
        {
            "q": "为什么某张卡片收入为零？",
            "a": "销售报告只包含 Apple 在该区间已经生成的数据。没有销售，或 Apple 尚未生成的区间，会显示为零而不是估算值。",
        },
        {
            "q": "可以切换到别的日期吗？",
            "a": "可以。日期箭头切换到前一天或后一天，刷新按钮拉取最新报告。",
        },
    ],
    "faq_title": "关于总览",
    "related": ["app-detail", "downloads-updates"],
    "nav_label": "销售总览",
    "card_title": "销售总览",
    "card_text": "区间合计，然后每款应用同样的四个数字。",
    "updated": "2026-12-30",
    "final": {
        "eyebrow": "先看合计",
        "title": "从整个账号开始。",
        "text": "下载 MoAppDev，在总览打开第一份销售报告。",
    },
}

PAGES["app-detail"] = {
    "title": "单款应用的收入、下载与地区 | MoAppDev",
    "description": "打开任意应用查看总收入、下载、更新、内购与地区，用标签切换各项指标、设备与按日、周、月的趋势。",
    "keywords": "应用收入详情, 应用下载详情, 内购笔数, 地区收入, 应用趋势, MoAppDev",
    "eyebrow": "应用详情",
    "h1": "一款应用，能看到的所有角度。",
    "lede": "总览告诉你哪款应用动了，详情页告诉你怎么动的：同一区间，拆成收入、下载、更新、内购与地区。",
    "quick": [
        "总览、收入、下载、设备与趋势五个标签。",
        "合计与上一区间的变化。",
        "内购笔数与收入 TOP 地区。",
    ],
    "hero_screen": "app-detail",
    "hero_alt": "MoAppDev 应用详情：应用头部、总览/收入/下载/设备/趋势标签、总收入、下载、更新、内购笔数与地区。",
    "section_screen": "overview",
    "section_alt": "MoAppDev 总览：每张应用卡片包含收入、下载、更新与内购。",
    "section_caption": "总览里的卡片，打开就是同一区间的这一页。",
    "sections": [
        {
            "eyebrow": "标签",
            "h2": "先看摘要，细节只差一次点击。",
            "paragraphs": [
                "应用打开后先显示总览：图标、日期区间，以及顶部五个标签——总览、收入、下载、设备与趋势。切换标签时，应用与区间保持不变。",
                "摘要把四个数字放在一起：收入、下载、更新与内购笔数。合计不够用时，再进入各自的标签细看。",
            ],
        },
        {
            "eyebrow": "对比",
            "h2": "没有参照的合计意义有限。",
            "paragraphs": [
                "收入卡片显示本区间合计，以及与上一区间相比的变化。绿色与红色描述的是不同的两周，同一张卡片让差异不用图表也能看见。",
                "四个数字下方是地区摘要，按收入列出主要地区。想判断变化来自单一市场还是整体，这是最快的方式。",
            ],
        },
        {
            "eyebrow": "趋势",
            "h2": "按日、按周、按月。",
            "paragraphs": [
                "趋势标签保留更长的视角：每日收入、每日下载、每日更新与每日内购趋势，同样的指标也提供周与月的版本。",
                "这些图表与合计来自同一批报告，所以图上的尖峰可以回到发生的那一天，而不是另找一份导出。",
            ],
            "bullets": [
                "一款应用、一个区间的五个标签。",
                "合计旁的上一区间变化。",
                "收入 TOP 地区与趋势图。",
            ],
        },
    ],
    "faq": [
        {
            "q": "设备标签显示什么？",
            "a": "同一款应用、同一区间的设备拆分，与其他标签并列，不离开应用就能按设备查看数字。",
        },
        {
            "q": "可以看单款应用的内购吗？",
            "a": "可以。内购笔数是应用总览四个合计之一，在详情与趋势视图中也有各自的位置。",
        },
        {
            "q": "列出哪些地区？",
            "a": "所选区间内有收入的地区，按收入排序。下载页另有自己的国家列表与地图。",
        },
    ],
    "faq_title": "关于应用详情",
    "related": ["sales-overview", "downloads-updates"],
    "nav_label": "应用详情",
    "card_title": "应用详情",
    "card_text": "单款应用的收入、下载、内购、地区与趋势。",
    "updated": "2026-12-30",
    "final": {
        "eyebrow": "打开一款应用",
        "title": "看看是什么在动。",
        "text": "下载 MoAppDev，从总览点进任意应用查看详情。",
    },
}

PAGES["downloads-updates"] = {
    "title": "按国家查看下载、重新下载与更新 | MoAppDev",
    "description": "把首次下载、重新下载与更新分开统计，查看日均与覆盖国家数，以及数字背后的地图与排名。",
    "keywords": "应用下载国家, 重新下载, 应用更新报告, App Store Connect 下载, MoAppDev",
    "eyebrow": "下载与更新",
    "h1": "安装到底落在哪里。",
    "lede": "一个下载总数藏了三件不同的事。MoAppDev 把首次下载、重新下载与更新分开，再把背后的国家摊开。",
    "quick": [
        "下载、重新下载与更新三个视图分开。",
        "合计、日均与国家数。",
        "国家地图与排名列表。",
    ],
    "hero_screen": "downloads",
    "hero_alt": "MoAppDev 下载页：总下载、日均、国家数、国家气泡地图与 TOP 国家列表。",
    "section_screen": "app-detail",
    "section_alt": "MoAppDev 应用详情：选中下载标签，上方是摘要数字。",
    "section_caption": "同一款应用、同一区间，按下载类型切开。",
    "sections": [
        {
            "eyebrow": "三件事",
            "h2": "新安装不等于一次更新。",
            "paragraphs": [
                "下载页把区间拆成下载、重新下载与更新，各自带小计。把三者分开之后，「更新很多的一周」与「新用户很多的一周」会呈现不同的样子。",
                "列表上方的摘要保留总下载、日均与国家数，先看清区间的大小，再看细节。",
            ],
        },
        {
            "eyebrow": "地图",
            "h2": "先看气泡，再看排名。",
            "paragraphs": [
                "国家地图在区间内有活动的国家上放置气泡，气泡里带有数量，所以在读任何列表之前，这周的形状已经可见。",
                "下方按国家排名，每个国家配一条比例条。排名回答的是地图引出的下一个问题：哪个市场在支撑这份数据。",
            ],
        },
        {
            "eyebrow": "用法",
            "h2": "把发布周读清楚。",
            "paragraphs": [
                "版本发布之后，更新通常先上升，下载随后跟上。把两者分开，能看出尖峰来自老用户更新，还是来自新用户到来——这决定了它是一次维护版本，还是一次真正的发布。",
                "日均与合计并排也是同一个道理：一个特别大的单日与平稳的一周，最终可能得到同样的总数。",
            ],
            "bullets": [
                "下载、重新下载与更新分开统计。",
                "合计、日均与国家数。",
                "国家地图与排名列表。",
            ],
        },
    ],
    "faq": [
        {
            "q": "什么是重新下载？",
            "a": "已经拥有这款应用的用户再次下载。它与首次下载分开计数，两者不会被混进同一个总数。",
        },
        {
            "q": "地图显示所有国家吗？",
            "a": "地图显示所选区间内有活动的国家；下方排名列表给出主要国家及其数量。",
        },
        {
            "q": "日均是按所选区间计算的吗？",
            "a": "是。日均按所选视图与区间计算，与合计、国家数放在一起。",
        },
    ],
    "faq_title": "关于下载",
    "related": ["sales-overview", "app-detail"],
    "nav_label": "下载",
    "card_title": "下载与更新",
    "card_text": "首次下载、重新下载与更新，配一张国家地图。",
    "updated": "2026-12-30",
    "final": {
        "eyebrow": "看看地图",
        "title": "它落在了哪里。",
        "text": "下载 MoAppDev，打开近七天的下载页。",
    },
}

PAGES["support"] = {
    "title": "MoAppDev 支持 — API 密钥与常见问题",
    "description": "配置 App Store Connect API 密钥，排查 Vendor Number 缺失、报告为空、请求额度用尽，并了解密钥保存在哪里。",
    "keywords": "MoAppDev 支持, App Store Connect API 密钥, Vendor Number, 销售报告为空, 请求额度",
    "eyebrow": "支持",
    "h1": "邮件由真人阅读。",
    "lede": "如果密钥、报告或小组件不太对劲，请写信给开发者。请附上应用版本、平台，以及当时总览显示的内容。",
    "contact_eyebrow": "联系",
    "contact_title": "告诉我们发生了什么。",
    "contact_text": "邮件是 MoAppDev 的支持渠道。附一张报错截图会有帮助。请不要在邮件里发送私钥或完整的 Issuer ID。",
    "sections": [
        {
            "h2": "创建 API 密钥",
            "paragraphs": [
                "在 App Store Connect 的「用户和访问 → 集成」中创建密钥，角色选择 Admin 或 Sales and Reports。MoAppDev 需要 Issuer ID、Key ID 与 .p8 私钥，以及财务报告里的 Vendor Number。",
                "保存前会校验字段：Issuer ID 需符合 UUID 格式，Key ID 为十位字母或数字，Vendor Number 只能是数字。私钥保存在本机钥匙串。",
            ],
        },
        {
            "h2": "报告为空与请求额度",
            "paragraphs": [
                "如果某个区间为空，换一个日期区间，或等待 App Store Connect 生成新的销售报告。如果应用提示今天的请求额度已用完，请稍后再试；额度属于 API 密钥，而不是 MoAppDev。",
                "清除本地缓存会删除已下载的报告数据，并在下次打开应用时重新拉取。",
            ],
        },
    ],
    "faq": [
        {
            "q": "提示 Vendor Number 未填写怎么办？",
            "a": "销售报告需要 Vendor Number。请到 App Store Connect 的「付款与财务报告」复制，并只输入数字。",
        },
        {
            "q": "为什么报告是空的？",
            "a": "可能 Apple 尚未生成该区间的报告，或密钥没有该账号的权限。先换一个日期区间，再检查密钥在 App Store Connect 中的角色。",
        },
        {
            "q": "请求额度用尽会怎样？",
            "a": "App Store Connect API 对每天的请求数有限制。应用会给出提示，额度重置后可以重新拉取报告。",
        },
        {
            "q": "密钥保存在哪里？",
            "a": "保存在本机钥匙串，不上传，也不通过 iCloud 同步。下载的销售数据同样留在设备上。",
        },
    ],
    "faq_title": "常见问题",
    "final": {
        "eyebrow": "还是没解决？",
        "title": "把细节发过来。",
        "text": "写信到 knowtimefeeback@163.com，并附上应用版本与问题的简短描述。",
    },
}

PAGES["privacy"] = {
    "title": "MoAppDev 隐私政策",
    "description": "MoAppDev 如何处理 App Store Connect 密钥与销售数据：保存在本机钥匙串与设备内，直接向 Apple 请求，从不上传。",
    "keywords": "MoAppDev 隐私, App Store Connect API 密钥, 钥匙串, 销售数据隐私",
    "eyebrow": "隐私",
    "h1": "密钥与报告都留在你这里。",
    "lede": "MoAppDev 读取属于你开发者账号的销售报告。这一页说明密钥去了哪里、数据去了哪里，以及这个网站本身做了什么。",
    "updated": "2026-12-30",
    "website_notice": {
        "title": "关于这个网站",
        "paragraphs": [
            "这个网站是静态站点。它不设置广告或统计 Cookie，不加载第三方脚本，也不要求你注册账号。托管服务商可能会处理常规技术日志，例如请求的页面与请求时间，用于提供并保护网站。",
            "唯一的直接联系方式是电子邮件。如果你写信给支持邮箱，邮件会由参与发送与接收的邮件服务商处理。",
        ],
    },
    "blocks": [
        {"type": "heading", "text": "MoAppDev 保存什么"},
        {"type": "paragraph", "text": "MoAppDev 保存 App Store Connect 的 Issuer ID、Key ID、私钥与 Vendor Number，以及下载的销售报告和你选择的设置。密钥保存在本机钥匙串，报告保存在应用的本地存储。"},
        {"type": "paragraph", "text": "应用不会创建 MoAppDev 账号，也不会为了广告、画像或出售而收集关于你的信息。"},
        {"type": "heading", "text": "向 Apple 发出的请求"},
        {"type": "paragraph", "text": "报告使用你创建的密钥，直接向 App Store Connect API 请求。应用不会把密钥或报告发送到开发者运营的服务器。Apple 可能对该密钥施加自己的请求额度。"},
        {"type": "heading", "text": "iCloud 与小组件"},
        {"type": "paragraph", "text": "密钥不会写入 iCloud。小组件读取应用已经保存的销售摘要，因此无需再次索取密钥就能显示每日数字。"},
        {"type": "heading", "text": "删除数据"},
        {"type": "paragraph", "text": "API 密钥可以在应用的密钥管理页删除。清除缓存会移除已下载的报告。删除应用会移除本地数据。"},
        {"type": "heading", "text": "联系"},
        {"type": "paragraph", "text": "与隐私有关的问题可以发送到 knowtimefeeback@163.com。"},
    ],
}
