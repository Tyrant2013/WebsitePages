# -*- coding: utf-8 -*-
"""English copy for the HiFocos site.

Facts come from the HiFocus project (version 1.0.4): the flip lock that starts
timing when the phone lies face down, the focus tag editor, the easy, hard and
allow-list focus modes, the day, month and year statistics, the month widget,
the settings screen and the App Store listing. No prices, ratings or review
counts are asserted.
"""

UI = {
    "skip": "Skip to content",
    "brand_home": "HiFocos home",
    "primary_nav": "Primary navigation",
    "language": "Language",
    "home": "Home",
    "features": "Features",
    "support": "Support",
    "privacy": "Privacy",
    "store_kicker": "Download on the",
    "store_label": "App Store",
    "learn_more": "Learn more",
    "quick_answer": "The short version",
    "faq_eyebrow": "FAQ",
    "faq_title": "Questions, answered",
    "related_title": "Keep exploring",
    "final_eyebrow": "Turn it over",
    "final_title": "Focus starts face down.",
    "final_text": "Download HiFocos, add a tag, and let the phone rest on the desk while the timer runs.",
    "footer_tagline": "A focus app that starts when the phone is face down: flip lock, focus modes, tasks and the statistics behind them.",
    "footer_explore": "Explore",
    "footer_legal": "Help",
    "rights": "© 2026 HiFocos. All rights reserved.",
    "breadcrumb": "Breadcrumb",
    "updated_label": "Updated",
}

PAGES = {}

