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

# Daily Vlog series
UI.update({
    "nav_vlog": "Vlog",
    "vlog_read_more": "Read the story",
    "vlog_in_this": "In this story",
    "vlog_updated": "Updated",
    "vlog_note_title": "About this article",
    "vlog_note_text": "HabitKit is a habit, todo and focus app for iPhone and iPad. This article describes features in the app and is not medical or psychological advice.",
    "vlog_home_eyebrow": "Vlog",
    "vlog_home_title": "Notes on small habits",
    "vlog_home_text": "Guides to daily targets, widgets, streaks, reminders, focus sessions and the numbers behind them.",
    "vlog_home_all": "All Vlog stories"
})

PAGES.update({
    "vlog": {
        "title": "HabitKit Vlog — Habit Trackers, Widgets, Streaks and Focus",
        "description": "Practical guides to daily habit targets, Home Screen widgets, streaks and badges, completion rates, reminders and focus sessions.",
        "keywords": "HabitKit Vlog, habit tracker guide, habit widgets, streak and badges, iOS focus timer",
        "updated": "2027-01-01",
        "eyebrow": "Vlog",
        "h1": "Notes on habits,\nand the days behind them.",
        "lede": "How to set a target you can reach, read the month honestly, and keep going after a week that did not go to plan.",
        "list_eyebrow": "The series",
        "list_title": "Every story",
        "issue_label": "HABITKIT JOURNAL",
        "issue_number": "10",
        "issue_topic": "Habits",
        "issue_note": "Check-ins · Widgets · Focus",
        "related": [
            "habit-tracker",
            "habit-widgets",
            "habit-streaks"
        ],
        "final": {
            "eyebrow": "HabitKit · Vlog",
            "title": "A small habit is enough.",
            "text": "Download HabitKit, add the habit you keep postponing, and let the next days add up."
        }
    },
    "daily-habit-targets-and-check-ins": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "January 1, 2027",
        "reading_time": "6 min read",
        "eyebrow": "Vlog · Daily targets",
        "title": "Set Daily Habit Targets That Actually Fit Your Day | HabitKit",
        "description": "How HabitKit targets work for once-a-day and multi-check-in habits, and why the target is the honest basis for a streak.",
        "keywords": "habit tracker with target, multiple daily check-ins, daily habit goals iPhone, habit progress, HabitKit",
        "h1": "One tick, or several.\nThe target decides.",
        "lede": "Some habits happen once a day; others happen in repetitions. HabitKit lets each habit define what a completed day actually means.",
        "card_title": "A target that matches the habit",
        "card_text": "From one check-in to five, the row shows what is left until today counts.",
        "hero_screen": "home",
        "hero_alt": "HabitKit home list showing habits with daily targets and check-in progress.",
        "key_points": [
            "Every habit has a target, and the day's check-ins count toward it.",
            "A planned day counts only once the target is reached.",
            "Repeat schedules include every day, workdays, weekends or chosen weekdays.",
            "Targets, repeat days, tags, time of day and reminders stay editable."
        ],
        "sections": [
            {
                "eyebrow": "01 · The difference",
                "h2": "A tick is not always the same as a done day",
                "paragraphs": [
                    "Make the bed or take a tablet: once is enough. Drink five glasses of water, read three pages, do two sets of stretches: once is only the beginning. A tracker that treats every habit as a single box either undercounts the repeated ones or forces you to create five separate habits.",
                    "In the [habit tracker](page:habit-tracker), every habit carries a target. The row keeps today's progress visible until the count is reached, so one screen answers both 'what did I do' and 'what is still left'."
                ]
            },
            {
                "eyebrow": "02 · Honest counting",
                "h2": "The target is what the streak reads",
                "paragraphs": [
                    "This matters beyond the daily list. A planned day counts only after the target is reached, which means the current run in [streaks and badges](page:habit-streaks-and-badges-explained) reflects the rule you set, not a casual tap. The number on the Growth screen means what it says.",
                    "That is also why starting with a realistic target is better than starting with an impressive one. Two check-ins you actually complete every day teach more than six you abandon by Thursday."
                ]
            },
            {
                "eyebrow": "03 · The schedule",
                "h2": "Choose the days that belong to the habit",
                "paragraphs": [
                    "A habit can repeat every day, on workdays, at the weekend, or on specific weekdays you select. Today's list shows only what belongs to today, so a weekend habit does not sit unanswered on a Wednesday.",
                    "The editor also holds a habitual time of day, a start date, an optional end date, a duration and a level. None are required, but each makes the habit easier to recognise when you come back to it weeks later."
                ]
            },
            {
                "eyebrow": "04 · Small fields",
                "h2": "Tags and time of day are context, not homework",
                "paragraphs": [
                    "Tags group habits that belong together, and a habitual time of day helps you remember when the check-in usually happens. [Reminders](page:habit-reminders) can then be tied to the same rhythm, firing only on the days the habit repeats.",
                    "Use as much or as little of the editor as you need. The point is a row you understand at a glance, not a configuration project."
                ]
            },
            {
                "eyebrow": "05 · Adjusting",
                "h2": "Change the target as the habit settles",
                "paragraphs": [
                    "Every part of a habit stays editable after creation — target, repeat schedule, tags, time of day, reminders and dates. If a target turns out to be too high or too low, adjust it instead of deleting the habit and losing its history.",
                    "When life interrupts completely, [pausing the habit](page:pausing-a-habit-without-losing-history) freezes the streak while keeping the recorded days. And if you want a faster glance during the day, the [Home Screen widgets](page:home-screen-habit-widgets) keep the important row in sight."
                ]
            }
        ],
        "faq": [
            {
                "q": "Can a habit require several check-ins a day?",
                "a": "Yes. Each habit has a target, and the day's check-ins count toward it. A planned day is counted only once the target is reached."
            },
            {
                "q": "Can I choose which weekdays a habit repeats?",
                "a": "Yes. Habits can repeat every day, on workdays, at the weekend, or on weekdays you select individually."
            },
            {
                "q": "Can I edit a habit after creating it?",
                "a": "Yes. The target, repeat schedule, tags, time of day, reminders and dates all remain editable."
            },
            {
                "q": "What happens if I only reach part of my target?",
                "a": "The progress stays visible on the row, but the planned day is not counted as complete until the target is reached."
            }
        ],
        "related": [
            "habit-tracker",
            "habit-streaks-and-badges-explained",
            "pausing-a-habit-without-losing-history"
        ],
        "final": {
            "eyebrow": "HabitKit · Targets",
            "title": "Make today's target reachable.",
            "text": "Download HabitKit and give each habit a target that fits a real day."
        }
    },
    "home-screen-habit-widgets": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "January 1, 2027",
        "reading_time": "6 min read",
        "eyebrow": "Vlog · Widgets",
        "title": "Four HabitKit Widgets for the Home Screen, Explained | HabitKit",
        "description": "What the single-habit, todo, week-trend and overview widgets show, which sizes they offer, and how todo check boxes work.",
        "keywords": "habit widget iPhone, interactive todo widget, habit tracker Home Screen, week trend widget, HabitKit",
        "h1": "The right habit,\nin the right glance.",
        "lede": "HabitKit has four Home Screen widgets: one for a single habit, one for today's todos, one for the week's trend and one for the whole day.",
        "card_title": "Four widgets, four ways to look at today",
        "card_text": "One habit, today's todos with interactive check boxes, the week trend and a daily overview.",
        "hero_screen": "todo",
        "hero_alt": "HabitKit todo list with times, tags and check boxes alongside the day's habits.",
        "key_points": [
            "Four widgets: single habit, today's todos, week trend and overview.",
            "The todo widget offers small, medium and large layouts.",
            "Todo check boxes are interactive and complete the item through an App Intent.",
            "Habit check-ins are made in the app; widgets follow the system update schedule."
        ],
        "sections": [
            {
                "eyebrow": "01 · One habit",
                "h2": "Give the newest habit its own card",
                "paragraphs": [
                    "The single-habit widget uses small and medium layouts and follows whichever habit you choose. It keeps one particular habit in sight while the rest of the list stays in the app — useful for something new, or something that keeps slipping at the same time of day.",
                    "One card, one decision. That limitation is the point: a widget that shows everything soon becomes wallpaper you stop reading."
                ]
            },
            {
                "eyebrow": "02 · Today's todos",
                "h2": "Tick a todo without opening the app",
                "paragraphs": [
                    "The todo widget comes in small, medium and large layouts and lists today's todos with their times and tags. Its check boxes are interactive: tapping one runs an App Intent that completes the todo and writes to the same store as the app.",
                    "That is different from a static widget that only displays a list. You can finish a small task while you are thinking about it, and the [todo tab](page:habit-widgets) in HabitKit reflects the result immediately."
                ]
            },
            {
                "eyebrow": "03 · The week",
                "h2": "A trend asks a better question than a number",
                "paragraphs": [
                    "The week-trend widget, available in small and medium layouts, shows the last days as a small chart. Instead of asking 'did I do it today?', it asks 'is the week holding, or is it slipping?' — a question that is easier to act on before Friday.",
                    "For the numbers behind the chart, the [completion rate and monthly statistics](page:completion-rate-and-monthly-statistics) give the longer view. Habit check-ins themselves are made in the app, not from the widget."
                ]
            },
            {
                "eyebrow": "04 · The overview",
                "h2": "One medium card for the whole day",
                "paragraphs": [
                    "The overview widget uses a medium layout and summarises the day's habits and their progress. It is a good choice when you want to see what is still open without committing a slot to one specific habit.",
                    "Pair it with a single-habit widget if one [target](page:daily-habit-targets-and-check-ins) needs extra attention, and leave the remaining screen space alone."
                ]
            },
            {
                "eyebrow": "05 · Updates",
                "h2": "What to expect from widget refresh",
                "paragraphs": [
                    "Widgets update on the system's schedule and budget. HabitKit asks for an update after a check-in, and opening the app always brings the full record up to date, so a brief delay on the Home Screen is normal rather than a lost entry.",
                    "If you miss [reminders](page:habit-reminders) too, check iOS notification permission as well. Widgets and notifications are two separate system channels."
                ]
            }
        ],
        "faq": [
            {
                "q": "Which widget sizes are available?",
                "a": "The single-habit and week-trend widgets use small and medium layouts, the overview uses medium, and the todo widget offers small, medium and large."
            },
            {
                "q": "Can I check in from a widget?",
                "a": "The todo widget has interactive check boxes that complete the todo through an App Intent. Habit check-ins are made in the app."
            },
            {
                "q": "Why is a widget sometimes behind?",
                "a": "Widget updates follow the system's schedule and budget. Opening HabitKit refreshes the record, and the widget catches up on its next update."
            },
            {
                "q": "Which widget is best for starting out?",
                "a": "Most people start with a single-habit widget for the habit they most want to protect, plus the todo widget for quick interactive check-offs."
            }
        ],
        "related": [
            "habit-widgets",
            "todos-and-habits-in-one-app",
            "daily-habit-targets-and-check-ins"
        ],
        "final": {
            "eyebrow": "HabitKit · Widgets",
            "title": "Keep one habit in sight.",
            "text": "Download HabitKit and choose the Home Screen widgets that fit the way you check in."
        }
    },
    "habit-streaks-and-badges-explained": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "January 1, 2027",
        "reading_time": "7 min read",
        "eyebrow": "Vlog · Streaks",
        "title": "Habit Streaks and Badges: The Four Rules Behind the Number | HabitKit",
        "description": "How HabitKit counts a continuous run, which days are skipped, what breaks a streak, and how the 7/30/180/360-day badges work.",
        "keywords": "habit streak rules, habit badges, 30 day habit badge, continuous habit record, HabitKit",
        "h1": "Four clear rules,\nno hidden penalties.",
        "lede": "A streak is motivating only when you can check it against the calendar. HabitKit states its four rules in the app rather than in a help page.",
        "card_title": "A current run you can actually verify",
        "card_text": "Planned days, rest days, pauses and four tree badges, all following visible rules.",
        "hero_screen": "growth",
        "hero_alt": "HabitKit growth and streak screen with current runs, total days and badge tiers.",
        "key_points": [
            "A planned day counts only after the habit's target is reached.",
            "Days the habit does not repeat are skipped and do not break the run.",
            "A missed planned day restarts the current streak at zero; earned badges stay.",
            "Four badges: Sprout at 7 days, Sapling at 30, Canopy at 180, Tree Rings at 360."
        ],
        "sections": [
            {
                "eyebrow": "01 · The rules",
                "h2": "Four sentences explain the whole number",
                "paragraphs": [
                    "Streak systems often feel arbitrary because the rules are invisible until a run breaks. The [streaks screen](page:habit-streaks) puts its four rules in view: a planned day counts only after the [target](page:habit-tracker) is reached; non-repeat days are skipped; a missed planned day restarts the current streak; pausing freezes it and keeps earned badges.",
                    "Because the rules are simple, the number on the Growth screen can be checked against the calendar in the habit detail. There is no mystery multiplier and no hidden penalty for a day that was never planned."
                ]
            },
            {
                "eyebrow": "02 · Rest days",
                "h2": "A day off is not a missed day",
                "paragraphs": [
                    "If a habit repeats on weekdays, the weekend is skipped rather than counted as a failure. That distinction matters for anyone building a workday reading or stretch routine: the streak should follow the schedule you chose, not an imaginary seven-day rule.",
                    "The same logic sits underneath [completion rate and monthly statistics](page:completion-rate-and-monthly-statistics): planned days are the denominator, and days the habit does not repeat are left out."
                ]
            },
            {
                "eyebrow": "03 · The badges",
                "h2": "Seven, thirty, one hundred and eighty, three hundred and sixty",
                "paragraphs": [
                    "HabitKit names its four badge tiers after a tree: Sprout at seven days, Sapling at 30, Canopy at 180 and Tree Rings at 360. Each badge records the date it was earned, and the locked ones show how many days remain.",
                    "A badge is kept once earned. A missed planned day restarts the current streak, not the badge collection — a useful boundary, because one bad week should not erase six months of work."
                ]
            },
            {
                "eyebrow": "04 · The pause",
                "h2": "A break should not erase the record",
                "paragraphs": [
                    "Pausing freezes the streak and keeps the earned badges, and resuming continues from the frozen value with the recorded days still in history. Travel, illness and busy weeks are part of real life; [pausing instead of deleting](page:pausing-a-habit-without-losing-history) treats them honestly.",
                    "The Growth screen also keeps the total days since the habit began. A current streak is one number inside a longer story, not the whole story."
                ]
            },
            {
                "eyebrow": "05 · Using it well",
                "h2": "Let the streak inform you, not police you",
                "paragraphs": [
                    "The most useful way to read a streak is as feedback on the schedule you chose. If the same planned day keeps breaking the run, the schedule or the target may be unrealistic — both are editable.",
                    "Combine the streak with the [monthly statistics](page:completion-rate-and-monthly-statistics) and the habit's own calendar before drawing a conclusion. A long current run is encouraging; a clear pattern of rest days and restarts is useful information too."
                ]
            }
        ],
        "faq": [
            {
                "q": "What breaks a streak in HabitKit?",
                "a": "Missing a planned day — a day the habit repeats on when the target was not reached. Days the habit does not repeat are skipped."
            },
            {
                "q": "Do I lose badges if I miss a day?",
                "a": "No. A badge is kept once earned. A missed day restarts the current streak, not the badge collection."
            },
            {
                "q": "What are the four badge tiers?",
                "a": "Sprout at 7 days, Sapling at 30, Canopy at 180 and Tree Rings at 360."
            },
            {
                "q": "Does pausing a habit end the streak?",
                "a": "No. Pausing freezes the streak and keeps earned badges; resuming continues from the frozen value."
            }
        ],
        "related": [
            "habit-streaks",
            "pausing-a-habit-without-losing-history",
            "completion-rate-and-monthly-statistics"
        ],
        "final": {
            "eyebrow": "HabitKit · Streaks",
            "title": "Know exactly what the number means.",
            "text": "Download HabitKit and follow a streak built on rules you can see and check."
        }
    },
    "pausing-a-habit-without-losing-history": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "January 1, 2027",
        "reading_time": "6 min read",
        "eyebrow": "Vlog · Breaks",
        "title": "Pause a Habit Instead of Deleting It: Protect Your History | HabitKit",
        "description": "How pausing freezes a streak, keeps badges and recorded days, and why it is the honest answer to travel, illness or a busy week.",
        "keywords": "pause a habit, habit tracker break, don't lose habit streak, resume habit history, HabitKit",
        "h1": "A break is a pause,\nnot a reset.",
        "lede": "Travel, illness and chaotic weeks happen. HabitKit gives you a way to step away without pretending the days you already did never existed.",
        "card_title": "Freeze the run, keep the work",
        "card_text": "Pause preserves earned badges and recorded days; deleting is still there when a habit has truly run its course.",
        "hero_screen": "detail",
        "hero_alt": "HabitKit habit detail screen with a month calendar, history and cumulative numbers.",
        "key_points": [
            "Pausing freezes the streak and keeps earned badges.",
            "Recorded days remain in the habit's history.",
            "Resuming continues the streak from the frozen value.",
            "Deleting remains available for a habit that has run its course."
        ],
        "sections": [
            {
                "eyebrow": "01 · The dilemma",
                "h2": "Why a break often turns into a deletion",
                "paragraphs": [
                    "When a routine is interrupted by a trip or a busy fortnight, many people delete the habit out of frustration. The immediate feeling is relief; the longer cost is losing a calendar of days that were genuinely completed.",
                    "HabitKit separates the two actions. Pausing is for an interruption; deleting is for a habit that no longer belongs in your life. The [habit tracker](page:habit-tracker) keeps both options, with the history in view when you decide."
                ]
            },
            {
                "eyebrow": "02 · What pause protects",
                "h2": "Streak, badges and recorded days stay intact",
                "paragraphs": [
                    "Pausing freezes the current streak, so a two-week break does not count as missed planned days. Earned badges stay on the shelf, and the days already recorded stay in the habit's history.",
                    "When you resume, the [streak](page:habit-streaks-and-badges-explained) continues from the frozen value rather than starting at zero. That makes returning after a break feel like picking up a thread instead of opening an empty screen."
                ]
            },
            {
                "eyebrow": "03 · The longer view",
                "h2": "The total days since the start do not disappear",
                "paragraphs": [
                    "Even while a streak is frozen, the Growth screen keeps the total days since the habit began. A current run is only one way of reading the record; the cumulative total shows the work that is still there.",
                    "The habit detail screen brings the month calendar, the history and the cumulative numbers into one place, so the decision to pause or resume is made with the record in front of you rather than on impulse."
                ]
            },
            {
                "eyebrow": "04 · Choosing well",
                "h2": "When to pause, when to adjust, when to delete",
                "paragraphs": [
                    "Pause for a known interruption: travel, injury, an unusually heavy period at work. If the habit keeps breaking even in normal weeks, consider adjusting the [target or repeat days](page:daily-habit-targets-and-check-ins) instead — the problem may be the plan, not your consistency.",
                    "Delete only when the habit has genuinely served its purpose. In both cases, the [monthly statistics](page:habit-statistics) are useful context: they show how the habit behaved before the interruption."
                ]
            },
            {
                "eyebrow": "05 · Coming back",
                "h2": "Make the return easy to see",
                "paragraphs": [
                    "A [single-habit widget](page:home-screen-habit-widgets) for the habit you paused makes the return visible without hunting through the full list. If you relied on [reminders](page:habit-reminders-that-follow-your-schedule), check that they still suit your schedule after the break.",
                    "Consistency over a year is rarely a straight line. Pause exists so that one interruption does not rewrite the whole history."
                ]
            }
        ],
        "faq": [
            {
                "q": "What happens to my streak when I pause a habit?",
                "a": "Pausing freezes the streak. Resuming continues from the frozen value rather than restarting at zero."
            },
            {
                "q": "Do I keep my badges and recorded days?",
                "a": "Yes. Earned badges are kept and previously recorded days remain in the habit's history."
            },
            {
                "q": "Can I still delete a habit?",
                "a": "Yes. Deleting remains available for a habit that has run its course; pausing is for temporary interruptions."
            },
            {
                "q": "Where can I see the history while a habit is paused?",
                "a": "The habit detail screen keeps the month calendar, history and cumulative numbers together, and Growth keeps total days since the start."
            }
        ],
        "related": [
            "habit-tracker",
            "habit-streaks-and-badges-explained",
            "completion-rate-and-monthly-statistics"
        ],
        "final": {
            "eyebrow": "HabitKit · Breaks",
            "title": "Keep the days you already earned.",
            "text": "Download HabitKit and pause a habit instead of losing its history."
        }
    },
    "completion-rate-and-monthly-statistics": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "January 1, 2027",
        "reading_time": "7 min read",
        "eyebrow": "Vlog · Statistics",
        "title": "Read Your Habit Completion Rate and Monthly Stats Honestly | HabitKit",
        "description": "What counts as a done day or a missed day, how completion rate is calculated, and how to use the month selector and history bar.",
        "keywords": "habit completion rate, monthly habit statistics, habit calendar, done days missed days, HabitKit",
        "h1": "The percentage is a start,\nnot the whole story.",
        "lede": "HabitKit's statistics show done days, missed days, completion rate and vitality — for the month as a whole and for every habit on its own.",
        "card_title": "One month, then one line per habit",
        "card_text": "Completion rate, done and missed days, a month selector and a calendar behind every number.",
        "hero_screen": "stats",
        "hero_alt": "HabitKit statistics screen with done days, missed days, vitality and completion rate for the month.",
        "key_points": [
            "Cumulative done days, missed days, vitality and completion rate appear together.",
            "The same four numbers are available for every habit on its own.",
            "A failed day is a planned day whose target was not reached; non-repeat days are skipped.",
            "A month selector and a history bar put the numbers in a longer context."
        ],
        "sections": [
            {
                "eyebrow": "01 · The four numbers",
                "h2": "One total, then one line per habit",
                "paragraphs": [
                    "A single percentage for all your habits tends to hide the interesting part. HabitKit's [statistics screen](page:habit-statistics) shows cumulative done days, missed days, vitality and completion rate for the month, then repeats the same four numbers for each habit individually.",
                    "That structure makes comparison fair. A month with five habits is not automatically better or worse than a month with two; you can see which habits are carrying the total and which ones need attention."
                ]
            },
            {
                "eyebrow": "02 · The definition",
                "h2": "What counts as a failed day",
                "paragraphs": [
                    "A failed day is a day the habit was planned and the [target](page:habit-tracker) was not reached. Days the habit does not repeat are skipped rather than counted as failures, so a weekday habit is not penalised for the weekend.",
                    "The completion rate compares planned days that were completed with the planned days in the month, taking the habit's start date into account. A habit created on the twentieth is not judged against the first nineteen days."
                ]
            },
            {
                "eyebrow": "03 · The calendar",
                "h2": "See the days behind the percentage",
                "paragraphs": [
                    "A percentage cannot tell you whether misses were clustered in one difficult week or spread evenly across the month. The month calendar in each habit's detail screen puts the days back on the grid, and the statistics screen has a month selector for stepping through earlier periods.",
                    "That is often enough to replace a vague judgement ('I'm bad at habits') with a specific observation ('travel week, plus a target that was too high')."
                ]
            },
            {
                "eyebrow": "04 · The history bar",
                "h2": "Read a run, not just a month",
                "paragraphs": [
                    "A single month can be misleading for a habit that is still new or was recently [paused](page:pausing-a-habit-without-losing-history). The history bar shows the habit's longer run, while the [streaks and badges](page:habit-streaks-and-badges-explained) describe the current continuous count.",
                    "Together they separate three different things: what happened this month, how long the habit has existed, and whether the current run is intact."
                ]
            },
            {
                "eyebrow": "05 · The next step",
                "h2": "Turn a number into one small adjustment",
                "paragraphs": [
                    "Use the monthly view to find one change rather than a complete overhaul: move a [reminder](page:habit-reminders-that-follow-your-schedule), lower a target for a busy season, or reduce the number of repeat days.",
                    "Because every change stays editable, the next month's statistics become a quick check on whether that adjustment worked."
                ]
            }
        ],
        "faq": [
            {
                "q": "What counts as a failed day?",
                "a": "A day the habit was planned and the target was not reached. Days the habit does not repeat are skipped."
            },
            {
                "q": "How is the completion rate calculated?",
                "a": "It compares completed planned days with planned days in the month, taking the habit's start date into account."
            },
            {
                "q": "Can I see statistics for a different month?",
                "a": "Yes. The statistics screen has a month selector, and each habit keeps its own month calendar in the detail screen."
            },
            {
                "q": "Are statistics shown per habit or only in total?",
                "a": "Both — the month view gives cumulative numbers, then the same four numbers for each habit on its own."
            }
        ],
        "related": [
            "habit-statistics",
            "daily-habit-targets-and-check-ins",
            "habit-streaks-and-badges-explained"
        ],
        "final": {
            "eyebrow": "HabitKit · Statistics",
            "title": "See what the month really looked like.",
            "text": "Download HabitKit and read the days behind every completion rate."
        }
    },
    "habit-reminders-that-follow-your-schedule": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "January 1, 2027",
        "reading_time": "6 min read",
        "eyebrow": "Vlog · Reminders",
        "title": "Set Habit Reminders That Follow Your Real Schedule | HabitKit",
        "description": "How multiple reminder times per habit work, why they follow repeat days, and what to check when notifications do not arrive.",
        "keywords": "habit reminder iPhone, multiple habit reminders, iOS habit notification, scheduled habit nudges, HabitKit",
        "h1": "A nudge at the right time,\nnever on a day off.",
        "lede": "A reminder that fires on a rest day teaches you to ignore reminders. HabitKit ties notifications to the habit's own repeat schedule.",
        "card_title": "Several times a day, only on the days that count",
        "card_text": "More than one reminder per habit, following the repeat days you chose.",
        "hero_screen": "sentence",
        "hero_alt": "HabitKit daily view with a habit reminder and the day's sentence alongside the habit list.",
        "key_points": [
            "A single habit can hold several reminder times.",
            "Reminders are tied to the habit's repeat days.",
            "Notifications can be switched off without deleting the habit.",
            "iOS notification permission is required; the editor prompts when it is missing."
        ],
        "sections": [
            {
                "eyebrow": "01 · More than one moment",
                "h2": "Some habits need a morning and an evening nudge",
                "paragraphs": [
                    "A single notification at nine in the morning is easy to miss on a day that runs differently. HabitKit lets one habit hold several reminder times, all visible together in the habit editor and in the habit detail screen.",
                    "That fits habits that naturally happen in more than one window — a midday check-in and an evening wind-down, or a reminder before and after a meal — without creating duplicate habits for the same goal."
                ]
            },
            {
                "eyebrow": "02 · The schedule",
                "h2": "No reminders on days the habit rests",
                "paragraphs": [
                    "Reminders follow the habit's repeat days. If a habit runs on weekdays, the weekend stays quiet; if it runs on chosen weekdays, notifications appear only on those days. That keeps the notification relationship trustworthy.",
                    "The same repeat days govern what counts as a [planned day](page:daily-habit-targets-and-check-ins) in the [streak rules](page:habit-streaks-and-badges-explained), so the reminders and the statistics agree about when the habit is active."
                ]
            },
            {
                "eyebrow": "03 · The permission",
                "h2": "Your choice, and an honest fallback",
                "paragraphs": [
                    "Notifications require permission in iOS Settings. When permission is not granted, the habit editor shows a prompt rather than silently failing, so you know why a reminder has not appeared.",
                    "You can also turn notifications off for a habit without deleting the habit or its history. The record and the [monthly statistics](page:habit-statistics) keep working whether reminders are on or off."
                ]
            },
            {
                "eyebrow": "04 · Troubleshooting",
                "h2": "Why a reminder did not arrive",
                "paragraphs": [
                    "Two checks solve most cases: confirm notifications are allowed for HabitKit in iOS Settings, and confirm the habit actually has at least one reminder time set. If the habit does not repeat today, no reminder is expected.",
                    "iOS also controls delivery timing. If a reminder seems late, it is worth checking system notification settings rather than deleting and recreating the habit."
                ]
            },
            {
                "eyebrow": "05 · Alternatives",
                "h2": "Pair reminders with a quiet visual cue",
                "paragraphs": [
                    "Notifications are one channel, not the only one. A [single-habit widget](page:habit-widgets) keeps the habit visible when you unlock the phone, without interrupting whatever you are doing.",
                    "For habits tied to a block of work, a [focus session](page:focus-timer-sessions-and-breaks) can provide the structure instead. Use the lightest nudge that works; the goal is to notice the habit, not to live inside alerts."
                ]
            }
        ],
        "faq": [
            {
                "q": "Can a habit have more than one reminder?",
                "a": "Yes. A habit can hold several reminder times, shown together in the habit editor and detail screen."
            },
            {
                "q": "Do reminders follow my repeat days?",
                "a": "Yes. Reminders are tied to the habit's schedule and only fire on the days the habit repeats."
            },
            {
                "q": "Why am I not receiving reminders?",
                "a": "Check that notifications are allowed for HabitKit in iOS Settings and that the habit has at least one reminder time. The editor shows a prompt when permission is missing."
            },
            {
                "q": "Can I turn off notifications without deleting the habit?",
                "a": "Yes. Notifications can be turned off while the habit and its recorded history remain."
            }
        ],
        "related": [
            "habit-reminders",
            "habit-tracker",
            "home-screen-habit-widgets"
        ],
        "final": {
            "eyebrow": "HabitKit · Reminders",
            "title": "Remind yourself only when it counts.",
            "text": "Download HabitKit and set reminders that follow the days your habits actually live on."
        }
    },
    "focus-timer-sessions-and-breaks": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "January 1, 2027",
        "reading_time": "7 min read",
        "eyebrow": "Vlog · Focus",
        "title": "Use the HabitKit Focus Timer for Sessions and Breaks | HabitKit",
        "description": "How focus sessions, short and long breaks, background sound and the easy, hard and allow-list modes work — and how sessions count toward habits.",
        "keywords": "focus timer iPhone, habit focus sessions, pomodoro timer app, Screen Time allow list, HabitKit",
        "h1": "A timer for the harder half\nof a habit.",
        "lede": "Knowing what to do is often the easy part. HabitKit's focus timer is for the stretch where you need to stay with the work.",
        "card_title": "Sessions, breaks and three ways to stay put",
        "card_text": "Short and long breaks, background sound and easy, hard or allow-list modes.",
        "hero_screen": "focus",
        "hero_alt": "HabitKit focus timer screen with remaining time, start button and sound controls.",
        "key_points": [
            "A focus session has a name, a duration, a short break and a long break.",
            "Background sound and an end-of-session alert, vibration or silence are configurable.",
            "Easy, hard and allow-list modes offer three levels of distraction control.",
            "A habit can use completed focus sessions as its target."
        ],
        "sections": [
            {
                "eyebrow": "01 · The session",
                "h2": "Start, focus, break, repeat",
                "paragraphs": [
                    "A focus session in HabitKit has a name, a duration, a short break and a long break. The timer screen is deliberately plain: the remaining time, a start button and the sound controls at the bottom, with nothing competing for attention.",
                    "When a session ends, HabitKit records it, shows the completion and returns you to the list. A session can run on its own from the focus tab, or it can belong to a habit."
                ]
            },
            {
                "eyebrow": "02 · Counting it",
                "h2": "Let finished sessions count toward a habit",
                "paragraphs": [
                    "A habit can be measured by check-ins, by todos, or by focus sessions. When it uses focus, each completed session counts toward the [target](page:habit-tracker) just as a check-in does, so the [streak](page:habit-streaks-and-badges-explained) and the [monthly statistics](page:completion-rate-and-monthly-statistics) reflect the actual work.",
                    "That is a better fit for habits like writing, studying or deep work, where the meaningful unit is a stretch of attention rather than a single tap."
                ]
            },
            {
                "eyebrow": "03 · The modes",
                "h2": "Three levels of staying put",
                "paragraphs": [
                    "Easy mode lets the session be stopped at any time. Hard mode does not allow leaving the app while the session runs. Allow-list mode uses Screen Time permission so only the apps you choose can be opened during the session.",
                    "The modes are options rather than moral rules. A session completed in easy mode is still a session, and the habit count does not care which mode you used — pick the level that matches the day."
                ]
            },
            {
                "eyebrow": "04 · The sound",
                "h2": "Quiet, or a little less quiet",
                "paragraphs": [
                    "Background sound can be off, or one of several fixed noises such as rain, ocean, fan or pink noise. At the end of a session, HabitKit can mark the moment with an alert, a vibration or nothing at all.",
                    "All of this is decided per focus, so a reading habit and a work habit can sound different without a global setting to argue over. If you also use [reminders](page:habit-reminders-that-follow-your-schedule), they stay separate from the timer's end alert."
                ]
            },
            {
                "eyebrow": "05 · Building a routine",
                "h2": "Small sessions beat an ideal plan",
                "paragraphs": [
                    "The most useful setup is usually one named focus you can start without thinking, linked to the habit you most often postpone. Pair it with a [Home Screen widget](page:habit-widgets) for the habit itself, and the path from 'I should start' to 'I have started' becomes very short.",
                    "Focus sessions are a tool for doing the work, not a test of discipline. A finished short session counts; an unstarted perfect plan does not."
                ]
            }
        ],
        "faq": [
            {
                "q": "Can a habit use focus sessions as its target?",
                "a": "Yes. A habit can be measured by check-ins, todos or focus sessions; completed sessions count toward the target."
            },
            {
                "q": "What does allow-list mode need?",
                "a": "Allow-list mode uses Screen Time permission to limit the apps that can be opened during a session. Without it, easy and hard modes remain available."
            },
            {
                "q": "Can I use the timer without creating a habit?",
                "a": "Yes. The focus tab can run a session on its own; linking it to a habit only decides where the result is counted."
            },
            {
                "q": "What sound options are included?",
                "a": "Background sound can be off or one of several fixed noises such as rain, ocean, fan or pink noise, with an alert, vibration or silence at the end."
            }
        ],
        "related": [
            "focus-timer",
            "habit-tracker",
            "vitality-points-and-rewards"
        ],
        "final": {
            "eyebrow": "HabitKit · Focus",
            "title": "Start the session that counts.",
            "text": "Download HabitKit and let focus sessions tick the habits that need real time."
        }
    },
    "todos-and-habits-in-one-app": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "January 1, 2027",
        "reading_time": "6 min read",
        "eyebrow": "Vlog · Todos",
        "title": "Habits vs Todos: Keeping Both Without Clutter | HabitKit",
        "description": "What belongs in a repeating habit and what belongs in a one-off todo, how the todo widget ticks items directly, and how both feed vitality.",
        "keywords": "habit and todo app, daily checklist iPhone, interactive todo widget, habits vs todos, HabitKit",
        "h1": "What repeats, and\nwhat just needs doing.",
        "lede": "A checklist mixing 'drink water' with 'book the dentist' becomes noise. HabitKit keeps habits and todos separate while letting them share one day.",
        "card_title": "Two lists, one calm day",
        "card_text": "Repeating habits on one side, dated todos on the other, with check-offs from the Home Screen.",
        "hero_screen": "todo",
        "hero_alt": "HabitKit todo screen with today's tasks, their times and tags, plus check boxes.",
        "key_points": [
            "Habits are for repeating routines with targets and repeat days.",
            "Todos are for individual tasks with times and tags.",
            "The todo widget can complete an item without opening the app.",
            "Habit check-ins and completed todos both add to Vitality."
        ],
        "sections": [
            {
                "eyebrow": "01 · The distinction",
                "h2": "A habit is a rhythm; a todo is a task",
                "paragraphs": [
                    "Habits repeat on a schedule and are measured against a [daily target](page:habit-tracker) and a [streak](page:habit-streaks-and-badges-explained). Todos are one-off items: a phone call, an appointment, a form to send. Mixing them into one undifferentiated checklist makes the repeating routines invisible.",
                    "HabitKit gives each its own place. The habit list shows what belongs to today according to the repeat schedule; the todo tab shows individual tasks with their times and tags."
                ]
            },
            {
                "eyebrow": "02 · The widget",
                "h2": "Tick a todo from the Home Screen",
                "paragraphs": [
                    "The [todo widget](page:habit-widgets) offers small, medium and large layouts and lists today's todos with their times and tags. Its check boxes are interactive through an App Intent, so a task can be completed without launching the app and written straight to the same store.",
                    "That is the practical difference between a display widget and an interactive one: if the task is right there when you unlock the phone, you can finish the bookkeeping at the same moment."
                ]
            },
            {
                "eyebrow": "03 · The overlap",
                "h2": "When one task becomes a habit",
                "paragraphs": [
                    "Some things start as todos and turn into routines. A one-off 'walk after lunch' that you keep writing on the list is a candidate for a habit with a repeat schedule and a target.",
                    "The reverse is rarer but valid: a habit that has run its course can be finished rather than paused. Because [statistics](page:completion-rate-and-monthly-statistics) are kept per habit, moving an item between the two lists does not rewrite the history of the work already done."
                ]
            },
            {
                "eyebrow": "04 · Scoring",
                "h2": "Both contribute to Vitality",
                "paragraphs": [
                    "Habit check-ins and completed todos both add points to [Vitality, rewards and repairs](page:vitality-points-and-rewards). That keeps one-off tasks from feeling like second-class work while still preserving the separate views for rhythm and tasks.",
                    "The Vitality screen keeps a dated ledger of those points, so you can see where they came from rather than staring at an unexplained total."
                ]
            },
            {
                "eyebrow": "05 · A quiet setup",
                "h2": "One screen for rhythm, one for tasks",
                "paragraphs": [
                    "A workable setup is the [overview or week-trend widget](page:habit-widgets) for habits plus the todo widget for today's tasks. If one habit needs extra attention, swap the overview for a single-habit card.",
                    "Separating repeating routines from one-off tasks is a small structural choice, but it is often what makes a daily checklist readable after the first enthusiastic week."
                ]
            }
        ],
        "faq": [
            {
                "q": "What is the difference between a habit and a todo in HabitKit?",
                "a": "A habit repeats on a schedule and is measured by a target and streak; a todo is a single task with its own time and tags."
            },
            {
                "q": "Can I tick a todo from the widget?",
                "a": "Yes. The todo widget has interactive check boxes that complete the item through an App Intent without opening the app."
            },
            {
                "q": "Do todos count toward Vitality?",
                "a": "Yes. Both habit check-ins and completed todos add points to Vitality."
            },
            {
                "q": "Are habit check-ins available from a widget?",
                "a": "Habit check-ins are made in the app; the todo widget's interactive check boxes are for todos."
            }
        ],
        "related": [
            "habit-widgets",
            "vitality-points-and-rewards",
            "daily-habit-targets-and-check-ins"
        ],
        "final": {
            "eyebrow": "HabitKit · Todos",
            "title": "Separate the rhythm from the errands.",
            "text": "Download HabitKit and give repeating habits and one-off todos each a clear place."
        }
    },
    "vitality-points-and-rewards": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "January 1, 2027",
        "reading_time": "6 min read",
        "eyebrow": "Vlog · Motivation",
        "title": "Vitality Points, Rewards and Repairs in HabitKit | HabitKit",
        "description": "How habit check-ins and todos add Vitality points, how rewards and repairs spend them, and why the dated ledger matters.",
        "keywords": "habit rewards app, motivation points habit tracker, Vitality points, habit repair, HabitKit",
        "h1": "Points that show\nwhere they came from.",
        "lede": "Vitality is HabitKit's point total. Check-ins and finished todos add to it; rewards and repairs spend it, with a dated ledger behind every change.",
        "card_title": "Earn from check-ins, spend on purpose",
        "card_text": "Vitality keeps a dated ledger of points from habits and todos, rewards and repairs.",
        "hero_screen": "vitality",
        "hero_alt": "HabitKit Vitality screen showing the point total and a dated ledger of gains and spending.",
        "key_points": [
            "Habit check-ins and completed todos add Vitality points.",
            "Rewards and repairs spend points rather than being free.",
            "The Vitality screen keeps a dated ledger of the total.",
            "HabitKit can be used without Premium; Premium removes the limit on habits and rewards."
        ],
        "sections": [
            {
                "eyebrow": "01 · The idea",
                "h2": "A small reward system with visible arithmetic",
                "paragraphs": [
                    "External rewards work best when the rules are transparent. Vitality is HabitKit's point total: [habit check-ins](page:habit-tracker) and completed [todos](page:todos-and-habits-in-one-app) add points, and rewards or repairs spend them.",
                    "Nothing is hidden in a black box. The Vitality screen keeps a dated ledger of the total, so you can see which days built the points and which ones used them."
                ]
            },
            {
                "eyebrow": "02 · Earning",
                "h2": "Both habits and todos feed the total",
                "paragraphs": [
                    "Because completed todos add points too, a day of practical tasks is not treated as less valuable than a day of repeating routines. That is a deliberate balance between the two sides of the app.",
                    "Points follow the record: if an entry is changed, the underlying habit and todo history remains the source of truth. For a view of how consistently the days were completed, read the [monthly statistics](page:habit-statistics) alongside the ledger."
                ]
            },
            {
                "eyebrow": "03 · Spending",
                "h2": "Rewards and repairs have a cost",
                "paragraphs": [
                    "Rewards spend points on something you choose to enjoy; repairs spend points when you want to account for a missed planned day without pretending it happened. Both are optional — the app never forces you to spend or to repair.",
                    "This is why the dated ledger is useful. Seeing points earned over weeks and then spent gives the total a story, rather than turning Vitality into another number that only goes up or down."
                ]
            },
            {
                "eyebrow": "04 · Relationship to streaks",
                "h2": "Vitality and streaks measure different things",
                "paragraphs": [
                    "A [streak](page:habit-streaks-and-badges-explained) measures a current continuous run under four fixed rules; Vitality measures accumulated points from check-ins and todos minus rewards and repairs. A repair may spend points without changing the streak rules, and a [paused habit](page:pausing-a-habit-without-losing-history) keeps its badges.",
                    "Reading both avoids confusion: one is a continuous run, the other is a point ledger. Neither replaces the calendar of actual days."
                ]
            },
            {
                "eyebrow": "05 · Limits",
                "h2": "Start without a subscription",
                "paragraphs": [
                    "HabitKit can be used without a subscription. Premium removes the limit on the number of habits and rewards; monthly, annual and lifetime plans and their current prices are shown in the app and on the App Store.",
                    "You do not need a large collection of rewards to make Vitality useful. A few meaningful ones, paired with the [focus timer](page:focus-timer-sessions-and-breaks) for the work itself, are enough to see how the ledger behaves over a month."
                ]
            }
        ],
        "faq": [
            {
                "q": "What is Vitality in HabitKit?",
                "a": "Vitality is the app's point total. Habit check-ins and completed todos add points, and rewards or repairs spend them."
            },
            {
                "q": "Where can I see how my points changed?",
                "a": "The Vitality screen keeps a dated ledger of the total, showing where points were earned and spent."
            },
            {
                "q": "Does spending points on a repair change my streak rules?",
                "a": "No. Streaks follow their own four rules; Vitality is a separate point ledger."
            },
            {
                "q": "Do I need Premium to use Vitality?",
                "a": "HabitKit can be used without a subscription. Premium removes the limit on the number of habits and rewards."
            }
        ],
        "related": [
            "habit-statistics",
            "todos-and-habits-in-one-app",
            "habit-streaks-and-badges-explained"
        ],
        "final": {
            "eyebrow": "HabitKit · Vitality",
            "title": "Give the points a story.",
            "text": "Download HabitKit and let every earned and spent point stay visible in a dated ledger."
        }
    },
    "habit-data-privacy-and-icloud-sync": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "January 1, 2027",
        "reading_time": "6 min read",
        "eyebrow": "Vlog · Privacy",
        "title": "Habit Data Privacy and iCloud Sync | HabitKit",
        "description": "No account, no advertising collection, records stored on device first and synced through your own iCloud when enabled.",
        "keywords": "private habit tracker, offline habit app, iCloud habit sync, no account habit tracker, HabitKit",
        "h1": "Your days are\nyour own record.",
        "lede": "A habit log is a quiet diary of ordinary days. HabitKit keeps those records on your device first and syncs through your own iCloud when you enable it.",
        "card_title": "No account, local first, your own iCloud",
        "card_text": "Records stay on the device and sync between your devices through iCloud when available.",
        "hero_screen": "home",
        "hero_alt": "HabitKit home screen with daily habits, check-in targets and progress.",
        "key_points": [
            "HabitKit does not require an account.",
            "Records are stored on the device first.",
            "iCloud syncs the same records between your devices when available and enabled.",
            "No advertising collection; the full terms are in the privacy policy."
        ],
        "sections": [
            {
                "eyebrow": "01 · The record",
                "h2": "A habit calendar is more personal than it looks",
                "paragraphs": [
                    "A list of check-in dates reveals sleep schedules, exercise, study, breaks and the weeks everything fell apart. That is ordinary human data, and it deserves the same restraint as a private notebook.",
                    "HabitKit does not require an account and does not collect information about you for advertising. You can open the app and create the [first habit](page:daily-habit-targets-and-check-ins) without signing up for anything."
                ]
            },
            {
                "eyebrow": "02 · On device",
                "h2": "The device is the home of the data",
                "paragraphs": [
                    "Records are stored on the device first. Without iCloud, the app still works as a complete [habit tracker](page:habit-tracker) with todos, [statistics](page:habit-statistics), streaks and a [focus timer](page:focus-timer-sessions-and-breaks).",
                    "Home Screen [widgets](page:home-screen-habit-widgets) read the same local records, so there is no separate cloud copy needed to see today's progress."
                ]
            },
            {
                "eyebrow": "03 · Your iCloud",
                "h2": "Sync between your own devices",
                "paragraphs": [
                    "When iCloud is available and enabled, it is used to sync the same records between devices. There is no HabitKit account in the middle and no developer-side profile to maintain.",
                    "If you are moving to a new iPhone, enabling iCloud with the same Apple account lets the [history, badges and vitality ledger](page:vitality-points-and-rewards) continue rather than starting from an empty screen."
                ]
            },
            {
                "eyebrow": "04 · Permissions",
                "h2": "Only what the features you choose need",
                "paragraphs": [
                    "Notifications require iOS permission and can be turned off without deleting a habit; allow-list focus mode uses Screen Time permission and only when you choose that mode.",
                    "Each permission is tied to a specific feature rather than to using the app at all. The [reminders guide](page:habit-reminders-that-follow-your-schedule) explains the notification check in detail."
                ]
            },
            {
                "eyebrow": "05 · Full terms",
                "h2": "Read the policy for the exact boundaries",
                "paragraphs": [
                    "This article is a plain-language summary; the [privacy policy](page:privacy) is the authoritative description of how HabitKit handles data. When comparing habit apps, the same three questions apply: is an account required, where are the records stored, and are they used for anything beyond your own devices?",
                    "HabitKit's answers are deliberately simple: no account, device first with your own iCloud for sync, and no advertising collection."
                ]
            }
        ],
        "faq": [
            {
                "q": "Does HabitKit work without iCloud?",
                "a": "Yes. Records are stored on the device first. iCloud is used to sync the same records between your devices when it is available and enabled."
            },
            {
                "q": "Do I need an account?",
                "a": "No. HabitKit does not require an account and does not collect information about you for advertising."
            },
            {
                "q": "How do I move my habits to a new iPhone?",
                "a": "With iCloud sync enabled and the same Apple account on both devices, the same records can sync between them."
            },
            {
                "q": "Which system permissions does HabitKit use?",
                "a": "Notifications for reminders and Screen Time for allow-list focus mode, both opt-in and managed in iOS Settings."
            }
        ],
        "related": [
            "privacy",
            "habit-tracker",
            "daily-habit-targets-and-check-ins"
        ],
        "final": {
            "eyebrow": "HabitKit · Privacy",
            "title": "Keep your days to yourself.",
            "text": "Download HabitKit and track habits on your device, with iCloud sync when you want it."
        }
    }
})
