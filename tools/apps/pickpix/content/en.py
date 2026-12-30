# -*- coding: utf-8 -*-
"""English copy for the PickPix site.

Facts come from PickPix 2.4.0: random rounds of photos, the keep and delete
swipes, the review groups (random, on this day, month, media type, album), the
related photos by date or place, the album overview with unified, bursts and
empty albums, the review calendar and the free daily rounds with a lifetime Pro
purchase. No prices or review counts are asserted.
"""

UI = {
    "skip": "Skip to content",
    "brand_home": "PickPix home",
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
    "final_eyebrow": "One round",
    "final_title": "Keep the good ones.",
    "final_text": "Download PickPix, draw a round of photos and leave the album lighter than you found it.",
    "footer_tagline": "A photo cleanup app that draws a round of photos, keeps the ones worth keeping and clears the empty albums behind them.",
    "footer_explore": "Explore",
    "footer_legal": "Help",
    "rights": "© 2026 PickPix. All rights reserved.",
    "breadcrumb": "Breadcrumb",
    "updated_label": "Updated",
}

PAGES = {}

PAGES["home"] = {
    "title": "PickPix — photo cleanup by keeping what matters",
    "description": "Draw photos at random, on this day, by month, kind or album, then keep or delete with a swipe. Clear empty albums and review related shots together.",
    "keywords": "PickPix, photo cleanup app, random photos, photo organizer, empty albums, duplicate photos, photo review, iPhone album cleanup",
    "eyebrow": "Photo cleanup",
    "h1": "Keep the ones\n*worth keeping.*",
    "lede": "PickPix turns the whole library into small rounds of photos. Each round is a quick decision, and the album gets lighter without a folder-by-folder audit.",
    "hero_points": [
        "Rounds drawn from the whole library",
        "Swipe to keep or delete, with undo",
        "Empty albums and burst groups cleared",
        "Related photos reviewed together",
    ],
    "hero_secondary": "See how a round works",
    "hero_screen": "home",
    "hero_alt": "PickPix home with a stack of photo cards, a Random label and the Organize and Albums buttons.",
    "hero_badge": "A round at a time",
    "hero_icon": "stack",
    "strip": ["Random rounds", "Swipe cleanup", "Albums", "Related", "Months", "Pro"],
    "features_intro": {
        "eyebrow": "Inside PickPix",
        "title": "Four ways to get through a library.",
        "text": "A round of photos, a set of review groups, the album list and the photos that belong together: each page follows one of them.",
    },
    "features": [
        {
            "icon": "stack",
            "kicker": "01 · Cleanup",
            "title": "Decide with a swipe",
            "text": "Keep what stays, delete what does not, and undo a keep when the finger moves too fast.",
            "link": "photo-cleanup",
            "link_label": "Explore cleanup",
        },
        {
            "icon": "shuffle",
            "kicker": "02 · Review groups",
            "title": "Random, this day, a month",
            "text": "Draw from the whole library, from today's date in past years, from one month, one media type or one album.",
            "link": "random-photo-review",
            "link_label": "Explore review groups",
        },
        {
            "icon": "folder",
            "kicker": "03 · Albums",
            "title": "Every album, with its progress",
            "text": "See how much of each album has been reviewed, find the empty ones and move kept photos into an album.",
            "link": "photo-albums",
            "link_label": "Explore albums",
        },
        {
            "icon": "link",
            "kicker": "04 · Related",
            "title": "The same moment, side by side",
            "text": "Photos from the same day or place appear together, so one can be kept and the rest deleted in the same view.",
            "link": "related-photos",
            "link_label": "Explore related photos",
        },
    ],
    "gallery": {
        "eyebrow": "A look inside",
        "title": "The stack, the groups, the albums.",
        "text": "Real screens from the app: a random round, the review menu, related photos and the album list.",
        "items": [
            {"screen": "home", "kicker": "Home", "title": "A stack waiting for a decision.", "alt": "PickPix home with three photo cards stacked and the Organize and Albums buttons."},
            {"screen": "menu", "kicker": "Groups", "title": "Five ways into the library.", "alt": "PickPix review menu with Random, On This Day, Pick a month, Media Type and Pick an album."},
            {"screen": "related", "kicker": "Related", "title": "The same day, kept together.", "alt": "PickPix related photos grid with photos from the same day and the keep and delete hints."},
            {"screen": "albums", "kicker": "Albums", "title": "Unified, bursts and the empty ones.", "alt": "PickPix albums screen with Unified, Bursts and Empty Albums rows and the user's albums below."},
        ],
    },
    "values": {
        "eyebrow": "The approach",
        "title": "Small decisions beat a big audit.",
        "text": "Nobody wants to review ten thousand photos. PickPix makes the unit small enough to finish in a queue.",
        "items": [
            {"title": "A round, not a project", "text": "Photos arrive a few at a time. The round ends when it ends, and the next one can wait."},
            {"title": "Deletion stays deliberate", "text": "Keeps can be undone, favorites ask before they go, and the count of deleted photos is shown before the round closes."},
            {"title": "The library stays yours", "text": "Photos are read and changed through the system photo library. There is no PickPix account and no upload."},
        ],
    },
    "pro": {
        "eyebrow": "PickPix Pro",
        "title": "Unlimited rounds, one purchase.",
        "text": "The free app allows a limited number of review rounds each day. Pro removes the daily limit as a lifetime purchase shown on the App Store purchase screen.",
        "bullets": [
            "Unlimited review rounds",
            "One lifetime purchase",
            "Restore on a new device with the same Apple account",
        ],
        "link_label": "See PickPix on the App Store",
        "icon": "spark",
    },
    "trust": {
        "eyebrow": "Your photos",
        "title": "The library stays in the library.",
        "text": "PickPix works through the photo library that iOS already manages. Photos are not copied to a PickPix server, and iCloud photos are downloaded only when they are needed for a round.",
        "points": [
            {"title": "Permission first", "text": "The app asks for access to the photo library before it draws a round, and explains what it reads."},
            {"title": "iCloud aware", "text": "A photo stored only in iCloud is downloaded with progress while the thumbnail loads, and the download can be cancelled."},
            {"title": "Deletion is a system action", "text": "Deleting a photo goes through the system library, so iOS keeps its own recently deleted copy and confirmation rules."},
        ],
        "link_label": "Read the privacy policy",
    },
    "faq": [
        {
            "q": "How does a round work?",
            "a": "PickPix draws a small set of photos and shows them as a stack. Swipe one way to keep a photo and another to delete it; the round ends after the set has been reviewed.",
        },
        {
            "q": "Can a delete be undone?",
            "a": "A keep can be undone with the opposite swipe. A deleted photo goes through the system photo library, where iOS keeps its recently deleted album.",
        },
        {
            "q": "Is there a free version?",
            "a": "Yes. The free app allows a limited number of review rounds each day, and Pro removes that daily limit as a lifetime purchase.",
        },
        {
            "q": "Does PickPix upload my photos?",
            "a": "No. Photos are read and changed through the system photo library, and iCloud photos are downloaded only to show them in a round.",
        },
    ],
    "faq_title": "A few practical questions",
    "final": {
        "eyebrow": "Start with one round",
        "title": "A lighter album, a few photos at a time.",
        "text": "Download PickPix, choose a group and keep the first photo that still means something.",
    },
}

