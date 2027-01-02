# -*- coding: utf-8 -*-
"""Music-list 官网简体中文文案。

事实来自 Music-list 1.1.2：带日期与星期的大号数字时钟、专辑封面模糊背景、
Apple Music 连接与播放控制、最近播放与推荐歌单、Default 与 Colorful 两种
小组件及三种尺寸、一次性买断会员。不写价格与评分。
"""

UI = {
    "skip": "跳到正文",
    "brand_home": "Music-list 首页",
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
    "final_eyebrow": "放上桌面",
    "final_title": "时间与音乐，同一屏。",
    "final_text": "下载 Music-list，连接 Apple Music，让时钟接管这块屏幕。",
    "footer_tagline": "一块会播放 Apple Music 的 iPhone 数字时钟，并用小组件把当前歌曲与播放控制留在主屏幕。",
    "footer_explore": "浏览",
    "footer_legal": "帮助",
    "rights": "© 2026 Music-list. 保留所有权利。",
    "breadcrumb": "面包屑导航",
    "updated_label": "更新于",
}

PAGES = {}

PAGES["home"] = {
    "title": "Music-list — 会播放 Apple Music 的数字时钟",
    "description": "大号数字时钟显示日期、星期与当前歌曲，两种风格的主屏幕小组件自带播放控制，不打开应用也能切歌。",
    "keywords": "Music-list, 翻页时钟, 数字时钟, Apple Music 小组件, 音乐小组件, iPhone 时钟",
    "eyebrow": "时钟与音乐",
    "h1": "桌上的时钟，\n*手边的音乐。*",
    "lede": "Music-list 用一块大号数字时钟占满屏幕，显示日期与正在播放的歌曲，再把同一套控制放进主屏幕小组件。",
    "hero_points": [
        "带日期与星期的数字时钟",
        "同一屏上的 Apple Music 播放",
        "两种风格、三种尺寸的小组件",
        "当前封面决定背景颜色",
    ],
    "hero_secondary": "看看 Music-list 显示什么",
    "hero_screen": "clock",
    "hero_alt": "Music-list 时钟界面：大号数字时间、日期与星期、当前歌曲与播放控制。",
    "hero_badge": "时钟与控制",
    "hero_icon": "clock",
    "strip": ["时钟", "小组件", "Apple Music", "歌单", "喜欢", "会员"],
    "features_intro": {
        "eyebrow": "走进 Music-list",
        "title": "一块时钟、一个小组件、一个播放器。",
        "text": "时钟界面是让应用一直开着的理由，小组件是让你关掉它的理由，播放器把两者连在一起。",
    },
    "features": [
        {
            "icon": "clock",
            "kicker": "01 · 时钟",
            "title": "隔着房间也能看清的数字",
            "text": "日期、星期与逐秒跳动的翻牌式时间，背景由当前专辑封面模糊而成。",
            "link": "flip-clock",
            "link_label": "了解时钟",
        },
        {
            "icon": "widget",
            "kicker": "02 · 小组件",
            "title": "控制离开应用",
            "text": "Default 与 Colorful 两种风格，小、中、大三种尺寸，都带着当前歌曲与播放控制。",
            "link": "music-widget",
            "link_label": "了解小组件",
        },
        {
            "icon": "note",
            "kicker": "03 · Apple Music",
            "title": "一次点击：播放、切歌或喜欢",
            "text": "播放与暂停、上一首与下一首、喜欢当前歌曲，音符图标背后还有最近播放与推荐歌单。",
            "link": "now-playing",
            "link_label": "了解播放",
        },
    ],
    "gallery": {
        "eyebrow": "界面一览",
        "title": "表盘、小组件、连接页。",
        "text": "来自应用的真实界面：时钟表盘、主屏幕小组件，以及 Apple Music 连接页。",
        "items": [
            {"screen": "clock", "kicker": "时钟", "title": "大号数字、日期与星期。", "alt": "Music-list 时钟界面，大号数字时间、日期与星期、当前歌曲与控制按钮。"},
            {"screen": "widgets", "kicker": "小组件", "title": "主屏幕上的中号与小号。", "alt": "iPhone 主屏幕，中号 Music-list 小组件显示封面与控制，下方是小号方形组件。"},
            {"screen": "connect", "kicker": "连接", "title": "通往 Apple Music 的门。", "alt": "Music-list 连接页，请求访问音乐资料库，并提供音乐按钮。"},
        ],
    },
    "values": {
        "eyebrow": "设计取舍",
        "title": "一台刚好能放歌的桌面时钟。",
        "text": "Music-list 不是资料库管理器。它是一块可以立在桌上的时钟，带着足够维持房间气氛的播放控制。",
        "items": [
            {"title": "先可读", "text": "时间是屏幕上最大的元素，日期与星期随后，音乐在下方。"},
            {"title": "一种背景", "text": "当前封面被模糊后铺在时钟背后，屏幕随歌曲变化，又不遮住数字。"},
            {"title": "控制在手边", "text": "同一套播放控制出现在主屏幕小组件上，暂停不必先打开应用。"},
        ],
    },
    "pro": {
        "eyebrow": "Music-list 会员",
        "title": "一次买断，不是订阅。",
        "text": "会员购买之前可以先试用；试用用完后，播放与小组件会要求完成 App Store 购买页所示的一次性买断。",
        "bullets": [
            "一次性买断",
            "试用结束后继续播放与使用小组件",
            "在新设备上用同一 Apple 账户恢复购买",
        ],
        "link_label": "在 App Store 查看 Music-list",
        "icon": "spark",
    },
    "trust": {
        "eyebrow": "你的数据",
        "title": "音乐仍然由 Apple Music 管理。",
        "text": "Music-list 通过 Apple 的 MusicKit 读取当前播放队列，让时钟、小组件与控制保持同步。没有 Music-list 账号。",
        "points": [
            {"title": "先请求权限", "text": "在显示或控制歌曲之前，应用会先申请音乐资料库权限，连接页也说明了用途。"},
            {"title": "使用系统播放器", "text": "播放交给系统音乐播放器，所以时钟显示的内容与 iPhone 正在播放的一致。"},
            {"title": "购买经由 Apple", "text": "一次性会员由 App Store 处理，应用只确认购买是否有效。"},
        ],
        "link_label": "阅读隐私政策",
    },
    "faq": [
        {
            "q": "使用 Music-list 需要 Apple Music 订阅吗？",
            "a": "应用通过 MusicKit 连接 Apple Music。没有订阅时，曲库播放可能受 Apple 限制，应用也可能弹出 Apple Music 订阅页。",
        },
        {
            "q": "小组件支持哪些尺寸？",
            "a": "Default 与 Colorful 两种风格都支持主屏幕的小、中、大三种尺寸。",
        },
        {
            "q": "可以在小组件里控制播放吗？",
            "a": "可以。小组件自带播放控制，不必打开应用就能暂停、继续或切歌。",
        },
        {
            "q": "这是订阅制吗？",
            "a": "不是。会员是通过 App Store 完成的一次性买断，购买前可以试用。",
        },
    ],
    "faq_title": "几个实际问题",
    "final": {
        "eyebrow": "把屏幕放下",
        "title": "时间与音乐，在一起。",
        "text": "下载 Music-list，连接 Apple Music，把时钟留在桌面。",
    },
}

PAGES["flip-clock"] = {
    "title": "带日期与星期的翻牌式数字时钟 | Music-list",
    "description": "把 iPhone 变成大号数字时钟：日期、星期与逐秒跳动的时间表盘，下方是当前歌曲与播放控制。",
    "keywords": "翻页时钟, 数字时钟, iPhone 桌面时钟, 带日期时钟, Music-list",
    "eyebrow": "时钟表盘",
    "h1": "大号数字，少一点打扰。",
    "lede": "时钟表盘是 Music-list 打开后看到的第一样东西：大号时间、日期与星期，还有真正会走动的秒数。",
    "quick": [
        "内置时钟字体的数字表盘。",
        "数字上方是日期与星期。",
        "当前封面模糊后铺满背景。",
    ],
    "hero_screen": "clock",
    "hero_alt": "Music-list 时钟界面，大号数字时间、日期与星期，以及播放控制。",
    "section_screen": "widgets",
    "section_alt": "iPhone 主屏幕，中号 Music-list 小组件带封面与播放控制，下方为小号方形组件。",
    "section_caption": "同一首歌与同一套控制，缩小成小组件。",
    "sections": [
        {
            "eyebrow": "表盘",
            "h2": "隔着房间也能读的时间。",
            "paragraphs": [
                "时间使用应用内置的时钟字体绘制，所以在任何设备上都保持分段翻牌的观感。表盘每秒刷新，而不是每分钟。",
                "数字上方是日期与星期，使用同一种字体。这个布局在支架和桌面上都保持清晰，也正是应用通常待着的位置。",
            ],
        },
        {
            "eyebrow": "颜色",
            "h2": "封面决定背景。",
            "paragraphs": [
                "白色数字背后，当前歌曲的封面被拉伸、模糊后铺满屏幕。时钟随音乐换色，而不是套用一套固定主题。",
                "模糊同时保住了对比度：数字保持白色，背景保持安静，下方的文字也不会与时间抢注意力。",
            ],
        },
        {
            "eyebrow": "房间",
            "h2": "值得一直亮着的屏幕。",
            "paragraphs": [
                "时钟界面隐藏状态栏，于是这台手机看起来像一块时钟，而不是一个应用。顶栏只留歌单与设置两个小图标，播放控制放在底部。",
                "布局会随可用宽度调整，所以在 iPad 与 iPhone 上数字都不会变形。",
            ],
            "bullets": [
                "逐秒跳动的数字时间。",
                "日期、星期与模糊封面背景。",
                "歌单与设置图标收在角落。",
            ],
        },
    ],
    "faq": [
        {
            "q": "时钟显示秒数吗？",
            "a": "表盘每秒刷新，应用打开时秒数会持续走动。",
        },
        {
            "q": "屏幕会自动常亮吗？",
            "a": "Music-list 不修改系统的自动锁定设置。如果需要更长时间亮屏，可以把手机接上电源，或在 iOS 设置中调整自动锁定。",
        },
        {
            "q": "可以更换时钟颜色吗？",
            "a": "背景来自当前封面并模糊后铺在数字后面，所以颜色随歌曲变化，而不是由配色设置决定。",
        },
    ],
    "faq_title": "关于时钟",
    "related": ["music-widget", "now-playing"],
    "nav_label": "时钟表盘",
    "card_title": "翻页时钟",
    "card_text": "大号数字、日期、星期与背后的封面。",
    "updated": "2026-12-30",
    "final": {
        "eyebrow": "把它放上支架",
        "title": "把时间放大。",
        "text": "下载 Music-list，把时钟界面留在桌面上。",
    },
}

