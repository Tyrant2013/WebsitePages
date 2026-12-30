# -*- coding: utf-8 -*-
"""English copy for the Music-list site.

Facts come from Music-list 1.1.2: the digital clock with date and weekday, the
artwork background, the Apple Music connection, the control bar, the recent and
recommended playlist views, the Default and Colorful widgets in three sizes and
the lifetime membership. No prices or review counts are asserted.
"""

UI = {
    "skip": "Skip to content",
    "brand_home": "Music-list home",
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
    "final_eyebrow": "Set it on the desk",
    "final_title": "Time and music, one screen.",
    "final_text": "Download Music-list, connect Apple Music, and let the clock take over the screen.",
    "footer_tagline": "A digital clock for iPhone that plays Apple Music, with widgets that keep the current song and its controls on the Home Screen.",
    "footer_explore": "Explore",
    "footer_legal": "Help",
    "rights": "© 2026 Music-list. All rights reserved.",
    "breadcrumb": "Breadcrumb",
    "updated_label": "Updated",
}

PAGES = {}

PAGES["home"] = {
    "title": "Music-list — a flip clock that plays Apple Music",
    "description": "A large digital clock with the date, weekday and current song, plus Home Screen widgets in two styles with playback controls built in.",
    "keywords": "Music-list, flip clock, digital clock app, Apple Music widget, music widget, iPhone clock",
    "eyebrow": "Clock and music",
    "h1": "A clock on the desk.\n*Your music in reach.*",
    "lede": "Music-list fills the screen with a large digital clock, the date and the song that is playing, then keeps the same controls on the Home Screen in a widget.",
    "hero_points": [
        "A digital clock with date and weekday",
        "Apple Music playback on the same screen",
        "Two widget styles in three sizes",
        "The artwork colours the background",
    ],
    "hero_secondary": "See what Music-list shows",
    "hero_screen": "clock",
    "hero_alt": "Music-list clock face with a large digital time, the date and weekday, the current track and playback controls.",
    "hero_badge": "Clock and controls",
    "hero_icon": "clock",
    "strip": ["Clock", "Widgets", "Apple Music", "Playlists", "Likes", "Membership"],
    "features_intro": {
        "eyebrow": "Inside Music-list",
        "title": "A clock, a widget and a player.",
        "text": "The clock face is the reason to leave the app open; the widget is the reason to close it; the player is what connects the two.",
    },
    "features": [
        {
            "icon": "clock",
            "kicker": "01 · Clock face",
            "title": "Digits you can read across a room",
            "text": "Date, weekday and a large flip-style time face that updates every second, on a background blurred from the current artwork.",
            "link": "flip-clock",
            "link_label": "Explore the clock",
        },
        {
            "icon": "widget",
            "kicker": "02 · Widgets",
            "title": "The controls, off the app",
            "text": "Default and Colorful styles in small, medium and large, each showing the current song and its playback controls.",
            "link": "music-widget",
            "link_label": "Explore the widgets",
        },
        {
            "icon": "note",
            "kicker": "03 · Apple Music",
            "title": "One tap to play, skip or like",
            "text": "Play and pause, move to the previous or next track and like the current song, with recent and recommended playlists behind the notes icon.",
            "link": "now-playing",
            "link_label": "Explore playback",
        },
    ],
    "gallery": {
        "eyebrow": "A look inside",
        "title": "The face, the widgets, the connection.",
        "text": "Real screens from the app: the clock face, the Home Screen widgets and the Apple Music connection page.",
        "items": [
            {"screen": "clock", "kicker": "Clock", "title": "Large digits, date and weekday.", "alt": "Music-list clock face with a large digital time, date and weekday, current track and controls."},
            {"screen": "widgets", "kicker": "Widgets", "title": "Medium and small on the Home Screen.", "alt": "iPhone Home Screen with a medium Music-list widget showing artwork and controls and a small square widget below it."},
            {"screen": "connect", "kicker": "Connect", "title": "The door to Apple Music.", "alt": "Music-list connection screen asking for access to the music library, with an Apple Music button."},
        ],
    },
    "values": {
        "eyebrow": "The approach",
        "title": "A desk clock that happens to be a player.",
        "text": "Music-list is not a library manager. It is a clock you can put on a stand, with enough music control to keep the room going.",
        "items": [
            {"title": "Readable first", "text": "The time is the largest element on the screen. The date and the weekday follow, and the music sits underneath."},
            {"title": "One background", "text": "The current artwork is blurred behind the clock, so the screen matches the song without hiding the digits."},
            {"title": "Controls where you are", "text": "The same playback controls appear on the Home Screen widget, so pausing does not mean opening the app."},
        ],
    },
    "pro": {
        "eyebrow": "Music-list membership",
        "title": "A lifetime purchase, not a subscription.",
        "text": "The app can be tried before a membership is bought; once the trial is used up, playback and the widgets ask for the lifetime purchase shown on the App Store purchase screen.",
        "bullets": [
            "One lifetime purchase",
            "Playback and widgets after the trial",
            "Restore on a new device with the same Apple account",
        ],
        "link_label": "See Music-list on the App Store",
        "icon": "spark",
    },
    "trust": {
        "eyebrow": "Your data",
        "title": "Apple Music stays in charge of the music.",
        "text": "Music-list reads the current queue through Apple's MusicKit and keeps the clock, the widget and the controls in step. There is no Music-list account.",
        "points": [
            {"title": "Permission before access", "text": "The app asks for access to the music library before it shows or controls a track, and the connection page explains why."},
            {"title": "The system player", "text": "Playback uses the system music player, so what the clock shows matches what the iPhone is playing."},
            {"title": "Purchase through Apple", "text": "The lifetime membership is processed by the App Store, and the app checks whether the purchase is active."},
        ],
        "link_label": "Read the privacy policy",
    },
    "faq": [
        {
            "q": "Does Music-list need an Apple Music subscription?",
            "a": "The app connects to Apple Music through MusicKit. Without a subscription, catalog playback may be limited by Apple, and the app may offer the Apple Music subscription page.",
        },
        {
            "q": "Which widget sizes are available?",
            "a": "The Default and Colorful styles both support the small, medium and large Home Screen sizes.",
        },
        {
            "q": "Can I control playback from the widget?",
            "a": "Yes. The widget includes playback controls, so the current song can be paused, resumed or skipped without opening the app.",
        },
        {
            "q": "Is the app a subscription?",
            "a": "No. The membership is a lifetime purchase made through the App Store, with a trial before it.",
        },
    ],
    "faq_title": "A few practical questions",
    "final": {
        "eyebrow": "Set the screen down",
        "title": "Time and music, together.",
        "text": "Download Music-list, connect Apple Music and leave the clock on the desk.",
    },
}