PAGES["photo-cleanup"] = {
    "title": "Swipe Photo Cleanup with Keep and Delete | PickPix",
    "description": "A round of photos on screen: swipe to keep, swipe to delete, undo a keep, and protect favorites with a confirmation before they go.",
    "keywords": "swipe photo cleanup, delete photos fast, photo organizer swipe, iPhone storage cleanup, PickPix",
    "eyebrow": "Cleanup",
    "h1": "One photo, one swipe.",
    "lede": "The cleanup screen shows a stack of photos and nothing else. The date is at the top, the delete count is at the bottom, and the decision takes a finger.",
    "quick": [
        "A stack of photos per round.",
        "Keep on one swipe, delete on the other.",
        "Favorites ask before they are deleted.",
    ],
    "hero_screen": "organize",
    "hero_alt": "PickPix cleanup screen with a photo, the date at the top, a delete button and the swipe hints at the bottom.",
    "section_screen": "albums-empty",
    "section_alt": "PickPix empty albums screen listing an empty album with a Done button.",
    "section_caption": "Empty albums are cleared from their own screen.",
    "sections": [
        {
            "eyebrow": "The round",
            "h2": "A stack you can finish.",
            "paragraphs": [
                "Each round holds a small set of photos, drawn from the group chosen on the home screen. The photo fills the screen, the capture date sits in a pill at the top, and the hints at the bottom explain the two swipes.",
                "The round ends when the set is done. There is no scroll back through the whole library and no second pass unless another round is started.",
            ],
        },
        {
            "eyebrow": "The safety",
            "h2": "Fast, but not careless.",
            "paragraphs": [
                "A keep can be undone, so a swipe in the wrong direction is not final. A photo that is already in favorites asks for confirmation before it is deleted, because the heart was a decision too.",
                "Deletion goes through the system photo library, so iOS keeps its own recently deleted album. The app shows how many photos were deleted before the round closes.",
            ],
        },
        {
            "eyebrow": "The leftovers",
            "h2": "Empty albums and burst groups.",
            "paragraphs": [
                "After the photos, the album list still holds the containers: albums with nothing in them and burst groups with near-identical frames. Both have their own rows, with a count beside each one.",
                "A burst group can be reduced to the frame worth keeping, and the rest deleted in one action rather than one photo at a time.",
            ],
            "bullets": [
                "Keep and delete with opposite swipes.",
                "Undo for keeps, a confirmation for favorites.",
                "Empty albums and burst groups cleared in bulk.",
            ],
        },
    ],
    "faq": [
        {
            "q": "Which direction keeps a photo?",
            "a": "The hints at the bottom of the cleanup screen show the two directions before the first swipe: one keeps the photo and the other deletes it.",
        },
        {
            "q": "What happens to a deleted photo?",
            "a": "It is deleted through the system photo library, which keeps its own recently deleted album for a limited time, so the photo can still be recovered there.",
        },
        {
            "q": "Can I undo a keep?",
            "a": "Yes. A keep can be undone with the opposite swipe before the round ends.",
        },
    ],
    "faq_title": "About cleanup",
    "related": ["random-photo-review", "photo-albums", "related-photos"],
    "nav_label": "Cleanup",
    "card_title": "Swipe cleanup",
    "card_text": "Keep or delete a photo with one gesture, with undo behind it.",
    "updated": "2026-12-30",
    "final": {
        "eyebrow": "Pick up the phone",
        "title": "One swipe at a time.",
        "text": "Download PickPix and finish a round while the kettle boils.",
    },
}