PAGES["music-widget"] = {
    "title": "带播放控制的 Apple Music 小组件 | Music-list",
    "description": "Default 与 Colorful 小组件，支持小、中、大三种尺寸：封面、当前歌曲，以及主屏幕上的播放、上一首与下一首控制。",
    "keywords": "Apple Music 小组件, 音乐小组件, 主屏幕小组件, 播放控制小组件, 正在播放小组件, Music-list",
    "eyebrow": "小组件",
    "h1": "控制离开应用。",
    "lede": "小组件是 Music-list 留在主屏幕上的那部分：封面、当前歌曲，以及足够改变播放内容的控制。",
    "quick": [
        "Default 与 Colorful 两种风格。",
        "小、中、大三种尺寸。",
        "小组件内直接播放控制。",
    ],
    "hero_screen": "widgets",
    "hero_alt": "iPhone 主屏幕，中号 Music-list 小组件显示封面与播放控制，下方是小号方形组件。",
    "section_screen": "clock",
    "section_alt": "Music-list 时钟界面，显示当前歌曲与控制按钮。",
    "section_caption": "小组件与时钟读取同一个播放队列。",
    "sections": [
        {
            "eyebrow": "两种风格",
            "h2": "朴素的，或彩色的。",
            "paragraphs": [
                "Default 风格把封面与控制放在深色底上。Colorful 风格让整块小组件随封面变色，适合一块本来就要被观看的主屏幕。",
                "两种风格都像普通小组件一样从组件库添加，放上主屏幕之后还可以继续配置。",
            ],
        },
        {
            "eyebrow": "三种尺寸",
            "h2": "方形、条状，或一大块。",
            "paragraphs": [
                "小号保留封面与曲名；中号加一排播放控制；大号给封面与控制更多空间。",
                "同一首歌与同一套控制在每种尺寸里都出现，所以尺寸只是主屏幕空间的选择，而不是功能的取舍。",
            ],
        },
        {
            "eyebrow": "控制",
            "h2": "不打开任何东西也能切歌。",
            "paragraphs": [
                "小组件按钮把播放意图交给应用，再由应用转给系统音乐播放器。暂停、继续、上一首与下一首都可以在主屏幕完成。",
                "歌曲切换时，小组件会请求刷新，所以主屏幕上的封面跟着歌曲走，而不是等到下一次定时刷新。",
            ],
            "bullets": [
                "Default 与 Colorful 两种风格。",
                "小、中、大三种主屏幕尺寸。",
                "跟随队列的封面与播放控制。",
            ],
        },
    ],
    "faq": [
        {
            "q": "怎么添加小组件？",
            "a": "长按主屏幕进入组件库，找到 Music-list，选择风格与尺寸。放上主屏幕后仍可修改配置。",
        },
        {
            "q": "没有会员可以使用小组件吗？",
            "a": "可以先试用。试用用完后，小组件会要求完成一次性买断才会继续更新。",
        },
        {
            "q": "小组件为什么显示旧歌？",
            "a": "小组件按 iOS 安排的节奏刷新。歌曲切换时应用会请求刷新，打开应用则能立刻看到当前状态。",
        },
    ],
    "faq_title": "关于小组件",
    "related": ["flip-clock", "now-playing"],
    "nav_label": "小组件",
    "card_title": "音乐小组件",
    "card_text": "两种风格、三种尺寸，自带播放控制。",
    "updated": "2026-12-30",
    "final": {
        "eyebrow": "添加一次",
        "title": "把控制留在手边。",
        "text": "下载 Music-list，把小组件放上主屏幕。",
    },
}

PAGES["now-playing"] = {
    "title": "Apple Music 的正在播放、歌单与喜欢 | Music-list",
    "description": "连接 Apple Music 后，在当前歌曲下方播放、暂停与切歌，喜欢正在播放的歌，并打开最近播放与推荐歌单。",
    "keywords": "Apple Music 播放器, 正在播放, 音乐歌单, 喜欢歌曲, MusicKit, Music-list",
    "eyebrow": "播放",
    "h1": "歌曲也是时钟的一部分。",
    "lede": "Music-list 把 Apple Music 当作播放器。当前歌曲在时间下方，同一个队列同时供给时钟、小组件与歌单界面。",
    "quick": [
        "一页权限说明后连接 Apple Music。",
        "时钟上直接上一首、播放或暂停、下一首。",
        "最近播放、推荐歌单与喜欢。",
    ],
    "hero_screen": "connect",
    "hero_alt": "Music-list 连接页，请求访问音乐资料库，并提供音乐按钮。",
    "section_screen": "clock",
    "section_alt": "Music-list 时钟界面，显示当前歌曲名称与播放控制。",
    "section_caption": "连接之后，队列出现在时间下方。",
    "sections": [
        {
            "eyebrow": "连接",
            "h2": "听歌之前的一页说明。",
            "paragraphs": [
                "首次启动会说明应用要做什么：读取当前正在播放的音乐，并在应用与小组件中控制与展示。音乐按钮会打开系统权限请求。",
                "开始播放时如果没有队列，Music-list 会加载最近播放的歌曲；没有历史记录时，则退回到个人推荐。",
            ],
        },
        {
            "eyebrow": "控制",
            "h2": "三个按钮，没有菜单。",
            "paragraphs": [
                "控制栏只有一个上一首、一个大号播放或暂停按钮、一个下一首。它们驱动系统音乐播放器，所以锁屏与控制中心的状态保持一致。",
                "曲名旁的心形按钮用于喜欢当前歌曲。这一切发生时，时钟的尺寸保持不变。",
            ],
        },
        {
            "eyebrow": "资料库",
            "h2": "音符图标背后的歌单。",
            "paragraphs": [
                "顶栏的音符图标打开推荐歌单界面，可以进入歌单并播放。最近播放与喜欢的歌曲各有独立界面。",
                "设置图标打开连接、反馈与会员入口，试用结束后的续购也在那里。",
            ],
            "bullets": [
                "先解释用途，再请求音乐权限。",
                "时钟上的上一首、播放或暂停、下一首。",
                "最近、推荐与喜欢分开展示。",
            ],
        },
    ],
    "faq": [
        {
            "q": "为什么应用要申请音乐访问权限？",
            "a": "MusicKit 需要权限才能读取当前队列并控制播放。没有权限时，时钟可以走，但曲名与控制无法工作。",
        },
        {
            "q": "没有队列时会播放什么？",
            "a": "Music-list 会加载最近播放的歌曲；没有最近记录时，使用个人推荐。",
        },
        {
            "q": "心形按钮会改动我的 Apple Music 资料库吗？",
            "a": "心形会通过音乐资料库喜欢当前歌曲，所以这个变化跟随 Apple Music 账户，而不是只留在 Music-list 里。",
        },
    ],
    "faq_title": "关于播放",
    "related": ["flip-clock", "music-widget"],
    "nav_label": "播放",
    "card_title": "正在播放",
    "card_text": "时钟上的 Apple Music，带歌单与喜欢。",
    "updated": "2026-12-30",
    "final": {
        "eyebrow": "连接资料库",
        "title": "让时钟开始放歌。",
        "text": "下载 Music-list，在首屏允许访问 Apple Music。",
    },
}

