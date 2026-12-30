# -*- coding: utf-8 -*-
"""English copy for the HabitKit site.

Facts come from the HabitKit project (version 3.0.0): the habit, todo and
focus tabs, the habit editor, the streak rules shown in the Growth screen, the
Vitality and Reward ledgers, the statistics screen, the widget extension and
the app's own privacy statement. No prices, ratings, review counts or trial
claims are asserted.
"""

UI = {
    "skip": "Skip to content",
    "brand_home": "HabitKit home",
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
    "final_eyebrow": "Start with one",
    "final_title": "A small habit is enough.",
    "final_text": "Download HabitKit, add the habit you keep postponing, and let the next days add up.",
    "footer_tagline": "A habit tracker for the everyday: habits, todos, focus, streaks and the numbers behind them.",
    "footer_explore": "Explore",
    "footer_legal": "Help",
    "rights": "© 2026 HabitKit. All rights reserved.",
    "breadcrumb": "Breadcrumb",
    "updated_label": "Updated",
}

PAGES = {}

PAGES["home"] = {
    "title": "HabitKit — Small habits, tracked day by day",
    "description": "Track daily habits with targets, tags and reminders, follow streaks and monthly statistics, and check in from the Home Screen — habits, todos and focus in one app.",
    "keywords": "HabitKit, habit tracker, habit app, habit widget, habit statistics, habit reminder, streak tracker, focus timer",
    "eyebrow": "Habit tracker",
    "h1": "Small habits.\n*Kept day after day.*",
    "lede": "HabitKit keeps the everyday list short: the habits planned for today, the todos beside them, and a focus timer for the ones that need quiet. Check in, watch the streak, and let the rest of the app stay out of the way.",
    "hero_points": [
        "Habits, todos and focus in one place",
        "Everyday, workday or custom repeat",
        "Streaks, badges and monthly statistics",
        "Home Screen widgets and iCloud sync",
    ],
    "hero_secondary": "See what HabitKit does",
    "hero_screen": "home",
    "hero_alt": "HabitKit home screen with the date, four habit tags, a vitality total, two of three habits done, and a list of habits with their check marks.",
    "hero_badge": "Habits, todos, focus",
    "hero_icon": "check",
    "strip": ["Habits", "Todos", "Focus", "Streaks", "Vitality", "Widgets"],
    "features_intro": {
        "eyebrow": "Inside HabitKit",
        "title": "A day, arranged around what you meant to do.",
        "text": "Six pages follow the app from the check-in to the widget to the numbers underneath. Each one covers a part of HabitKit that already exists on the phone.",
    },
    "features": [
        {
            "icon": "check",
            "kicker": "01 · The check-in",
            "title": "A habit is more than a tick",
            "text": "Set a target, choose the days it counts, add tags and a reminder. The row shows what is left today, and pausing keeps a break from looking like a failure.",
            "link": "habit-tracker",
            "link_label": "Explore the habit tracker",
        },
        {
            "icon": "widget",
            "kicker": "02 · Widgets",
            "title": "Today, without opening the app",
            "text": "One habit, today's todos, the week's trend and an overview, with a todo you can tick straight from the Home Screen.",
            "link": "habit-widgets",
            "link_label": "Explore the widgets",
        },
        {
            "icon": "chart",
            "kicker": "03 · Statistics",
            "title": "What the month actually looks like",
            "text": "Done days, missed days, completion rate and the longest run, for the month as a whole and for each habit on its own.",
            "link": "habit-statistics",
            "link_label": "Explore the statistics",
        },
        {
            "icon": "bell",
            "kicker": "04 · Reminders",
            "title": "A nudge at the time you chose",
            "text": "Several reminder times per habit, on the days it repeats, with notifications you can switch off without losing the record.",
            "link": "habit-reminders",
            "link_label": "Explore the reminders",
        },
        {
            "icon": "spark",
            "kicker": "05 · Streaks",
            "title": "A streak that counts honestly",
            "text": "Planned days, days off and pauses each follow a rule, and the badges from seven to 360 days stay once they are earned.",
            "link": "habit-streaks",
            "link_label": "Explore streaks and badges",
        },
        {
            "icon": "timer",
            "kicker": "06 · Focus",
            "title": "A timer for the harder half",
            "text": "Focus sessions with short and long breaks, background sound, and a stricter mode that keeps you inside the app.",
            "link": "focus-timer",
            "link_label": "Explore the focus timer",
        },
    ],
    "gallery": {
        "eyebrow": "A look inside",
        "title": "The same day, from a few angles.",
        "text": "Real HabitKit screens: today's habits, one habit's month, the statistics, the vitality ledger, growth badges and the focus timer.",
        "items": [
            {"screen": "home", "kicker": "Home", "title": "The day, with its own score.", "alt": "HabitKit home screen with habit tags, a vitality score and today's habit rows showing check marks."},
            {"screen": "detail", "kicker": "Habit detail", "title": "One habit, its month and its history.", "alt": "HabitKit habit detail screen with the habit level, a monthly calendar of done days and pause, edit and delete buttons."},
            {"screen": "stats", "kicker": "Statistics", "title": "The month, habit by habit.", "alt": "HabitKit statistics screen with cumulative done days, failures, vitality and completion rate above per-habit cards."},
            {"screen": "vitality", "kicker": "Vitality", "title": "Every check-in, written down.", "alt": "HabitKit vitality ledger with a current total and dated entries showing points gained for each check-in."},
            {"screen": "growth", "kicker": "Growth", "title": "Seven days to a sprout.", "alt": "HabitKit growth screen with a current streak of 34 days, four badge tiers and the counting rules."},
            {"screen": "focus", "kicker": "Focus", "title": "Twenty-five minutes, then a break.", "alt": "HabitKit focus timer at 25 minutes with a start button, sound and send controls."},
        ],
    },
    "values": {
        "eyebrow": "The approach",
        "title": "A tracker should be easy to leave.",
        "text": "HabitKit is built for the moment you open it, check in and put the phone down. The screens are compact, the counters are honest, and nothing asks for more than the habit needs.",
        "items": [
            {"title": "Planned, not perfect", "text": "A habit counts on the days it repeats, with a target you set. A missed day is data, not a verdict, and a pause is a legitimate way to keep a habit."},
            {"title": "One source of truth", "text": "The check-in, the calendar, the statistics and the widget all read the same record. There is no second list to reconcile at the end of the month."},
            {"title": "Quiet by default", "text": "There is no feed, no social graph and no streak-shaming. The app opens on today, and the rest is one tab away."},
        ],
    },
    "pro": {
        "eyebrow": "HabitKit Premium",
        "title": "More habits, more rewards.",
        "text": "The free app covers a daily practice. Premium removes the limits on habits and rewards, with monthly, annual and lifetime plans shown on the App Store purchase screen.",
        "bullets": [
            "Unlimited habits",
            "Unlimited rewards",
            "Monthly, annual and lifetime plans",
            "Restorable on the same Apple ID",
        ],
        "link_label": "See HabitKit on the App Store",
        "icon": "spark",
    },
    "trust": {
        "eyebrow": "Your data",
        "title": "Your habits stay on your device.",
        "text": "HabitKit stores habits, todos and focus sessions on the device and, when iCloud is available, in your own iCloud. The app does not collect information about you for advertising or profiling.",
        "points": [
            {"title": "Stored on the device", "text": "Habits, check-ins, todos, focus sessions, rewards and settings are kept locally so the app works without a connection."},
            {"title": "Through your iCloud", "text": "With iCloud enabled, the same records sync through your own Apple account. The network prompt in the app is for that sync and for purchases."},
            {"title": "Purchases by Apple", "text": "Premium is billed through your Apple ID. Payment details stay with Apple and are not available to the app."},
        ],
        "link_label": "Read the privacy policy",
    },
    "faq": [
        {
            "q": "Is HabitKit free?",
            "a": "HabitKit can be used without a subscription. Premium removes the limit on the number of habits and rewards. Monthly, annual and lifetime plans and their current prices are shown on the App Store purchase screen.",
        },
        {
            "q": "Does it work without iCloud?",
            "a": "Yes. Records are stored on the device first. iCloud is used to sync the same records between devices when it is available and enabled.",
        },
        {
            "q": "What is Vitality?",
            "a": "Vitality is the app's point total. Habit check-ins and completed todos add points, and rewards or repairs spend them. The Vitality screen keeps a dated ledger of both directions.",
        },
        {
            "q": "Which widgets are included?",
            "a": "There are widgets for a single habit, today's todos, the week's trend and an overview of the day. The todo widget can tick an item without opening the app.",
        },
    ],
    "faq_title": "A few practical questions",
    "final": {
        "eyebrow": "Start with today",
        "title": "One habit is a good start.",
        "text": "Download HabitKit, add one habit you can keep, and check in before the day gets away.",
    },
}