PAGES["random-photo-review"] = {
    "title": "Random Photo Review by Month, Type or Album | PickPix",
    "description": "Choose random, on this day, a month, a media type or an album, and let PickPix draw the photos; the review calendar shows how far you have come.",
    "keywords": "random photo review, on this day photos, photo review by month, media type filter, photo review calendar, PickPix",
    "eyebrow": "Review groups",
    "h1": "Five ways into an old library.",
    "lede": "A whole library is too large to start. PickPix asks which slice to draw from, then keeps drawing from that slice until it has been seen.",
    "quick": [
        "Random, On This Day, month, media type or album.",
        "A month picker with a count for each month.",
        "A review calendar and progress by capture year.",
    ],
    "hero_screen": "menu",
    "hero_alt": "PickPix review menu with Random, On This Day, Pick a month, Media Type and Pick an album beside a stack of photos.",
    "section_screen": "month-picker",
    "section_alt": "PickPix review by month screen listing months with total and not reviewed counts.",
    "section_caption": "The month list shows what is left in each one.",
    "sections": [
        {
            "eyebrow": "The five groups",
            "h2": "Start where the library feels familiar.",
            "paragraphs": [
                "Random draws from everything. On This Day returns to the same date in earlier years. Pick a month narrows to one month, Media Type separates photos, videos and Live Photos, and Pick an album stays inside one album.",
                "The choice sets the pool for the rounds that follow, so a session can stay on one month until it is finished instead of jumping around the library.",
            ],
        },
        {
            "eyebrow": "The month list",
            "h2": "A count beside every month.",
            "paragraphs": [
                "The review by month screen groups the library by year, then lists the months with the total photos and the ones not reviewed yet. The month with the most unreviewed photos is the obvious place to start.",
                "The same idea appears for albums: each album shows its total and how much of it has been reviewed.",
            ],
        },
        {
            "eyebrow": "The calendar",
            "h2": "Proof that something happened.",
            "paragraphs": [
                "The review calendar marks the days when a round was finished, and the progress view counts reviewed days out of the days with photos, weeks out of weeks, months out of months.",
                "Progress by capture year answers a different question: which years of the library have never been opened at all.",
            ],
            "bullets": [
                "Five pools for the next round.",
                "A month list with unreviewed counts.",
                "Calendar and progress by capture year.",
            ],
        },
    ],
    "faq": [
        {
            "q": "What does On This Day show?",
            "a": "Photos taken on the same date in earlier years, so the round returns to the same day in the library's history.",
        },
        {
            "q": "Can I review only videos?",
            "a": "Yes. Media Type separates photos, videos and Live Photos, and the chosen type becomes the pool for the rounds.",
        },
        {
            "q": "What does the review calendar count?",
            "a": "It marks the days when at least one round was finished, and the progress view compares that with the days, weeks and months that contain photos.",
        },
    ],
    "faq_title": "About review groups",
    "related": ["photo-cleanup", "photo-albums", "related-photos"],
    "nav_label": "Review groups",
    "card_title": "Random review",
    "card_text": "Random, this day, a month, a type or an album.",
    "updated": "2026-12-30",
    "final": {
        "eyebrow": "Choose a slice",
        "title": "Start with one month.",
        "text": "Download PickPix and open the month with the most unreviewed photos.",
    },
}

