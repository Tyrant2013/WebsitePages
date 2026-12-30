# -*- coding: utf-8 -*-
"""English copy for the TaSe site.

Facts come from the TaSe project: the home, entry, trend and widget views, the
Premium and Privacy localisations, and the current App Store listing. No prices,
ratings, review counts or free-trial claims are asserted.
"""

UI = {
    "skip": "Skip to content",
    "brand_home": "TaSe home",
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
    "final_eyebrow": "Start with today",
    "final_title": "One entry at a time.",
    "final_text": "Download TaSe and keep today's spending in one calm, readable place.",
    "footer_tagline": "A pocket ledger for the everyday: income, expenses, budgets and the month behind them.",
    "footer_explore": "Explore",
    "footer_legal": "Help",
    "rights": "© 2026 TaSe. All rights reserved.",
    "breadcrumb": "Breadcrumb",
    "updated_label": "Updated",
}

PAGES = {}

PAGES["home"] = {
    "title": "TaSe — A pocket ledger for everyday spending",
    "description": "Record income and expenses in seconds, follow a monthly budget, and see where the month went with clear charts, a calendar and widgets.",
    "keywords": "TaSe, expense tracker, bookkeeping app, budget tracker, spending statistics, iOS",
    "eyebrow": "Pocket bookkeeping",
    "h1": "The everyday ledger.\n*Clear from the first entry.*",
    "lede": "TaSe keeps daily spending, monthly budgets and the shape of the month in one place. Tap the pen, add an amount, and let the list, the budget bar and the charts stay in step.",
    "hero_points": [
        "Income and expenses in one list",
        "Monthly and daily budgets",
        "Charts, calendar and widgets",
        "Stored on your device and in iCloud",
    ],
    "hero_secondary": "See what TaSe does",
    "hero_screen": "home",
    "hero_alt": "TaSe home screen with monthly income and expenses, a budget bar and today's entries.",
    "hero_badge": "Ledger in your pocket",
    "hero_icon": "wallet",
    "strip": ["Daily entries", "Budgets", "Trends", "Widgets", "iCloud sync", "CSV export"],
    "features_intro": {
        "eyebrow": "Inside TaSe",
        "title": "Five ways to keep the month honest.",
        "text": "Each part of TaSe answers a different question: what did I spend, what is left, where did it go, and how do I see it without opening the app.",
    },
    "features": [
        {
            "icon": "plus",
            "kicker": "01 · Everyday entries",
            "title": "A ledger you will actually keep",
            "text": "A keypad, a category grid and a date are enough for most entries. Add a note, a photo or a wallet when you want more.",
            "link": "expense-tracker",
            "link_label": "Explore the expense tracker",
        },
        {
            "icon": "wallet",
            "kicker": "02 · Budgets",
            "title": "A budget that answers today",
            "text": "Set the month, then see what is left, what today still allows, and whether the month is pacing ahead or behind.",
            "link": "budget-tracker",
            "link_label": "Explore the budget tracker",
        },
        {
            "icon": "chart",
            "kicker": "03 · Statistics",
            "title": "The month, in more than one view",
            "text": "Seven days, this week, the month, the year, categories and a calendar of daily totals, all from the same records.",
            "link": "spending-statistics",
            "link_label": "Explore spending statistics",
        },
        {
            "icon": "widget",
            "kicker": "04 · Widgets",
            "title": "A glance, not a session",
            "text": "Fast Bill, Day Balance and the Bottle view keep the day visible on the Home Screen, with a quick way back into the ledger.",
            "link": "bookkeeping-widget",
            "link_label": "Explore the widgets",
        },
        {
            "icon": "calendar",
            "kicker": "05 · Recurring records",
            "title": "The bills that come back",
            "text": "Schedule subscriptions and installments weekly, monthly or yearly, and let TaSe keep the next date in view.",
            "link": "periodic-bookkeeping",
            "link_label": "Explore periodic bookkeeping",
        },
    ],
    "gallery": {
        "eyebrow": "A look inside",
        "title": "The same day, read a few ways.",
        "text": "Real TaSe screens: the monthly list, the budget bar, a calendar of daily totals, a visual balance and the charts behind them.",
        "items": [
            {"screen": "home", "kicker": "Home", "title": "The month at the top, today below.", "alt": "TaSe home screen showing income, expenses, a budget bar and entries grouped by date."},
            {"screen": "calendar", "kicker": "Calendar", "title": "Every day, with its own total.", "alt": "TaSe calendar view with daily income and expense totals for the month."},
            {"screen": "jar", "kicker": "Bottle", "title": "A balance you can see.", "alt": "TaSe bottle view showing monthly totals, budget remaining and a jar of coins."},
            {"screen": "entry", "kicker": "Entry", "title": "Category, amount, done.", "alt": "TaSe entry screen with category icons, a numeric keypad, wallet, date and budget controls."},
            {"screen": "trend", "kicker": "Trends", "title": "The shape of the month.", "alt": "TaSe trend screen with a seven-day expense chart, weekly bars and month comparisons."},
            {"screen": "cats", "kicker": "Categories", "title": "Fewer taps, better records.", "alt": "TaSe entry screen with food and drink categories and a note field."},
        ],
    },
    "values": {
        "eyebrow": "The approach",
        "title": "Bookkeeping should take less than a minute.",
        "text": "TaSe is built around the moment after a purchase, when the record is either made or lost. The entry screen stays short, the list stays readable, and the numbers are there when you want them.",
        "items": [
            {"title": "Fast where it matters", "text": "The keypad, recent categories and a date default keep the common entry quick, without turning the app into a spreadsheet."},
            {"title": "Readable, not decorative", "text": "Income and expenses have their own colours, but the list, the budget and the charts use the same records and the same month."},
            {"title": "Your records, portable", "text": "Export a date range to CSV, keep a password lock on the app, and let iCloud carry the ledger between your devices."},
        ],
    },
    "pro": {
        "eyebrow": "TaSe Pro",
        "title": "More room for the whole month.",
        "text": "The free app already records the day. TaSe Pro adds the slower parts: recurring records, bill photos, a custom month start and a lock screen password.",
        "bullets": [
            "Periodic bookkeeping for subscriptions and installments",
            "Bill photos attached to a record",
            "A month that starts on the day you choose",
            "Lock screen password for the app",
        ],
        "link_label": "See TaSe on the App Store",
        "icon": "spark",
    },
    "trust": {
        "eyebrow": "Your data",
        "title": "No TaSe account. No developer-side ledger.",
        "text": "TaSe stores your records on your device and in your own iCloud. The app does not collect information about you, and the network prompt you may see is for iCloud sync and in-app purchases.",
        "points": [
            {"title": "On your device", "text": "The ledger is yours. TaSe does not require a TaSe account to start."},
            {"title": "Through your iCloud", "text": "When iCloud is available, records sync through your own Apple account."},
            {"title": "Export when you want", "text": "Choose a date range and export the records you need as a CSV file."},
        ],
        "link_label": "Read the privacy policy",
    },
    "faq": [
        {
            "q": "Is TaSe free to use?",
            "a": "TaSe can be used without a membership, and TaSe Pro is an optional upgrade for features such as periodic bookkeeping and bill photos. Prices and any available offer are shown on the App Store purchase screen.",
        },
        {
            "q": "Do I need an account?",
            "a": "No TaSe account is needed. Records are stored on your device and, when iCloud is available, synced through your own iCloud account.",
        },
        {
            "q": "Can I export my records?",
            "a": "Yes. TaSe can export a date range of records as a CSV file, including the type, category, currency, amount, wallet, tags and note.",
        },
        {
            "q": "Does TaSe need an Apple Watch?",
            "a": "No. TaSe is an iPhone app; widgets and Live Activity live on iPhone. An Apple Watch is not required.",
        },
    ],
    "faq_title": "A few practical questions",
    "final": {
        "eyebrow": "Start where you are",
        "title": "Today's coffee counts too.",
        "text": "Download TaSe, add one entry, and let the month build from there.",
    },
}