PAGES["home"] = {
    "title": "HiFocos — Focus that starts face down",
    "description": "Flip the phone face down to start focusing, keep other apps locked with Screen Time, and read the day, month and year in focus statistics and a large month widget.",
    "keywords": "HiFocus, HiFocos, focus timer, flip phone focus, app blocker, focus statistics, focus widget, focus mode",
    "eyebrow": "Focus app",
    "h1": "Flip the phone over.\n*Focus begins.*",
    "lede": "HiFocos starts the timer when the phone lies face down on the desk. While it stays there, other apps are locked. Pick it up and the app records the lapse instead of pretending nothing happened.",
    "hero_points": [
        "Face-down start, measured by the motion sensor",
        "Easy, hard and allow-list focus modes",
        "Day, month and year statistics",
        "A large month heatmap widget",
    ],
    "hero_secondary": "See what HiFocos does",
    "hero_screen": "home",
    "hero_alt": "HiFocos focus screen with a 25 minute timer, the Reading tag and a Start button.",
    "hero_badge": "Flip to focus",
    "hero_icon": "flip",
    "strip": ["Flip lock", "Focus modes", "Tasks", "Statistics", "Widget", "iCloud"],
    "features_intro": {
        "eyebrow": "Inside HiFocos",
        "title": "Four ways the app keeps you here.",
        "text": "Each page follows one part of the app: the flip that starts a session, the timer and its breaks, the three focus modes, and the numbers that come out at the end.",
    },
    "features": [
        {
            "icon": "flip",
            "kicker": "01 · Flip lock",
            "title": "The desk becomes the start button",
            "text": "Timing and app locking begin when the phone is face down. Picking it up is counted as time lost while the session keeps running.",
            "link": "flip-focus-lock",
            "link_label": "Explore flip lock",
        },
        {
            "icon": "timer",
            "kicker": "02 · Focus timer",
            "title": "Sessions, breaks and background sound",
            "text": "A tag carries a duration and the timer runs short and long breaks, an optional alert and a choice of background noise.",
            "link": "focus-timer",
            "link_label": "Explore the timer",
        },
        {
            "icon": "lock",
            "kicker": "03 · Focus modes",
            "title": "Three levels of staying put",
            "text": "Easy can be stopped at any time, hard does not let the app be left, and the allow list keeps only the apps you chose open.",
            "link": "focus-modes",
            "link_label": "Explore focus modes",
        },
        {
            "icon": "chart",
            "kicker": "04 · Statistics",
            "title": "Held time, lost time, patience",
            "text": "Focus minutes, abandoned sessions, pick-ups and the wait before the first pick-up, counted by day, month and year.",
            "link": "focus-statistics",
            "link_label": "Explore the statistics",
        },
    ],
    "gallery": {
        "eyebrow": "A look inside",
        "title": "The timer, the tags and the month behind them.",
        "text": "Screens from the app: the focus timer, the tag picker, the three focus modes and a month of statistics.",
        "items": [
            {"screen": "home", "kicker": "Focus", "title": "Twenty-five minutes, one tag.", "alt": "HiFocos focus screen with a 25 minute countdown and the Reading tag."},
            {"screen": "picker", "kicker": "Tags", "title": "Study, sport or something else.", "alt": "HiFocos tag picker with Study and Sport chips and a More Focus Tags button."},
            {"screen": "modes", "kicker": "Modes", "title": "Easy, hard or allow list.", "alt": "HiFocos focus mode sheet listing Easy, Hard and Allow List with a short explanation for each."},
            {"screen": "stats-month", "kicker": "Statistics", "title": "The month, day by day.", "alt": "HiFocos month statistics with focused and abandoned totals and a calendar of the month."},
        ],
    },
    "values": {
        "eyebrow": "The approach",
        "title": "A focus app should get out of the way.",
        "text": "HiFocos is deliberately plain. There is one timer, a short list of settings, and a record that is written while you work instead of after.",
        "items": [
            {"title": "Physical first", "text": "The most important interaction is putting the phone down. Everything else follows from that one gesture, including the lock and the timer."},
            {"title": "Honest numbers", "text": "A pick-up is recorded as lost time. The statistics separate what was focused from what was abandoned, so the total means something."},
            {"title": "Your record", "text": "Sessions and tags are stored with the app and, with Premium, synced through your own iCloud. There is no feed and no account to create."},
        ],
    },
    "pro": {
        "eyebrow": "HiFocos Premium",
        "title": "More tags, more tasks, one iCloud.",
        "text": "The free app allows three focus tags and three daily tasks. Premium removes both limits, adds iCloud sync and unlocks the allow-list mode, as a lifetime purchase shown on the App Store purchase screen.",
        "bullets": [
            "Unlimited focus tags",
            "Unlimited daily tasks",
            "iCloud sync between devices",
            "Allow-list focus mode",
        ],
        "link_label": "See HiFocos on the App Store",
        "icon": "spark",
    },
    "trust": {
        "eyebrow": "Your data",
        "title": "The record stays with you.",
        "text": "HiFocos keeps focus tags, tasks, sessions and statistics in the app's own store. With iCloud enabled, the same records sync through your Apple account instead of a developer server.",
        "points": [
            {"title": "Stored on the device", "text": "Tags, tasks and focus records are written locally, so the timer works without a connection."},
            {"title": "Through your iCloud", "text": "Premium syncs the same records through your own iCloud account. The developer does not run a separate server for them."},
            {"title": "Permissions on request", "text": "Motion is used to notice the phone is face down, Screen Time is used to lock apps, and notifications are used for reminders."},
        ],
        "link_label": "Read the privacy policy",
    },
    "faq": [
        {
            "q": "What starts a focus session?",
            "a": "Placing the phone face down on the desk. The motion sensor confirms the position, then the timer and the app lock start together. Lifting the phone does not pause the timer; it is recorded as time lost.",
        },
        {
            "q": "Is HiFocos free?",
            "a": "The app can be used without a purchase, with up to three focus tags and three daily tasks. Premium removes those limits, adds iCloud sync and unlocks the allow-list mode.",
        },
        {
            "q": "Which permissions does the app ask for?",
            "a": "Motion and fitness for the face-down detection, Screen Time to lock apps during a session, and notifications for reminders. Each one is requested when its feature is used.",
        },
        {
            "q": "Can I use the timer without locking apps?",
            "a": "Yes. A focus mode can be stopped at any time, and the session is still recorded. The lock is a choice, not a requirement.",
        },
    ],
    "faq_title": "A few practical questions",
    "final": {
        "eyebrow": "Start with one tag",
        "title": "Put the phone down.",
        "text": "Download HiFocos, choose a tag and let the desk do the rest.",
    },
}