PAGES["habit-tracker"] = {
    "title": "Habit Tracker with Targets, Tags and Pauses | HabitKit",
    "description": "Create habits with a target, a repeat schedule, tags and reminders, then check in from one list that shows what is left today.",
    "keywords": "habit tracker, daily habit app, habit target, habit tags, habit schedule, HabitKit",
    "eyebrow": "Habit tracker",
    "h1": "A habit, written the way you actually keep it.",
    "lede": "A habit is not just a name and a tick. HabitKit lets you decide how often it counts, how many times a day, when it belongs, and what happens when life interrupts.",
    "quick": [
        "A target per day, with the check marks still on the same row.",
        "Everyday, workdays, weekend or a custom set of days.",
        "Tags, a habitual time of day and several reminder times.",
    ],
    "hero_screen": "detail",
    "hero_alt": "HabitKit habit detail screen for a reading habit with level four, a current streak, a monthly calendar and pause, edit and delete buttons.",
    "section_screen": "home",
    "section_alt": "HabitKit home screen with four tags, a vitality total and habit rows showing their daily check marks.",
    "section_caption": "The day's habits, with the first one already done.",
    "sections": [
        {
            "eyebrow": "The target",
            "h2": "A habit can ask for more than one check-in.",
            "paragraphs": [
                "Some habits happen once: make the bed, take the tablet. Others happen in repetitions: five glasses of water, three pages, two sets of stretches. HabitKit gives every habit a target, and the row keeps the progress visible until the day's count is reached.",
                "The target is also what the streak reads. A planned day counts only after the target is reached, so the number in the Growth screen means what it says.",
            ],
        },
        {
            "eyebrow": "The schedule",
            "h2": "Days that fit the habit, not the other way round.",
            "paragraphs": [
                "A habit can repeat every day, on workdays, at the weekend, or on a set of weekdays you choose. The list shows only what belongs to today, so a weekend habit does not clutter a Wednesday.",
                "The editor also holds a habitual time of day, a start date, an optional end date, a duration and a level. None of these are required, but each one makes the habit easier to recognise later.",
            ],
        },
        {
            "eyebrow": "The interruptions",
            "h2": "Pause instead of deleting.",
            "paragraphs": [
                "Travel, illness and busy weeks happen. Pausing a habit freezes its streak and keeps the days already recorded, so the return does not start from an empty screen.",
                "Deleting is still there for a habit that has run its course. The habit detail screen keeps the month calendar, the history and the cumulative numbers together, so the decision is made with the record in view.",
            ],
            "bullets": [
                "Tags for grouping habits and filtering the home list.",
                "A pause that freezes the streak instead of breaking it.",
                "A month calendar with done days, missed days and the total.",
            ],
        },
    ],
    "faq": [
        {
            "q": "Can a habit require several check-ins a day?",
            "a": "Yes. Each habit has a target, and the day's check-ins count toward it. A planned day is only counted once the target is reached.",
        },
        {
            "q": "Can I choose which weekdays a habit repeats?",
            "a": "Yes. A habit can repeat every day, on workdays, at the weekend, or on weekdays you select individually.",
        },
        {
            "q": "What happens to my streak if I pause a habit?",
            "a": "Pausing freezes the streak and keeps the earned badges. The recorded days stay in the habit's history.",
        },
        {
            "q": "Can I edit a habit after creating it?",
            "a": "Yes. The habit editor keeps the target, repeat schedule, tags, time of day, reminders and dates editable.",
        },
    ],
    "faq_title": "About habits",
    "related": ["habit-streaks", "habit-reminders", "habit-statistics"],
    "nav_label": "Habit tracker",
    "card_title": "Habit tracker",
    "card_text": "Targets, repeat days, tags and pauses, in one editor.",
    "updated": "2026-12-29",
    "final": {
        "eyebrow": "Write it down",
        "title": "Give the habit a shape.",
        "text": "Download HabitKit and set the days, the target and the name you will recognise next month.",
    },
}

