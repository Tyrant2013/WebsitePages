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

# Daily Vlog series
UI.update({
    "nav_vlog": "Vlog",
    "vlog_read_more": "Read the story",
    "vlog_in_this": "In this story",
    "vlog_updated": "Updated",
    "vlog_note_title": "About this article",
    "vlog_note_text": "Music-list is an iPhone and iPad clock with Apple Music controls. It connects through MusicKit, does not require its own account, and uses a lifetime membership rather than a subscription.",
    "vlog_home_eyebrow": "Vlog",
    "vlog_home_title": "Notes on time and music",
    "vlog_home_text": "Small guides to the clock, the widgets, playback controls and the way album artwork colours the screen.",
    "vlog_home_all": "All Vlog stories"
})

PAGES.update({
    "vlog": {
        "title": "Music-list Vlog — Flip Clock, Apple Music Widgets and Controls",
        "description": "Guides to the Music-list digital clock, Home Screen music widgets, now playing, playback controls, artwork backgrounds and MusicKit privacy.",
        "keywords": "Music-list Vlog, flip clock Apple Music, Apple Music widget, now playing clock, iPhone desk clock",
        "updated": "2027-01-01",
        "eyebrow": "Vlog",
        "h1": "Notes on time,\nand what is playing.",
        "lede": "How the clock, the widgets and the Apple Music controls in Music-list work together on one screen.",
        "list_eyebrow": "The series",
        "list_title": "Every story",
        "issue_label": "MUSIC-LIST JOURNAL",
        "issue_number": "10",
        "issue_topic": "Music",
        "issue_note": "Clock · Widgets · Apple Music",
        "related": [
            "flip-clock",
            "music-widget",
            "now-playing"
        ],
        "final": {
            "eyebrow": "Music-list · Vlog",
            "title": "Time and music, one screen.",
            "text": "Download Music-list and let the clock show what is playing."
        }
    },
    "flip-clock-with-apple-music": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "January 1, 2027",
        "reading_time": "6 min read",
        "eyebrow": "Vlog · The clock",
        "title": "A Flip Clock That Plays Apple Music | Music-list",
        "description": "A large digital clock with date, weekday and the current song below, with Apple Music controls and blurred artwork behind the digits.",
        "keywords": "flip clock Apple Music, digital clock with music, iPhone music clock, desk clock with playback, Music-list",
        "h1": "A clock that knows\nwhat is playing.",
        "lede": "Music-list puts the time, the date and the current track on the same screen, so the phone on the desk can be both a clock and a small music player.",
        "card_title": "One screen for the time and the song",
        "card_text": "Large digits, date and weekday, blurred artwork and Apple Music controls below.",
        "hero_screen": "clock",
        "hero_alt": "Music-list showing a large digital clock with date, weekday, blurred album artwork and the current song with controls.",
        "key_points": [
            "A large digital time face with a bundled clock font refreshes every second.",
            "Date and weekday sit above the digits.",
            "The current album artwork is blurred behind the whole screen.",
            "Playback controls and the current song sit below the time."
        ],
        "sections": [
            {
                "eyebrow": "01 · One surface",
                "h2": "Why time and music belong together",
                "paragraphs": [
                    "A phone used as a desk clock is already sitting next to the speaker or the headphones. Showing the current song on that same screen saves the small ritual of opening a music app just to see what is playing or to skip a track.",
                    "That is the idea behind the [flip-style digital clock](page:flip-clock) in Music-list: the time stays large and readable, while the track and its controls live directly underneath. Neither one has to be opened in a separate tab."
                ]
            },
            {
                "eyebrow": "02 · The digits",
                "h2": "A clock you can read across the room",
                "paragraphs": [
                    "The time face uses a bundled clock font with large digits that refresh every second, so the display feels alive rather than frozen between minute marks. Date and weekday sit above the time, which is often all the calendar context a desk needs.",
                    "Because the [clock is the main surface](page:flip-clock), the layout gives the digits the most space and keeps the song information secondary. You read the time first and notice the music a moment later."
                ]
            },
            {
                "eyebrow": "03 · The artwork",
                "h2": "The background comes from the song",
                "paragraphs": [
                    "Instead of a fixed colour theme, Music-list blurs the current album artwork behind everything. When the track changes, the tone of the screen changes with it. There is no separate colour setting to tune, because the music itself supplies the palette.",
                    "This also means the [artwork-coloured background](page:album-artwork-colored-background) is different for every playlist, which keeps a familiar desk clock from looking static all day."
                ]
            },
            {
                "eyebrow": "04 · The controls",
                "h2": "Play, pause and skip below the digits",
                "paragraphs": [
                    "The song title and playback controls sit below the clock, connected to Apple Music through MusicKit. Previous, play or pause and next are within reach without leaving the clock; for the full picture of queue and playlists, the [now playing view](page:now-playing) is one step away.",
                    "The same controls also appear in the [Home Screen widgets](page:apple-music-home-screen-widget), so you can keep the music close even when the clock app is not open."
                ],
                "bullets": [
                    "Use the clock on a desk where the screen can stay visible.",
                    "Read date and weekday above the large digits.",
                    "Let the current artwork set the background tone.",
                    "Use the controls below the time to pause or skip without switching apps."
                ]
            },
            {
                "eyebrow": "05 · Keeping it on",
                "h2": "A note about the screen staying awake",
                "paragraphs": [
                    "Music-list does not change the system auto-lock setting. If you want the clock and song to stay visible on the desk, keep the phone on a charger and adjust Auto-Lock in iOS Settings, or use the [desk clock setup](page:desk-clock-music-workflow) as a starting point.",
                    "Apple Music playback itself is handled by the system player through MusicKit. The app reads the current queue and sends control commands; it does not need its own account to do so."
                ]
            }
        ],
        "faq": [
            {
                "q": "Does the Music-list clock show seconds?",
                "a": "Yes. The digital time face refreshes every second while the app is open."
            },
            {
                "q": "Does Music-list keep the screen awake?",
                "a": "No. The app does not change the iOS auto-lock setting. Keep the phone on a charger or adjust Auto-Lock in iOS Settings if you want the screen to stay on longer."
            },
            {
                "q": "Can I change the clock colours?",
                "a": "The background comes from the current album artwork blurred behind the digits, so it changes with the song rather than through a colour setting."
            },
            {
                "q": "Do I need Apple Music to use the clock?",
                "a": "The clock can run on its own, but showing the current track and using playback controls requires Apple Music access through MusicKit."
            }
        ],
        "related": [
            "flip-clock",
            "now-playing",
            "album-artwork-colored-background",
            "apple-music-home-screen-widget"
        ],
        "final": {
            "eyebrow": "Music-list · Clock",
            "title": "Let the clock show the song.",
            "text": "Download Music-list and put time and music on the same screen."
        }
    },
    "apple-music-home-screen-widget": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "January 1, 2027",
        "reading_time": "6 min read",
        "eyebrow": "Vlog · Widgets",
        "title": "An Apple Music Widget With Playback Controls | Music-list",
        "description": "Add Default or Colorful Music-list widgets in small, medium and large sizes to see artwork, the current song and playback controls on the Home Screen.",
        "keywords": "Apple Music widget, music widget with controls, Home Screen music widget, iPhone song widget, Music-list",
        "h1": "The current song,\nright on the Home Screen.",
        "lede": "A clock widget shows the time. A Music-list widget shows the time beside the music and lets you pause or skip without opening an app.",
        "card_title": "Music widgets with controls built in",
        "card_text": "Default and Colorful styles, small, medium and large, playback included.",
        "hero_screen": "widgets",
        "hero_alt": "Music-list widgets in two styles showing album artwork, the current song and playback controls.",
        "key_points": [
            "Default and Colorful styles are available in small, medium and large sizes.",
            "Artwork, the current song and playback controls live inside the widget.",
            "Play, pause and skip work from the Home Screen.",
            "The widget configuration can be changed after it is placed."
        ],
        "sections": [
            {
                "eyebrow": "01 · Two styles",
                "h2": "Default and Colorful",
                "paragraphs": [
                    "The [music widget](page:music-widget) comes in two styles. Default keeps the presentation restrained so the artwork and track title carry the page; Colorful leans into the colour of the cover for a livelier Home Screen.",
                    "Both styles support small, medium and large sizes, so the choice of style is about the mood of the page rather than about losing a feature. You can change the configuration after placing the widget if it does not fit the layout."
                ]
            },
            {
                "eyebrow": "02 · Controls",
                "h2": "Pause and skip without opening the app",
                "paragraphs": [
                    "What makes the widget more than a display is the controls inside it. Playback, previous and next sit alongside the artwork and song title, so a track you do not feel like listening to can be skipped from the Home Screen in one tap.",
                    "This is the same control set found under the digits on the [flip-style clock](page:flip-clock), brought out to the surface you already see whenever you unlock the phone."
                ]
            },
            {
                "eyebrow": "03 · Adding it",
                "h2": "Placing the widget on iOS",
                "paragraphs": [
                    "Long-press the Home Screen, open the widget gallery, find Music-list and pick a style and size. If you want a matching look across the phone, pair the widget with the [artwork-coloured clock](page:album-artwork-colored-background) so the same cover shapes both surfaces.",
                    "Widgets refresh on a schedule set by iOS. Music-list asks for a refresh when the track changes, and opening the app forces the current state if a widget briefly shows an older song."
                ]
            },
            {
                "eyebrow": "04 · Membership",
                "h2": "Trials and lifetime membership",
                "paragraphs": [
                    "The app can be tried first. When the trial is used up, the widget asks for the lifetime membership before it keeps updating. Music-list is not a recurring subscription; the membership is a one-time purchase through the App Store.",
                    "Playback itself uses Apple Music through MusicKit, and Apple Music subscription availability is governed by Apple. The [privacy and access guide](page:musickit-access-and-privacy) explains the boundary between the two."
                ],
                "bullets": [
                    "Pick Default for a calm page or Colorful to echo the cover art.",
                    "Choose a size that leaves room for the controls to be tapped comfortably.",
                    "Long-press to reconfigure a widget after adding it.",
                    "Open the app once if a widget shows a song from a moment earlier."
                ]
            },
            {
                "eyebrow": "05 · Beyond the widget",
                "h2": "When you want the queue and playlists",
                "paragraphs": [
                    "A widget is built for quick control. When you want to browse recent tracks, recommended playlists or likes, the [now playing screen](page:now-playing) inside the app gives you the wider view without leaving the same Apple Music connection.",
                    "Together they cover two different moments: a tap on the way past the Home Screen, and a quieter browse when you actually choose what to hear next."
                ]
            }
        ],
        "faq": [
            {
                "q": "How do I add a Music-list widget?",
                "a": "Long-press the Home Screen, open the widget gallery, find Music-list and choose a style and size. You can reconfigure it later by long-pressing the widget."
            },
            {
                "q": "Can I control playback from the widget?",
                "a": "Yes. Play, pause, previous and next are built into the widget, so you can skip or pause a song without opening the app."
            },
            {
                "q": "What widget sizes are supported?",
                "a": "Both Default and Colorful styles support small, medium and large Home Screen sizes."
            },
            {
                "q": "Why does the widget sometimes show an older song?",
                "a": "Widgets refresh on a schedule set by iOS. Music-list requests a refresh on track changes; opening the app forces the current state."
            }
        ],
        "related": [
            "music-widget",
            "small-medium-large-music-widgets",
            "flip-clock",
            "now-playing"
        ],
        "final": {
            "eyebrow": "Music-list · Widgets",
            "title": "Put the controls where you see them.",
            "text": "Download Music-list and add a music widget with playback controls to the Home Screen."
        }
    },
    "now-playing-on-your-clock": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "January 1, 2027",
        "reading_time": "6 min read",
        "eyebrow": "Vlog · Now Playing",
        "title": "See What Is Playing on Your iPhone Clock | Music-list",
        "description": "Connect Apple Music to show the current track on the Music-list clock, control playback, like songs and open recent tracks and recommended playlists.",
        "keywords": "now playing clock iPhone, Apple Music current song display, music clock app, recent playlists, Music-list",
        "h1": "Know the song\nwithout looking away.",
        "lede": "Music-list connects to Apple Music through MusicKit so the current track appears under the clock, with the controls right beside it.",
        "card_title": "Now playing, right under the time",
        "card_text": "Connect Apple Music once, then see, control and like the current track.",
        "hero_screen": "connect",
        "hero_alt": "Music-list showing the Apple Music connection screen and the link between clock and playback.",
        "key_points": [
            "One permission screen connects Apple Music through MusicKit.",
            "Previous, play or pause and next sit under the clock digits.",
            "The heart button likes the current song in the Apple Music library.",
            "Recent tracks and recommended playlists are available in the app."
        ],
        "sections": [
            {
                "eyebrow": "01 · The connection",
                "h2": "One permission screen",
                "paragraphs": [
                    "Music-list reads the current queue and controls playback through MusicKit, so it asks for music access once. Without that permission, the clock can still run, but the track title and playback controls cannot appear.",
                    "The [now playing view](page:now-playing) keeps the Apple Music connection in the background: playback runs on the system player, and Music-list shows what that player is doing."
                ]
            },
            {
                "eyebrow": "02 · The track",
                "h2": "What appears under the digits",
                "paragraphs": [
                    "On the [flip-style clock](page:flip-clock), the current song and its controls sit below the large time face, with the artwork blurred behind the digits. You can see what changed without opening another app or returning to a queue screen.",
                    "If nothing is queued, Music-list loads recently played songs and uses a personal recommendation when there is no recent history, so the screen still has something useful to show."
                ]
            },
            {
                "eyebrow": "03 · The controls",
                "h2": "Play, pause, skip and like",
                "paragraphs": [
                    "Previous, play or pause and next are the everyday controls. The heart button likes the current song through the music library, so the change follows your Apple Music account rather than staying inside Music-list.",
                    "For quick control from another screen, the [Home Screen widget](page:apple-music-home-screen-widget) carries the same play and skip actions without opening the app."
                ]
            },
            {
                "eyebrow": "04 · Discovering",
                "h2": "Recent tracks and recommended playlists",
                "paragraphs": [
                    "The clock is for what is playing now; browsing is for what to hear next. Music-list includes recent tracks and recommended playlists so you can move from a familiar song to a different corner of your library without leaving the same screen.",
                    "That is a narrower, calmer alternative to a full music store: the [now playing page](page:now-playing) stays around what you already listen to and what Apple Music suggests from it."
                ],
                "bullets": [
                    "Grant music access once to see the track and controls.",
                    "Use the controls under the clock to pause or skip.",
                    "Tap the heart to like a song in your Apple Music library.",
                    "Open recent tracks or recommended playlists when you want a change."
                ]
            },
            {
                "eyebrow": "05 · Boundaries",
                "h2": "Music-list is not a music service",
                "paragraphs": [
                    "Playback comes from Apple Music, and catalog availability depends on your Apple Music subscription and region. Music-list supplies the clock, the artwork background, the controls and the widgets around it.",
                    "For details on what is read through MusicKit and what stays on the device, see [MusicKit access and privacy](page:musickit-access-and-privacy)."
                ]
            }
        ],
        "faq": [
            {
                "q": "Why does Music-list ask for music access?",
                "a": "MusicKit needs permission to read the current queue and control playback. Without it, the clock runs but the track and controls cannot appear."
            },
            {
                "q": "What plays if nothing is queued?",
                "a": "Music-list loads recently played songs, and uses a personal recommendation when there is no recent history."
            },
            {
                "q": "Does the like button change my Apple Music library?",
                "a": "Yes. The heart likes the current song through the music library, so the change follows your Apple Music account."
            },
            {
                "q": "Can I skip a song without opening the app?",
                "a": "Yes. Both the clock's controls and the Home Screen widget include previous and next."
            }
        ],
        "related": [
            "now-playing",
            "flip-clock",
            "like-songs-from-the-clock",
            "apple-music-home-screen-widget"
        ],
        "final": {
            "eyebrow": "Music-list · Now Playing",
            "title": "See the song, keep the time.",
            "text": "Download Music-list and connect Apple Music to bring now playing onto the clock."
        }
    },
    "play-pause-skip-from-widget": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "January 1, 2027",
        "reading_time": "5 min read",
        "eyebrow": "Vlog · Controls",
        "title": "Play, Pause and Skip Without Opening a Music App | Music-list",
        "description": "How the playback controls in the Music-list clock and Home Screen widget let you pause, resume and skip Apple Music tracks in one tap.",
        "keywords": "skip song from widget, pause music from Home Screen, Apple Music controls widget, iPhone music controls, Music-list",
        "h1": "One tap, no detour\nthrough an app.",
        "lede": "The smallest music interactions happen many times a day. Music-list puts play, pause and skip on the clock and in the widget.",
        "card_title": "Controls where your thumb already is",
        "card_text": "Pause, resume and skip Apple Music from the Home Screen or the clock.",
        "hero_screen": "widgets",
        "hero_alt": "Music-list widget showing artwork, song title and playback controls on the Home Screen.",
        "key_points": [
            "Play, pause, previous and next are built into the widget.",
            "The same controls sit below the digits on the clock.",
            "Playback runs through the Apple Music system player via MusicKit.",
            "Widget refreshes follow an iOS schedule; opening the app forces the current state."
        ],
        "sections": [
            {
                "eyebrow": "01 · The small actions",
                "h2": "Why skip and pause deserve one tap",
                "paragraphs": [
                    "Choosing an album is a deliberate task. Pausing a song when someone speaks, or skipping one that does not fit the moment, is not. Those small actions are better served by a visible control on a surface you already have open than by launching a full music app.",
                    "Music-list places previous, play or pause and next inside the [Home Screen music widget](page:apple-music-home-screen-widget) and below the [digital clock](page:flip-clock), so either surface is enough."
                ]
            },
            {
                "eyebrow": "02 · From the Home Screen",
                "h2": "Control a song while doing something else",
                "paragraphs": [
                    "When the phone is in your hand, the widget is often faster than the app. The artwork tells you what is playing, and the controls beside it let you pause or move on without navigating to a queue.",
                    "Both Default and Colorful styles include playback controls, in small, medium and large sizes. The [widget size guide](page:small-medium-large-music-widgets) helps pick one where the buttons stay comfortable to tap."
                ]
            },
            {
                "eyebrow": "03 · From the clock",
                "h2": "Control music while the phone sits on the desk",
                "paragraphs": [
                    "When the phone is propped up on a desk, the [clock face](page:flip-clock) becomes the remote: time above, song and controls below. It is a natural fit for a kitchen or work table where the phone stays visible and you do not want to pick it up.",
                    "For likes and browsing, the [now playing screen](page:now-playing) is one tap away, but pause and skip never require leaving the clock."
                ]
            },
            {
                "eyebrow": "04 · What happens behind the tap",
                "h2": "MusicKit and the system player",
                "paragraphs": [
                    "Music-list does not run its own playback engine. It sends control commands through MusicKit to the Apple Music system player, which means the same song continues seamlessly whether you tap the widget, the clock or another Apple Music interface.",
                    "Because iOS schedules widget updates, a widget can occasionally show the previous track for a moment. Music-list requests a refresh on track changes; opening the app synchronises the display immediately."
                ],
                "bullets": [
                    "Use the widget when the phone is in your hand.",
                    "Use the clock controls when the phone is on the desk.",
                    "Tap the heart on the clock if you want to like the current song.",
                    "Open the app once if a widget looks a beat behind."
                ]
            },
            {
                "eyebrow": "05 · Staying in the flow",
                "h2": "Fewer interruptions, same music",
                "paragraphs": [
                    "The point of putting controls in several places is not to add features, but to remove the detour between hearing something and reacting to it. The clock, the widget and the app all control the same Apple Music queue.",
                    "If you are setting up the phone as a music clock on a desk, the [desk workflow](page:desk-clock-music-workflow) covers placement and screen-on behaviour as well."
                ]
            }
        ],
        "faq": [
            {
                "q": "Can I skip a track from the Home Screen widget?",
                "a": "Yes. Previous, play or pause and next are built into all widget sizes in both Default and Colorful styles."
            },
            {
                "q": "Does playback continue if I control it from the clock?",
                "a": "Yes. Music-list controls the Apple Music system player through MusicKit, so the same playback continues across surfaces."
            },
            {
                "q": "Why does the widget sometimes lag behind by one song?",
                "a": "iOS schedules widget refreshes. Music-list asks for a refresh when the track changes, and opening the app forces the current state."
            },
            {
                "q": "Can I like a song from the clock?",
                "a": "Yes. The heart button on the now playing screen likes the current song in your Apple Music library."
            }
        ],
        "related": [
            "music-widget",
            "flip-clock",
            "small-medium-large-music-widgets",
            "now-playing"
        ],
        "final": {
            "eyebrow": "Music-list · Controls",
            "title": "Skip without switching apps.",
            "text": "Download Music-list and put playback controls on the clock and Home Screen."
        }
    },
    "album-artwork-colored-background": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "January 1, 2027",
        "reading_time": "5 min read",
        "eyebrow": "Vlog · Appearance",
        "title": "How Album Artwork Colours the Clock Background | Music-list",
        "description": "Music-list blurs the current album artwork behind the digits, so the clock's background changes with each song without a colour setting.",
        "keywords": "album artwork clock background, music clock colours, blurred artwork iPhone, song cover background, Music-list",
        "h1": "The cover chooses\nthe colour of the clock.",
        "lede": "There is no colour picker in the Music-list clock. The current album artwork supplies the background, blurred behind the digits.",
        "card_title": "A background that follows the music",
        "card_text": "Blurred cover art behind large digits, changing with every song.",
        "hero_screen": "clock",
        "hero_alt": "Music-list clock with blurred album artwork behind large digital time and date.",
        "key_points": [
            "The current artwork is blurred behind the whole screen.",
            "Date and weekday sit above the digits, with the song below.",
            "The background changes with the song rather than with a colour setting.",
            "Colorful widgets lean into the cover's palette on the Home Screen."
        ],
        "sections": [
            {
                "eyebrow": "01 · No colour picker",
                "h2": "A palette that comes from the music",
                "paragraphs": [
                    "Many clock apps offer a list of accent colours to choose from. Music-list takes a different route: it blurs the artwork of the current track and lays the digits over it. The screen's mood therefore belongs to what you are listening to rather than to a setting you chose once.",
                    "On the [flip-style digital clock](page:flip-clock), date and weekday sit above the large time, the song and its controls sit below, and the blurred cover holds the whole composition together."
                ]
            },
            {
                "eyebrow": "02 · Legibility",
                "h2": "Why the artwork is blurred",
                "paragraphs": [
                    "A sharp cover competing with large digits would make the time harder to read. Blurring turns the artwork into a field of colour and shape, so the clock remains the first thing you see while the song still gives the screen its tone.",
                    "As tracks change, the background shifts gently without any animation demanding attention. That is why the [artwork background](page:flip-clock) works well on a desk where the phone stays on for long stretches."
                ]
            },
            {
                "eyebrow": "03 · On the Home Screen",
                "h2": "Colorful widgets carry the same idea",
                "paragraphs": [
                    "The Colorful style of the [music widget](page:apple-music-home-screen-widget) leans into the cover's palette on the Home Screen, while Default keeps things more restrained. Both show the artwork, the current song and playback controls.",
                    "If you want the clock and the Home Screen to feel like one setup, pairing the Colorful widget with the [clock face](page:flip-clock) keeps the same song colour present in both places."
                ]
            },
            {
                "eyebrow": "04 · Different music, different room",
                "h2": "A small change every few minutes",
                "paragraphs": [
                    "A playlist with varied covers turns the desk clock into something that slowly changes colour over an afternoon. A quiet album keeps the screen calmer. Nothing has to be configured to get that effect; it follows the [now playing track](page:now-playing).",
                    "This is also a gentle reminder that the clock and the player are the same surface rather than two unrelated apps."
                ],
                "bullets": [
                    "Expect the background to change when the track changes.",
                    "Use the clock across the room; the blur keeps digits readable.",
                    "Choose Colorful widgets if you want the cover palette on the Home Screen too.",
                    "There is no separate clock colour setting to maintain."
                ]
            },
            {
                "eyebrow": "05 · Access",
                "h2": "What the app needs for artwork",
                "paragraphs": [
                    "Album artwork arrives with the Apple Music queue through MusicKit. When music access is granted, the clock can show the cover behind the time and the track below it; [MusicKit access and privacy](page:musickit-access-and-privacy) describes exactly what is read.",
                    "If nothing is queued, Music-list falls back to recently played songs and personal recommendations, which still carry their own artwork."
                ]
            }
        ],
        "faq": [
            {
                "q": "Can I change the clock colours in Music-list?",
                "a": "No separate colour setting is provided. The current album artwork is blurred behind the digits, so the background changes with the song."
            },
            {
                "q": "Does the blurred artwork make the time hard to read?",
                "a": "The artwork is blurred specifically so it becomes a field of colour behind the large digits rather than competing with them."
            },
            {
                "q": "Do widgets use the same artwork?",
                "a": "Yes. Both Default and Colorful widgets show the current artwork, with Colorful placing more emphasis on its palette."
            },
            {
                "q": "What if nothing is queued?",
                "a": "Music-list loads recently played songs, or a personal recommendation when there is no recent history, so the clock still has artwork and a track to display."
            }
        ],
        "related": [
            "flip-clock",
            "music-widget",
            "now-playing",
            "desk-clock-music-workflow"
        ],
        "final": {
            "eyebrow": "Music-list · Appearance",
            "title": "Let the music set the colour.",
            "text": "Download Music-list and watch the clock change with every song."
        }
    },
    "recent-tracks-and-recommended-playlists": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "January 1, 2027",
        "reading_time": "5 min read",
        "eyebrow": "Vlog · Discovery",
        "title": "Recent Tracks and Recommended Playlists in Music-list | Music-list",
        "description": "When nothing is queued, Music-list draws on recently played songs and personal recommendations so the clock still has music to show.",
        "keywords": "recently played Apple Music, recommended playlists, empty queue music, Apple Music clock, Music-list",
        "h1": "When the queue is empty,\nthe clock still has music.",
        "lede": "A music clock looks odd with a blank space under the digits. Music-list fills it with recent tracks and recommendations from Apple Music.",
        "card_title": "What plays when nothing is queued",
        "card_text": "Recent songs first, personal recommendations when there is no history.",
        "hero_screen": "connect",
        "hero_alt": "Music-list Apple Music connection view that brings recent tracks and playlists onto the clock.",
        "key_points": [
            "Music-list loads recently played songs when no queue is active.",
            "With no recent history, it uses a personal recommendation.",
            "Recent tracks and recommended playlists are browsable in the app.",
            "Artwork from those tracks also colours the clock background."
        ],
        "sections": [
            {
                "eyebrow": "01 · The empty queue",
                "h2": "A common state, handled quietly",
                "paragraphs": [
                    "Most of the time a phone is not in the middle of a carefully built queue. If the clock showed an empty line beneath the digits whenever playback stopped, it would spend much of the day looking unfinished.",
                    "Music-list handles that state by loading [recently played songs](page:now-playing), and when there is no recent history, a personal recommendation. The [clock face](page:flip-clock) keeps its song, artwork and controls without you having to start a playlist first."
                ]
            },
            {
                "eyebrow": "02 · Recent tracks",
                "h2": "Starting from what you already like",
                "paragraphs": [
                    "Recently played songs are a practical starting point: familiar tracks, familiar artwork, no decision required. They also keep the [artwork-coloured background](page:album-artwork-colored-background) active, so the clock continues to reflect your library.",
                    "Because the tracks come from your own listening history through Apple Music, the clock stays personal rather than turning into a generic radio display."
                ]
            },
            {
                "eyebrow": "03 · Playlists",
                "h2": "Recommended playlists for a change",
                "paragraphs": [
                    "When you do want to choose something different, the [now playing view](page:now-playing) includes recommended playlists alongside recent tracks. It is a small, focused browsing surface that stays close to the music rather than opening a large store.",
                    "The playlists sit in the same app that draws the clock, so moving from a quiet track to a longer listening session does not require a second app."
                ]
            },
            {
                "eyebrow": "04 · The controls",
                "h2": "From discovery to playback in one place",
                "paragraphs": [
                    "Once a track or playlist is playing, the same controls under the clock and inside the [Home Screen widget](page:apple-music-home-screen-widget) take over. Previous, play or pause and next work across all surfaces because playback runs through the Apple Music system player.",
                    "You can also like a song straight from the clock if it turns out to be a good find; that action writes back to your Apple Music library."
                ],
                "bullets": [
                    "Expect recently played songs when no queue is set.",
                    "Look to personal recommendations if the history is empty.",
                    "Open recommended playlists when you want a longer change of pace.",
                    "Use the widget to pause or skip without opening the app."
                ]
            },
            {
                "eyebrow": "05 · Boundaries",
                "h2": "What comes from Apple Music",
                "paragraphs": [
                    "The recent history and recommendations come from Apple Music through MusicKit. Music-list arranges them around a clock and a set of controls; it does not build a separate music catalogue or account.",
                    "For the exact scope of music access, see [MusicKit access and privacy](page:musickit-access-and-privacy)."
                ]
            }
        ],
        "faq": [
            {
                "q": "What plays in Music-list if nothing is queued?",
                "a": "The app loads recently played songs, and uses a personal recommendation when there is no recent history."
            },
            {
                "q": "Can I browse playlists inside Music-list?",
                "a": "Yes. The now playing area includes recent tracks and recommended playlists."
            },
            {
                "q": "Is the music stored inside Music-list?",
                "a": "No. Playback and recommendations come from Apple Music through MusicKit; Music-list provides the clock, controls and widgets."
            },
            {
                "q": "Do recent tracks still show artwork on the clock?",
                "a": "Yes. The current track's artwork is blurred behind the clock digits."
            }
        ],
        "related": [
            "now-playing",
            "flip-clock",
            "album-artwork-colored-background",
            "musickit-access-and-privacy"
        ],
        "final": {
            "eyebrow": "Music-list · Discovery",
            "title": "Always something worth hearing.",
            "text": "Download Music-list and let the clock follow what you play."
        }
    },
    "like-songs-from-the-clock": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "January 1, 2027",
        "reading_time": "5 min read",
        "eyebrow": "Vlog · Likes",
        "title": "Liking Songs From the Clock, and What It Changes | Music-list",
        "description": "The heart button in Music-list likes the current Apple Music song through your library, so the change follows your Apple Music account.",
        "keywords": "like song from clock, Apple Music heart button, favorite songs iPhone clock, MusicKit library, Music-list",
        "h1": "A heart on the clock,\na change in your library.",
        "lede": "Music-list lets you like the current song from the same screen that shows the time. The like goes back to Apple Music, not into a separate list.",
        "card_title": "Like a song without opening the app",
        "card_text": "The heart writes to your Apple Music library through the system music account.",
        "hero_screen": "connect",
        "hero_alt": "Music-list showing the Apple Music connection that enables playback controls and song likes.",
        "key_points": [
            "The heart button likes the current track through the music library.",
            "The change follows the Apple Music account rather than staying inside Music-list.",
            "Playback controls and the like button share the same now playing view.",
            "MusicKit permission is required for library actions."
        ],
        "sections": [
            {
                "eyebrow": "01 · One tap",
                "h2": "Why liking belongs next to the song",
                "paragraphs": [
                    "Liking a song is most useful at the moment you hear it. Opening a separate player, finding the track and tapping a heart afterwards is enough friction that the impulse often passes. Music-list puts the heart with the song and controls in the [now playing view](page:now-playing).",
                    "When the phone is on a desk, that means you can mark a track from the [clock](page:flip-clock) without picking it up or switching apps."
                ]
            },
            {
                "eyebrow": "02 · Where the like goes",
                "h2": "It follows your Apple Music account",
                "paragraphs": [
                    "The heart is not a private bookmark inside Music-list. It likes the current song through the Apple Music library, so the change appears with your Apple Music account and travels with it.",
                    "That is possible because Music-list reads the queue and sends library actions through MusicKit while playback itself runs on the system player. The [privacy and access guide](page:musickit-access-and-privacy) describes that边界 clearly."
                ]
            },
            {
                "eyebrow": "03 · The surrounding controls",
                "h2": "Like, skip, pause, repeat",
                "paragraphs": [
                    "The heart sits alongside previous, play or pause and next, so reacting to a song is one short sequence on one surface. For music you already know you want to hear again, the [Home Screen widget](page:apple-music-home-screen-widget) still handles the quick pause and skip actions when the app is not open.",
                    "The clock, the widget and the app all act on the same Apple Music queue; a like entered on one is reflected in the library regardless of where you tapped it."
                ]
            },
            {
                "eyebrow": "04 · Everyday use",
                "h2": "A desk clock that learns your taste",
                "paragraphs": [
                    "Over time, the songs you like on the clock become part of the library that Apple Music uses for history and recommendations. When nothing is queued, Music-list draws on [recent tracks and recommended playlists](page:recent-tracks-and-recommended-playlists), so small reactions on the clock quietly shape what appears later.",
                    "Meanwhile the [artwork background](page:album-artwork-colored-background) keeps changing with whatever plays next."
                ],
                "bullets": [
                    "Tap the heart on the now playing screen to like the current song.",
                    "Expect the like to appear in Apple Music, not a separate Music-list list.",
                    "Grant MusicKit permission so library actions can be sent.",
                    "Use the widget for quick pause and skip without opening the app."
                ]
            },
            {
                "eyebrow": "05 · Access",
                "h2": "What the app is allowed to do",
                "paragraphs": [
                    "Music-list asks for music access so it can read the current queue, control playback and send a like. You can review or change that permission in iOS settings at any time; without it the clock still shows the time, but the track, controls and heart cannot work.",
                    "See [MusicKit access and privacy](page:musickit-access-and-privacy) for the full picture."
                ]
            }
        ],
        "faq": [
            {
                "q": "Does the like button change my Apple Music library?",
                "a": "Yes. The heart likes the current song through the music library, so the change follows your Apple Music account rather than staying inside Music-list."
            },
            {
                "q": "Can I like a song directly from the clock?",
                "a": "Yes. The heart is in the now playing controls shown with the clock."
            },
            {
                "q": "Does liking require a permission?",
                "a": "Yes. MusicKit needs music access to read the current queue and send library actions."
            },
            {
                "q": "What happens if I turn off music access?",
                "a": "The clock can still run, but the current song, playback controls and like button cannot work until access is granted again."
            }
        ],
        "related": [
            "now-playing",
            "flip-clock",
            "musickit-access-and-privacy",
            "recent-tracks-and-recommended-playlists"
        ],
        "final": {
            "eyebrow": "Music-list · Likes",
            "title": "Mark the song while it plays.",
            "text": "Download Music-list and keep the heart beside the clock."
        }
    },
    "small-medium-large-music-widgets": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "January 1, 2027",
        "reading_time": "6 min read",
        "eyebrow": "Vlog · Layout",
        "title": "Small, Medium and Large Music Widgets: Which One Fits | Music-list",
        "description": "A layout guide to the small, medium and large Default and Colorful widgets in Music-list, with artwork, song title and playback controls.",
        "keywords": "small medium large music widget, iPhone widget sizes, Home Screen music layout, colorful music widget, Music-list",
        "h1": "Three sizes,\ntwo styles, one song.",
        "lede": "Both Music-list widget styles come in small, medium and large. Here is how to choose one that fits the page and keeps the controls easy to tap.",
        "card_title": "Choosing a widget size that fits",
        "card_text": "Default and Colorful, small to large, with playback controls in every size.",
        "hero_screen": "widgets",
        "hero_alt": "Music-list widgets showing multiple sizes and styles with artwork and playback controls.",
        "key_points": [
            "Default and Colorful styles both support small, medium and large sizes.",
            "Every widget includes artwork, the current song and playback controls.",
            "Large sizes give the artwork more room; small sizes act as compact controls.",
            "Style and size can be changed after the widget is placed."
        ],
        "sections": [
            {
                "eyebrow": "01 · The matrix",
                "h2": "Two styles, three sizes",
                "paragraphs": [
                    "The [music widget](page:music-widget) is built on a simple grid: Default or Colorful, in small, medium or large. Default keeps the presentation calm so the cover and track title sit quietly on the page; Colorful draws more from the cover's colours for a bolder look.",
                    "Because the playback controls are part of every size, choosing a size is about space and emphasis rather than about losing functionality."
                ]
            },
            {
                "eyebrow": "02 · Small",
                "h2": "Compact control between other icons",
                "paragraphs": [
                    "A small widget works when the Home Screen page is crowded and you mainly want quick access to pause or skip. Artwork and controls stay compact, so the widget sits beside other apps without taking over the page.",
                    "If the clock is already on a desk, a small widget on the phone can serve as the portable counterpart to the [clock's controls](page:flip-clock)."
                ]
            },
            {
                "eyebrow": "03 · Medium",
                "h2": "A balanced everyday choice",
                "paragraphs": [
                    "Medium is the middle ground: enough room for artwork and the song title to be read at a glance, with playback buttons that remain comfortable to tap. For many Home Screen layouts it is the easiest size to live with.",
                    "Pair it with the Colorful style if you want the [artwork palette](page:album-artwork-colored-background) to carry across the Home Screen and the clock."
                ]
            },
            {
                "eyebrow": "04 · Large",
                "h2": "When the music deserves the page",
                "paragraphs": [
                    "A large widget gives the cover art space to breathe and turns a Home Screen page into a small listening surface. It suits a dedicated music page, especially if you also keep the [now playing view](page:now-playing) nearby for likes and playlists.",
                    "Whichever size you start with, long-press the widget to reconfigure its style and size later – nothing about the choice is permanent."
                ],
                "bullets": [
                    "Small: compact playback control in a busy page.",
                    "Medium: readable artwork, song title and comfortable controls.",
                    "Large: artwork-led page for dedicated listening.",
                    "Default for restraint, Colorful to echo the cover palette."
                ]
            },
            {
                "eyebrow": "05 · Keeping it current",
                "h2": "Refresh and membership",
                "paragraphs": [
                    "Widgets refresh on a schedule set by iOS; Music-list asks for a refresh when the track changes, and opening the app forces the current state. After the trial, the widget asks for the lifetime membership before it keeps updating.",
                    "For the full playback workflow from widget to clock, see [play, pause and skip from the widget](page:play-pause-skip-from-widget)."
                ]
            }
        ],
        "faq": [
            {
                "q": "Which widget sizes does Music-list support?",
                "a": "Both Default and Colorful styles support small, medium and large Home Screen sizes."
            },
            {
                "q": "Do all sizes include playback controls?",
                "a": "Yes. Artwork, the current song and play, previous and next controls are built into the widget."
            },
            {
                "q": "Can I change a widget after adding it?",
                "a": "Yes. Long-press the widget on the Home Screen to change its style and size."
            },
            {
                "q": "Why does the widget sometimes show an older song?",
                "a": "iOS schedules widget refreshes. Music-list requests a refresh on track changes; opening the app forces the current state."
            }
        ],
        "related": [
            "music-widget",
            "apple-music-home-screen-widget",
            "play-pause-skip-from-widget",
            "album-artwork-colored-background"
        ],
        "final": {
            "eyebrow": "Music-list · Widgets",
            "title": "Find the size that fits your page.",
            "text": "Download Music-list and add a music widget with controls in the size you want."
        }
    },
    "musickit-access-and-privacy": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "January 1, 2027",
        "reading_time": "6 min read",
        "eyebrow": "Vlog · Privacy",
        "title": "MusicKit Access and Privacy in Music-list | Music-list",
        "description": "How Music-list uses Apple Music access through MusicKit, leaves playback to the system player and stores its settings without its own account.",
        "keywords": "MusicKit privacy, Apple Music permission app, music app no account, Apple Music widget privacy, Music-list",
        "h1": "Music access, kept\nwithin its boundaries.",
        "lede": "Music-list sits around Apple Music rather than replacing it. Here is what the music permission is for and what stays on the device.",
        "card_title": "A clock with a narrow permission",
        "card_text": "MusicKit reads the queue and controls playback; settings stay on the device, with no Music-list account.",
        "hero_screen": "connect",
        "hero_alt": "Music-list Apple Music permission and connection screen.",
        "key_points": [
            "The library is read through MusicKit, with a single permission screen.",
            "Playback runs on the Apple Music system player.",
            "Music-list has no account of its own.",
            "Settings are stored on the device."
        ],
        "sections": [
            {
                "eyebrow": "01 · The permission",
                "h2": "What music access is for",
                "paragraphs": [
                    "To show the current song and place controls under the clock, Music-list needs to know what Apple Music is playing. It asks through MusicKit on one permission screen, and uses that access to read the current queue and send playback commands.",
                    "Without the permission, the [clock](page:flip-clock) still tells the time, but the track title, artwork background and controls cannot appear. The choice stays reversible in iOS settings."
                ]
            },
            {
                "eyebrow": "02 · The player",
                "h2": "Playback belongs to the system",
                "paragraphs": [
                    "Music-list does not run its own playback engine or maintain a separate catalogue. Playback runs on Apple Music's system player, which is why a song continues smoothly when you move between the clock, the [Home Screen widget](page:apple-music-home-screen-widget) and any other Apple Music surface.",
                    "Library actions such as liking a song also go back through the music library to your Apple Music account, as described in [liking songs from the clock](page:like-songs-from-the-clock)."
                ]
            },
            {
                "eyebrow": "03 · On the device",
                "h2": "Settings without an account",
                "paragraphs": [
                    "Music-list has no account, no sign-in and no profile of its own. Its settings are stored on the device. The app's membership is a lifetime purchase through the App Store, with a trial before it, rather than a recurring subscription tied to an identity.",
                    "That separation is useful on a shared phone or on an iPad kept in the kitchen: the clock can show the time and the current song without asking you to create anything inside Music-list."
                ]
            },
            {
                "eyebrow": "04 · Apple Music",
                "h2": "Subscription boundaries",
                "paragraphs": [
                    "Apple Music itself is a separate service. Without an Apple Music subscription, catalog playback may be limited by Apple and the app may offer the Apple Music subscription page. Music-list's widgets also ask for the lifetime membership once the trial ends before they keep updating.",
                    "The [widget guide](page:apple-music-home-screen-widget) explains that flow in more detail, while the [now playing page](page:now-playing) covers what the permission enables on the clock."
                ],
                "bullets": [
                    "Grant music access once to connect the clock to Apple Music.",
                    "Expect playback to run on the system player, not inside Music-list.",
                    "Revoke or review the permission anytime in iOS settings.",
                    "No Music-list account is needed; settings stay on the device."
                ]
            },
            {
                "eyebrow": "05 · The exact scope",
                "h2": "Reading the privacy policy",
                "paragraphs": [
                    "The app's privacy policy sets out precisely how Apple Music access and stored settings are handled. If you are setting up the clock as a shared [desk music player](page:desk-clock-music-workflow), it is worth reading before handing the phone a permanent role beside the speaker.",
                    "The boundary is simple: Apple Music supplies the music, the system plays it, and Music-list supplies the clock, the artwork background and the controls."
                ]
            }
        ],
        "faq": [
            {
                "q": "Why does Music-list ask for music access?",
                "a": "MusicKit needs permission to read the current queue and control playback so the clock can show the song and its controls."
            },
            {
                "q": "Does Music-list have its own account?",
                "a": "No. There is no account or sign-in in Music-list; settings stay on the device."
            },
            {
                "q": "Does playback happen inside Music-list?",
                "a": "No. Playback runs on the Apple Music system player, while Music-list displays the current state and sends control commands."
            },
            {
                "q": "What if I do not have an Apple Music subscription?",
                "a": "The clock can still run, but catalog playback may be limited by Apple and the app may show the Apple Music subscription page."
            }
        ],
        "related": [
            "now-playing",
            "flip-clock",
            "like-songs-from-the-clock",
            "apple-music-home-screen-widget"
        ],
        "final": {
            "eyebrow": "Music-list · Privacy",
            "title": "A clear boundary around your music.",
            "text": "Download Music-list and decide what the clock is allowed to see."
        }
    },
    "desk-clock-music-workflow": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "January 1, 2027",
        "reading_time": "6 min read",
        "eyebrow": "Vlog · Workflow",
        "title": "Setting Up an iPhone Desk Clock for Music While You Work | Music-list",
        "description": "A practical desk setup with Music-list: large digits, date and weekday, the current song, playback controls and honest notes about auto-lock and charging.",
        "keywords": "iPhone desk clock with music, music while working clock, desk setup Apple Music, phone as music clock, Music-list",
        "h1": "A desk clock that\nalso runs the music.",
        "lede": "Put the phone where you can see the time and the song at once. Music-list makes the desk clock a small, quiet control surface for Apple Music.",
        "card_title": "One visible surface for time and sound",
        "card_text": "Digits, date, artwork background and playback controls in one calm desk setup.",
        "hero_screen": "clock",
        "hero_alt": "Music-list digital clock showing date, weekday, blurred artwork, current song and playback controls.",
        "key_points": [
            "Large digits with date and weekday sit above the current song.",
            "Playback controls under the clock remove the need to open a music app.",
            "Blurred artwork keeps the background calm as songs change.",
            "Music-list does not change auto-lock, so charging and iOS settings matter."
        ],
        "sections": [
            {
                "eyebrow": "01 · The place",
                "h2": "Give the phone one visible spot",
                "paragraphs": [
                    "A desk clock works best where the screen is already in your line of sight: beside a monitor, near a speaker, or on a kitchen counter while you cook. Music-list is built for that distance, with [large digital digits](page:flip-clock) and date and weekday above them.",
                    "Because the current song and its controls sit directly below, the phone stops being a device you pick up to check and becomes a small panel for time and sound."
                ]
            },
            {
                "eyebrow": "02 · The controls",
                "h2": "React to a song without breaking focus",
                "paragraphs": [
                    "While you work, the useful actions are small: pause when a call comes in, skip a track that interrupts your concentration, or like one you want to keep. All three live with the [now playing controls](page:now-playing) under the clock digits.",
                    "When you reach for the phone, the [Home Screen widget](page:apple-music-home-screen-widget) offers the same pause and skip actions for the moments the clock is not open."
                ]
            },
            {
                "eyebrow": "03 · The background",
                "h2": "Let the artwork soften the desk",
                "paragraphs": [
                    "The blurred [album artwork background](page:album-artwork-colored-background) changes with each song, so a screen left on for hours does not feel static. The blur keeps the digits legible without making the desk feel like a bright advertisement.",
                    "If nothing is queued, Music-list uses [recent tracks and recommendations](page:recent-tracks-and-recommended-playlists), so the desk setup keeps its song and artwork without preparation."
                ]
            },
            {
                "eyebrow": "04 · Screen on",
                "h2": "Auto-lock, charging and an honest caveat",
                "paragraphs": [
                    "Music-list does not change the iOS auto-lock setting. If you want the clock and the song to remain visible throughout a work session, keep the phone on a charger and set a longer Auto-Lock in iOS Settings, or wake the screen when you glance at it.",
                    "A continuously lit screen uses power, so for an all-day desk setup a cable along the back of the desk is the simplest answer. This is a different approach from a dedicated always-bright clock; it relies on system settings rather than an in-app switch."
                ],
                "bullets": [
                    "Place the phone beside the speaker or monitor where the digits are readable.",
                    "Connect to power for long desk sessions and adjust iOS Auto-Lock if needed.",
                    "Use the controls under the clock to pause, skip and like.",
                    "Pair with a Home Screen widget for quick control when carrying the phone."
                ]
            },
            {
                "eyebrow": "05 · What it needs",
                "h2": "Music, membership and privacy",
                "paragraphs": [
                    "The clock runs on its own, but artwork, playback and likes require Apple Music access through MusicKit. Apple Music subscription terms are set by Apple; Music-list itself offers a trial and a lifetime membership through the App Store, not a recurring subscription.",
                    "For the exact boundary between Apple Music and the app, see [MusicKit access and privacy](page:musickit-access-and-privacy)."
                ]
            }
        ],
        "faq": [
            {
                "q": "Does Music-list keep the screen awake on the desk?",
                "a": "No. It does not change the system auto-lock setting. Keep the phone on a charger and adjust Auto-Lock in iOS Settings if you want the screen to stay on longer."
            },
            {
                "q": "Can I control playback without touching the app?",
                "a": "Yes. Both the clock's controls and the Home Screen widget include play, pause, previous and next."
            },
            {
                "q": "What shows on the clock when no music is queued?",
                "a": "Music-list loads recently played songs, or a personal recommendation when there is no recent history."
            },
            {
                "q": "Does the desk setup need an account inside Music-list?",
                "a": "No. Music-list has no account of its own; settings stay on the device, while music comes from Apple Music through MusicKit."
            }
        ],
        "related": [
            "flip-clock",
            "now-playing",
            "play-pause-skip-from-widget",
            "musickit-access-and-privacy"
        ],
        "final": {
            "eyebrow": "Music-list · Desk setup",
            "title": "Put time and music on the desk.",
            "text": "Download Music-list and let one screen keep the time and the song."
        }
    }
})