PAGES["flip-focus-lock"] = {
    "title": "Face-Down Focus Lock with Motion Detection | HiFocos",
    "description": "Start a session by placing the phone face down: HiFocos detects the position with the motion sensor, locks other apps with Screen Time and logs every pick-up.",
    "keywords": "flip focus lock, face down phone focus, motion sensor focus app, app blocker, screen time lock, HiFocos",
    "eyebrow": "Flip lock",
    "h1": "The desk is the start button.",
    "lede": "Most focus apps start with a tap and end with a notification. HiFocos starts when the phone is face down, and it treats the moment you pick it up as part of the record.",
    "quick": [
        "Timing and app locking begin on the face-down position.",
        "The motion sensor needs about 1.5 seconds to confirm it.",
        "Picking the phone up is counted as time lost, not a pause.",
    ],
    "hero_screen": "home",
    "hero_alt": "HiFocos focus screen with a 25 minute timer and the Reading tag before a session starts.",
    "section_screen": "settings",
    "section_alt": "HiFocos settings with the Focus Lock row, short break, long break and appearance.",
    "section_caption": "Flip lock, breaks and appearance live in one settings screen.",
    "sections": [
        {
            "eyebrow": "The flip",
            "h2": "Face down, then the clock runs.",
            "paragraphs": [
                "Tapping Start does not begin the countdown. It opens the flip page and waits for the phone to lie face down; only then do the timer and the app lock begin, so the session measures time away from the screen rather than time with the app open.",
                "The sensor needs a moment to confirm the position, which keeps a wave of the hand from starting a session. Once confirmed, the phone can be picked up at any time without stopping the timer.",
            ],
        },
        {
            "eyebrow": "The lock",
            "h2": "Other apps stay closed while it rests.",
            "paragraphs": [
                "With the Screen Time permission, HiFocos blocks other apps for as long as the phone is face down. Apps you add as exceptions stay available, so a call, a timer or a music app can be left open on purpose.",
                "Some things cannot be locked: system apps such as Phone and Control Center are outside the app's reach. The app says so on the settings page instead of promising a total lock.",
            ],
        },
        {
            "eyebrow": "The record",
            "h2": "A pick-up is data, not a failure.",
            "paragraphs": [
                "Lifting the phone during a session is recorded as time lost. The session continues, the lost minutes accumulate, and the statistics later show how long the phone was held compared with how long it stayed down.",
                "The settings also control whether the screen stays on and whether an encouragement message appears when the phone is lifted. If Screen Time or motion access is revoked, flip lock turns itself off while timing and history keep working.",
            ],
            "bullets": [
                "Face-down detection with a short stability window.",
                "Screen Time lock with an exception list.",
                "Pick-ups recorded as lost time.",
            ],
        },
    ],
    "faq": [
        {
            "q": "Does picking up the phone pause the session?",
            "a": "No. The timer keeps running while the phone is in your hand, and the time is recorded as lost. The lock is not released until the session ends.",
        },
        {
            "q": "Can I keep a few apps available?",
            "a": "Yes. Apps chosen as exceptions stay usable during a session. System apps such as Phone and Control Center cannot be locked at all.",
        },
        {
            "q": "What happens if I revoke motion or Screen Time access?",
            "a": "Flip lock turns itself off, because it cannot detect the position or lock apps without those permissions. Timing and the existing history continue to work.",
        },
    ],
    "faq_title": "About flip lock",
    "related": ["focus-timer", "focus-modes", "focus-statistics"],
    "nav_label": "Flip lock",
    "card_title": "Flip focus lock",
    "card_text": "Face-down timing, an app lock and every pick-up recorded.",
    "updated": "2026-12-30",
    "final": {
        "eyebrow": "Turn it over",
        "title": "Let the phone rest.",
        "text": "Download HiFocos and start the next session by placing the phone face down.",
    },
}