PAGES["habit-widgets"] = {
    "title": "Habit Widgets for the Home Screen | HabitKit",
    "description": "Keep one habit, today's todos, the week trend or a full overview on the Home Screen, and tick a todo from the widget without opening the app.",
    "keywords": "habit widget, home screen widget, todo widget, habit overview widget, HabitKit",
    "eyebrow": "Widgets",
    "h1": "The habit you need, on the screen you already look at.",
    "lede": "A widget is not a second app. HabitKit's widgets read the same records as the app, choose what to show, and in the case of today's todos, let you check something off on the spot.",
    "quick": [
        "Four widgets: one habit, today's todos, the week trend and an overview.",
        "Small, medium and large layouts for the todo widget.",
        "A todo can be completed from the widget itself.",
    ],
    "hero_screen": "todo",
    "hero_alt": "HabitKit todo tab with timed todos, tags and check boxes, plus the habit summary at the top.",
    "section_screen": "home",
    "section_alt": "HabitKit home screen with the day's tags, vitality and habit check marks.",
    "section_caption": "The same day the widgets read from.",
    "sections": [
        {
            "eyebrow": "One habit",
            "h2": "Keep the one that needs attention.",
            "paragraphs": [
                "The single-habit widget is a small card for one habit. Choose which habit it follows, and the widget keeps that habit in sight while the rest of the list stays in the app.",
                "It is useful for a habit that is still new, or one that keeps slipping at the same time of day. The card is small on purpose: one habit, one decision.",
            ],
        },
        {
            "eyebrow": "Today's todos",
            "h2": "Tick it while you are thinking about it.",
            "paragraphs": [
                "The todo widget comes in small, medium and large layouts and lists today's todos with their times and tags. Its check boxes are interactive, so a todo can be completed without launching HabitKit.",
                "That interaction is built with App Intents: the button runs a small intent, writes the check-in to the same store as the app, and asks the widget to refresh. The todo tab in the app shows the result immediately.",
            ],
        },
        {
            "eyebrow": "The week and the day",
            "h2": "Two ways to read the same record.",
            "paragraphs": [
                "The week trend widget shows the last days as a small chart, which is a better question than a single number: is the week holding, or is it slipping?",
                "The overview widget summarises the day's habits and their progress. Both widgets update on the system's schedule, and opening the app always brings the full record up to date.",
            ],
            "bullets": [
                "A single-habit widget for the habit that needs attention.",
                "A todo widget that checks in from the Home Screen.",
                "A week trend and a daily overview.",
            ],
        },
    ],
    "faq": [
        {
            "q": "Which widget sizes are available?",
            "a": "The single-habit and week trend widgets use small and medium layouts, the overview uses a medium layout, and the todo widget offers small, medium and large.",
        },
        {
            "q": "Can I check in from a widget?",
            "a": "The todo widget has interactive check boxes that complete the todo through an App Intent. Habit check-ins are made in the app.",
        },
        {
            "q": "Why is a widget sometimes behind?",
            "a": "Widget updates follow the system's schedule and budget. Opening HabitKit refreshes the record, and the widget catches up on its next update.",
        },
    ],
    "faq_title": "About widgets",
    "related": ["habit-tracker", "habit-statistics", "habit-reminders"],
    "nav_label": "Widgets",
    "card_title": "Habit widgets",
    "card_text": "One habit, today's todos, the week and the day.",
    "updated": "2026-12-29",
    "final": {
        "eyebrow": "Keep it in sight",
        "title": "One glance is enough.",
        "text": "Download HabitKit and put the habit you keep forgetting on the Home Screen.",
    },
}