PAGES["expense-tracker"] = {
    "title": "Expense Tracker for Everyday Spending | TaSe",
    "description": "Record expenses and income in seconds with a fast keypad, clear categories, wallets and a daily list that adds up.",
    "keywords": "expense tracker, daily expense app, income tracker, bookkeeping app, TaSe",
    "eyebrow": "Expense tracker",
    "h1": "Record the coffee before you forget it.",
    "lede": "TaSe is built for the small entries that make up a month. Open the keypad, choose a category, enter the amount, and the ledger is done before the receipt goes in your pocket.",
    "quick": [
        "Income and expenses share one daily list.",
        "Categories, wallets, notes and photos are optional details, not required fields.",
        "Every entry can be edited later, so a quick record is still a good record.",
    ],
    "hero_screen": "entry",
    "hero_alt": "TaSe entry screen with expense categories, a numeric keypad, wallet, date and budget controls.",
    "section_screen": "home",
    "section_alt": "TaSe home screen with entries grouped by date and daily income and expense totals.",
    "section_caption": "The day's entries, with their own totals.",
    "sections": [
        {
            "eyebrow": "The entry",
            "h2": "A keypad, not a form.",
            "paragraphs": [
                "Most bookkeeping apps ask for more than the moment deserves. TaSe starts with the amount and a category grid, then keeps the extra fields close but optional: a note, a photo, the wallet you paid from, the date and the budget it belongs to.",
                "When you want to add another entry straight away, the same screen stays open. That is the whole point of a pocket ledger: the record should be easier than remembering.",
            ],
        },
        {
            "eyebrow": "The list",
            "h2": "One list that stays readable.",
            "paragraphs": [
                "Entries are grouped by day, with income and expenses counted separately. Each row carries the category, the time, the note, the wallet and the amount, so the list can be read without opening a detail screen.",
                "The month header keeps the bigger picture in view. Income, expenses, the balance and the budget bar sit above the list, and the list itself stays a list.",
            ],
        },
        {
            "eyebrow": "The details",
            "h2": "Add only what you will use.",
            "paragraphs": [
                "A photo of the receipt, a short note, a different wallet or a second account book can all be part of an entry, but none of them are required. TaSe keeps the shortcuts short and the detail available.",
                "Search and the calendar make old records findable. The calendar gives each day its own income and expense total, which is often the fastest way back to a specific purchase.",
            ],
        },
    ],
    "faq": [
        {
            "q": "Can I record income as well as expenses?",
            "a": "Yes. TaSe records both income and expenses, and keeps their totals separate in the day, the month and the charts.",
        },
        {
            "q": "Can I change an entry after saving it?",
            "a": "Yes. Entries can be edited or deleted later, including the category, amount, wallet, date and note.",
        },
        {
            "q": "Does TaSe support more than one currency?",
            "a": "TaSe includes currency settings for records. The currency you choose is part of the record and the export.",
        },
    ],
    "faq_title": "About everyday entries",
    "related": ["budget-tracker", "spending-statistics", "periodic-bookkeeping"],
    "nav_label": "Expense tracker",
    "card_title": "Expense tracker",
    "card_text": "A fast keypad, clear categories and a daily list that adds up.",
    "updated": "2026-12-29",
    "final": {
        "eyebrow": "Keep the small ones",
        "title": "The ledger starts with one entry.",
        "text": "Download TaSe and record the next purchase in the time it takes to close the receipt.",
    },
}