PAGES["flip-clock"] = {
    "title": "Flip-Style Digital Clock with Date | Music-list",
    "description": "Turn the iPhone into a large digital clock: date, weekday and a second-by-second time face, with the current song and its controls below.",
    "keywords": "flip clock app, digital clock iPhone, desk clock app, clock with date, Music-list",
    "eyebrow": "Clock face",
    "h1": "Big digits, small distractions.",
    "lede": "The clock face is the first thing Music-list shows. A large time, the date and the weekday, with a second hand you can actually see move.",
    "quick": [
        "A large digital time face with a bundled clock font.",
        "Date and weekday above the digits.",
        "The current artwork blurred behind everything.",
    ],
    "hero_screen": "clock",
    "hero_alt": "Music-list clock face with a large digital time, date and weekday and playback controls.",
    "section_screen": "widgets",
    "section_alt": "iPhone Home Screen with a medium Music-list widget with artwork and playback controls and a small square widget below.",
    "section_caption": "The same track and controls, reduced to a widget.",
    "sections": [
        {
            "eyebrow": "The face",
            "h2": "A time you can read across the room.",
            "paragraphs": [
                "The time is drawn with the clock font bundled into the app, so the digits keep the segmented, flip-board look on every device. The face refreshes every second rather than every minute.",
                "Above the digits sit the date and the weekday, both in the same typeface. The layout stays legible from a stand or a desk, which is where the app is usually left.",
            ],
        },
        {
            "eyebrow": "The colour",
            "h2": "The artwork sets the background.",
            "paragraphs": [
                "Behind the white digits, the current song's artwork is stretched and blurred to fill the screen. The clock changes colour with the music instead of using a fixed theme.",
                "The blur also keeps the contrast: the digits stay white, the background stays quiet, and the text underneath does not fight the time.",
            ],
        },
        {
            "eyebrow": "The room",
            "h2": "A screen that earns its place.",
            "paragraphs": [
                "The clock face hides the status bar, so the phone reads as a clock rather than an app. The top bar keeps two small icons for playlists and settings, and the playback controls sit at the bottom.",
                "The layout adapts to the available width, which keeps the digits intact on an iPad as well as an iPhone.",
            ],
            "bullets": [
                "Second-by-second digital time.",
                "Date, weekday and blurred artwork.",
                "Playlist and settings icons kept out of the way.",
            ],
        },
    ],
    "faq": [
        {
            "q": "Does the clock show seconds?",
            "a": "The time face refreshes every second, so the seconds move while the app is open.",
        },
        {
            "q": "Does the screen stay awake?",
            "a": "Music-list does not change the system auto-lock setting. Keep the phone on a charger or adjust auto-lock in iOS Settings if the screen should stay on longer.",
        },
        {
            "q": "Can I change the clock colours?",
            "a": "The background comes from the current artwork, blurred behind the digits, so it changes with the song rather than with a colour setting.",
        },
    ],
    "faq_title": "About the clock",
    "related": ["music-widget", "now-playing"],
    "nav_label": "Clock face",
    "card_title": "Flip clock",
    "card_text": "Large digits, date, weekday and artwork behind them.",
    "updated": "2026-12-30",
    "final": {
        "eyebrow": "Put it on the stand",
        "title": "The time, made large.",
        "text": "Download Music-list and leave the clock face open on the desk.",
    },
}