PAGES["habit-statistics"] = {
    "title": "Habit Statistics, Completion Rate and History | HabitKit",
    "description": "See done days, missed days, completion rate, continuous records and vitality for the month, both overall and for every habit.",
    "keywords": "habit statistics, habit completion rate, habit history, monthly habit report, HabitKit",
    "eyebrow": "Statistics",
    "h1": "The month, counted honestly.",
    "lede": "The home screen answers today. The statistics screen answers the slower question: which habits are actually holding, and which ones only look fine because they are easy to tick.",
    "quick": [
        "Cumulative done days, missed days, vitality and completion rate.",
        "The same four numbers for every habit on its own.",
        "A month selector and a history bar for the habit's run.",
    ],
    "hero_screen": "stats",
    "hero_alt": "HabitKit statistics screen with cumulative done days, failures, vitality and completion rate, then cards for reading, running and meditation.",
    "section_screen": "detail",
    "section_alt": "HabitKit habit detail screen with the level, current streak and a month calendar of done days.",
    "section_caption": "Each month keeps its days, its failures and its total.",
    "sections": [
        {
            "eyebrow": "The month",
            "h2": "One total, then one line per habit.",
            "paragraphs": [
                "The statistics screen opens with the month selected and a cumulative row: days done, days failed, vitality earned and the completion rate across the habits. It is the fastest way to see whether the month is going the way you intended.",
                "Below it, each habit gets its own card with done days, missed days, the current continuous record and a completion rate. The cards are the same shape, so the comparison is immediate.",
            ],
        },
        {
            "eyebrow": "The calendar",
            "h2": "The days behind the percentage.",
            "paragraphs": [
                "A completion rate is a summary, and summaries hide the interesting part. The habit detail screen keeps the month as a calendar: done days in green, missed planned days marked, the total at the top, and the day you started.",
                "The history bar underneath shows the run as a span, from the first recorded day to the latest. Together they answer a question the percentage cannot: when did this habit actually change?",
            ],
        },
        {
            "eyebrow": "The longer run",
            "h2": "Continuous records, not just totals.",
            "paragraphs": [
                "A high total and a broken chain are different situations, so HabitKit reports the continuous record beside the totals. A habit can be at 80 percent for the month and still be on its longest run, or at 95 percent with a reset last week.",
                "The numbers come from the same check-ins as the home list. Nothing needs to be exported, and nothing is recalculated from a second source.",
            ],
            "bullets": [
                "Done days, failed days and completion rate per month.",
                "A continuous record for every habit.",
                "A month calendar and a history bar in the habit detail.",
            ],
        },
    ],
    "faq": [
        {
            "q": "What counts as a failed day?",
            "a": "A day the habit was planned and the target was not reached. Days the habit does not repeat are skipped rather than counted as failures.",
        },
        {
            "q": "Can I see statistics for a different month?",
            "a": "Yes. The statistics screen has a month selector, and each habit keeps its own month calendar in the detail screen.",
        },
        {
            "q": "How is the completion rate calculated?",
            "a": "It compares the planned days that were completed with the planned days in the month. The habit's start date is taken into account, so a new habit is not penalised for days before it existed.",
        },
    ],
    "faq_title": "About the numbers",
    "related": ["habit-tracker", "habit-streaks", "habit-widgets"],
    "nav_label": "Statistics",
    "card_title": "Habit statistics",
    "card_text": "Completion rate, continuous records and a month calendar.",
    "updated": "2026-12-29",
    "final": {
        "eyebrow": "Look at the month",
        "title": "The percentage is only the start.",
        "text": "Download HabitKit and read the month behind the check marks.",
    },
}