PAGES["budget-tracker"] = {
    "title": "Monthly Budget Tracker with a Daily Allowance | TaSe",
    "description": "Set a monthly budget and see what is left, what today still allows, and how the month is pacing — without turning the budget into a test.",
    "keywords": "budget tracker, monthly budget app, daily budget, spending limit, TaSe",
    "eyebrow": "Budget tracker",
    "h1": "A budget that answers *today*.",
    "lede": "A monthly total is useful, but the question is usually smaller: can I spend this today? TaSe turns the month's budget into a remaining balance and a daily allowance, then keeps both beside the ledger.",
    "quick": [
        "Set a budget for the month and follow the used percentage.",
        "See the remaining balance and the amount still available today.",
        "Follow the budget over time instead of checking one number once.",
    ],
    "hero_screen": "budget",
    "hero_alt": "TaSe home screen with the monthly budget used percentage, balance and remaining daily budget.",
    "section_screen": "trend",
    "section_alt": "TaSe trend screen with daily expense bars and month comparison.",
    "section_caption": "The month's pace, in bars rather than guesses.",
    "sections": [
        {
            "eyebrow": "The month",
            "h2": "One budget, with a visible pace.",
            "paragraphs": [
                "Give the month a total and TaSe shows how much has been used, how much remains and how the remaining amount is spread across the days that are left. The same numbers appear on the home screen and in the trend views.",
                "Because the budget is read beside the ledger, an entry changes the picture immediately. There is no separate budget spreadsheet to update, and no second version of the month.",
            ],
        },
        {
            "eyebrow": "The day",
            "h2": "A daily allowance, not a daily rule.",
            "paragraphs": [
                "The home screen shows what is left for today after the month's spending and the days remaining are taken into account. It is a guide for the next decision, not a grade for the day.",
                "Some days cost more. A birthday, a repair or a train ticket can move the line. TaSe shows the new line rather than scolding you for the old one.",
            ],
        },
        {
            "eyebrow": "The trend",
            "h2": "See whether the month is ahead or behind.",
            "paragraphs": [
                "The budget trend compares what has been spent with the budget across the period, so a single expensive day can be read in context. A month that is slightly behind is different from a month that has already run out.",
                "If a category is doing the damage, the category statistics show where the money went. The budget answers how much; the categories answer why.",
            ],
        },
    ],
    "faq": [
        {
            "q": "How is the daily budget calculated?",
            "a": "TaSe uses the budget remaining and the days left in the budget period to show a remaining daily amount. It is a guide, not a hard limit.",
        },
        {
            "q": "Can I change the budget later?",
            "a": "Yes. The budget can be adjusted for the period, and the home screen and trend views update from the same setting.",
        },
        {
            "q": "What happens when I go over budget?",
            "a": "TaSe keeps showing the real remaining amount, including a negative balance, so the record stays honest. The budget is there to inform the next decision.",
        },
    ],
    "faq_title": "About budgets",
    "related": ["expense-tracker", "spending-statistics", "periodic-bookkeeping"],
    "nav_label": "Budget",
    "card_title": "Budget tracker",
    "card_text": "A monthly total, a daily allowance and a visible pace.",
    "updated": "2026-12-29",
    "final": {
        "eyebrow": "Give the month a line",
        "title": "A budget you can read at a glance.",
        "text": "Set the month in TaSe and let the remaining balance answer the next small question.",
    },
}

