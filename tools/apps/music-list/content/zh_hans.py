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