PAGES["habit-reminders"] = {
    "title": "Habit Reminders That Fit the Day | HabitKit",
    "description": "Set several reminder times for a habit, on the days it repeats, and keep notifications useful without turning them into noise.",
    "keywords": "habit reminder, habit notification, daily reminder app, habit alarm, HabitKit",
    "eyebrow": "Reminders",
    "h1": "A reminder at the time it can still help.",
    "lede": "The best reminder is the one that arrives before the moment passes. HabitKit lets each habit carry its own reminder times, on its own repeat days, with a time of day to keep the list sensible.",
    "quick": [
        "More than one reminder time for a single habit.",
        "Reminders follow the habit's repeat days.",
        "Notifications can be turned off without deleting the habit.",
    ],
    "hero_screen": "detail",
    "hero_alt": "HabitKit habit detail screen with an everyday schedule and a reminder bell beside the habit name.",
    "section_screen": "home",
    "section_alt": "HabitKit home screen with the day's habits and their check marks.",
    "section_caption": "The reminder is only there to bring you back to this list.",
    "sections": [
        {
            "eyebrow": "The times",
            "h2": "One habit, several moments.",
            "paragraphs": [
                "A reminder does not have to be a single alarm. A habit can hold a morning nudge and an evening one, or a time for each repetition of its target, and the habit editor keeps them together under Reminders.",
                "The habitual time of day (morning, afternoon, evening or all day) is a separate setting. It tells the app where the habit belongs, while the reminder times decide when the phone speaks up.",
            ],
        },
        {
            "eyebrow": "The schedule",
            "h2": "No reminders on days the habit rests.",
            "paragraphs": [
                "Reminders follow the repeat schedule. A workday habit does not notify on a Sunday, and a custom weekday set only rings on the days it names. That is the difference between a helpful reminder and a notification you learn to ignore.",
                "Changing the schedule changes the reminders with it. There is no second place to update, and no leftover alarm from an old routine.",
            ],
        },
        {
            "eyebrow": "The permission",
            "h2": "Your choice, and an honest fallback.",
            "paragraphs": [
                "Notifications need permission from iOS. If permission is off, the habit editor says so and offers a way to authorise it; the habit itself still works, and check-ins can still be made by hand.",
                "Turning reminders off never removes the record. The habit, its streak and its history stay where they are, which makes a quiet week easy to return from.",
            ],
            "bullets": [
                "Several reminder times for the same habit.",
                "Reminders that respect the repeat schedule.",
                "A clear prompt when notification permission is missing.",
            ],
        },
    ],
    "faq": [
        {
            "q": "Can a habit have more than one reminder?",
            "a": "Yes. A habit can hold several reminder times, and they appear together in the habit editor and the habit detail.",
        },
        {
            "q": "Do reminders follow my repeat days?",
            "a": "Yes. Reminders are tied to the habit's schedule, so they only fire on the days the habit repeats.",
        },
        {
            "q": "Why am I not receiving reminders?",
            "a": "Check that notifications are allowed for HabitKit in iOS Settings, and that the habit has at least one reminder time. The habit editor shows a prompt when notification permission is missing.",
        },
    ],
    "faq_title": "About reminders",
    "related": ["habit-tracker", "habit-widgets", "habit-streaks"],
    "nav_label": "Reminders",
    "card_title": "Habit reminders",
    "card_text": "Several times a day, only on the days that count.",
    "updated": "2026-12-29",
    "final": {
        "eyebrow": "Ask once",
        "title": "A nudge, not a nag.",
        "text": "Download HabitKit and give the habit a time when you can still act on it.",
    },
}