PAGES["spending-statistics"] = {
    "title": "Spending Statistics, Charts and Calendar | TaSe",
    "description": "See the last seven days, this week, the month and the year, with category totals, a daily calendar and month-over-month comparisons.",
    "keywords": "spending statistics, expense chart app, category spending, monthly report, TaSe",
    "eyebrow": "Spending statistics",
    "h1": "Where the month actually went.",
    "lede": "The list tells you what happened. The charts tell you the shape of it. TaSe reads the same records as a week, a month, a year, a category and a calendar, without a second data entry pass.",
    "quick": [
        "Recent seven days and the current week at a glance.",
        "Monthly and annual trends, with the previous period beside them.",
        "Category totals and a calendar of daily income and expenses.",
    ],
    "hero_screen": "trend",
    "hero_alt": "TaSe trend screen with a seven-day expense chart, weekly bars and current versus previous month totals.",
    "section_screen": "calendar",
    "section_alt": "TaSe calendar with daily expense totals across the month.",
    "section_caption": "A month of days, each with its own total.",
    "sections": [
        {
            "eyebrow": "The near view",
            "h2": "Start with seven days.",
            "paragraphs": [
                "The trend screen opens on the recent days and the current week, because that is the part of the month you can still change. Bars show each day's expenses, with the amount above the bar and the date below it.",
                "A quiet day and a heavy day sit side by side without commentary. The comparison is the useful part: the pattern is easier to see than any single bar.",
            ],
        },
        {
            "eyebrow": "The categories",
            "h2": "Follow the money into a category.",
            "paragraphs": [
                "Category statistics group the same records by primary category and by subcategory. You can see which part of the month is carrying the spending, then open the detail for the entries behind the total.",
                "This is also where a budget becomes actionable. The budget says how much is left; the categories suggest where the next change could come from.",
            ],
        },
        {
            "eyebrow": "The longer view",
            "h2": "Month, year and the day-by-day calendar.",
            "paragraphs": [
                "Monthly and annual trends put the current period beside the previous one, with balance, income and expense totals. The calendar gives every day its own net total, so a single date can be found and read quickly.",
                "TaSe does not turn these numbers into a prediction. They are a record of what happened, arranged so the next decision is a little better informed.",
            ],
        },
    ],
    "faq": [
        {
            "q": "Which periods can I see?",
            "a": "TaSe includes recent days, the current week, monthly and annual trend views, plus a calendar with daily totals.",
        },
        {
            "q": "Can I see statistics by category?",
            "a": "Yes. Category statistics group income and expenses by primary category and subcategory, with a detail view for the entries behind each total.",
        },
        {
            "q": "Do the charts include income?",
            "a": "Yes. Income and expenses are tracked together, and the trend and comparison views can show income, expenses or both.",
        },
    ],
    "faq_title": "About the numbers",
    "related": ["budget-tracker", "expense-tracker", "bookkeeping-widget"],
    "nav_label": "Statistics",
    "card_title": "Spending statistics",
    "card_text": "Week, month, year, categories and a calendar of daily totals.",
    "updated": "2026-12-29",
    "final": {
        "eyebrow": "Look back to look ahead",
        "title": "The month is easier to read in shapes.",
        "text": "Download TaSe and let the charts show what the list has been telling you.",
    },
}