PAGES["music-widget"] = {
    "title": "Apple Music Widget with Playback Controls | Music-list",
    "description": "Default and Colorful widgets in small, medium and large: artwork, the current song and play, previous and next controls on the Home Screen.",
    "keywords": "Apple Music widget, music widget, Home Screen widget, playback control widget, now playing widget, Music-list",
    "eyebrow": "Widgets",
    "h1": "The controls, off the app.",
    "lede": "The widget is the part of Music-list that stays on the Home Screen. It carries the artwork, the current song and enough controls to change what is playing.",
    "quick": [
        "Default and Colorful styles.",
        "Small, medium and large sizes.",
        "Playback controls inside the widget.",
    ],
    "hero_screen": "widgets",
    "hero_alt": "iPhone Home Screen with a medium Music-list widget showing artwork and playback controls and a small square widget below it.",
    "section_screen": "clock",
    "section_alt": "Music-list clock face with the current track and controls.",
    "section_caption": "The widget and the clock read the same queue.",
    "sections": [
        {
            "eyebrow": "Two styles",
            "h2": "A plain widget or a colourful one.",
            "paragraphs": [
                "The Default style keeps the artwork and the controls on a dark surface. The Colorful style changes the whole widget with the artwork, for a Home Screen that is meant to be looked at.",
                "Both styles are added from the widget gallery like any other widget, and both can be configured after they are placed.",
            ],
        },
        {
            "eyebrow": "Three sizes",
            "h2": "A square, a strip or a block.",
            "paragraphs": [
                "The small size keeps the artwork and the track. The medium size adds the playback controls in a row. The large size gives the artwork and the controls more room.",
                "The same song and the same controls appear at every size, so the choice is about space on the Home Screen rather than about features.",
            ],
        },
        {
            "eyebrow": "The controls",
            "h2": "Skip without opening anything.",
            "paragraphs": [
                "The widget buttons send playback intents to the app, which passes them to the system music player. Pausing, resuming, skipping back and skipping forward all happen from the Home Screen.",
                "When the track changes, the widget asks to refresh, so the artwork on the Home Screen follows the song instead of waiting for the next scheduled update.",
            ],
            "bullets": [
                "Default and Colorful styles.",
                "Small, medium and large Home Screen sizes.",
                "Playback controls and artwork that follow the queue.",
            ],
        },
    ],
    "faq": [
        {
            "q": "How do I add the widget?",
            "a": "Long-press the Home Screen, choose the widget gallery, find Music-list and pick a style and size. The configuration can be changed after the widget is placed.",
        },
        {
            "q": "Can I use the widget without a membership?",
            "a": "The app can be tried first. When the trial is used up, the widget asks for the lifetime membership before it keeps updating.",
        },
        {
            "q": "Why does the widget show an older song?",
            "a": "Widgets refresh on a schedule set by iOS. The app asks for a refresh when the track changes; opening the app forces the current state.",
        },
    ],
    "faq_title": "About the widget",
    "related": ["flip-clock", "now-playing"],
    "nav_label": "Widgets",
    "card_title": "Music widgets",
    "card_text": "Two styles, three sizes, playback controls included.",
    "updated": "2026-12-30",
    "final": {
        "eyebrow": "Add it once",
        "title": "Keep the controls at hand.",
        "text": "Download Music-list and add the widget to the Home Screen.",
    },
}