PAGES["habit-streaks"] = {
    "title": "Habit Streaks, Badges and Growth | HabitKit",
    "description": "Follow a continuous record with clear rules, earn badges from seven to 360 days, and keep them even when a habit is paused.",
    "keywords": "habit streak, streak tracker, habit badges, continuous record, habit growth, HabitKit",
    "eyebrow": "Streaks",
    "h1": "A streak with rules you can read.",
    "lede": "A streak is only motivating when you know how it is counted. HabitKit writes the rules on the Growth screen, so a long number is something to trust rather than something to decode.",
    "quick": [
        "A current streak and the total days since the habit started.",
        "Four badges: seven, 30, 180 and 360 days.",
        "Pausing freezes the streak and keeps earned badges.",
    ],
    "hero_screen": "growth",
    "hero_alt": "HabitKit growth screen with a 34 day current streak, sprout, sapling, canopy and tree rings badges, and the counting rules.",
    "section_screen": "detail",
    "section_alt": "HabitKit habit detail screen with a streak, the next badge and the month calendar.",
    "section_caption": "The streak and the calendar are the same record.",
    "sections": [
        {
            "eyebrow": "The rules",
            "h2": "Four sentences, no surprises.",
            "paragraphs": [
                "A planned day counts only after the target is reached. Days the habit does not repeat are skipped and do not break the run. A missed planned day restarts the streak at zero. Pausing freezes it, and badges already earned are kept forever.",
                "Those four lines are shown in the app, not buried in a help page. The point is that the number on the Growth screen can be checked against the calendar in the habit detail.",
            ],
        },
        {
            "eyebrow": "The badges",
            "h2": "Seven, thirty, one hundred and eighty, three hundred and sixty.",
            "paragraphs": [
                "The badge tiers are named after a tree: Sprout at seven days, Sapling at 30, Canopy at 180 and Tree Rings at 360. Each badge records the date it was earned, and the locked ones show how many days remain.",
                "The naming makes the progression readable at a glance. A sapling is not a small canopy; it is a different stage, and the app treats the next one as a distance rather than a mystery.",
            ],
        },
        {
            "eyebrow": "The pause",
            "h2": "A break should not erase the work.",
            "paragraphs": [
                "Pausing is the honest answer to a holiday, an injury or a week that got away. The streak stops counting, the badge shelf stays intact, and resuming picks up from the same place.",
                "The Growth screen also keeps the total days since the habit began, so a paused streak is still visible inside a longer history. The streak is a current run, not the whole story.",
            ],
            "bullets": [
                "The counting rules are written on the Growth screen.",
                "Badges record the date they were earned.",
                "Paused habits keep their streak and their badges.",
            ],
        },
    ],
    "faq": [
        {
            "q": "What breaks a streak?",
            "a": "Missing a planned day, meaning a day the habit repeats on which the target was not reached. Days the habit does not repeat are skipped.",
        },
        {
            "q": "Do I lose badges if I miss a day?",
            "a": "No. A badge is kept once it is earned. A missed day restarts the current streak, not the badge collection.",
        },
        {
            "q": "Does pausing a habit end the streak?",
            "a": "No. Pausing freezes the streak, and resuming continues from the frozen value with the recorded days still in the history.",
        },
    ],
    "faq_title": "About streaks",
    "related": ["habit-tracker", "habit-statistics", "habit-reminders"],
    "nav_label": "Streaks",
    "card_title": "Streaks and badges",
    "card_text": "Four rules, four badges, and a pause that keeps the work.",
    "updated": "2026-12-29",
    "final": {
        "eyebrow": "Let it grow",
        "title": "The streak is the side effect.",
        "text": "Download HabitKit and let a week turn into a month without turning it into a test.",
    },
}