PAGES["photo-albums"] = {
    "title": "Album Cleanup, Empty Albums and Bursts | PickPix",
    "description": "See every album with its reviewed count, find empty albums and burst groups, and move kept photos into an existing album or a new one.",
    "keywords": "photo album cleanup, empty albums, burst photos, photo album organizer, add to album, PickPix",
    "eyebrow": "Albums",
    "h1": "The album list, with the leftovers.",
    "lede": "Photos are only half of a library. The other half is the containers: albums that are empty, burst groups that repeat, and albums nobody has opened in years.",
    "quick": [
        "Unified, Bursts and Empty Albums rows.",
        "Every album with total and reviewed counts.",
        "Add kept photos to an existing or new album.",
    ],
    "hero_screen": "albums",
    "hero_alt": "PickPix albums screen with Unified, Bursts and Empty Albums rows and the user's albums with reviewed counts.",
    "section_screen": "album-detail",
    "section_alt": "PickPix album detail with a date range, a photo count and a grid of photos.",
    "section_caption": "An album opens into its own grid and count.",
    "sections": [
        {
            "eyebrow": "The three rows",
            "h2": "Unified, bursts, empty.",
            "paragraphs": [
                "Unified gathers the whole library into one pool. Bursts lists the burst groups, where several frames describe the same second. Empty Albums lists the albums with nothing inside them.",
                "Each row carries a count, so the size of the cleanup is known before it starts. Empty albums can be removed from their own screen with a single Done.",
            ],
        },
        {
            "eyebrow": "The albums",
            "h2": "Reviewed and unreviewed, per album.",
            "paragraphs": [
                "Below the three rows, the user's albums are listed with their total photos and the number not reviewed yet. The list can be sorted, and an album opens into its own grid with a date range and a count.",
                "That makes an old album a candidate for a review group: open it, draw from it, and watch the unreviewed number fall.",
            ],
        },
        {
            "eyebrow": "The new home",
            "h2": "Move a kept photo somewhere useful.",
            "paragraphs": [
                "A photo that survives a round can be added to an album from the cleanup screen. The album picker searches existing albums, marks the ones that already contain the photo, and can create a new album on the spot.",
                "The photo can also be left unfiled, which is where the unfiled view keeps everything that is not in any album.",
            ],
            "bullets": [
                "Unified, bursts and empty albums with counts.",
                "Album list with reviewed progress.",
                "Add to an existing album or create one.",
            ],
        },
    ],
    "faq": [
        {
            "q": "What is the Unified row?",
            "a": "It gathers the whole photo library into one pool, so a round can draw from everything rather than from a single album.",
        },
        {
            "q": "How are empty albums removed?",
            "a": "Empty Albums lists the albums with no photos, and the screen removes them together with a single Done.",
        },
        {
            "q": "Can PickPix create an album?",
            "a": "Yes. The album picker includes a new album option, and the photo can be added to it straight away.",
        },
    ],
    "faq_title": "About albums",
    "related": ["photo-cleanup", "random-photo-review", "related-photos"],
    "nav_label": "Albums",
    "card_title": "Albums",
    "card_text": "Unified, bursts and empty albums, with progress per album.",
    "updated": "2026-12-30",
    "final": {
        "eyebrow": "Open the album list",
        "title": "Clear the containers too.",
        "text": "Download PickPix and remove the albums with nothing left in them.",
    },
}