PAGES["bookkeeping-widget"] = {
    "title": "Bookkeeping Widgets for the Home Screen | TaSe",
    "description": "Keep the day's balance and a quick way to record spending on the Home Screen with TaSe's Fast Bill, Day Balance and Bottle widgets.",
    "keywords": "bookkeeping widget, expense widget, home screen widget, daily balance, TaSe",
    "eyebrow": "Widgets",
    "h1": "A glance, not a session.",
    "lede": "Some days you only want to know one thing: what is left today. TaSe's widgets keep that answer on the Home Screen, and the Fast Bill widget keeps a quick entry within reach.",
    "quick": [
        "Fast Bill for a quick record from the widget.",
        "Day Balance for today's income and expenses.",
        "Bottle for a visual read of the month's balance.",
    ],
    "hero_screen": "jar",
    "hero_alt": "TaSe bottle view with income, expenses, total balance, budget remaining and a jar of coins.",
    "section_screen": "home",
    "section_alt": "TaSe home screen with the monthly summary and today's entries.",
    "section_caption": "The Home Screen answer, with the ledger one tap away.",
    "sections": [
        {
            "eyebrow": "Fast Bill",
            "h2": "Record without opening the ledger.",
            "paragraphs": [
                "The Fast Bill widget keeps recent entries and a quick entry action close at hand. It is for the moment when the record would otherwise wait until later, and later usually means never.",
                "The widget reads the same ledger as the app. There is no separate widget inbox to clear and no second list to reconcile.",
            ],
        },
        {
            "eyebrow": "Day Balance",
            "h2": "Today, in one small card.",
            "paragraphs": [
                "Day Balance shows the day's income and expenses together, with the visual weight of each side. It is a small, honest answer to the question that comes up between other things.",
                "Because it uses the same records as the home screen, the number is never a stale summary from yesterday. Widget updates follow the system's schedule, and the app always has the full detail.",
            ],
        },
        {
            "eyebrow": "Bottle",
            "h2": "A balance you can recognise.",
            "paragraphs": [
                "The Bottle view turns the month's balance into a visual object: a jar that fills or empties as the month moves. It is not a different set of numbers, just a different way to notice them.",
                "The same idea appears inside the app, where the home screen can show the monthly totals beside the jar. A visual balance is easier to remember than a percentage, especially on a busy day.",
            ],
        },
    ],
    "faq": [
        {
            "q": "Which widget sizes are available?",
            "a": "TaSe includes small, medium and large widget layouts for the Fast Bill, Day Balance and Bottle views, with the available layouts depending on the widget.",
        },
        {
            "q": "Can I record an entry from the widget?",
            "a": "The Fast Bill widget provides a quick entry action. The full entry screen remains in the app for details such as a note, photo or wallet.",
        },
        {
            "q": "Why does a widget sometimes look behind?",
            "a": "Widget updates follow the system's schedule. Opening TaSe refreshes the full ledger, and the widget catches up on its next update.",
        },
    ],
    "faq_title": "About widgets",
    "related": ["expense-tracker", "spending-statistics", "budget-tracker"],
    "nav_label": "Widgets",
    "card_title": "Bookkeeping widgets",
    "card_text": "Fast Bill, Day Balance and Bottle, on the Home Screen.",
    "updated": "2026-12-29",
    "final": {
        "eyebrow": "Keep it in sight",
        "title": "The day, without opening the app.",
        "text": "Add a TaSe widget and keep the next small decision in view.",
    },
}