PAGES["support"] = {
    "title": "Music-list 支持 — Apple Music 与小组件",
    "description": "获取 Music-list 帮助：连接 Apple Music、队列为空、小组件不刷新、试用结束与恢复一次性购买。",
    "keywords": "Music-list 支持, Apple Music 权限, 小组件不更新, 恢复购买, Music-list 帮助",
    "eyebrow": "支持",
    "h1": "邮件由真人阅读。",
    "lede": "如果时钟、连接或小组件不太对劲，请写信给开发者。请附上应用版本、iOS 版本，以及当时屏幕显示的内容。",
    "contact_eyebrow": "联系",
    "contact_title": "告诉我们发生了什么。",
    "contact_text": "邮件是 Music-list 的支持渠道。附一张界面截图会有帮助，也请说明当时正在播放的歌曲。",
    "sections": [
        {
            "h2": "连接 Apple Music",
            "paragraphs": [
                "首次启动会显示连接页。如果权限被拒绝，请到 iOS 设置里找到 Music-list，允许访问音乐资料库，然后重新打开应用。",
                "如果队列为空，应用会加载最近播放的歌曲。没有收听历史的设备，需要先在 Apple Music 里播放点什么。",
            ],
        },
        {
            "h2": "试用与小组件",
            "paragraphs": [
                "会员是一次性买断。试用结束后会出现购买页，恢复购买可以在新设备上用同一个 Apple 账户找回。",
                "小组件按系统节奏刷新。封面滞后时，打开一次应用即可；歌曲切换时应用也会请求刷新。",
            ],
        },
    ],
    "faq": [
        {
            "q": "应用找不到我的音乐，应该检查什么？",
            "a": "在 iOS 设置中允许访问音乐资料库，并确认设备已登录 Apple Music。然后在 Apple Music 里播放一首，再重新打开 Music-list。",
        },
        {
            "q": "怎么恢复一次性购买？",
            "a": "打开 Music-list 的购买页，用购买时的 Apple 账户登录后选择恢复购买。",
        },
        {
            "q": "播放为什么停止了？",
            "a": "试用按收听次数计算，可能已经结束。购买页会说明当前状态，并提供一次性购买或恢复购买。",
        },
        {
            "q": "小组件为什么显示另一首歌？",
            "a": "小组件按系统节奏更新。打开应用会立即同步当前队列，歌曲切换时应用也会请求更新。",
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
    "title": "Music-list 隐私政策",
    "description": "Music-list 如何使用 Apple Music 访问权限并保存设置：通过 MusicKit 读取资料库、播放交给系统播放器，没有账号。",
    "keywords": "Music-list 隐私, MusicKit 权限, Apple Music 数据, 小组件数据",
    "eyebrow": "隐私",
    "h1": "音乐仍然留在 Apple Music 里。",
    "lede": "Music-list 读取并控制音乐资料库，才能让时钟与小组件工作。这一页说明这项访问的范围，以及这个网站本身做了什么。",
    "updated": "2026-12-30",
    "website_notice": {
        "title": "关于这个网站",
        "paragraphs": [
            "这个网站是静态站点。它不设置广告或统计 Cookie，不加载第三方脚本，也不要求你注册账号。托管服务商可能会处理常规技术日志，例如请求的页面与请求时间，用于提供并保护网站。",
            "唯一的直接联系方式是电子邮件。如果你写信给支持邮箱，邮件会由参与发送与接收的邮件服务商处理。",
        ],
    },
    "blocks": [
        {"type": "heading", "text": "Music-list 会访问什么"},
        {"type": "paragraph", "text": "在获得权限后，应用读取当前播放队列、当前歌曲封面、最近播放的歌曲，以及界面所需的歌单。同一份数据同时供给时钟与小组件。"},
        {"type": "paragraph", "text": "应用也会保存自己的设置、试用状态与会员状态。它不会创建 Music-list 账号，也不会为了广告、画像或出售而收集关于你的信息。"},
        {"type": "heading", "text": "Apple Music 与 MusicKit"},
        {"type": "paragraph", "text": "音乐访问由 Apple 通过 MusicKit 提供，播放使用系统音乐播放器。音乐本身、收听历史与喜欢都属于你的 Apple Music 账户，并留在 Apple 那里。"},
        {"type": "heading", "text": "小组件"},
        {"type": "paragraph", "text": "小组件从共享的应用数据中读取当前歌曲，以便在主屏幕显示封面与控制。应用内的时钟使用同一个队列。"},
        {"type": "heading", "text": "购买"},
        {"type": "paragraph", "text": "一次性会员由 Apple 通过 App Store 处理。应用使用购买管理服务确认会员是否有效；开发者不会收到你的支付信息。"},
        {"type": "heading", "text": "联系"},
        {"type": "paragraph", "text": "与隐私有关的问题可以发送到 knowtimefeeback@163.com。"},
    ],
}

# Daily Vlog series
UI.update({
    "nav_vlog": "Vlog",
    "vlog_read_more": "阅读文章",
    "vlog_in_this": "本文内容",
    "vlog_updated": "更新于",
    "vlog_note_title": "关于本文",
    "vlog_note_text": "Music-list 是一款带 Apple Music 控制的 iPhone / iPad 时钟。它通过 MusicKit 连接音乐资料库，不需要自己的账号，会员为一次性购买而非订阅。",
    "vlog_home_eyebrow": "Vlog",
    "vlog_home_title": "关于时间与音乐的笔记",
    "vlog_home_text": "时钟、小组件、播放控制，以及专辑封面如何为屏幕着色。",
    "vlog_home_all": "查看全部文章"
})

PAGES.update({
    "vlog": {
        "title": "Music-list Vlog — 数字时钟、音乐小组件与播放控制",
        "description": "了解 Music-list 的数字时钟、主屏幕音乐小组件、正在播放、播放控制、封面背景与 MusicKit 权限。",
        "keywords": "Music-list Vlog, 翻牌时钟 Apple Music, 音乐小组件, 正在播放时钟, iPhone 桌面时钟",
        "updated": "2027-01-01",
        "eyebrow": "Vlog",
        "h1": "关于时间，\n以及正在播放的歌。",
        "lede": "Music-list 的时钟、小组件与 Apple Music 控制如何在同一块屏幕上配合。",
        "list_eyebrow": "系列文章",
        "list_title": "全部故事",
        "issue_label": "MUSIC-LIST 手记",
        "issue_number": "10",
        "issue_topic": "音乐",
        "issue_note": "时钟 · 小组件 · Apple Music",
        "related": [
            "flip-clock",
            "music-widget",
            "now-playing"
        ],
        "final": {
            "eyebrow": "Music-list · Vlog",
            "title": "时间与音乐，同一屏。",
            "text": "下载 Music-list，让时钟同时显示正在播放的歌。"
        }
    },
    "flip-clock-with-apple-music": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "2027年1月1日",
        "reading_time": "约 6 分钟",
        "eyebrow": "Vlog · 时钟",
        "title": "一块会播放 Apple Music 的翻牌时钟 | Music-list",
        "description": "大号数字时钟显示日期、星期与当前歌曲，下方是 Apple Music 播放控制，当前封面模糊后铺满背景。",
        "keywords": "翻牌时钟 Apple Music, 带音乐的数字时钟, iPhone 音乐时钟, 桌面播放控制, Music-list",
        "h1": "一块知道\n正在播什么的钟。",
        "lede": "Music-list 把时间、日期和当前歌曲放在同一屏，摆在桌上的手机于是同时成了时钟和一台小小的音乐播放器。",
        "card_title": "时间与歌曲，待在同一屏",
        "card_text": "大号数字、日期星期、模糊封面，下方是播放控制。",
        "hero_screen": "clock",
        "hero_alt": "Music-list 显示大号数字时钟、日期星期、模糊专辑封面以及当前歌曲与播放控制。",
        "key_points": [
            "内置时钟字体的大号数字表盘逐秒刷新。",
            "数字上方显示日期与星期。",
            "当前专辑封面模糊后铺满整个背景。",
            "当前歌曲与播放控制位于时间下方。"
        ],
        "sections": [
            {
                "eyebrow": "01 · 一块屏幕",
                "h2": "时间与音乐为什么该在一起",
                "paragraphs": [
                    "当作桌面时钟的手机，本来就在音箱或耳机旁边。把当前歌曲显示在同一块屏幕上，就省去了为了看歌名或切歌而专门打开音乐 App 的小动作。",
                    "这正是 Music-list [翻牌式数字时钟](page:flip-clock)的想法：时间保持大而清楚，歌曲与控制就在下方，两者都不必切到别的标签页才能看到。"
                ]
            },
            {
                "eyebrow": "02 · 数字",
                "h2": "隔着房间也读得清的时钟",
                "paragraphs": [
                    "数字表盘采用内置时钟字体，逐秒刷新，画面有轻微的呼吸感，而不是停在分钟刻度之间。日期与星期排在大号数字上方，通常是桌面所需的全部日历信息。",
                    "因为[时钟是主界面](page:flip-clock)，数字占据最多空间，歌曲信息退居其次。先读到时间，再顺带看见音乐，顺序很自然。"
                ]
            },
            {
                "eyebrow": "03 · 封面",
                "h2": "背景由正在播的歌决定",
                "paragraphs": [
                    "Music-list 没有固定配色主题，而是把当前专辑封面模糊后铺在整块屏幕后面。换一首歌，屏幕色调就跟着变；不需要单独调色，因为音乐本身提供了配色。",
                    "这也让[封面模糊背景](page:album-artwork-colored-background)在每个歌单里都不一样，一块熟悉的桌面时钟不会整天一成不变。"
                ]
            },
            {
                "eyebrow": "04 · 控制",
                "h2": "数字下方直接播放、暂停与切歌",
                "paragraphs": [
                    "歌名与播放控制就在时钟下方，通过 MusicKit 连接 Apple Music。上一首、播放或暂停、下一首都不必离开时钟画面；想看队列和歌单时，再进入[正在播放](page:now-playing)即可。",
                    "同样的控制也出现在[主屏幕小组件](page:apple-music-home-screen-widget)里，即使没有打开时钟 App 也能随手切歌。"
                ],
                "bullets": [
                    "把手机放在屏幕能长期看见的桌面上。",
                    "从数字上方读取日期与星期。",
                    "让当前封面决定背景色调。",
                    "用时间下方的控制直接暂停或切歌。"
                ]
            },
            {
                "eyebrow": "05 · 屏幕常亮",
                "h2": "关于让屏幕一直亮着",
                "paragraphs": [
                    "Music-list 不会修改系统自动锁定设置。想让时钟与歌曲持续显示在桌上，可以让手机连接充电器，并在 iOS 设置中调整自动锁定；也可参考[桌面音乐工作流](page:desk-clock-music-workflow)。",
                    "Apple Music 播放由系统播放器通过 MusicKit 完成，应用负责读取队列并发送控制指令，本身不需要账号。"
                ]
            }
        ],
        "faq": [
            {
                "q": "Music-list 的时钟显示秒数吗？",
                "a": "显示。应用打开时，数字时间表盘逐秒刷新。"
            },
            {
                "q": "Music-list 会让屏幕保持常亮吗？",
                "a": "不会。应用不修改 iOS 自动锁定设置；想让屏幕亮得更久，请连接充电器或在 iOS 设置中调整自动锁定。"
            },
            {
                "q": "可以更换时钟颜色吗？",
                "a": "没有单独的颜色设置。当前专辑封面会模糊后铺在数字背后，颜色随歌曲变化。"
            },
            {
                "q": "使用时钟需要 Apple Music 吗？",
                "a": "时钟本身可以独立运行；要显示当前歌曲和使用播放控制，则需要通过 MusicKit 连接 Apple Music。"
            }
        ],
        "related": [
            "flip-clock",
            "now-playing",
            "album-artwork-colored-background",
            "apple-music-home-screen-widget"
        ],
        "final": {
            "eyebrow": "Music-list · 时钟",
            "title": "让时钟显示正在播的歌。",
            "text": "下载 Music-list，把时间与音乐放在同一屏。"
        }
    },
    "apple-music-home-screen-widget": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "2027年1月1日",
        "reading_time": "约 6 分钟",
        "eyebrow": "Vlog · 小组件",
        "title": "自带播放控制的 Apple Music 小组件 | Music-list",
        "description": "在主屏幕添加 Default 或 Colorful 风格的 Music-list 小组件，小、中、大尺寸均含封面、歌名与播放控制。",
        "keywords": "Apple Music 小组件, 带播放控制的小组件, 主屏幕音乐小组件, iPhone 歌曲小组件, Music-list",
        "h1": "当前这首歌，\n就在主屏幕上。",
        "lede": "时钟小组件显示时间，Music-list 的小组件把时间和音乐放在一起，还能不打开 App 就暂停或切歌。",
        "card_title": "自带播放控制的音乐小组件",
        "card_text": "Default 与 Colorful 两种风格，小、中、大三种尺寸。",
        "hero_screen": "widgets",
        "hero_alt": "Music-list 两种风格的小组件，显示专辑封面、当前歌曲与播放控制。",
        "key_points": [
            "Default 与 Colorful 两种风格，均支持小、中、大尺寸。",
            "封面、歌名与播放控制都在小组件内。",
            "在主屏幕即可播放、暂停与切歌。",
            "添加之后仍可重新调整风格与尺寸。"
        ],
        "sections": [
            {
                "eyebrow": "01 · 两种风格",
                "h2": "Default 与 Colorful",
                "paragraphs": [
                    "[音乐小组件](page:music-widget)有两种风格。Default 保持克制，让封面与歌名承担画面；Colorful 更靠近封面的颜色，让主屏幕更鲜活。",
                    "两种风格都支持小、中、大尺寸，因此选风格关乎页面气质，而不是功能取舍。放置后若不合适，长按即可重新配置。"
                ]
            },
            {
                "eyebrow": "02 · 控制",
                "h2": "不打开 App 就能暂停与切歌",
                "paragraphs": [
                    "让小组件不止于展示的，是内置其中的播放控制。播放、上一首与下一首就在封面与歌名旁边，遇到不想听的歌，在主屏幕点一下就能跳过。",
                    "这与[数字时钟](page:flip-clock)下方的控制是同一套，只是搬到了你每次解锁都会看到的界面上。"
                ]
            },
            {
                "eyebrow": "03 · 添加",
                "h2": "在 iOS 上放置小组件",
                "paragraphs": [
                    "长按主屏幕进入编辑模式，打开小组件库，找到 Music-list 并选择风格与尺寸。若想让手机与桌面保持一致，可搭配[封面配色时钟](page:album-artwork-colored-background)，让同一张封面同时影响两处画面。",
                    "小组件按 iOS 的节奏刷新；歌曲切换时应用会请求刷新，若偶尔显示上一首，打开 App 即可同步当前状态。"
                ]
            },
            {
                "eyebrow": "04 · 会员",
                "h2": "试用与一次性购买",
                "paragraphs": [
                    "可以先试用。试用结束后，小组件会要求一次性会员购买才会继续更新。Music-list 不是按月续费的订阅制，会员通过 App Store 一次性购买。",
                    "播放本身仍由 Apple Music 通过 MusicKit 提供，订阅相关规则由 Apple 决定；两者的边界见[权限与隐私说明](page:musickit-access-and-privacy)。"
                ],
                "bullets": [
                    "想要克制选 Default，想呼应封面配色选 Colorful。",
                    "选一个按钮点起来舒服的尺寸。",
                    "添加后长按小组件可随时改风格与尺寸。",
                    "若小组件慢了半拍，打开一次 App 即可刷新。"
                ]
            },
            {
                "eyebrow": "05 · 更完整的视图",
                "h2": "想看队列与歌单时",
                "paragraphs": [
                    "小组件适合快速控制。想浏览最近播放、推荐歌单或喜欢时，App 内的[正在播放](page:now-playing)提供更大的视图，仍沿用同一条 Apple Music 连接。",
                    "两者覆盖两种时刻：路过主屏幕时的一下轻点，以及真正要挑下一首歌时的从容浏览。"
                ]
            }
        ],
        "faq": [
            {
                "q": "怎么添加 Music-list 小组件？",
                "a": "长按主屏幕进入编辑模式，打开小组件库，找到 Music-list 并选择风格与尺寸，之后也可长按重新配置。"
            },
            {
                "q": "可以在小组件里控制播放吗？",
                "a": "可以。播放、暂停、上一首与下一首都内置在小组件中，不必打开 App。"
            },
            {
                "q": "支持哪些尺寸？",
                "a": "Default 与 Colorful 两种风格都支持小、中、大三种主屏幕尺寸。"
            },
            {
                "q": "小组件为什么有时显示旧歌？",
                "a": "小组件按 iOS 安排刷新；歌曲变化时应用会请求刷新，打开 App 可强制显示当前状态。"
            }
        ],
        "related": [
            "music-widget",
            "small-medium-large-music-widgets",
            "flip-clock",
            "now-playing"
        ],
        "final": {
            "eyebrow": "Music-list · 小组件",
            "title": "把控制放到看得见的地方。",
            "text": "下载 Music-list，在主屏幕添加带播放控制的音乐小组件。"
        }
    },
    "now-playing-on-your-clock": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "2027年1月1日",
        "reading_time": "约 6 分钟",
        "eyebrow": "Vlog · 正在播放",
        "title": "在 iPhone 时钟上查看正在播放的歌 | Music-list",
        "description": "通过 MusicKit 连接 Apple Music，在时钟上显示当前曲目、控制播放、喜欢歌曲，并打开最近播放与推荐歌单。",
        "keywords": "正在播放时钟 iPhone, Apple Music 当前歌曲显示, 音乐时钟 App, 最近播放歌单, Music-list",
        "h1": "不用移开视线，\n就知道在播哪首。",
        "lede": "Music-list 通过 MusicKit 连接 Apple Music，把当前歌曲显示在时钟下方，控制也就在旁边。",
        "card_title": "时间下方，就是正在播放",
        "card_text": "一次连接 Apple Music，随后查看、控制与喜欢当前歌曲。",
        "hero_screen": "connect",
        "hero_alt": "Music-list 的 Apple Music 连接界面，把时钟与播放连在一起。",
        "key_points": [
            "一页权限说明即可通过 MusicKit 连接 Apple Music。",
            "上一首、播放或暂停、下一首就在时钟数字下方。",
            "心形按钮会在 Apple Music 资料库中喜欢当前歌曲。",
            "应用内可查看最近播放与推荐歌单。"
        ],
        "sections": [
            {
                "eyebrow": "01 · 连接",
                "h2": "一页权限说明",
                "paragraphs": [
                    "Music-list 通过 MusicKit 读取当前队列并控制播放，因此只需一次性授予音乐访问权限。没有这项权限时，时钟仍能走时，但歌名与播放控制不会出现。",
                    "[正在播放视图](page:now-playing)把这条连接留在后台：播放交给系统播放器，Music-list 负责显示它正在做什么。"
                ]
            },
            {
                "eyebrow": "02 · 歌曲",
                "h2": "数字下方会出现什么",
                "paragraphs": [
                    "在[翻牌式数字时钟](page:flip-clock)上，当前歌曲与控制位于大号时间下方，封面模糊后铺在数字后面。不必打开别的 App 或回到队列页，就能知道换了哪首歌。",
                    "如果没有队列，Music-list 会加载最近播放的歌曲；没有最近记录时则使用个人推荐，屏幕不会空着。"
                ]
            },
            {
                "eyebrow": "03 · 控制",
                "h2": "播放、暂停、切歌与喜欢",
                "paragraphs": [
                    "上一首、播放或暂停、下一首是日常操作；心形按钮则通过音乐资料库喜欢当前歌曲，改动会跟随你的 Apple Music 账号，而不是留在 Music-list 里。",
                    "想从别的界面快速控制时，[主屏幕小组件](page:apple-music-home-screen-widget)带有同样的播放与切歌按钮。"
                ]
            },
            {
                "eyebrow": "04 · 发现",
                "h2": "最近播放与推荐歌单",
                "paragraphs": [
                    "时钟负责「现在在播什么」，浏览负责「接下来听什么」。Music-list 的[正在播放](page:now-playing)提供最近播放与推荐歌单，是一个围绕已有音乐的小范围浏览界面，而不是完整的音乐商店。",
                    "它与时钟在同一个应用里，从一首熟悉的歌换到别的歌单，不必来回切换 App。"
                ],
                "bullets": [
                    "一次授予音乐权限，即可显示歌名与控制。",
                    "用数字下方的按钮暂停或切歌。",
                    "点心形按钮把喜欢写回 Apple Music 资料库。",
                    "想换风格时打开最近播放或推荐歌单。"
                ]
            },
            {
                "eyebrow": "05 · 边界",
                "h2": "Music-list 不是音乐服务",
                "paragraphs": [
                    "播放来自 Apple Music，曲库可用性取决于你的 Apple Music 订阅与地区。Music-list 提供的是时钟、封面背景、控制与小组件这一层。",
                    "关于通过 MusicKit 读取了什么、哪些内容留在设备上，见[权限与隐私](page:musickit-access-and-privacy)。"
                ]
            }
        ],
        "faq": [
            {
                "q": "为什么应用要申请音乐访问权限？",
                "a": "MusicKit 需要权限读取当前队列并控制播放；没有它，时钟可以运行，但歌名与控制无法显示。"
            },
            {
                "q": "没有队列时会播放什么？",
                "a": "Music-list 会加载最近播放的歌曲；没有最近记录时使用个人推荐。"
            },
            {
                "q": "心形按钮会改动我的 Apple Music 资料库吗？",
                "a": "会。喜欢操作通过音乐资料库完成，改动跟随你的 Apple Music 账号，而不是留在 Music-list 内部。"
            },
            {
                "q": "不打开 App 也能切歌吗？",
                "a": "可以。时钟下方的控制与主屏幕小组件都提供上一首与下一首。"
            }
        ],
        "related": [
            "now-playing",
            "flip-clock",
            "like-songs-from-the-clock",
            "apple-music-home-screen-widget"
        ],
        "final": {
            "eyebrow": "Music-list · 正在播放",
            "title": "看见歌名，也看得见时间。",
            "text": "下载 Music-list，连接 Apple Music，让正在播放走上时钟。"
        }
    },
    "play-pause-skip-from-widget": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "2027年1月1日",
        "reading_time": "约 5 分钟",
        "eyebrow": "Vlog · 控制",
        "title": "不打开音乐 App 也能播放、暂停与切歌 | Music-list",
        "description": "Music-list 的时钟与主屏幕小组件内置播放控制，一次轻点即可暂停、继续或跳过 Apple Music 歌曲。",
        "keywords": "从小组件切歌, 主屏幕暂停音乐, Apple Music 控制小组件, iPhone 播放控制, Music-list",
        "h1": "一下轻点，\n不必绕进 App。",
        "lede": "音乐里最频繁的动作往往只是暂停或跳过。Music-list 把这些按钮放在时钟和小组件上。",
        "card_title": "按钮就在拇指已经到达的地方",
        "card_text": "在主屏幕或时钟上暂停、继续与跳过 Apple Music。",
        "hero_screen": "widgets",
        "hero_alt": "Music-list 小组件显示封面、歌名与播放控制。",
        "key_points": [
            "小组件内置播放、暂停、上一首与下一首。",
            "时钟数字下方是同一套控制。",
            "播放通过 MusicKit 交给 Apple Music 系统播放器。",
            "小组件按 iOS 节奏刷新，打开 App 可强制同步。"
        ],
        "sections": [
            {
                "eyebrow": "01 · 小动作",
                "h2": "暂停与切歌值得只花一次轻点",
                "paragraphs": [
                    "挑一张专辑是认真挑选的事；有人说话时暂停一下、跳过不合时宜的一首，并不是。这类小动作更适合由眼前现成的按钮完成，而不是打开完整的音乐 App。",
                    "Music-list 把上一首、播放或暂停、下一首同时放进[主屏幕音乐小组件](page:apple-music-home-screen-widget)和[数字时钟](page:flip-clock)下方，两处都够用。"
                ]
            },
            {
                "eyebrow": "02 · 主屏幕",
                "h2": "做别的事时顺手控制",
                "paragraphs": [
                    "手机拿在手里时，小组件往往比 App 更快。封面告诉你正在播什么，旁边的按钮让你暂停或切到下一首，不必进入队列页。",
                    "Default 与 Colorful 两种风格都带播放控制，小、中、大三种尺寸都有；[尺寸指南](page:small-medium-large-music-widgets)可帮你挑一个按钮点起来最舒服的布局。"
                ]
            },
            {
                "eyebrow": "03 · 时钟",
                "h2": "手机摆在桌上时也能遥控",
                "paragraphs": [
                    "手机支在书桌上时，[时钟画面](page:flip-clock)就是遥控器：上面是时间，下面是歌曲与控制。特别适合厨房或工作台，不必把手机拿起来。",
                    "想喜欢或浏览歌单时，[正在播放](page:now-playing)再进一步；单纯暂停和切歌不需要离开时钟。"
                ]
            },
            {
                "eyebrow": "04 · 背后发生了什么",
                "h2": "MusicKit 与系统播放器",
                "paragraphs": [
                    "Music-list 不自己跑一套播放引擎，而是通过 MusicKit 向 Apple Music 系统播放器发送指令。因此无论你在时钟、小组件还是别的 Apple Music 界面上点按，同一首歌都会连续播放。",
                    "由于 iOS 安排小组件刷新，偶尔会短暂显示上一首；歌曲变化时应用会请求刷新，打开 App 则立即同步。"
                ],
                "bullets": [
                    "手机在手时用小组件，摆在桌上时用时钟控制。",
                    "想记住某首歌就点时钟上的心形按钮。",
                    "若小组件慢了半拍，打开一次 App 即可刷新。",
                    "时钟、小组件与 App 控制的是同一个队列。"
                ]
            },
            {
                "eyebrow": "05 · 更少打断",
                "h2": "少绕路，音乐照旧",
                "paragraphs": [
                    "把控制放在几处，并不是堆功能，而是缩短「听见」到「反应」之间的距离。时钟、小组件与 App 都指向同一条 Apple Music 队列。",
                    "如果你正把手机布置成桌面的音乐时钟，[桌面工作流](page:desk-clock-music-workflow)还覆盖了摆放与亮屏的注意事项。"
                ]
            }
        ],
        "faq": [
            {
                "q": "能从小组件直接切歌吗？",
                "a": "可以。Default 与 Colorful 的小、中、大尺寸都内置播放、暂停、上一首与下一首。"
            },
            {
                "q": "从时钟控制时播放会中断吗？",
                "a": "不会。Music-list 通过 MusicKit 控制 Apple Music 系统播放器，歌曲在各个界面之间连续播放。"
            },
            {
                "q": "小组件为什么有时会慢一首？",
                "a": "iOS 安排小组件刷新时机；歌曲变化时应用会请求刷新，打开 App 可强制显示当前状态。"
            },
            {
                "q": "能从时钟喜欢当前歌曲吗？",
                "a": "可以。正在播放视图里的心形按钮会把喜欢写入你的 Apple Music 资料库。"
            }
        ],
        "related": [
            "music-widget",
            "flip-clock",
            "small-medium-large-music-widgets",
            "now-playing"
        ],
        "final": {
            "eyebrow": "Music-list · 控制",
            "title": "切歌不用切应用。",
            "text": "下载 Music-list，把播放控制放到时钟与主屏幕上。"
        }
    },
    "album-artwork-colored-background": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "2027年1月1日",
        "reading_time": "约 5 分钟",
        "eyebrow": "Vlog · 外观",
        "title": "专辑封面如何为时钟背景着色 | Music-list",
        "description": "Music-list 把当前专辑封面模糊后铺在数字背后，屏幕色调随歌曲变化，无需手动选择时钟颜色。",
        "keywords": "专辑封面时钟背景, 音乐时钟颜色, 模糊封面背景 iPhone, 歌曲封面背景, Music-list",
        "h1": "封面替时钟\n挑好了颜色。",
        "lede": "Music-list 里没有颜色选择器。当前专辑封面被模糊后铺在数字背后，成为时钟的背景。",
        "card_title": "跟着音乐变化的背景",
        "card_text": "模糊封面铺在大号数字背后，换一首歌就换一种色调。",
        "hero_screen": "clock",
        "hero_alt": "Music-list 时钟，模糊的专辑封面铺在大号数字与日期背后。",
        "key_points": [
            "当前封面模糊后铺满整个屏幕背景。",
            "日期与星期在数字上方，歌曲在下方。",
            "背景随歌曲变化，而非由颜色设置决定。",
            "Colorful 小组件把同样的封面配色带到主屏幕。"
        ],
        "sections": [
            {
                "eyebrow": "01 · 没有调色盘",
                "h2": "配色来自正在听的歌",
                "paragraphs": [
                    "许多时钟 App 提供一组强调色让你挑。Music-list 走了另一条路：把当前歌曲的封面模糊，把数字叠在上面。于是屏幕的气质属于正在听的音乐，而不是某个一次性选好的设置。",
                    "在[翻牌式数字时钟](page:flip-clock)上，日期与星期在数字上方，歌曲和控制在下方，模糊封面把这几层画面轻轻托在一起。"
                ]
            },
            {
                "eyebrow": "02 · 可读性",
                "h2": "为什么要把封面模糊",
                "paragraphs": [
                    "清晰的封面若和大号数字抢注意力，时间反而不好读。模糊让封面成为一片色彩与形状，时钟仍是第一眼看到的东西，歌曲则负责给屏幕定调。",
                    "换歌时背景平缓地变化，不需要抢眼的动画。正因如此，[封面背景](page:flip-clock)适合手机长时间摆在桌上的场景。"
                ]
            },
            {
                "eyebrow": "03 · 主屏幕",
                "h2": "Colorful 小组件延续同一想法",
                "paragraphs": [
                    "[音乐小组件](page:apple-music-home-screen-widget)的 Colorful 风格把封面配色更明显地带到主屏幕，Default 则保持克制。两种风格都显示封面、歌名与播放控制。",
                    "若希望桌面时钟和主屏幕看起来是一套，把 Colorful 小组件与[时钟画面](page:flip-clock)搭配，同一首歌的颜色就会同时出现在两处。"
                ]
            },
            {
                "eyebrow": "04 · 不同的歌，不同的桌面",
                "h2": "一下午缓慢变化的颜色",
                "paragraphs": [
                    "封面各异的歌单会让桌面时钟在一下午里慢慢换色调，一张安静的专辑则让屏幕更沉稳。这些都不必配置，只跟着[正在播放](page:now-playing)走。",
                    "这也温和地提醒你：时钟和播放器本来就是同一个界面，而不是两个互不相干的 App。"
                ],
                "bullets": [
                    "换歌时背景会跟着改变，无需手动调色。",
                    "模糊处理保证大号数字依然清楚。",
                    "想让主屏幕也带封面配色，选 Colorful 风格。",
                    "没有单独的时钟颜色设置需要维护。"
                ]
            },
            {
                "eyebrow": "05 · 权限",
                "h2": "封面从哪里来",
                "paragraphs": [
                    "专辑封面随 Apple Music 队列通过 MusicKit 提供。授予音乐访问权限后，时钟就能把封面铺在数字背后、把歌名显示在下方；具体读取范围见[权限与隐私](page:musickit-access-and-privacy)。",
                    "没有队列时，Music-list 会取最近播放歌曲或推荐内容，它们同样带着各自的封面。"
                ]
            }
        ],
        "faq": [
            {
                "q": "能修改 Music-list 的时钟颜色吗？",
                "a": "没有单独的颜色设置。当前专辑封面模糊后铺在数字背后，颜色随歌曲变化。"
            },
            {
                "q": "模糊封面会影响读时间吗？",
                "a": "不会。封面被模糊成一片色彩与形状，作为大号数字的背景，不与时间争抢注意力。"
            },
            {
                "q": "小组件也用同一张封面吗？",
                "a": "是的。Default 与 Colorful 都显示当前封面，Colorful 更强调封面配色。"
            },
            {
                "q": "没有队列时背景会怎样？",
                "a": "Music-list 会加载最近播放歌曲或个人推荐，时钟仍有歌曲与对应封面。"
            }
        ],
        "related": [
            "flip-clock",
            "music-widget",
            "now-playing",
            "desk-clock-music-workflow"
        ],
        "final": {
            "eyebrow": "Music-list · 外观",
            "title": "让音乐替时钟上色。",
            "text": "下载 Music-list，看时钟随每一首歌改变色调。"
        }
    },
    "recent-tracks-and-recommended-playlists": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "2027年1月1日",
        "reading_time": "约 5 分钟",
        "eyebrow": "Vlog · 发现",
        "title": "Music-list 里的最近播放与推荐歌单 | Music-list",
        "description": "没有播放队列时，Music-list 会加载最近播放歌曲与个人推荐，让时钟下方始终有音乐可显示。",
        "keywords": "最近播放 Apple Music, 推荐歌单, 空队列放什么, Apple Music 时钟, Music-list",
        "h1": "队列空着时，\n时钟仍有歌可播。",
        "lede": "多数时候手机并不处在精心排好的队列里。Music-list 用最近播放与推荐内容填补时钟下方的空白。",
        "card_title": "没有队列时会放什么",
        "card_text": "优先最近播放，没有历史记录时使用个人推荐。",
        "hero_screen": "connect",
        "hero_alt": "Music-list 的 Apple Music 连接视图，把最近播放与歌单带到时钟上。",
        "key_points": [
            "没有队列时，Music-list 加载最近播放的歌曲。",
            "没有最近历史时使用个人推荐。",
            "应用内可浏览最近播放与推荐歌单。",
            "这些歌曲的封面同样会为时钟背景着色。"
        ],
        "sections": [
            {
                "eyebrow": "01 · 空队列",
                "h2": "一个常见状态，安静地处理好",
                "paragraphs": [
                    "大多数时间，手机并不在一条认真排好的播放队列中间。如果每次停下播放，时钟下方就空出一行，它一天里会有很长时间显得没做完。",
                    "Music-list 的处理方式是加载[最近播放的歌曲](page:now-playing)；没有最近历史时则给出个人推荐。[数字时钟](page:flip-clock)于是始终有歌名、封面和控制，不必先手动建一个歌单。"
                ]
            },
            {
                "eyebrow": "02 · 最近播放",
                "h2": "从熟悉的歌开始",
                "paragraphs": [
                    "最近播放是最省心的起点：熟悉的曲子、熟悉的封面，不需要先做决定。它们也让[封面配色背景](page:album-artwork-colored-background)继续工作，时钟仍 reflects 你的资料库。",
                    "因为这些歌来自你自己的收听记录并通过 MusicKit 读取，时钟更像一块属于你的屏幕，而不是一块通用的电台屏。"
                ]
            },
            {
                "eyebrow": "03 · 歌单",
                "h2": "想换口味时看推荐歌单",
                "paragraphs": [
                    "真正想挑点别的听时，[正在播放](page:now-playing)里有推荐歌单，与最近播放并列。这是一个收拢的小浏览界面，不把你带进庞大的音乐商店。",
                    "歌单与时钟在同一个应用里，从一首熟歌延伸到一段更长的聆听，不必换 App。"
                ]
            },
            {
                "eyebrow": "04 · 控制",
                "h2": "从发现到播放，一路顺手",
                "paragraphs": [
                    "歌曲一旦开始播放，数字下方的控制与[主屏幕小组件](page:apple-music-home-screen-widget)就接管操作。上一首、播放或暂停、下一首在每一处都可用，因为播放跑在 Apple Music 系统播放器上。",
                    "如果偶然听到喜欢的歌，也可以直接从时钟点心形按钮，把喜欢写回 Apple Music 资料库。"
                ],
                "bullets": [
                    "没有设置队列时，预期看到最近播放的歌曲。",
                    "没有收听历史时，由个人推荐补上。",
                    "想换一段较长的聆听，打开推荐歌单。",
                    "用主屏幕小组件快速暂停或切歌。"
                ]
            },
            {
                "eyebrow": "05 · 边界",
                "h2": "内容来自 Apple Music",
                "paragraphs": [
                    "最近历史与推荐都来自 Apple Music，通过 MusicKit 提供。Music-list 只负责把这些内容安排在时钟与控制周围，不另建音乐目录或账号。",
                    "读取范围见[权限与隐私](page:musickit-access-and-privacy)。"
                ]
            }
        ],
        "faq": [
            {
                "q": "Music-list 没有队列时会播放什么？",
                "a": "会加载最近播放的歌曲；没有最近历史时使用个人推荐。"
            },
            {
                "q": "能在 Music-list 里浏览歌单吗？",
                "a": "可以。正在播放区域包含最近播放与推荐歌单。"
            },
            {
                "q": "音乐存在 Music-list 里面吗？",
                "a": "不存在。播放与推荐来自 Apple Music 的 MusicKit，Music-list 提供时钟、控制与小组件。"
            },
            {
                "q": "最近播放的歌也有封面背景吗？",
                "a": "有。当前歌曲的专辑封面会模糊后铺在时钟数字背后。"
            }
        ],
        "related": [
            "now-playing",
            "flip-clock",
            "album-artwork-colored-background",
            "musickit-access-and-privacy"
        ],
        "final": {
            "eyebrow": "Music-list · 发现",
            "title": "总有下一首适合此刻的歌。",
            "text": "下载 Music-list，让时钟跟着你的收听记录走。"
        }
    },
    "like-songs-from-the-clock": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "2027年1月1日",
        "reading_time": "约 5 分钟",
        "eyebrow": "Vlog · 喜欢",
        "title": "在时钟上喜欢一首歌，会发生什么 | Music-list",
        "description": "Music-list 的心形按钮通过 Apple Music 资料库喜欢当前歌曲，改动跟随你的 Apple Music 账号，而不是留在应用内。",
        "keywords": "从时钟喜欢歌曲, Apple Music 心形按钮, 收藏歌曲 iPhone 时钟, MusicKit 资料库, Music-list",
        "h1": "时钟上的一颗心，\n写进你的资料库。",
        "lede": "Music-list 让你在显示时间的同一屏喜欢当前歌曲。这个喜欢会回到 Apple Music，而不是存进一张单独的清单。",
        "card_title": "不打开 App 也能喜欢当前歌曲",
        "card_text": "心形按钮通过 Apple Music 账号写回音乐资料库。",
        "hero_screen": "connect",
        "hero_alt": "Music-list 的 Apple Music 连接界面，启用播放控制与歌曲喜欢。",
        "key_points": [
            "心形按钮通过音乐资料库喜欢当前曲目。",
            "改动跟随 Apple Music 账号，而非留在 Music-list 内部。",
            "喜欢与播放控制位于同一个正在播放视图。",
            "资料库操作需要 MusicKit 权限。"
        ],
        "sections": [
            {
                "eyebrow": "01 · 一次轻点",
                "h2": "喜欢该发生在听见的那一下",
                "paragraphs": [
                    "喜欢一首歌最有用的时刻，就是听到它的当下。事后另开播放器、找回曲目再点心形，步骤一多，这个念头往往就过去了。Music-list 把心形按钮与[正在播放控制](page:now-playing)放在一起。",
                    "手机摆在桌上时，这意味着你可以直接从[时钟](page:flip-clock)标记一首歌，不必把它拿起来或切换应用。"
                ]
            },
            {
                "eyebrow": "02 · 改动去了哪里",
                "h2": "它跟随你的 Apple Music 账号",
                "paragraphs": [
                    "这颗心不是 Music-list 的私人书签。它通过音乐资料库喜欢当前歌曲，改动会出现在你的 Apple Music 账号里，并跟着账号走。",
                    "之所以能做到，是因为 Music-list 通过 MusicKit 读取队列并发送资料库操作，播放本身则由系统播放器完成；[权限与隐私说明](page:musickit-access-and-privacy)把这条边界写得很清楚。"
                ]
            },
            {
                "eyebrow": "03 · 周围的控制",
                "h2": "喜欢、切歌、暂停在同一处",
                "paragraphs": [
                    "心形按钮旁边就是上一首、播放或暂停、下一首，对一首歌做出反应只需在同一块小区域完成。想在不打开 App 时快速暂停或跳过，[主屏幕小组件](page:apple-music-home-screen-widget)仍然够用。",
                    "时钟、小组件与 App 都作用于同一条 Apple Music 队列，在任一处点的喜欢都会写回资料库。"
                ]
            },
            {
                "eyebrow": "04 · 日常",
                "h2": "一块渐渐了解你口味的桌面钟",
                "paragraphs": [
                    "时间一长，你在时钟上点过喜欢的歌会成为 Apple Music 历史与推荐的一部分。队列为空时，Music-list 又会取[最近播放与推荐歌单](page:recent-tracks-and-recommended-playlists)，于是这些小小的反应悄悄影响了之后出现的内容。",
                    "与此同时，[封面背景](page:album-artwork-colored-background)仍随着下一首歌变化。"
                ],
                "bullets": [
                    "在正在播放界面点心形按钮喜欢当前歌曲。",
                    "预期改动出现在 Apple Music，而非 Music-list 的独立列表。",
                    "需要授予 MusicKit 权限才能发送资料库操作。",
                    "快速暂停与切歌可交给主屏幕小组件。"
                ]
            },
            {
                "eyebrow": "05 · 权限",
                "h2": "应用被允许做什么",
                "paragraphs": [
                    "Music-list 申请音乐访问，是为了读取当前队列、控制播放并发送喜欢操作。你可以随时在 iOS 设置里查看或更改；关闭权限后时钟仍能走时，但歌名、控制和心形按钮都无法工作。",
                    "完整范围见[权限与隐私](page:musickit-access-and-privacy)。"
                ]
            }
        ],
        "faq": [
            {
                "q": "心形按钮会改动我的 Apple Music 资料库吗？",
                "a": "会。喜欢操作通过音乐资料库完成，改动跟随你的 Apple Music 账号，而不是留在 Music-list 内。"
            },
            {
                "q": "能直接从时钟喜欢歌曲吗？",
                "a": "可以。心形按钮就在时钟上的正在播放控制里。"
            },
            {
                "q": "喜欢歌曲需要权限吗？",
                "a": "需要。MusicKit 要获得音乐访问权限，才能读取队列并发送资料库操作。"
            },
            {
                "q": "关掉音乐访问会怎样？",
                "a": "时钟仍可显示时间，但当前歌曲、播放控制与喜欢按钮要等重新授权后才能工作。"
            }
        ],
        "related": [
            "now-playing",
            "flip-clock",
            "musickit-access-and-privacy",
            "recent-tracks-and-recommended-playlists"
        ],
        "final": {
            "eyebrow": "Music-list · 喜欢",
            "title": "听见就记下，不必等回头。",
            "text": "下载 Music-list，把心形按钮放在时钟旁边。"
        }
    },
    "small-medium-large-music-widgets": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "2027年1月1日",
        "reading_time": "约 6 分钟",
        "eyebrow": "Vlog · 布局",
        "title": "小、中、大音乐小组件怎么选 | Music-list",
        "description": "对比 Music-list Default 与 Colorful 风格的小、中、大尺寸，按主屏幕留白与播放控制的易用度挑选。",
        "keywords": "小中大音乐小组件, iPhone 小组件尺寸, 主屏幕音乐布局, Colorful 小组件, Music-list",
        "h1": "三种尺寸，\n两种风格，一首歌。",
        "lede": "Music-list 的两种小组件风格都支持小、中、大尺寸。怎么挑一版既贴合页面、按钮又好点？",
        "card_title": "选一个适合页面的尺寸",
        "card_text": "Default 与 Colorful，从小到大，每种都带播放控制。",
        "hero_screen": "widgets",
        "hero_alt": "Music-list 多种尺寸与风格的音乐小组件，含封面与播放控制。",
        "key_points": [
            "Default 与 Colorful 两种风格都支持小、中、大尺寸。",
            "每种尺寸都包含封面、当前歌曲与播放控制。",
            "大尺寸给封面更多空间，小尺寸是紧凑的控制入口。",
            "添加后可随时重新选择风格与尺寸。"
        ],
        "sections": [
            {
                "eyebrow": "01 · 组合",
                "h2": "两种风格，三种尺寸",
                "paragraphs": [
                    "[音乐小组件](page:music-widget)的选择很简单：风格在 Default 与 Colorful 之间，尺寸在小、中、大之间。Default 画面克制，让封面与歌名安静地待着；Colorful 更贴近封面色彩，主屏幕更明快。",
                    "播放控制属于每一种尺寸，因此挑尺寸只关乎空间与视觉重心，不必担心少了功能。"
                ]
            },
            {
                "eyebrow": "02 · 小尺寸",
                "h2": "塞在图标之间的紧凑控制",
                "paragraphs": [
                    "页面已经比较满、只想要快速暂停或切歌时，小尺寸正合适。封面与控制收得紧凑，能与其他 App 并排而不占满整页。",
                    "如果时钟已经摆在桌上，手机上的小组件就是[时钟控制](page:flip-clock)的随身版本。"
                ]
            },
            {
                "eyebrow": "03 · 中尺寸",
                "h2": "日常最平衡的一档",
                "paragraphs": [
                    "中尺寸留出了看清封面与歌名的空间，播放按钮也仍然好点。对多数主屏幕布局来说，它是最容易长期相处的一档。",
                    "想让封面配色同时出现在手机和桌面，可把中尺寸设为 Colorful，与[封面背景时钟](page:album-artwork-colored-background)呼应。"
                ]
            },
            {
                "eyebrow": "04 · 大尺寸",
                "h2": "让音乐独占一页",
                "paragraphs": [
                    "大尺寸给封面充分呼吸空间，把一页主屏幕变成小小的聆听界面。适合专门留作音乐的一页，尤其旁边还有[正在播放](page:now-playing)可看歌单与喜欢。",
                    "无论从哪一档开始，长按小组件都能改风格与尺寸，选择并不锁定。"
                ],
                "bullets": [
                    "小：拥挤页面里的紧凑播放控制。",
                    "中：封面、歌名与按钮都舒服的平衡档。",
                    "大：以封面为主角的音乐页。",
                    "Default 偏克制，Colorful 呼应封面配色。"
                ]
            },
            {
                "eyebrow": "05 · 刷新与会员",
                "h2": "保持当前状态",
                "paragraphs": [
                    "小组件按 iOS 的安排刷新；歌曲变化时应用会请求刷新，打开一次 App 可强制同步当前状态。试用结束后，小组件会要求一次性会员购买才会继续更新。",
                    "从主屏幕到时钟的完整控制路径，见[不打开 App 也能播放、暂停与切歌](page:play-pause-skip-from-widget)。"
                ]
            }
        ],
        "faq": [
            {
                "q": "Music-list 支持哪些小组件尺寸？",
                "a": "Default 与 Colorful 两种风格都支持小、中、大三种主屏幕尺寸。"
            },
            {
                "q": "每种尺寸都有播放控制吗？",
                "a": "都有。封面、当前歌曲与播放、上一首、下一首都包含在内。"
            },
            {
                "q": "添加后还能修改吗？",
                "a": "可以。长按主屏幕上的小组件即可重新选择风格与尺寸。"
            },
            {
                "q": "小组件为什么有时显示旧歌？",
                "a": "iOS 安排刷新节奏；歌曲变化时应用会请求刷新，打开 App 可强制显示当前状态。"
            }
        ],
        "related": [
            "music-widget",
            "apple-music-home-screen-widget",
            "play-pause-skip-from-widget",
            "album-artwork-colored-background"
        ],
        "final": {
            "eyebrow": "Music-list · 小组件",
            "title": "找到适合那一页的尺寸。",
            "text": "下载 Music-list，把带播放控制的音乐小组件放到主屏幕。"
        }
    },
    "musickit-access-and-privacy": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "2027年1月1日",
        "reading_time": "约 6 分钟",
        "eyebrow": "Vlog · 隐私",
        "title": "Music-list 的 MusicKit 权限与隐私边界 | Music-list",
        "description": "Music-list 如何通过 MusicKit 读取 Apple Music 队列、把播放交给系统播放器，并在不设自己账号的情况下把设置留在设备本机。",
        "keywords": "MusicKit 隐私, Apple Music 权限, 无账号音乐时钟, 音乐小组件隐私, Music-list",
        "h1": "音乐访问，\n守在自己的边界里。",
        "lede": "Music-list 围绕 Apple Music 而存在，并不取代它。这里说清音乐权限用来做什么，哪些内容留在设备上。",
        "card_title": "一项范围明确的音乐权限",
        "card_text": "MusicKit 读取队列并控制播放；设置留在设备本机，无需 Music-list 账号。",
        "hero_screen": "connect",
        "hero_alt": "Music-list 的 Apple Music 权限与连接画面。",
        "key_points": [
            "通过一页权限说明使用 MusicKit 读取音乐资料库。",
            "播放交给 Apple Music 系统播放器。",
            "Music-list 没有自己的账号。",
            "应用设置保存在设备本机。"
        ],
        "sections": [
            {
                "eyebrow": "01 · 权限",
                "h2": "音乐访问用来做什么",
                "paragraphs": [
                    "要在时钟下显示当前歌曲并放上控制按钮，Music-list 需要知道 Apple Music 正在播什么。它通过 MusicKit 在一页权限说明中请求访问，用这项权限读取当前队列并发送播放指令。",
                    "没有权限时，[时钟](page:flip-clock)依然走时，但歌名、封面背景与控制不会出现。这项决定随时可以在 iOS 设置里更改。"
                ]
            },
            {
                "eyebrow": "02 · 播放器",
                "h2": "播放属于系统",
                "paragraphs": [
                    "Music-list 不另建播放引擎，也不维护一套音乐目录。播放跑在 Apple Music 系统播放器上，所以从时钟切到[主屏幕小组件](page:apple-music-home-screen-widget)或别的 Apple Music 界面时，同一首歌会连续播下去。",
                    "喜欢歌曲等资料库操作同样回到 Apple Music 账号，见[在时钟上喜欢一首歌](page:like-songs-from-the-clock)。"
                ]
            },
            {
                "eyebrow": "03 · 本机",
                "h2": "不需要账号的设置",
                "paragraphs": [
                    "Music-list 没有账号、登录或个人资料，设置保存在设备本机。会员是通过 App Store 的一次性购买，试用在前，不是绑定身份的周期订阅。",
                    "这种分工在共用手机或放在厨房的 iPad 上很实用：时钟可以显示时间和当前歌曲，却不需要你在 Music-list 里创建任何东西。"
                ]
            },
            {
                "eyebrow": "04 · Apple Music",
                "h2": "订阅的边界",
                "paragraphs": [
                    "Apple Music 本身是另一项服务。没有 Apple Music 订阅时，曲库播放可能受 Apple 限制，应用也可能显示 Apple Music 的订阅页面；Music-list 的小组件则在试用结束后要求一次性会员购买才会继续更新。",
                    "[小组件指南](page:apple-music-home-screen-widget)详述这一流程，[正在播放](page:now-playing)则说明权限开启了哪些时钟功能。"
                ],
                "bullets": [
                    "一次授予音乐访问，把时钟连到 Apple Music。",
                    "播放由系统播放器完成，不发生在 Music-list 内部。",
                    "随时可在 iOS 设置中查看或撤销权限。",
                    "无需 Music-list 账号，设置留在设备本机。"
                ]
            },
            {
                "eyebrow": "05 · 准确范围",
                "h2": "阅读隐私政策",
                "paragraphs": [
                    "应用的隐私政策准确说明了 Apple Music 访问与设置存储的处理方式。如果你打算把手机长期摆在音箱旁当[桌面音乐时钟](page:desk-clock-music-workflow)，值得在赋予它这个固定角色前先看一眼。",
                    "边界很简单：Apple Music 提供音乐，系统负责播放，Music-list 提供时钟、封面背景与控制。"
                ]
            }
        ],
        "faq": [
            {
                "q": "为什么 Music-list 要申请音乐访问权限？",
                "a": "MusicKit 需要权限读取当前队列并控制播放，这样时钟才能显示歌曲与控制按钮。"
            },
            {
                "q": "Music-list 有自己的账号吗？",
                "a": "没有。无需账号或登录，设置保存在设备本机。"
            },
            {
                "q": "播放是在 Music-list 里进行的吗？",
                "a": "不是。播放由 Apple Music 系统播放器完成，Music-list 显示状态并发送控制指令。"
            },
            {
                "q": "没有 Apple Music 订阅会怎样？",
                "a": "时钟仍能运行，但曲库播放可能受 Apple 限制，应用也可能显示 Apple Music 订阅页面。"
            }
        ],
        "related": [
            "now-playing",
            "flip-clock",
            "like-songs-from-the-clock",
            "apple-music-home-screen-widget"
        ],
        "final": {
            "eyebrow": "Music-list · 隐私",
            "title": "给音乐访问划一条清楚的线。",
            "text": "下载 Music-list，自己决定时钟可以看到什么。"
        }
    },
    "desk-clock-music-workflow": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "2027年1月1日",
        "reading_time": "约 6 分钟",
        "eyebrow": "Vlog · 工作流",
        "title": "把 iPhone 布置成工作时的音乐桌面时钟 | Music-list",
        "description": "用 Music-list 把时间与音乐放在一张桌面上：大号数字、封面背景、播放控制，以及关于自动锁定与充电的实际说明。",
        "keywords": "iPhone 音乐桌面时钟, 工作时听歌时钟, 桌面音乐设置, 手机当时钟放音箱旁, Music-list",
        "h1": "一块会放音乐的\n桌面时钟。",
        "lede": "把手机放在看得见时间与歌曲的位置。Music-list 让桌面时钟顺便成为一块安静的 Apple Music 控制面板。",
        "card_title": "时间与音乐共用一张桌面",
        "card_text": "数字、日期、封面背景与播放控制集中在一块屏幕。",
        "hero_screen": "clock",
        "hero_alt": "Music-list 数字时钟显示日期星期、模糊封面、当前歌曲与播放控制。",
        "key_points": [
            "大号数字与日期星期位于当前歌曲上方。",
            "数字下方的控制免去打开音乐 App 的步骤。",
            "模糊封面让长时间摆放的屏幕保持柔和。",
            "Music-list 不修改自动锁定，充电与系统设置需要一起考虑。"
        ],
        "sections": [
            {
                "eyebrow": "01 · 位置",
                "h2": "给手机一个看得见的位置",
                "paragraphs": [
                    "桌面时钟最好放在视线自然落到的地方：显示器旁、音箱边，或做饭时的厨房台面。Music-list 正是为这个距离设计的，[大号数字](page:flip-clock)上方还有日期与星期。",
                    "歌曲与控制就在数字下方，手机不再是需要拿起来查看的设备，而成了时间与声音共用的小面板。"
                ]
            },
            {
                "eyebrow": "02 · 控制",
                "h2": "不打断手头的事就能回应一首歌",
                "paragraphs": [
                    "工作时最常用的动作很小：来电话时暂停、跳过打断了专注的歌、遇到喜欢的顺手点个喜欢。它们都在[正在播放控制](page:now-playing)里，就在时钟数字下方。",
                    "拿起手机时，[主屏幕小组件](page:apple-music-home-screen-widget)同样提供暂停与切歌，适合时钟没有打开的片刻。"
                ]
            },
            {
                "eyebrow": "03 · 背景",
                "h2": "让封面柔化桌面",
                "paragraphs": [
                    "[模糊封面背景](page:album-artwork-colored-background)随每首歌缓慢变化，一块亮上几个小时的屏幕因此不会显得呆板，又不至于像一块刺眼的广告牌。",
                    "没有队列时，Music-list 会用[最近播放与推荐](page:recent-tracks-and-recommended-playlists)补上，桌面设置无需事先准备歌单就能工作。"
                ]
            },
            {
                "eyebrow": "04 · 亮屏",
                "h2": "自动锁定、充电与一句实话",
                "paragraphs": [
                    "Music-list 不会修改 iOS 自动锁定设置。若希望时钟与歌曲在整个工作时段都可见，请保持手机连接充电器，并在 iOS 设置中把自动锁定调长，或抬眼时轻触唤醒屏幕。",
                    "持续点亮的屏幕会耗电，全天摆在桌上的最简单办法，是沿桌背走一根充电线。这与自带常亮开关的专用时钟不同：它依赖系统设置，而不是应用内的一个按钮。"
                ],
                "bullets": [
                    "放在音箱或显示器旁，确保数字清晰可读。",
                    "长时间摆放时连接电源，按需调整 iOS 自动锁定。",
                    "用时钟下方的控制暂停、切歌与喜欢。",
                    "搭配主屏幕小组件，带走手机时也能快速控制。"
                ]
            },
            {
                "eyebrow": "05 · 前提",
                "h2": "音乐、会员与隐私",
                "paragraphs": [
                    "时钟本身可独立运行，但封面、播放与喜欢需要 MusicKit 音乐访问。Apple Music 订阅规则由 Apple 决定；Music-list 提供试用和 App Store 一次性会员购买，不是周期订阅。",
                    "两者之间的准确分工见[权限与隐私](page:musickit-access-and-privacy)。"
                ]
            }
        ],
        "faq": [
            {
                "q": "Music-list 会让桌面时钟屏幕一直亮着吗？",
                "a": "不会。它不修改系统自动锁定设置；想让屏幕亮得更久，请连接充电器并在 iOS 设置里调整自动锁定。"
            },
            {
                "q": "不打开 App 也能控制播放吗？",
                "a": "可以。时钟下方的控制与主屏幕小组件都提供播放、暂停、上一首与下一首。"
            },
            {
                "q": "没有队列时桌面时钟会显示什么？",
                "a": "会加载最近播放的歌曲；没有最近历史时使用个人推荐。"
            },
            {
                "q": "桌面设置需要 Music-list 账号吗？",
                "a": "不需要。Music-list 没有自己的账号，设置留在设备本机，音乐通过 MusicKit 来自 Apple Music。"
            }
        ],
        "related": [
            "flip-clock",
            "now-playing",
            "play-pause-skip-from-widget",
            "musickit-access-and-privacy"
        ],
        "final": {
            "eyebrow": "Music-list · 桌面设置",
            "title": "把时间与音乐一起放上桌。",
            "text": "下载 Music-list，让一块屏幕同时照看时间与歌单。"
        }
    }
})