PAGES["focus-timer"] = {
    "title": "Focus Timer with Sessions and Breaks | HabitKit",
    "description": "Run focus sessions with short and long breaks, background sound and a stricter mode, and count the sessions toward a habit target.",
    "keywords": "focus timer, pomodoro app, focus session, study timer, background sound, HabitKit",
    "eyebrow": "Focus timer",
    "h1": "A timer for the part that needs quiet.",
    "lede": "Some habits are not a tick. They are twenty-five minutes with the phone face down. HabitKit's focus tab runs the session, keeps the breaks, and adds the result to the habit it belongs to.",
    "quick": [
        "Focus sessions with short and long breaks.",
        "Background sound and an end-of-session alert.",
        "Easy, hard and allow-list modes for different levels of distraction.",
    ],
    "hero_screen": "focus",
    "hero_alt": "HabitKit focus screen with a 25 minute timer, a start button and sound and send controls.",
    "section_screen": "home",
    "section_alt": "HabitKit home screen with the habit, todo and focus tabs at the bottom.",
    "section_caption": "The focus tab sits beside habits and todos.",
    "sections": [
        {
            "eyebrow": "The session",
            "h2": "Start, focus, break, repeat.",
            "paragraphs": [
                "A focus session has a name, a duration, a short break and a long break. The timer screen is deliberately plain: the remaining time, a start button, and the sound controls at the bottom.",
                "When the session ends, HabitKit records it, shows the completion and returns you to the list. A habit that uses focus sessions as its target counts them the same way a check-in counts.",
            ],
        },
        {
            "eyebrow": "The modes",
            "h2": "Three levels of staying put.",
            "paragraphs": [
                "Easy mode lets the session be stopped at any time. Hard mode does not allow the app to be left while the session runs. Allow-list mode uses Screen Time permission so only the apps you choose can be opened during the session.",
                "The modes are a choice, not a requirement. A session in easy mode is still a session, and the habit count does not care which mode was used.",
            ],
        },
        {
            "eyebrow": "The sound",
            "h2": "Quiet, or a little less quiet.",
            "paragraphs": [
                "Background sound can be off, or one of several fixed noises such as rain, ocean, fan or pink noise. The end of a session can be marked with an alert, a vibration or nothing at all.",
                "All of this is decided per focus, so a reading habit and a work habit can sound different without a global setting to argue with.",
            ],
            "bullets": [
                "Session, short break and long break durations.",
                "Easy, hard and allow-list focus modes.",
                "Background sound and an optional end alert.",
            ],
        },
    ],
    "faq": [
        {
            "q": "Can a habit use focus sessions as its target?",
            "a": "Yes. A habit can be measured by check-ins, by todos, or by focus sessions. When it uses focus, the completed sessions count toward the target.",
        },
        {
            "q": "What does allow-list mode need?",
            "a": "Allow-list mode uses the Screen Time permission to limit the apps that can be opened during a session. Without that permission, easy and hard modes remain available.",
        },
        {
            "q": "Can I use the timer without creating a habit?",
            "a": "Yes. The focus tab can run a session on its own. Linking it to a habit only decides where the result is counted.",
        },
    ],
    "faq_title": "About focus",
    "related": ["habit-tracker", "habit-statistics", "habit-widgets"],
    "nav_label": "Focus",
    "card_title": "Focus timer",
    "card_text": "Sessions, breaks, background sound and stricter modes.",
    "updated": "2026-12-29",
    "final": {
        "eyebrow": "Clear the desk",
        "title": "Twenty-five minutes is a start.",
        "text": "Download HabitKit and give the hardest habit a timer instead of a reminder.",
    },
}