PAGES["periodic-bookkeeping"] = {
    "title": "Recurring and Installment Bookkeeping | TaSe",
    "description": "Schedule subscriptions and installments weekly, monthly or yearly, with reminders, a clear next date and a record that stays in the ledger.",
    "keywords": "recurring bookkeeping, subscription tracker, installment tracker, periodic payments, TaSe",
    "eyebrow": "Periodic bookkeeping",
    "h1": "The bills that come back.",
    "lede": "Subscriptions and installments are easy to forget precisely because they are regular. TaSe keeps the amount, the period and the next date together, then adds the record when it is due.",
    "quick": [
        "Weekly, monthly and yearly periods.",
        "Subscriptions and installments in the same place.",
        "A next date and a reminder before it arrives.",
    ],
    "hero_screen": "cats",
    "hero_alt": "TaSe entry screen with categories and the amount keypad.",
    "section_screen": "home",
    "section_alt": "TaSe home screen with monthly totals and dated entries.",
    "section_caption": "Regular records land in the same ledger as everything else.",
    "sections": [
        {
            "eyebrow": "Set it once",
            "h2": "A record with a rhythm.",
            "paragraphs": [
                "Choose the name, the type, the amount and the period, then set when it starts and when it ends, or leave the end open. TaSe keeps the next date and the recording status visible so a regular payment does not disappear into the background.",
                "Subscriptions and installments are both supported. The difference is in how the total and the remaining periods are read, not in a separate app or a separate list.",
            ],
        },
        {
            "eyebrow": "Keep it visible",
            "h2": "The next date, before it arrives.",
            "paragraphs": [
                "A periodic record can carry a notification for its next date. That turns a quiet subscription into a decision you can still make before the charge, rather than a line you find afterwards.",
                "If a record is set outside the budget, TaSe can mark it as out of budget, so the monthly picture stays honest about what is included.",
            ],
        },
        {
            "eyebrow": "The honest total",
            "h2": "See what the rhythm costs.",
            "paragraphs": [
                "The periodic views add up what has been deducted, what has been received and what is still scheduled. That is a more useful number than a list of individual charges, especially for installments that run for months.",
                "Free users can add a limited number of periodic records; TaSe Pro unlocks more. The exact limit is shown in the app, and the App Store purchase screen shows the current plans and prices.",
            ],
        },
    ],
    "faq": [
        {
            "q": "Which periods are supported?",
            "a": "Periodic records can run weekly, monthly or yearly, with a start date and either a fixed number of periods or an open end.",
        },
        {
            "q": "Are subscriptions and installments different?",
            "a": "Both are periodic records. TaSe presents subscription and installment types with their own totals and status, so each can be read in the way it is actually paid.",
        },
        {
            "q": "Do periodic records count in the budget?",
            "a": "A periodic record can be included in the budget or marked as out of budget, so the monthly total reflects what you choose to count.",
        },
        {
            "q": "Can I get a reminder?",
            "a": "Yes. A periodic record can notify you before its next date. Notifications require permission in iOS Settings.",
        },
    ],
    "faq_title": "About recurring records",
    "related": ["budget-tracker", "expense-tracker", "spending-statistics"],
    "nav_label": "Periodic",
    "card_title": "Periodic bookkeeping",
    "card_text": "Subscriptions and installments, with a next date and a reminder.",
    "updated": "2026-12-29",
    "final": {
        "eyebrow": "Make the regular visible",
        "title": "The next charge, before it happens.",
        "text": "Download TaSe and keep subscriptions and installments in the same ledger as the rest of the month.",
    },
}