PAGES["now-playing"] = {
    "title": "Now Playing, Playlists and Likes for Apple Music | Music-list",
    "description": "Connect Apple Music to see the current track on the clock, play, pause and skip it, like the song, and open recent and recommended playlists.",
    "keywords": "Apple Music player, now playing app, music playlists, like song, MusicKit, Music-list",
    "eyebrow": "Playback",
    "h1": "The song is part of the clock.",
    "lede": "Music-list uses Apple Music as its player. The current track sits under the time, and the same queue feeds the clock, the widget and the playlist views.",
    "quick": [
        "Connect Apple Music with one permission screen.",
        "Previous, play or pause and next on the clock.",
        "Recent tracks, recommended playlists and likes.",
    ],
    "hero_screen": "connect",
    "hero_alt": "Music-list connection screen asking for access to the music library with an Apple Music button.",
    "section_screen": "clock",
    "section_alt": "Music-list clock face showing the current track title and playback controls.",
    "section_caption": "After the connection, the queue appears under the time.",
    "sections": [
        {
            "eyebrow": "The connection",
            "h2": "One screen before the music.",
            "paragraphs": [
                "The first launch explains what the app will do: read the music that is currently playing and control and show it in the app and the widget. The Apple Music button opens the system permission request.",
                "If nothing is queued when playback starts, Music-list loads the recently played songs, and falls back to the personal recommendation when there is no history yet.",
            ],
        },
        {
            "eyebrow": "The controls",
            "h2": "Three buttons, no menu.",
            "paragraphs": [
                "The control bar has a previous button, a large play or pause button and a next button. They drive the system music player, so the lock screen and Control Center stay in step.",
                "A heart button next to the track likes the current song. The clock keeps its size while all of this happens underneath it.",
            ],
        },
        {
            "eyebrow": "The library",
            "h2": "Playlists behind the notes icon.",
            "paragraphs": [
                "The notes icon in the top bar opens the recommended playlist view, where playlists can be opened and played. A separate view keeps the recently played songs and another keeps the favourites.",
                "The settings icon opens the connection section, the feedback section and the membership entry, which is also where an expired trial is renewed.",
            ],
            "bullets": [
                "Apple Music permission explained before the request.",
                "Previous, play or pause and next on the clock.",
                "Recent, recommended and liked music in separate views.",
            ],
        },
    ],
    "faq": [
        {
            "q": "Why does the app ask for music access?",
            "a": "MusicKit needs permission to read the current queue and to control playback. Without it, the clock can run but the track and the controls cannot.",
        },
        {
            "q": "What plays if nothing is queued?",
            "a": "Music-list loads recently played songs, and uses the personal recommendation when there is no recent history.",
        },
        {
            "q": "Does the like button change my Apple Music library?",
            "a": "The heart likes the current song through the music library, so the change follows the Apple Music account rather than staying inside Music-list.",
        },
    ],
    "faq_title": "About playback",
    "related": ["flip-clock", "music-widget"],
    "nav_label": "Playback",
    "card_title": "Now playing",
    "card_text": "Apple Music on the clock, with playlists and likes.",
    "updated": "2026-12-30",
    "final": {
        "eyebrow": "Connect the library",
        "title": "Let the clock play.",
        "text": "Download Music-list and allow access to Apple Music on the first screen.",
    },
}