PAGES["focus-timer"] = {
    "title": "Focus Timer with Short and Long Breaks | HiFocos",
    "description": "Give each tag its own duration, run short and long breaks on a rhythm you choose, and finish a session with a sound, a vibration or silence.",
    "keywords": "focus timer, pomodoro timer, study timer, focus break timer, background noise, HiFocos",
    "eyebrow": "Focus timer",
    "h1": "A tag, a duration, a quiet phone.",
    "lede": "The timer is the plainest screen in HiFocos: a large countdown, the tag it belongs to, and a Start button. The detail is underneath, in the breaks and the sound.",
    "quick": [
        "A duration for every focus tag.",
        "Short breaks, long breaks and how often the long one comes.",
        "Background noise, an end alert and vibration.",
    ],
    "hero_screen": "home",
    "hero_alt": "HiFocos focus timer showing 25 minutes, the Reading tag and a Start button.",
    "section_screen": "picker",
    "section_alt": "HiFocos tag picker over the timer, with Study and Sport chips and a More Focus Tags button.",
    "section_caption": "Switching the tag changes the duration above it.",
    "sections": [
        {
            "eyebrow": "The session",
            "h2": "Each tag keeps its own length.",
            "paragraphs": [
                "A focus tag is not only a label. It carries a colour, a duration and an optional reminder, so a reading tag can run for 25 minutes while a workout tag runs for something else entirely.",
                "The timer uses that duration every time the tag is selected. There is no separate preset list to manage, and the tag row sits under the countdown so the current context stays visible.",
            ],
        },
        {
            "eyebrow": "The breaks",
            "h2": "Rest is part of the rhythm.",
            "paragraphs": [
                "After a focus session, HiFocos runs a short break and, after a set number of short breaks, a long one. The settings hold the short break, the long break, and how many short breaks come before the long one; the defaults are five minutes, thirty minutes and four short breaks.",
                "Breaks are their own phase, so the app knows the difference between focused time and resting time when the statistics are calculated.",
            ],
        },
        {
            "eyebrow": "The sound",
            "h2": "Quiet, or exactly as quiet as you like.",
            "paragraphs": [
                "Background sound can be off or one of several fixed noises, including white noise, pink noise, a fan, the ocean, underwater, light rain and heavy rain. The end of a session can be marked with a chime, a short alert or a vibration.",
                "Sound is a per-session choice rather than a global switch, so a session can be silent in a shared room and audible at home.",
            ],
            "bullets": [
                "A duration stored on the tag itself.",
                "Short and long breaks with a configurable rhythm.",
                "Background noise, an end alert and vibration.",
            ],
        },
    ],
    "faq": [
        {
            "q": "Where do I change the focus duration?",
            "a": "In the tag editor. Each tag holds its own duration, so changing the tag is how you change the length of the session.",
        },
        {
            "q": "How are long breaks scheduled?",
            "a": "After a number of short breaks that you set, the next break is a long one. The settings screen holds the short break length, the long break length and how many short breaks come first.",
        },
        {
            "q": "Can I run the timer without sound?",
            "a": "Yes. Background noise can be off and the end of the session can be silent. A vibration or a short alert can be used instead.",
        },
    ],
    "faq_title": "About the timer",
    "related": ["flip-focus-lock", "focus-modes", "focus-statistics"],
    "nav_label": "Focus timer",
    "card_title": "Focus timer",
    "card_text": "A duration per tag, a break rhythm and optional sound.",
    "updated": "2026-12-30",
    "final": {
        "eyebrow": "Set the length",
        "title": "One tag, one countdown.",
        "text": "Download HiFocos and give the next session a duration you can keep.",
    },
}