PAGES["related-photos"] = {
    "title": "Related Photos by Date and Place | PickPix",
    "description": "Photos from the same day or place appear together, so one frame can be kept and the near-identical rest deleted without leaving the view.",
    "keywords": "related photos, duplicate photos, same day photos, burst photos, photo place review, PickPix",
    "eyebrow": "Related photos",
    "h1": "The same moment, shown together.",
    "lede": "Most duplicates are not copies. They are five frames of the same second and twelve photos of the same afternoon. PickPix puts them in one place before asking which one stays.",
    "quick": [
        "Photos grouped by the same day or place.",
        "One kept, the rest deleted together.",
        "Places can be opened in Maps.",
    ],
    "hero_screen": "related",
    "hero_alt": "PickPix related photos grid with photos from the same day and hints for keeping and deleting.",
    "section_screen": "albums",
    "section_alt": "PickPix albums screen with the Unified, Bursts and Empty Albums rows.",
    "section_caption": "Bursts are the place where the near-identical frames wait.",
    "sections": [
        {
            "eyebrow": "The group",
            "h2": "Same day, same place.",
            "paragraphs": [
                "Related photos collect the shots that share a date or a location. Instead of meeting them again one by one in a random round, they are shown as a grid, where the repeats are obvious.",
                "The grid keeps the keep and delete hints from the cleanup screen, so the decision is the same gesture, just with more context.",
            ],
        },
        {
            "eyebrow": "The burst",
            "h2": "Keep one, delete the others.",
            "paragraphs": [
                "A burst group is the purest version of the problem: several frames of the same second. PickPix shows the group and offers to delete the other frames once one has been chosen.",
                "That single action removes the near-duplicates that would otherwise survive every random round, because each one looks like a different photo until they are placed side by side.",
            ],
        },
        {
            "eyebrow": "The place",
            "h2": "A footprint, not a folder.",
            "paragraphs": [
                "Photos with a location can be reviewed by place, and a place can be opened in Maps to remember what the afternoon was. The places with photos still waiting appear in their own list.",
                "A place is a better unit than a folder for travel: one trip, one afternoon, one set of photos that belong to the same memory.",
            ],
            "bullets": [
                "Related photos by date or place.",
                "Burst groups reduced to one frame.",
                "Places open in Maps for context.",
            ],
        },
    ],
    "faq": [
        {
            "q": "What makes two photos related?",
            "a": "The same capture date or the same location. PickPix groups them so the near-identical shots can be compared in one view.",
        },
        {
            "q": "Does it find exact duplicates?",
            "a": "The groups are built from bursts, dates and places rather than a file hash, so the result is about the same moment rather than an identical file.",
        },
        {
            "q": "Can I see where a photo was taken?",
            "a": "For photos with a location, the place can be opened in Maps from the review view.",
        },
    ],
    "faq_title": "About related photos",
    "related": ["photo-cleanup", "photo-albums", "random-photo-review"],
    "nav_label": "Related",
    "card_title": "Related photos",
    "card_text": "Same day or place, kept or deleted as a group.",
    "updated": "2026-12-30",
    "final": {
        "eyebrow": "Open one afternoon",
        "title": "Keep the best frame.",
        "text": "Download PickPix and let the related view show what the day actually looked like.",
    },
}