PAGES["support"] = {
    "title": "Music-list Support — Apple Music and Widgets",
    "description": "Get help with Music-list: connecting Apple Music, an empty queue, widgets that do not refresh, an expired trial and restoring the lifetime purchase.",
    "keywords": "Music-list support, Apple Music permission, widget not updating, restore purchase, Music-list help",
    "eyebrow": "Support",
    "h1": "A real person reads the mail.",
    "lede": "If the clock, the connection or the widget is not behaving, write to the developer. Include the app version, the iOS version and what the screen showed at the time.",
    "contact_eyebrow": "Contact",
    "contact_title": "Tell us what happened.",
    "contact_text": "Email is the support channel for Music-list. A screenshot of the screen helps, and so does the name of the song that was playing.",
    "sections": [
        {
            "h2": "Connecting Apple Music",
            "paragraphs": [
                "The first launch shows a connection screen. If the permission was declined, open iOS Settings, find Music-list and allow access to the music library, then reopen the app.",
                "If the queue is empty, the app loads recently played songs. A device without listening history has nothing to load until something is played in Apple Music first.",
            ],
        },
        {
            "h2": "The trial and the widgets",
            "paragraphs": [
                "The membership is a lifetime purchase. When a trial ends, the purchase screen appears and the restore option brings the purchase back on a new device, provided the same Apple account is used.",
                "Widgets refresh on the system's schedule. If the artwork is behind, open the app once; the app also asks for a refresh when the track changes.",
            ],
        },
    ],
    "faq": [
        {
            "q": "The app cannot find my music. What should I check?",
            "a": "Allow access to the music library in iOS Settings and make sure the device is signed in to Apple Music. Then play something in Apple Music and reopen Music-list.",
        },
        {
            "q": "How do I restore the lifetime purchase?",
            "a": "Open the purchase screen in Music-list and use restore while signed in with the Apple account used for the purchase.",
        },
        {
            "q": "Why did playback stop working?",
            "a": "The trial is counted by listening and can end. The purchase screen explains the state and offers the lifetime purchase or a restore.",
        },
        {
            "q": "Why does the widget show a different song?",
            "a": "Widgets update on the system schedule. Opening the app forces the current queue, and the app also asks for an update when the track changes.",
        },
    ],
    "faq_title": "Common questions",
    "final": {
        "eyebrow": "Still stuck?",
        "title": "Send the details.",
        "text": "Write to knowtimefeeback@163.com with the app version and a short description of the issue.",
    },
}

PAGES["privacy"] = {
    "title": "Music-list Privacy Policy",
    "description": "How Music-list uses Apple Music access and stores its settings: the library is read through MusicKit, playback runs on the system player, and there is no account.",
    "keywords": "Music-list privacy, MusicKit permission, Apple Music data, widget data",
    "eyebrow": "Privacy",
    "h1": "The music stays in Apple Music.",
    "lede": "Music-list reads and controls the music library to run the clock and the widget. This page explains what that access covers and what this website does.",
    "updated": "2026-12-30",
    "website_notice": {
        "title": "About this website",
        "paragraphs": [
            "This website is a static site. It does not set advertising or analytics cookies, does not load third-party scripts, and does not ask you to create an account. The hosting provider may process ordinary technical logs, such as the requested page and the time of the request, to serve and protect the site.",
            "The only direct contact channel is email. If you write to support, your message is handled by the mail providers involved in sending and receiving it.",
        ],
    },
    "blocks": [
        {"type": "heading", "text": "What Music-list accesses"},
        {"type": "paragraph", "text": "With permission, the app reads the current playback queue, the artwork of the current song, the recently played songs and the playlists needed for its views. The same data feeds the clock face and the widget."},
        {"type": "paragraph", "text": "The app also stores its own settings, the trial state and the membership state. It does not create a Music-list account and does not collect information about you for advertising, profiling or sale."},
        {"type": "heading", "text": "Apple Music and MusicKit"},
        {"type": "paragraph", "text": "Music access is provided by Apple through MusicKit, and playback uses the system music player. The music itself, the listening history and the likes belong to your Apple Music account and stay with Apple."},
        {"type": "heading", "text": "The widget"},
        {"type": "paragraph", "text": "The widget reads the current track from the shared app data so it can show the artwork and the controls on the Home Screen. The same queue is used by the clock inside the app."},
        {"type": "heading", "text": "Purchases"},
        {"type": "paragraph", "text": "The lifetime membership is processed by Apple through the App Store. The app uses a purchase management service to check whether the membership is active; the developer does not receive your payment details."},
        {"type": "heading", "text": "Contact"},
        {"type": "paragraph", "text": "Questions about privacy can be sent to knowtimefeeback@163.com."},
    ],
}