PAGES["focus-modes"] = {
    "title": "Easy, Hard and Allow-List Focus Modes | HiFocos",
    "description": "Choose how strictly the phone stays put: stop anytime in easy mode, stay inside the app in hard mode, or leave only chosen apps open with the allow list.",
    "keywords": "focus mode, app blocker, strict focus mode, allow list focus, screen time focus, HiFocos",
    "eyebrow": "Focus modes",
    "h1": "Three levels of staying put.",
    "lede": "Focus is not the same task at 9 in the morning and 11 at night. HiFocos lets the level of commitment change without changing the timer or the record.",
    "quick": [
        "Easy can be stopped at any time.",
        "Hard does not let the app be left while the session runs.",
        "Allow list keeps only the apps you choose open.",
    ],
    "hero_screen": "modes",
    "hero_alt": "HiFocos focus mode sheet with Easy, Hard and Allow List options and a one-line description for each.",
    "section_screen": "home",
    "section_alt": "HiFocos timer screen with the Reading tag, before a session starts.",
    "section_caption": "The mode is chosen before the phone goes face down.",
    "sections": [
        {
            "eyebrow": "Easy",
            "h2": "A habit you can stop.",
            "paragraphs": [
                "Easy mode can be stopped at any time. It suits a first week of focusing, a short session between meetings, or a day when the phone has to stay within reach.",
                "The record does not care which mode was used. A session in easy mode is still a session, and its minutes are counted the same way.",
            ],
        },
        {
            "eyebrow": "Hard",
            "h2": "The app stays in front.",
            "paragraphs": [
                "Hard mode does not allow the app to be left while the session runs. It is the right choice when the problem is not the phone in your hand but the habit of switching away.",
                "As with every session, the phone still goes face down to start. Hard mode adds a lock on leaving the app on top of the focus lock, not instead of it.",
            ],
        },
        {
            "eyebrow": "Allow list",
            "h2": "Only the exceptions stay open.",
            "paragraphs": [
                "Allow-list mode uses the Screen Time permission to keep only chosen apps available during a session. A notes app, a reference book or a music player can stay open while everything else is closed.",
                "The allow-list mode is part of Premium. Without the Screen Time permission, easy and hard modes remain available and the timer works as before.",
            ],
            "bullets": [
                "Easy, hard and allow-list modes for different days.",
                "The mode changes the lock, not the timer.",
                "Allow list needs Screen Time access.",
            ],
        },
    ],
    "faq": [
        {
            "q": "Which mode should a beginner use?",
            "a": "Easy. It can be stopped at any time, and the session is still recorded. Hard and allow-list modes can come later, once the habit of putting the phone down exists.",
        },
        {
            "q": "Does hard mode block the whole phone?",
            "a": "No. Hard mode does not allow the app to be left while the session runs. It is not a system-wide block of every app.",
        },
        {
            "q": "Is the allow list free?",
            "a": "Allow-list mode is part of Premium. Easy and hard modes are available without a purchase.",
        },
    ],
    "faq_title": "About focus modes",
    "related": ["flip-focus-lock", "focus-timer", "focus-statistics"],
    "nav_label": "Focus modes",
    "card_title": "Focus modes",
    "card_text": "Easy, hard and allow list, chosen per session.",
    "updated": "2026-12-30",
    "final": {
        "eyebrow": "Pick a level",
        "title": "Match the day you are having.",
        "text": "Download HiFocos and start gently in easy mode, or close the doors in hard mode.",
    },
}