PAGES["support"] = {
    "title": "PickPix Support — Photos, iCloud and Pro",
    "description": "Get help with PickPix: photo library permission, iCloud downloads, the daily free rounds, restoring Pro and finding a deleted photo.",
    "keywords": "PickPix support, photo permission, iCloud photos, restore Pro, deleted photo recovery",
    "eyebrow": "Support",
    "h1": "A real person reads the mail.",
    "lede": "If a round, a permission or a purchase is not behaving, write to the developer. Include the app version, the iOS version and the screen you were on.",
    "contact_eyebrow": "Contact",
    "contact_title": "Tell us what happened.",
    "contact_text": "Email is the support channel for PickPix. A screenshot of the screen helps, and so does the name of the album or the month involved.",
    "sections": [
        {
            "h2": "Photos, iCloud and empty screens",
            "paragraphs": [
                "PickPix needs access to the photo library before it can draw a round. If the permission was declined, open iOS Settings, find PickPix and allow photo access, then reopen the app.",
                "A photo stored only in iCloud is downloaded while its thumbnail loads, with progress shown. If the connection is slow, the photo may stay a placeholder until the download finishes.",
            ],
        },
        {
            "h2": "Free rounds and Pro",
            "paragraphs": [
                "The free app allows a limited number of review rounds each day, and the counter is shown on the home screen. Pro removes the daily limit as a lifetime purchase, and the restore option brings it back on a new device with the same Apple account.",
                "A deleted photo goes through the system photo library, so the Recently Deleted album in Photos is the first place to look before the system removes it permanently.",
            ],
        },
    ],
    "faq": [
        {
            "q": "The app shows no photos. What should I check?",
            "a": "Allow photo access in iOS Settings for PickPix, and make sure the library is not empty. A photo only in iCloud needs a connection before its thumbnail can appear.",
        },
        {
            "q": "Why is the round limit reached?",
            "a": "The free app allows a limited number of rounds per day. The counter on the home screen shows how many are left; Pro removes the limit.",
        },
        {
            "q": "How do I restore Pro?",
            "a": "Open the purchase screen and use restore while signed in with the Apple account used for the purchase.",
        },
        {
            "q": "Can I recover a photo deleted by PickPix?",
            "a": "Deletion goes through the system photo library, so the Recently Deleted album in Photos keeps it for a limited time before it is removed permanently.",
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
    "title": "PickPix Privacy Policy",
    "description": "How PickPix works with the photo library: photos are read and changed through PhotoKit, iCloud downloads happen on request, and there is no account or upload.",
    "keywords": "PickPix privacy, photo library permission, PhotoKit, iCloud photos, deleted photos",
    "eyebrow": "Privacy",
    "h1": "The photos never leave the library.",
    "lede": "PickPix reads the photo library to draw a round and deletes through the same library. This page explains what that access covers and what this website does.",
    "updated": "2026-12-30",
    "website_notice": {
        "title": "About this website",
        "paragraphs": [
            "This website is a static site. It does not set advertising or analytics cookies, does not load third-party scripts, and does not ask you to create an account. The hosting provider may process ordinary technical logs, such as the requested page and the time of the request, to serve and protect the site.",
            "The only direct contact channel is email. If you write to support, your message is handled by the mail providers involved in sending and receiving it.",
        ],
    },
    "blocks": [
        {"type": "heading", "text": "What PickPix accesses"},
        {"type": "paragraph", "text": "With permission, the app reads the photos, videos and Live Photos in the library, their capture dates, their locations and their album membership, because the review groups are built from those details. The same access is used to delete a photo or add it to an album."},
        {"type": "paragraph", "text": "The app also stores its own settings, the review progress and the Pro state. It does not create a PickPix account and does not collect information about you for advertising, profiling or sale."},
        {"type": "heading", "text": "iCloud photos"},
        {"type": "paragraph", "text": "A photo that is only stored in iCloud is downloaded when a round needs to show it, with progress reported on the thumbnail. The download can be cancelled. The photo is kept in iCloud; the app does not keep a second copy."},
        {"type": "heading", "text": "Deleting photos"},
        {"type": "paragraph", "text": "A deletion is performed through the system photo library. iOS applies its own confirmation rules and keeps the Recently Deleted album, where the photo stays for a limited time."},
        {"type": "heading", "text": "Purchases"},
        {"type": "paragraph", "text": "Pro is a lifetime purchase processed by Apple through the App Store. The app reads the transaction to check whether Pro is active; the developer does not receive your payment details."},
        {"type": "heading", "text": "Contact"},
        {"type": "paragraph", "text": "Questions about privacy can be sent to knowtimefeeback@163.com."},
    ],
}