PAGES["support"] = {
    "title": "HabitKit Support — Contact and Common Questions",
    "description": "Get help with HabitKit: restore Premium, understand iCloud sync, fix reminders and widgets, and find the habit data stored on your device.",
    "keywords": "HabitKit support, HabitKit help, restore purchase, iCloud sync, widget help",
    "eyebrow": "Support",
    "h1": "A real person reads the mail.",
    "lede": "If a habit, a reminder, a widget or a purchase is not behaving, write to the developer. Include the app version, the iOS version and what you were doing when the problem appeared.",
    "contact_eyebrow": "Contact",
    "contact_title": "Tell us what happened.",
    "contact_text": "Email is the support channel for HabitKit. A screenshot of the screen helps, and so does the habit or widget involved. Please do not send personal notes you keep inside your habit names.",
    "sections": [
        {
            "h2": "Purchases and restoring",
            "paragraphs": [
                "HabitKit Premium is purchased through the App Store. If you reinstall the app or move to a new device, use the restore option on the purchase screen with the same Apple account. Subscriptions are managed in your Apple account settings, and deleting the app does not cancel a subscription.",
            ],
        },
        {
            "h2": "Reminders, widgets and iCloud",
            "paragraphs": [
                "Reminders need notification permission and at least one reminder time on the habit. Widgets refresh on the system's schedule, so opening the app is the quickest way to bring them up to date. If records look missing, check that the same iCloud account is active on both devices, then reopen the app.",
            ],
        },
    ],
    "faq": [
        {
            "q": "How do I restore Premium?",
            "a": "Open the purchase screen in HabitKit and choose restore while signed in with the Apple account used for the purchase. If the purchase is not found, write to support with the purchase date.",
        },
        {
            "q": "How do I cancel a subscription?",
            "a": "Subscriptions are managed by Apple. Open your Apple account's subscription settings to cancel or change the plan. Deleting the app does not cancel a subscription.",
        },
        {
            "q": "Where is my habit data stored?",
            "a": "On your device and, when iCloud is available, in your own iCloud account. HabitKit does not require an account and does not collect information about you for advertising.",
        },
        {
            "q": "Why does a widget not update immediately?",
            "a": "iOS decides when widgets refresh. HabitKit asks for an update after a check-in, and opening the app always shows the current record.",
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
    "title": "HabitKit Privacy Policy",
    "description": "How HabitKit handles habit data: stored on your device and in iCloud, with no developer-side collection, no advertising and no account.",
    "keywords": "HabitKit privacy, habit data, iCloud, privacy policy",
    "eyebrow": "Privacy",
    "h1": "Your habits are yours.",
    "lede": "HabitKit is a habit tracker, not a data business. This page explains what the app stores, where it goes, and what this website does.",
    "updated": "2026-12-29",
    "website_notice": {
        "title": "About this website",
        "paragraphs": [
            "This website is a static site. It does not set advertising or analytics cookies, does not load third-party scripts, and does not ask you to create an account. The hosting provider may process ordinary technical logs, such as the requested page and the time of the request, to serve and protect the site.",
            "The only direct contact channel is email. If you write to support, your message is handled by the mail providers involved in sending and receiving it.",
        ],
    },
    "blocks": [
        {"type": "heading", "text": "What HabitKit stores"},
        {"type": "paragraph", "text": "HabitKit stores the habits you create, the days and times they repeat, their targets, tags, reminders and notes, together with the check-ins, todos, focus sessions, vitality entries, rewards and settings. The app's own privacy statement describes this data as stored on your device and in iCloud."},
        {"type": "paragraph", "text": "HabitKit does not collect information about you for advertising, profiling or sale, and the app does not require a HabitKit account."},
        {"type": "heading", "text": "iCloud sync"},
        {"type": "paragraph", "text": "When iCloud is available and enabled, records sync through your own iCloud account using Apple's CloudKit, so they can appear on your other devices. The developer does not operate a separate server for your habit data."},
        {"type": "paragraph", "text": "The network permission prompt in the app appears because of iCloud sync and in-app purchases."},
        {"type": "heading", "text": "Purchases"},
        {"type": "paragraph", "text": "HabitKit Premium, including subscriptions and the lifetime purchase, is processed by Apple through the App Store. The app uses a subscription management service to check whether a purchase is active; the developer does not receive your payment details."},
        {"type": "heading", "text": "Notifications, photos and Screen Time"},
        {"type": "paragraph", "text": "Habit reminders need notification permission from iOS. A reward can use an image you choose from your photo library. Allow-list focus mode uses the Screen Time permission to limit which apps can be opened during a session. Each permission is requested when the related feature is used."},
        {"type": "heading", "text": "Deleting data"},
        {"type": "paragraph", "text": "Habits, todos and focus sessions can be deleted in the app. Deleting the app removes its local data; copies in iCloud are governed by your iCloud settings, where you can also remove the app's data."},
        {"type": "heading", "text": "Contact"},
        {"type": "paragraph", "text": "Questions about privacy can be sent to knowtimefeeback@163.com."},
    ],
}