PAGES["focus-statistics"] = {
    "title": "Focus Statistics, Pick-Ups and Monthly Heatmap | HiFocos",
    "description": "See focused and abandoned sessions, minutes held and lost, average pick-ups and patience before the first lift, for the day, month and year.",
    "keywords": "focus statistics, focus history, pick up counter, focus heatmap, monthly focus report, HiFocos",
    "eyebrow": "Statistics",
    "h1": "What the phone actually did.",
    "lede": "The timer answers whether you are focusing now. The statistics answer the slower question: how long the phone stayed down, and how often you reached for it.",
    "quick": [
        "Day, week, month and year views.",
        "Focused and abandoned sessions, with averages.",
        "Pick-ups, patience and a month heatmap.",
    ],
    "hero_screen": "stats-month",
    "hero_alt": "HiFocos month statistics with focused and abandoned totals and a calendar for the month.",
    "section_screen": "stats-day",
    "section_alt": "HiFocos day statistics with focused and abandoned sessions, averages and a focused per lost chart.",
    "section_caption": "The day view keeps the sessions and the lost minutes apart.",
    "sections": [
        {
            "eyebrow": "The totals",
            "h2": "Focused and abandoned, side by side.",
            "paragraphs": [
                "The statistics screen opens on the day and shows focused sessions, abandoned sessions and the average of each. Changing the period to week, month or year keeps the same card layout, so the comparison is immediate.",
                "A session counts as focused when the countdown reaches the end. An abandoned session is one that was ended early, and it stays in the record rather than disappearing.",
            ],
        },
        {
            "eyebrow": "The charts",
            "h2": "Held time against time in hand.",
            "paragraphs": [
                "The focused and lost chart places minutes held down next to minutes with the phone in hand, day by day. A second chart shows patience before the first pick-up, which is the time between the flip and the first lift, and treats a longer wait as a better result.",
                "Two more views break the same record differently: pick-ups per day as a heatmap, and the hours when the phone stays flipped. Together they show not only how much you focused but when the habit is weakest.",
            ],
        },
        {
            "eyebrow": "The month and the year",
            "h2": "One glance, one calendar.",
            "paragraphs": [
                "The month view keeps a calendar with the focused and abandoned marks for each day. The year view arranges the twelve months as a grid, each with its own totals.",
                "The large month widget on the Home Screen follows the same data: the month name, the focused duration and a thermodynamic chart of the month, without opening the app.",
            ],
            "bullets": [
                "Focused and abandoned sessions with averages.",
                "Patience, pick-up heat and hourly spread.",
                "Month calendar, year grid and a large month widget.",
            ],
        },
    ],
    "faq": [
        {
            "q": "What counts as an abandoned session?",
            "a": "A session that ends before the countdown reaches zero. It is recorded as abandoned and kept in the history instead of being removed.",
        },
        {
            "q": "What does patience mean?",
            "a": "The time between the phone being placed face down and the first time it is picked up. A longer patience is treated as a better result in the chart.",
        },
        {
            "q": "Does the widget show the same data?",
            "a": "Yes. The large month widget reads the same focus records as the statistics screen: the month name, the total focused duration and a daily heatmap.",
        },
    ],
    "faq_title": "About the numbers",
    "related": ["flip-focus-lock", "focus-timer", "focus-modes"],
    "nav_label": "Statistics",
    "card_title": "Focus statistics",
    "card_text": "Sessions, pick-ups, patience and a month heatmap.",
    "updated": "2026-12-30",
    "final": {
        "eyebrow": "Look at the month",
        "title": "The number is the side effect.",
        "text": "Download HiFocos and let the statistics show how the phone behaved, not how you felt.",
    },
}

PAGES["support"] = {
    "title": "HiFocos Support — Contact and Common Questions",
    "description": "Get help with HiFocos: flip lock permissions, Screen Time, focus statistics, iCloud sync and restoring Premium on a new device.",
    "keywords": "HiFocos support, HiFocus help, flip lock not working, restore purchase, iCloud sync",
    "eyebrow": "Support",
    "h1": "A real person reads the mail.",
    "lede": "If a session, a permission or a purchase is not behaving, write to the developer. Include the app version, the iOS version and the screen you were on when the problem appeared.",
    "contact_eyebrow": "Contact",
    "contact_title": "Tell us what happened.",
    "contact_text": "Email is the support channel for HiFocos. A screenshot of the screen helps, and so does the focus tag or the mode involved. Please do not send personal notes you keep inside a tag name.",
    "sections": [
        {
            "h2": "Permissions, flip lock and Screen Time",
            "paragraphs": [
                "Flip lock needs motion and fitness access to notice the phone is face down, and Screen Time access to lock other apps. If either permission is missing, the app says so on the Focus Lock page and flip lock stays off while the timer and history keep working.",
                "If the phone never starts a session, check that motion access is allowed for HiFocos in iOS Settings, then reopen the app. If other apps are not locked, check Screen Time access on the same page.",
            ],
        },
        {
            "h2": "Purchases, iCloud and the widget",
            "paragraphs": [
                "Premium is a lifetime purchase made through the App Store. If you reinstall the app or move to a new device, use the restore option on the purchase screen with the same Apple account. iCloud sync needs the same Apple account on both devices.",
                "Widgets refresh on the system's schedule, so opening the app is the quickest way to bring the month widget up to date.",
            ],
        },
    ],
    "faq": [
        {
            "q": "Flip lock does not start. What should I check?",
            "a": "Open iOS Settings and allow Motion and Fitness for HiFocos, and allow Screen Time access on the Focus Lock page. Without both permissions flip lock stays off; the timer and history still work.",
        },
        {
            "q": "How do I restore Premium?",
            "a": "Open the purchase screen in HiFocos and choose restore while signed in with the Apple account used for the purchase. If the purchase is not found, write to support with the purchase date.",
        },
        {
            "q": "Why is my focus data missing on a new device?",
            "a": "Premium syncs records through iCloud. Check that the same Apple account is active on both devices and that iCloud is available, then reopen the app.",
        },
        {
            "q": "Why does the widget not update immediately?",
            "a": "iOS decides when widgets refresh. HiFocos asks for an update after a session, and opening the app always shows the current record.",
        },
    ],
    "faq_title": "Common questions",
    "final": {
        "eyebrow": "Still stuck?",
        "title": "Send the details.",
        "text": "Write to knowtimefeeback@163.com and include the app version and a short description of the issue.",
    },
}