PAGES["support"] = {
    "title": "TaSe Support — Contact and Common Questions",
    "description": "Get help with TaSe: contact the developer, restore a purchase, understand iCloud records and export your bookkeeping data.",
    "keywords": "TaSe support, TaSe help, restore purchase, iCloud bookkeeping, contact",
    "eyebrow": "Support",
    "h1": "A real person reads the mail.",
    "lede": "If something in TaSe is unclear, or a purchase or a record needs help, write to the developer. Include the app version and what you were doing when the issue appeared.",
    "contact_eyebrow": "Contact",
    "contact_title": "Tell us what happened.",
    "contact_text": "Email is the support channel for TaSe. Screenshots and the iOS version help, but please do not send a full ledger export unless it is necessary.",
    "sections": [
        {
            "h2": "Purchases and restoring",
            "paragraphs": [
                "TaSe Pro is purchased through the App Store. If you reinstall the app or move to a new device, use the restore option in the app with the same Apple account that made the purchase. Subscriptions are managed in your Apple account settings.",
            ],
        },
        {
            "h2": "Records, iCloud and export",
            "paragraphs": [
                "Records are stored on your device and, when iCloud is available, synced through your own iCloud account. If a record looks missing, check that the same iCloud account is active on the device. TaSe can also export a date range to CSV for your own backup.",
            ],
        },
    ],
    "faq": [
        {
            "q": "How do I restore TaSe Pro?",
            "a": "Open the membership screen in TaSe and choose the restore option while signed in with the Apple account used for the purchase. If the purchase is not found, contact support with the date of purchase.",
        },
        {
            "q": "Where are my records stored?",
            "a": "On your device and, when iCloud is available, in your own iCloud account. TaSe does not require a TaSe account and does not collect information about you.",
        },
        {
            "q": "Can I move my records to a new phone?",
            "a": "With iCloud sync enabled and the same Apple account on both devices, records can sync through iCloud. A CSV export is also available as a separate backup.",
        },
        {
            "q": "How do I cancel a subscription?",
            "a": "Subscriptions are managed by Apple. Open your Apple account's subscription settings to cancel or change the plan; deleting the app does not cancel a subscription.",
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
    "title": "TaSe Privacy Policy",
    "description": "How TaSe handles bookkeeping data: stored on your device and in iCloud, with no developer-side collection and no TaSe account.",
    "keywords": "TaSe privacy, bookkeeping data, iCloud, privacy policy",
    "eyebrow": "Privacy",
    "h1": "Your ledger stays yours.",
    "lede": "TaSe is a bookkeeping tool, not a data business. This page explains what the app stores, where it goes, and what this website does.",
    "updated": "2026-12-29",
    "website_notice": {
        "title": "About this website",
        "paragraphs": [
            "This website is a static site. It does not set advertising or analytics cookies, does not load third-party scripts, and does not ask you to create an account. The hosting provider may process ordinary technical logs, such as the requested page and the time of the request, to serve and protect the site.",
            "The only direct contact channel is email. If you write to support, your message is handled by the mail providers involved in sending and receiving it.",
        ],
    },
    "blocks": [
        {"type": "heading", "text": "What TaSe stores"},
        {"type": "paragraph", "text": "TaSe stores the records you create: income and expenses, categories, amounts, currencies, wallets, account books, notes, bill photos, budgets and periodic bookkeeping settings. These records are kept on your device."},
        {"type": "paragraph", "text": "TaSe does not require a TaSe account and does not collect information about you for advertising, profiling or sale."},
        {"type": "heading", "text": "iCloud sync"},
        {"type": "paragraph", "text": "When iCloud is available and enabled, your records are synced through your own iCloud account so they can appear on your other devices. That sync is provided by Apple under your Apple account; the developer does not operate a separate ledger server."},
        {"type": "paragraph", "text": "The network permission prompt you may see in the app relates to iCloud sync and in-app purchases."},
        {"type": "heading", "text": "Purchases"},
        {"type": "paragraph", "text": "TaSe Pro purchases and subscriptions are processed by Apple through the App Store. TaSe receives the purchase status needed to unlock features; payment details are handled by Apple and are not available to the app."},
        {"type": "heading", "text": "Photos, notifications and the app lock"},
        {"type": "paragraph", "text": "If you attach a photo to a record, TaSe uses the photo you choose. If you enable notifications for a periodic record, iOS asks for notification permission. The app lock uses a password stored for the app on your device."},
        {"type": "heading", "text": "Export and deletion"},
        {"type": "paragraph", "text": "You can export a date range of records as a CSV file. Records can be deleted in the app; deleting the app removes its local data, and iCloud copies are governed by your iCloud settings."},
        {"type": "heading", "text": "Contact"},
        {"type": "paragraph", "text": "Questions about privacy can be sent to knowtimefeeback@163.com."},
    ],
}