PAGES["privacy"] = {
    "title": "HiFocos Privacy Policy",
    "description": "How HiFocos handles focus data: stored with the app and in your iCloud, with motion and Screen Time permissions used only for flip lock.",
    "keywords": "HiFocos privacy, focus data, iCloud, motion permission, Screen Time privacy",
    "eyebrow": "Privacy",
    "h1": "Your focus record is yours.",
    "lede": "HiFocos is a focus timer, not a data business. This page explains what the app stores, which permissions it asks for, and what this website does.",
    "updated": "2026-12-30",
    "website_notice": {
        "title": "About this website",
        "paragraphs": [
            "This website is a static site. It does not set advertising or analytics cookies, does not load third-party scripts, and does not ask you to create an account. The hosting provider may process ordinary technical logs, such as the requested page and the time of the request, to serve and protect the site.",
            "The only direct contact channel is email. If you write to support, your message is handled by the mail providers involved in sending and receiving it.",
        ],
    },
    "blocks": [
        {"type": "heading", "text": "What HiFocos stores"},
        {"type": "paragraph", "text": "HiFocos stores the focus tags you create, their colours, durations and reminders, the daily tasks you add, and the focus sessions with their start, length, result and pick-up statistics. The app also stores settings such as the break lengths and the appearance."},
        {"type": "paragraph", "text": "The app does not require a HiFocos account and does not collect information about you for advertising, profiling or sale."},
        {"type": "heading", "text": "iCloud sync"},
        {"type": "paragraph", "text": "With Premium and iCloud enabled, the same records sync through your own iCloud account, so they can appear on your other devices. The developer does not operate a separate server for focus data."},
        {"type": "heading", "text": "Motion, Screen Time and notifications"},
        {"type": "paragraph", "text": "Motion and fitness data is used to tell whether the phone is face down, which is what starts a session. Screen Time access is used to lock other apps during a session and, in allow-list mode, to keep chosen apps available. Notifications are used for reminders. The app reads these permissions only for those features."},
        {"type": "heading", "text": "Purchases"},
        {"type": "paragraph", "text": "HiFocos Premium, a lifetime purchase, is processed by Apple through the App Store. The app uses a purchase management service to check whether the purchase is active; the developer does not receive your payment details."},
        {"type": "heading", "text": "Deleting data"},
        {"type": "paragraph", "text": "Tags, tasks and focus records can be deleted in the app. Deleting the app removes its local data; copies in iCloud are governed by your iCloud settings, where you can also remove the app's data."},
        {"type": "heading", "text": "Contact"},
        {"type": "paragraph", "text": "Questions about privacy can be sent to knowtimefeeback@163.com."},
    ],
}
