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

# Daily Vlog series
UI.update({
    "nav_vlog": "Vlog",
    "vlog_read_more": "Read the story",
    "vlog_in_this": "In this story",
    "vlog_updated": "Updated",
    "vlog_note_title": "About this article",
    "vlog_note_text": "TaSe is an iPhone bookkeeping app for income, expenses, budgets and recurring records. This article describes features in the app, not financial or investment advice.",
    "vlog_home_eyebrow": "Vlog",
    "vlog_home_title": "Notes on everyday money",
    "vlog_home_text": "Small guides to recording a day, reading a budget and finding where the month went.",
    "vlog_home_all": "All Vlog stories"
})

PAGES.update({
    "vlog": {
        "title": "TaSe Vlog — Bookkeeping, Budgets and Spending Notes",
        "description": "Practical guides to daily expense tracking, monthly budgets, widgets, category statistics, recurring bills and CSV export in TaSe.",
        "keywords": "TaSe Vlog, iPhone bookkeeping guide, expense tracker tips, monthly budget app, spending statistics",
        "updated": "2027-01-01",
        "eyebrow": "Vlog",
        "h1": "Small notes on\nthe everyday ledger.",
        "lede": "How to record a day in seconds, read a monthly budget without stress, and understand the numbers behind an ordinary month.",
        "list_eyebrow": "The series",
        "list_title": "Every story",
        "issue_label": "TASE JOURNAL",
        "issue_number": "10",
        "issue_topic": "Bookkeeping",
        "issue_note": "Entries · Budgets · Widgets",
        "related": [
            "expense-tracker",
            "budget-tracker",
            "spending-statistics"
        ],
        "final": {
            "eyebrow": "TaSe · Vlog",
            "title": "Start with one line.",
            "text": "Download TaSe and put today's spending into one calm, readable ledger."
        }
    },
    "daily-expense-tracking-habit": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "January 1, 2027",
        "reading_time": "6 min read",
        "eyebrow": "Vlog · Daily entries",
        "title": "How to Actually Keep a Daily Expense Log on iPhone | TaSe",
        "description": "A practical way to build a daily bookkeeping habit: amount first, category grid, optional details, and a widget that saves the moment.",
        "keywords": "daily expense log, iPhone expense tracker, quick bookkeeping habit, spend tracking app, TaSe",
        "h1": "The easiest ledger\nis the one you keep.",
        "lede": "Most people do not quit bookkeeping because the math is hard. They quit because each entry feels like filling out a form. TaSe removes the form.",
        "card_title": "A five-second entry you will repeat tomorrow",
        "card_text": "Amount, category, done — with notes, wallets and photos waiting only if you want them.",
        "hero_screen": "entry",
        "hero_alt": "TaSe entry screen with a numeric keypad, category grid and optional note, wallet and photo fields.",
        "key_points": [
            "Start from the amount and a category grid instead of a multi-field form.",
            "Notes, receipt photos, wallets and dates are optional details, not required fields.",
            "Entries are grouped by day, with income and expenses counted separately.",
            "The Fast Bill widget puts a quick entry action on the Home Screen."
        ],
        "sections": [
            {
                "eyebrow": "01 · The friction",
                "h2": "Why a bookkeeping habit usually breaks",
                "paragraphs": [
                    "A spending record is worth almost nothing if it is written three days later from memory. Yet many apps ask for a title, a date, an account, a tag and a note before the amount is even accepted. At the checkout counter, that is too much friction for a two-coffee day.",
                    "TaSe starts with the part you actually know at that moment: how much you paid and roughly what it was for. The [expense tracker](page:expense-tracker) opens on an amount keypad and a category grid. Everything else sits close by but stays optional, so a fast record is still a complete record."
                ]
            },
            {
                "eyebrow": "02 · The entry",
                "h2": "Amount, category, and then move on",
                "paragraphs": [
                    "Tap the amount, choose a category and save. If you want more, you can add a short note, a photo of the receipt, the wallet you paid from, the date or the budget it belongs to. None of these block the save, and every one can be added later by editing the entry.",
                    "When several purchases happen in a row, the same entry screen stays open. That small detail matters on a grocery run or a travel day: the ledger keeps pace with reality instead of asking you to restart after every item."
                ]
            },
            {
                "eyebrow": "03 · The list",
                "h2": "Read the day without opening each row",
                "paragraphs": [
                    "Entries are grouped by day, with income and expenses counted separately. Each row carries the category, time, note, wallet and amount, so the [daily list](page:expense-tracker) answers most questions at a glance. Above it, a month header holds income, expenses, balance and the budget bar.",
                    "That structure keeps the list a list. You are not forced through a dashboard to find what you spent on lunch, and the bigger picture is still visible when you want it. If a particular purchase is harder to find, the [calendar of daily totals](page:spending-statistics) gives you another way back."
                ]
            },
            {
                "eyebrow": "04 · The shortcut",
                "h2": "Catch the entry before you forget it",
                "paragraphs": [
                    "A habit survives on convenience. The [Fast Bill widget](page:home-screen-bookkeeping-widgets) keeps a quick record action on the Home Screen, alongside recent entries, so the moment you paid is the moment it gets written down. There is no separate widget inbox to reconcile later.",
                    "If you also want to see how the day is shaping up while you are out, the Day Balance widget shows today's income and expenses in one small card. It reads the same ledger as the app; opening TaSe always refreshes the full detail."
                ]
            },
            {
                "eyebrow": "05 · The payoff",
                "h2": "What a month of small records gives you",
                "paragraphs": [
                    "After a few weeks, the entries stop being a chore and become raw material. The [category statistics](page:spending-statistics) show which kinds of spending repeat, and the [monthly budget](page:monthly-budget-daily-allowance) turns those totals into a number for the days still ahead.",
                    "You do not need perfect records to get value from that view. Consistent, approximate entries beat meticulous ones that stopped on the ninth of the month. Start with one line today and let the list do the remembering."
                ]
            }
        ],
        "faq": [
            {
                "q": "What is the minimum I need to save an entry in TaSe?",
                "a": "An amount and a category are enough to get started. Notes, photos, wallets, dates and budget links are optional and can be edited in later."
            },
            {
                "q": "Can I record income as well as expenses?",
                "a": "Yes. Income and expenses share the daily list but are counted separately in the day, the month and the charts."
            },
            {
                "q": "Can I fix a mistaken entry afterwards?",
                "a": "Yes. Any entry can be edited or deleted later, including its category, amount, wallet, date and note."
            },
            {
                "q": "Do I have to use the widget to keep a daily log?",
                "a": "No. The widget is a shortcut for recording quickly; the full entry screen inside TaSe works on its own."
            }
        ],
        "related": [
            "expense-tracker",
            "home-screen-bookkeeping-widgets",
            "where-did-the-money-go-category-statistics"
        ],
        "final": {
            "eyebrow": "TaSe · Daily log",
            "title": "One line today is enough.",
            "text": "Download TaSe and make the next purchase the easiest entry you have ever written."
        }
    },
    "monthly-budget-daily-allowance": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "January 1, 2027",
        "reading_time": "6 min read",
        "eyebrow": "Vlog · Budgeting",
        "title": "Turn a Monthly Budget Into a Daily Allowance | TaSe",
        "description": "How TaSe turns one monthly budget into remaining balance, today's allowance and a visible pace without turning each day into a test.",
        "keywords": "monthly budget app, daily allowance, budget tracker iPhone, budget pace, TaSe",
        "h1": "A budget for the month,\nreadable today.",
        "lede": "A single monthly number tells you very little on the eleventh of the month. TaSe keeps the remaining amount and today's allowance beside the ledger.",
        "card_title": "A monthly total that answers today's question",
        "card_text": "Used, remaining, today's allowance and the pace of the month — all from the same ledger.",
        "hero_screen": "budget",
        "hero_alt": "TaSe budget screen showing the month's total, used percentage, remaining balance and daily allowance.",
        "key_points": [
            "Set one monthly total and follow used percentage, remaining balance and daily allowance.",
            "The daily allowance is derived from what is left and the days remaining — a guide, not a hard limit.",
            "Going over budget still shows the real remaining amount, including a negative balance.",
            "The budget can be adjusted mid-month and updates the home screen and trends together."
        ],
        "sections": [
            {
                "eyebrow": "01 · The problem",
                "h2": "Why a monthly number is not enough",
                "paragraphs": [
                    "Budgets usually fail in the middle of the month. You know the monthly ceiling, but not whether a dinner out today is reasonable given what has already been spent. Without a sense of pace, the choice becomes either guesswork or guilt.",
                    "In TaSe, the [budget tracker](page:budget-tracker) is read next to the ledger rather than in a separate spreadsheet. Every [daily entry](page:daily-expense-tracking-habit) changes the same picture, so the numbers stay current without a second round of bookkeeping."
                ]
            },
            {
                "eyebrow": "02 · The allowance",
                "h2": "A daily allowance is a guide, not a rule",
                "paragraphs": [
                    "TaSe takes the budget remaining and the days left in the period to show a remaining daily amount. On the home screen, that number sits beside the month's spending so you can make a decision with both in view.",
                    "Some days cost more than the average. A birthday, a repair or a train ticket can move the line. The daily allowance is deliberately a guide rather than a strict cap: TaSe shows the new line after your spending instead of grading the day."
                ]
            },
            {
                "eyebrow": "03 · The pace",
                "h2": "Read the month as a trend, not a verdict",
                "paragraphs": [
                    "A single expensive day looks very different inside a trend. The budget view compares what has been spent with the budget across the period, so you can see whether the month is pacing ahead or running behind. That context is what makes a budget useful rather than discouraging.",
                    "If a category is driving the difference, the [category statistics](page:spending-statistics) answer the why: the budget answers how much is left, and the categories show where it went. Together they turn a vague worry into one concrete adjustment."
                ]
            },
            {
                "eyebrow": "04 · The honest number",
                "h2": "What happens when you go over",
                "paragraphs": [
                    "TaSe does not hide or freeze the budget when spending passes the limit. It continues to show the real remaining amount, including a negative balance, so the record stays honest. An over-budget month is information for the next month, not a failed exam.",
                    "You can also adjust the budget for the period. Because the home screen and the [trend views](page:week-month-year-spending-review) read from the same setting, a revised budget updates everywhere at once instead of leaving multiple versions of the month to reconcile."
                ]
            },
            {
                "eyebrow": "05 · The rhythm",
                "h2": "Include the bills that come back",
                "paragraphs": [
                    "A monthly budget is easier to trust when fixed obligations are already visible. [Recurring subscriptions and installments](page:subscriptions-and-installments-ledger) can be included in the budget or marked as out of budget, so the monthly total reflects exactly what you chose to count.",
                    "Seeing the next date of a regular payment before it arrives makes the daily allowance more realistic. The goal is not to spend less than everyone else; it is to make the month legible while it is still happening."
                ]
            }
        ],
        "faq": [
            {
                "q": "How is the daily budget calculated in TaSe?",
                "a": "It uses the budget remaining and the days left in the budget period to show a remaining daily amount. It is a guide for decisions, not a hard spending limit."
            },
            {
                "q": "Can I change my budget after the month has started?",
                "a": "Yes. The budget can be adjusted for the period, and the home screen and trend views update from the same setting."
            },
            {
                "q": "What does TaSe show if I spend more than the budget?",
                "a": "It keeps showing the real remaining amount, including a negative balance, so the ledger stays honest."
            },
            {
                "q": "Do recurring bills affect the budget?",
                "a": "A periodic record can be included in the budget or marked as out of budget, whichever matches how you want to count it."
            }
        ],
        "related": [
            "budget-tracker",
            "where-did-the-money-go-category-statistics",
            "subscriptions-and-installments-ledger"
        ],
        "final": {
            "eyebrow": "TaSe · Budget",
            "title": "Know what today allows.",
            "text": "Download TaSe, set a monthly total, and let the daily allowance keep the month readable."
        }
    },
    "subscriptions-and-installments-ledger": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "January 1, 2027",
        "reading_time": "7 min read",
        "eyebrow": "Vlog · Recurring records",
        "title": "Track Subscriptions and Installments in One Ledger | TaSe",
        "description": "How to schedule weekly, monthly and yearly recurring payments, keep the next date in view, and see what the rhythm costs over time.",
        "keywords": "subscription tracker iPhone, installment tracker, recurring bill reminder, periodic bookkeeping, TaSe",
        "h1": "The bills that come back,\nwithout the surprise.",
        "lede": "A subscription is easy to forget precisely because it is small and regular. TaSe gives recurring payments a next date and a place in the ledger.",
        "card_title": "Subscriptions and installments with a visible next date",
        "card_text": "Weekly, monthly or yearly records, with reminders and a clear total of what the rhythm costs.",
        "hero_screen": "jar",
        "hero_alt": "TaSe periodic bookkeeping and monthly balance view showing recurring totals alongside the jar balance.",
        "key_points": [
            "Schedule recurring records weekly, monthly or yearly, with a fixed count or an open end.",
            "Subscriptions and installments share one place, with their own totals and status.",
            "A reminder can notify you before the next date; notifications need iOS permission.",
            "Each record can be counted in the budget or marked as out of budget."
        ],
        "sections": [
            {
                "eyebrow": "01 · The blind spot",
                "h2": "Regular charges are easy to stop noticing",
                "paragraphs": [
                    "One-off purchases announce themselves with a receipt and a line in the daily list. Subscriptions and installments do the opposite: they repeat quietly until a monthly total looks larger than expected. Tracking them separately from everyday spending makes that rhythm visible.",
                    "TaSe's [periodic bookkeeping](page:periodic-bookkeeping) keeps these records alongside the ledger. You set a name, type, amount and period, then a start date and either a fixed number of periods or an open end. The next date stays in view rather than living in a calendar reminder you might dismiss."
                ]
            },
            {
                "eyebrow": "02 · Two types",
                "h2": "Subscriptions and installments are read differently",
                "paragraphs": [
                    "Both are recurring records, but they answer different questions. A subscription asks whether you still want the service; an installment asks how many payments remain. TaSe presents the two types with their own totals and status so each is read the way it is actually paid.",
                    "That distinction also helps with the [monthly budget](page:budget-tracker). You can include a recurring record in the budget or mark it out of budget, so the monthly total reflects your own definition of what counts."
                ]
            },
            {
                "eyebrow": "03 · The nudge",
                "h2": "See the next date before the charge",
                "paragraphs": [
                    "A periodic record can carry a notification before its next date. That turns a silent deduction into a decision you can still make in time, whether you want to renew, cancel or simply be ready for it. Notifications require permission in iOS Settings, and you control them per record.",
                    "The next date is also useful for cash flow. Knowing which regular payments land early in the month makes the [daily allowance](page:budget-tracker) for the remaining days much easier to interpret."
                ]
            },
            {
                "eyebrow": "04 · The total",
                "h2": "Add up what the rhythm really costs",
                "paragraphs": [
                    "Lists of individual charges are hard to judge. The periodic views add up what has been deducted, what has been received and what is still scheduled, which is especially helpful for installments that run for months. A single number makes the commitment clear.",
                    "Because these records live in the same app as your [daily entries](page:daily-expense-tracking-habit), you can check a recurring charge against the rest of the month without switching tools or exporting anything."
                ]
            },
            {
                "eyebrow": "05 · The limit",
                "h2": "Start with the records that matter",
                "paragraphs": [
                    "Free users can add a limited number of periodic records, and TaSe Pro unlocks more. The exact limit is shown in the app, and the App Store purchase screen shows the current plans and prices. You do not need to schedule every small subscription to get value; start with the ones that are easy to forget.",
                    "Once the next dates and totals are visible, the [week, month and year reviews](page:week-month-year-spending-review) become more honest too, because recurring commitments are no longer a surprise hidden inside the monthly total."
                ]
            }
        ],
        "faq": [
            {
                "q": "Which repeat periods does TaSe support?",
                "a": "Periodic records can run weekly, monthly or yearly, with a start date and either a fixed number of periods or an open end."
            },
            {
                "q": "Are subscriptions and installments treated differently?",
                "a": "Both are periodic records, but TaSe presents subscription and installment types with their own totals and status so each matches the way it is paid."
            },
            {
                "q": "Can I get a reminder before a recurring payment?",
                "a": "Yes. A periodic record can notify you before its next date. Notifications require permission in iOS Settings."
            },
            {
                "q": "Can I exclude a recurring record from my budget?",
                "a": "Yes. Each periodic record can be included in the budget or marked as out of budget."
            }
        ],
        "related": [
            "periodic-bookkeeping",
            "monthly-budget-daily-allowance",
            "week-month-year-spending-review"
        ],
        "final": {
            "eyebrow": "TaSe · Recurring",
            "title": "Let the next date stay in sight.",
            "text": "Download TaSe and give every subscription and installment a clear place in the ledger."
        }
    },
    "home-screen-bookkeeping-widgets": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "January 1, 2027",
        "reading_time": "6 min read",
        "eyebrow": "Vlog · Widgets",
        "title": "Fast Bill, Day Balance and Bottle Widgets | TaSe",
        "description": "What each TaSe widget shows, which sizes are available, and how a quick entry on the Home Screen helps a bookkeeping habit stick.",
        "keywords": "bookkeeping widget iPhone, expense tracker widget, quick bill widget, day balance widget, TaSe",
        "h1": "The ledger, one\nglance away.",
        "lede": "A widget is useful when it removes a step between paying for something and recording it. TaSe offers three different ways to keep the day in sight.",
        "card_title": "Three widgets for three moments of the day",
        "card_text": "Record quickly with Fast Bill, read today with Day Balance, and see the month in the Bottle.",
        "hero_screen": "home",
        "hero_alt": "TaSe home screen with income, expenses, balance, budget bar and a daily list of entries.",
        "key_points": [
            "Fast Bill offers a quick entry action and recent entries without opening the full ledger.",
            "Day Balance shows today's income and expenses side by side in one small card.",
            "Bottle turns the month's balance into a visual jar that fills or empties.",
            "Small, medium and large layouts are available depending on the widget."
        ],
        "sections": [
            {
                "eyebrow": "01 · Why a widget",
                "h2": "The best record is the one made at the moment",
                "paragraphs": [
                    "An entry postponed until the evening is an entry reconstructed from memory. A Home Screen widget shortens the path from a purchase to a record, which is where most bookkeeping habits are won or lost.",
                    "TaSe's [bookkeeping widgets](page:bookkeeping-widget) all read the same ledger as the app. There is no separate widget list to clear and no second copy of the month to reconcile. Opening TaSe refreshes the full record, and the widget catches up on the system's update schedule."
                ]
            },
            {
                "eyebrow": "02 · Fast Bill",
                "h2": "Fast Bill for the moment you just paid",
                "paragraphs": [
                    "Fast Bill keeps a quick entry action close at hand, with recent entries visible in the same place. It is built for the moment when opening an app would mean too many taps and the record would otherwise wait until later — and later usually means never.",
                    "For details such as a note, a receipt photo, a wallet or a budget link, the [full entry screen](page:expense-tracker) inside TaSe is still there. Fast Bill removes the friction of starting; it does not take away the detail when you want it."
                ]
            },
            {
                "eyebrow": "03 · Day Balance",
                "h2": "Day Balance for a quick answer",
                "paragraphs": [
                    "Day Balance shows today's income and expenses together, with the visual weight of each side. It answers the question that comes up between other tasks: how much has moved today, without opening a chart or scrolling a list.",
                    "Because it uses the same records as the home screen, the number is not a stale summary from yesterday. If you want the context behind it, the [monthly budget](page:monthly-budget-daily-allowance) shows what today still allows."
                ]
            },
            {
                "eyebrow": "04 · Bottle",
                "h2": "Bottle makes the month tangible",
                "paragraphs": [
                    "The Bottle view turns the month's balance into a jar that fills or empties as the month moves. It is not a different set of numbers — just a different way to notice them. A visual balance is often easier to remember than a percentage on a busy day.",
                    "The same jar appears inside TaSe beside the monthly totals, so what you glance at on the Home Screen and what you read in the app are the same picture. If the jar is moving faster than expected, [category statistics](page:where-did-the-money-go-category-statistics) can explain why."
                ]
            },
            {
                "eyebrow": "05 · Choosing layouts",
                "h2": "Pick the size that fits the screen",
                "paragraphs": [
                    "TaSe includes small, medium and large widget layouts for the Fast Bill, Day Balance and Bottle views, with the exact options depending on the widget. A practical setup is one quick-entry widget where your thumb lands first, and one balance widget you can read while waiting.",
                    "Widgets update on the system's schedule, so a brand-new entry may take a moment to appear. Opening TaSe always shows the current ledger. Keep the arrangement simple: two widgets that you actually look at beat a full screen of cards you stop noticing."
                ]
            }
        ],
        "faq": [
            {
                "q": "Which widget sizes are available in TaSe?",
                "a": "TaSe includes small, medium and large layouts for the Fast Bill, Day Balance and Bottle views, with available layouts depending on the widget."
            },
            {
                "q": "Can I record an entry directly from a widget?",
                "a": "Yes. The Fast Bill widget provides a quick entry action. Detailed fields such as a note, photo or wallet remain in the full entry screen in the app."
            },
            {
                "q": "What is the Bottle widget?",
                "a": "It is a visual read of the month's balance — a jar that fills or empties as the month moves, using the same records as the ledger."
            },
            {
                "q": "Why does a widget sometimes look behind the app?",
                "a": "Widget updates follow the system's schedule. Opening TaSe refreshes the full ledger and the widget catches up on its next update."
            }
        ],
        "related": [
            "bookkeeping-widget",
            "daily-expense-tracking-habit",
            "monthly-budget-daily-allowance"
        ],
        "final": {
            "eyebrow": "TaSe · Widgets",
            "title": "Put today where you can see it.",
            "text": "Download TaSe and choose the widgets that make recording effortless."
        }
    },
    "where-did-the-money-go-category-statistics": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "January 1, 2027",
        "reading_time": "6 min read",
        "eyebrow": "Vlog · Statistics",
        "title": "Find Out Where the Money Went With Category Statistics | TaSe",
        "description": "How category totals, subcategories and drill-down entry lists turn a monthly number into an understandable spending pattern.",
        "keywords": "spending by category, expense statistics iPhone, category budget analysis, where did my money go, TaSe",
        "h1": "The month adds up.\nNow find out why.",
        "lede": "A total tells you that the month was expensive. Category statistics tell you which habits produced that total, with the individual entries one tap away.",
        "card_title": "From a total to the entries behind it",
        "card_text": "Category and subcategory totals that open straight into the records that made them.",
        "hero_screen": "cats",
        "hero_alt": "TaSe category statistics screen grouping income and expenses by primary category and subcategory.",
        "key_points": [
            "Category statistics group income and expenses by primary category and subcategory.",
            "Each total opens into a detail view of the entries behind it.",
            "Recent seven days, current week, monthly and annual views all come from the same records.",
            "Category insight pairs directly with the monthly budget to explain what is ahead or behind."
        ],
        "sections": [
            {
                "eyebrow": "01 · The question",
                "h2": "'Where did it all go?' is a category question",
                "paragraphs": [
                    "When a monthly total feels higher than expected, the number itself cannot answer anything. You need the month broken into the kinds of spending that made it up. That is what [spending statistics](page:spending-statistics) in TaSe are built for: not a wall of charts, but a way to follow the money back to real entries.",
                    "Category statistics group both income and expenses by primary category and subcategory. That two-level structure keeps the overview short while leaving enough detail to separate, for example, everyday meals from occasional dining out."
                ]
            },
            {
                "eyebrow": "02 · The drill-down",
                "h2": "Every total has a list behind it",
                "paragraphs": [
                    "A percentage without evidence is easy to distrust. In TaSe, a category total opens a detail view of the entries behind it — the dates, amounts, notes and wallets that produced that share of the month. If a number looks wrong, you can check it and edit the record rather than arguing with a chart.",
                    "This is where the [five-second daily entry](page:daily-expense-tracking-habit) pays off. Because each entry already carries a category, the statistics assemble themselves with no tagging session at the end of the month."
                ]
            },
            {
                "eyebrow": "03 · The timeframe",
                "h2": "Choose a window that matches the question",
                "paragraphs": [
                    "Different questions need different windows. TaSe shows the recent seven days and the current week for short-term habits, plus monthly and annual [trend views](page:week-month-year-spending-review) with the previous period beside them for a longer view.",
                    "A category that dominates a single week may be a one-off; the same category leading three months in a row is a pattern. Reading the short and long windows together keeps a busy week from turning into an unnecessary rule."
                ]
            },
            {
                "eyebrow": "04 · The budget link",
                "h2": "Use categories to explain the budget",
                "paragraphs": [
                    "The [monthly budget](page:budget-tracker) answers how much is left; category statistics answer why. If the month is pacing ahead, the category view shows whether that comes from a handful of large payments or from many small ones accumulating quietly.",
                    "That distinction changes what you do next. A cluster of small entries suggests a daily limit or a different routine; one large entry is usually a planned decision you can simply account for."
                ]
            },
            {
                "eyebrow": "05 · The calendar",
                "h2": "When you remember a day, not a category",
                "paragraphs": [
                    "Sometimes the memory is about a date rather than a type of spending: a trip, a gift, a repair. The [calendar of daily income and expenses](page:calendar-and-daily-totals) gives each day its own total and is often the fastest way back to a specific purchase.",
                    "Between the calendar, the categories and the trends, the same ledger can be read from three angles. None of them requires a second app or a spreadsheet — only entries that were easy enough to keep."
                ]
            }
        ],
        "faq": [
            {
                "q": "Can I see statistics by category in TaSe?",
                "a": "Yes. Category statistics group income and expenses by primary category and subcategory, with a detail view for the entries behind each total."
            },
            {
                "q": "Do the charts include income?",
                "a": "Yes. Income and expenses are tracked together, and trend and comparison views can show income, expenses or both."
            },
            {
                "q": "Which periods can I view?",
                "a": "TaSe includes recent days, the current week, monthly and annual trend views, plus a calendar with daily totals."
            },
            {
                "q": "Can I edit an entry from a category detail view?",
                "a": "Entries shown behind a total are the same records in your ledger, so editing an entry updates the statistics from the same source."
            }
        ],
        "related": [
            "spending-statistics",
            "budget-tracker",
            "calendar-and-daily-totals"
        ],
        "final": {
            "eyebrow": "TaSe · Statistics",
            "title": "Turn a total into an answer.",
            "text": "Download TaSe and let the categories show what the month was really made of."
        }
    },
    "calendar-and-daily-totals": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "January 1, 2027",
        "reading_time": "6 min read",
        "eyebrow": "Vlog · Calendar",
        "title": "Use the Daily Calendar to Find Any Purchase | TaSe",
        "description": "How a calendar of daily income and expense totals becomes the fastest way back to a specific day and the purchases behind it.",
        "keywords": "expense calendar, daily spending history, find past purchase iPhone, bookkeeping calendar, TaSe",
        "h1": "Remember the day,\nfind the entries.",
        "lede": "Most people remember the shape of a day before they remember a category. TaSe's calendar turns that memory into a direct route back to the ledger.",
        "card_title": "A day-by-day map of the month",
        "card_text": "Daily income and expense totals that lead straight to the entries on that date.",
        "hero_screen": "calendar",
        "hero_alt": "TaSe calendar view with daily income and expense totals across the month.",
        "key_points": [
            "Each date on the calendar shows its own income and expense totals.",
            "Opening a day leads to the entries recorded on that date.",
            "The calendar complements category statistics when you remember a date, not a type of spending.",
            "Old records stay searchable and tied to their original date."
        ],
        "sections": [
            {
                "eyebrow": "01 · How memory works",
                "h2": "We remember days more often than categories",
                "paragraphs": [
                    "Ask someone what they spent on transport last March and they will probably draw a blank. Ask about the weekend they took a train to another city and the details come back quickly. Bookkeeping tools that only offer category filters make you translate a memory into a label you may not have used.",
                    "TaSe's [calendar of daily totals](page:spending-statistics) works in the other direction. Each date carries its own income and expense numbers, so you can start from the day you remember and step straight into the records."
                ]
            },
            {
                "eyebrow": "02 · Reading the grid",
                "h2": "A month at a glance, with both sides shown",
                "paragraphs": [
                    "The calendar shows daily income and expenses side by side rather than collapsing the month into one colour. A quiet week, a payday and an unusual Saturday become visible as a pattern of days, not just an average spread across thirty entries.",
                    "That daily view also makes the [monthly budget](page:budget-tracker) easier to read. When one date carries most of the month's spending, the calendar tells you why the budget line moved on that day instead of leaving you to guess."
                ]
            },
            {
                "eyebrow": "03 · Getting to the entry",
                "h2": "From a day to the exact purchase",
                "paragraphs": [
                    "Choose a date and the [daily list](page:expense-tracker) shows the entries recorded on it, with category, time, note, wallet and amount on each row. If you added a receipt photo or a short note at the time, that context is right there as well.",
                    "This is the argument for recording little details only when they help. A note such as 'gift for Sam' or a photo of a receipt can turn a date months later from a mystery into an answer, without slowing down the other twenty entries in the same week."
                ]
            },
            {
                "eyebrow": "04 · Reconciling a month",
                "h2": "Check the story against the category totals",
                "paragraphs": [
                    "The calendar and the [category statistics](page:where-did-the-money-go-category-statistics) answer different questions about the same records. Categories tell you which kind of spending grew; the calendar tells you when it happened and whether it was one event or a steady drift.",
                    "Reading both before a monthly review avoids a common mistake: cutting a whole category because of one unusual day. If the calendar shows a single spike, the category is probably fine."
                ]
            },
            {
                "eyebrow": "05 · Keeping it findable",
                "h2": "Why old records stay useful",
                "paragraphs": [
                    "Bookkeeping is only valuable if last month's records are still readable next year. TaSe keeps entries tied to their dates and supports exporting a date range as CSV when you want a portable copy.",
                    "With consistent [five-second entries](page:daily-expense-tracking-habit), the calendar becomes a quiet index of the year: not an audit trail for its own sake, but a way to answer a practical question in seconds."
                ]
            }
        ],
        "faq": [
            {
                "q": "What does TaSe's calendar show?",
                "a": "A calendar with daily income and expense totals, so each day in the month can be read at a glance and opened for its entries."
            },
            {
                "q": "Can I get back to a specific purchase from the calendar?",
                "a": "Yes. Choosing a date brings up the entries recorded on that day, including category, time, note, wallet and amount."
            },
            {
                "q": "Does the calendar include income as well as expenses?",
                "a": "Yes. Income and expenses are tracked together and shown separately on the calendar."
            },
            {
                "q": "How is the calendar different from category statistics?",
                "a": "Categories group spending by type; the calendar places it in time. Both read from the same ledger."
            }
        ],
        "related": [
            "spending-statistics",
            "expense-tracker",
            "where-did-the-money-go-category-statistics"
        ],
        "final": {
            "eyebrow": "TaSe · Calendar",
            "title": "Start from the day you remember.",
            "text": "Download TaSe and let the calendar lead you back to any entry."
        }
    },
    "csv-export-and-data-portability": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "January 1, 2027",
        "reading_time": "7 min read",
        "eyebrow": "Vlog · Your data",
        "title": "Export Your Bookkeeping Data as CSV and Move It Safely | TaSe",
        "description": "What a TaSe CSV export contains, how iCloud sync moves records to a new iPhone, and why portability matters for a personal ledger.",
        "keywords": "export expenses CSV, backup bookkeeping data, iCloud sync iPhone ledger, move expense records to new phone, TaSe",
        "h1": "Your ledger should\nnever be a hostage.",
        "lede": "A personal ledger is built from hundreds of small decisions. TaSe keeps those records on your device and in your iCloud, and lets you export a date range as CSV.",
        "card_title": "A portable copy of every entry",
        "card_text": "CSV export with the fields you recorded, plus iCloud sync for moving between your own devices.",
        "hero_screen": "trend",
        "hero_alt": "TaSe trend view showing monthly and annual income, expenses and comparison totals.",
        "key_points": [
            "TaSe can export a date range of records as a CSV file.",
            "Exports include type, category, currency, amount, wallet, tags and note.",
            "Records are stored on the device and, when iCloud is available, synced through your own iCloud account.",
            "A CSV export can also serve as a separate backup alongside iCloud sync."
        ],
        "sections": [
            {
                "eyebrow": "01 · Why portability",
                "h2": "A ledger is a long-term record",
                "paragraphs": [
                    "Expense records are boring right up until the day you need last year's numbers — for a move, a shared household, a tax conversation or simply a review of your own habits. A bookkeeping app that locks those entries inside a proprietary screen turns a personal record into a dependency.",
                    "TaSe treats portability as a normal feature. You can export a date range as a CSV file, with the fields you actually put into each record, rather than asking you to transcribe numbers from the [daily list](page:expense-tracker)."
                ]
            },
            {
                "eyebrow": "02 · What is inside",
                "h2": "The fields that come with each entry",
                "paragraphs": [
                    "A CSV export includes the record type, category, currency, amount, wallet, tags and note. Those are the same details carried by an entry in the app, so a spreadsheet can reconstruct the ledger without losing the context you added at the time.",
                    "That is also a reason to keep optional fields light but meaningful: a short note or a consistent wallet name makes an exported file much more readable months later. The [category statistics](page:spending-statistics) benefit from the same consistency."
                ]
            },
            {
                "eyebrow": "03 · Moving devices",
                "h2": "iCloud sync handles the new phone",
                "paragraphs": [
                    "Records are stored on your device and, when iCloud is available, synced through your own iCloud account. With iCloud sync enabled and the same Apple account on both devices, a new iPhone can pick up the same ledger without starting over.",
                    "A CSV export is a separate backup you can keep for yourself. Between the two, there is no TaSe account to create and no developer-side database holding your spending history. For the privacy details, the [privacy policy](page:privacy) spells out what is stored where."
                ]
            },
            {
                "eyebrow": "04 · Choosing a range",
                "h2": "Export the period you actually need",
                "paragraphs": [
                    "You can export a date range rather than being forced to take everything at once. A monthly export is a manageable file to check in a spreadsheet; an annual export is useful for a longer review or a personal archive.",
                    "If you want to verify that the numbers match what you saw in the app, compare the exported totals with the [monthly and annual trends](page:week-month-year-spending-review). Both read from the same records, so a difference usually points to the date range you selected."
                ]
            },
            {
                "eyebrow": "05 · A good habit",
                "h2": "Make an occasional copy part of the routine",
                "paragraphs": [
                    "Sync is convenient, and a periodic CSV copy is a simple second layer. You do not need to do it every week; once a month or before changing devices is enough for most people who keep a [daily expense log](page:expense-tracker).",
                    "Knowing that the data can leave in a standard format makes it easier to trust the app you use every day. The ledger stays yours, whether you read it in TaSe or in a spreadsheet."
                ]
            }
        ],
        "faq": [
            {
                "q": "Can I export my TaSe records?",
                "a": "Yes. TaSe can export a date range of records as a CSV file, including type, category, currency, amount, wallet, tags and note."
            },
            {
                "q": "Where are my records stored?",
                "a": "On your device and, when iCloud is available, in your own iCloud account. No TaSe account is required."
            },
            {
                "q": "Can I move my records to a new phone?",
                "a": "With iCloud sync enabled and the same Apple account on both devices, records can sync through iCloud. A CSV export is also available as a separate backup."
            },
            {
                "q": "Is a CSV export the same as iCloud sync?",
                "a": "No. iCloud sync keeps records current across your devices; a CSV export gives you a portable file for a chosen date range."
            }
        ],
        "related": [
            "expense-tracker",
            "spending-statistics",
            "privacy-first-offline-ledger"
        ],
        "final": {
            "eyebrow": "TaSe · Your data",
            "title": "Keep the records you made.",
            "text": "Download TaSe, record with confidence, and export your ledger whenever you want."
        }
    },
    "privacy-first-offline-ledger": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "January 1, 2027",
        "reading_time": "6 min read",
        "eyebrow": "Vlog · Privacy",
        "title": "No-Account Bookkeeping: How TaSe Stores Data | TaSe",
        "description": "Why TaSe needs no account, how on-device storage and personal iCloud sync work, and what never leaves your own accounts.",
        "keywords": "private expense tracker, offline bookkeeping app, no account budget app, iCloud private ledger, TaSe",
        "h1": "Your spending is\nnobody else's business.",
        "lede": "A ledger contains more than numbers: routines, places, habits. TaSe is designed so that record stays on your device and in your own iCloud.",
        "card_title": "No account, no developer-side collection",
        "card_text": "Records live on your device and sync through your own iCloud when enabled.",
        "hero_screen": "balance",
        "hero_alt": "TaSe balance view showing income, expenses and the month's balance inside the app.",
        "key_points": [
            "No TaSe account is required to start or keep using the app.",
            "Records are stored on your device first.",
            "When iCloud is available and enabled, sync runs through your own iCloud account.",
            "CSV export gives you a portable copy without involving a third-party service."
        ],
        "sections": [
            {
                "eyebrow": "01 · The sensitivity",
                "h2": "A spending log is personal by nature",
                "paragraphs": [
                    "Even without a single sensitive field, a dated list of purchases reveals a lot about a person's day. That is why a bookkeeping app should be explicit about where the data sits rather than hiding the answer behind a sign-in screen.",
                    "TaSe takes the simpler route: no TaSe account, no developer-side collection of your records, and storage that begins on your device. You can open the app and write the [first entry](page:daily-expense-tracking-habit) without creating an identity for a service you have never met."
                ]
            },
            {
                "eyebrow": "02 · On device first",
                "h2": "The phone is the home of the ledger",
                "paragraphs": [
                    "Records are stored on your device first. That means the app works as a personal ledger even if you never turn on sync, and your [daily list](page:expense-tracker), [budget](page:budget-tracker) and [statistics](page:spending-statistics) all read from that local store.",
                    "This is also why the app's Home Screen widgets read the same ledger: there is no separate cloud copy that has to be fetched before you can see today's numbers."
                ]
            },
            {
                "eyebrow": "03 · Your own iCloud",
                "h2": "Sync through an account you already own",
                "paragraphs": [
                    "When iCloud is available and enabled, TaSe syncs records through your own iCloud account. That keeps an iPhone and other devices consistent without introducing a separate TaSe account or a developer-run database of personal expenses.",
                    "If you prefer not to use iCloud, the local records still stand on their own. If you want an independent copy in your own files, a [CSV export](page:csv-export-and-data-portability) gives you one for any date range."
                ]
            },
            {
                "eyebrow": "04 · Notifications",
                "h2": "Reminders stay under system control",
                "paragraphs": [
                    "[Recurring records](page:periodic-bookkeeping) can remind you before the next payment date, but notifications require permission in iOS Settings. You choose whether to allow them and can turn them off without losing a single entry.",
                    "The same principle applies throughout: optional conveniences are opt-in, and the underlying ledger never depends on them."
                ]
            },
            {
                "eyebrow": "05 · The full detail",
                "h2": "Read the policy, not just the summary",
                "paragraphs": [
                    "This article is a plain-language guide to how TaSe handles data; the [privacy policy](page:privacy) is the place for the full terms. If you are comparing bookkeeping apps, the useful questions are simple: is an account required, where are the records stored, and can you take them with you?",
                    "TaSe's answers are intentionally short: no account, device and your own iCloud, and CSV export whenever you want it. That leaves the [monthly budget](page:monthly-budget-daily-allowance) and the entries themselves as the only things you need to think about."
                ]
            }
        ],
        "faq": [
            {
                "q": "Do I need an account to use TaSe?",
                "a": "No. TaSe does not require a TaSe account. Records are stored on your device and, when iCloud is available, synced through your own iCloud account."
            },
            {
                "q": "Does TaSe collect information about me?",
                "a": "TaSe does not require an account and does not collect information about you for developer-side bookkeeping databases; see the privacy policy for the full details."
            },
            {
                "q": "Can I use TaSe without iCloud?",
                "a": "Yes. Records are stored on the device first, so the ledger works locally. iCloud is only used to sync between your own devices when enabled."
            },
            {
                "q": "Can I keep my own copy outside the app?",
                "a": "Yes. You can export a date range as a CSV file at any time."
            }
        ],
        "related": [
            "privacy",
            "csv-export-and-data-portability",
            "daily-expense-tracking-habit"
        ],
        "final": {
            "eyebrow": "TaSe · Privacy",
            "title": "A ledger that stays yours.",
            "text": "Download TaSe and keep your everyday spending on your device and in your own iCloud."
        }
    },
    "wallets-notes-and-receipt-photos": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "January 1, 2027",
        "reading_time": "6 min read",
        "eyebrow": "Vlog · Details",
        "title": "When to Add Wallets, Notes and Receipt Photos to an Entry | TaSe",
        "description": "Which optional details actually make a bookkeeping entry more useful later, and how to add them without slowing down daily recording.",
        "keywords": "wallet bookkeeping, receipt photo expense app, expense notes, track spending by payment method, TaSe",
        "h1": "Extra detail, only\nwhen it earns its place.",
        "lede": "TaSe makes notes, wallet names and receipt photos optional for a reason: the fastest entry is the one you will still be making next month.",
        "card_title": "Optional fields that pay off later",
        "card_text": "A wallet, a short note or a receipt photo can turn an ordinary line into an answer months from now.",
        "hero_screen": "entry",
        "hero_alt": "TaSe entry screen showing the amount keypad, category grid and optional note, wallet and photo fields.",
        "key_points": [
            "Notes, receipt photos, wallets, dates and budget links are optional on every entry.",
            "Any entry can be edited later to add details you skipped at the moment of purchase.",
            "Each row in the daily list shows its category, time, note, wallet and amount.",
            "CSV export carries wallet, tags and note alongside category, currency and amount."
        ],
        "sections": [
            {
                "eyebrow": "01 · The balance",
                "h2": "Detail is useful, until it becomes a chore",
                "paragraphs": [
                    "Bookkeeping advice often pushes in two directions at once: record everything instantly, and capture every possible detail. In practice, those two goals collide at the checkout counter. TaSe resolves the conflict by separating the required fields from the optional ones.",
                    "The [entry screen](page:expense-tracker) starts with an amount and a category grid. From there you can add a note, a photo of the receipt, the wallet you paid from, the date or the budget it belongs to — or save immediately and come back later."
                ]
            },
            {
                "eyebrow": "02 · Wallets",
                "h2": "A wallet name answers a different question",
                "paragraphs": [
                    "Categories answer what the money was for; wallets answer what it was paid from. That distinction is handy when different cards, cash or accounts are in play, and each row in the [daily list](page:daily-expense-tracking-habit) carries the wallet beside the amount.",
                    "You do not need a wallet for every coffee. Use one consistently for the payments where the source matters, and the [calendar and daily totals](page:spending-statistics) stay just as readable."
                ]
            },
            {
                "eyebrow": "03 · Notes",
                "h2": "Short notes beat perfect descriptions",
                "paragraphs": [
                    "A note does not need to be a sentence. Two or three words — a person's name, a trip, a repair — are often enough to identify a purchase months later. Because notes appear on the daily row, they also make the [category statistics](page:where-did-the-money-go-category-statistics) easier to interpret when you drill into a total.",
                    "Notes travel with the [CSV export](page:csv-export-and-data-portability) as well, so a short habit made in the app keeps its meaning in a spreadsheet."
                ]
            },
            {
                "eyebrow": "04 · Receipt photos",
                "h2": "Photograph the receipts that matter",
                "paragraphs": [
                    "A receipt photo is most valuable when the amount or the details may be questioned later: a large purchase, a work expense, a return, a warranty. Attaching it at the moment you pay avoids the familiar search through a pocket or an email inbox weeks later.",
                    "Photos are optional on an entry, so they never slow down routine spending. The same applies to the budget link: when a payment belongs to a specific budget, attaching it keeps the [monthly budget](page:monthly-budget-daily-allowance) more accurate without extra bookkeeping."
                ]
            },
            {
                "eyebrow": "05 · Editing",
                "h2": "Save now, refine when you have a moment",
                "paragraphs": [
                    "Every entry can be edited later, including its category, amount, wallet, date and note. That makes 'rough now, complete later' a legitimate workflow rather than a compromise: capture the amount at the till, add the receipt photo when you get home.",
                    "The one rule worth keeping is consistency on the fields you rely on. Pick a small set of categories and wallet names you will actually use, and let the rest stay optional."
                ]
            }
        ],
        "faq": [
            {
                "q": "Which fields are required to save an entry?",
                "a": "An amount and a category are enough. Notes, photos, wallets, dates and budget links are optional."
            },
            {
                "q": "Can I add a receipt photo after saving an entry?",
                "a": "Yes. Entries can be edited later to add or change a photo, note, wallet, category, amount or date."
            },
            {
                "q": "Where can I see the details I added?",
                "a": "Category, time, note, wallet and amount appear on each row of the daily list, and the full entry keeps the photo and other fields."
            },
            {
                "q": "Are notes and wallets included in CSV export?",
                "a": "Yes. A CSV export includes type, category, currency, amount, wallet, tags and note."
            }
        ],
        "related": [
            "expense-tracker",
            "daily-expense-tracking-habit",
            "csv-export-and-data-portability"
        ],
        "final": {
            "eyebrow": "TaSe · Details",
            "title": "Record fast, remember clearly.",
            "text": "Download TaSe and add only the details that will still matter next month."
        }
    },
    "week-month-year-spending-review": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "January 1, 2027",
        "reading_time": "7 min read",
        "eyebrow": "Vlog · Review",
        "title": "How to Do a Weekly, Monthly and Yearly Spending Review | TaSe",
        "description": "A simple review routine using TaSe's seven-day, monthly and annual trends, previous-period comparisons and budget pace.",
        "keywords": "monthly spending review, yearly expense trends, weekly budget check, spending comparison, TaSe",
        "h1": "Look back without\nturning it into a chore.",
        "lede": "A review is not an audit. It is a few minutes with the right windows open, asking what the numbers say before the next week begins.",
        "card_title": "Seven days, a month and a year from one ledger",
        "card_text": "Trends with the previous period beside them, plus a budget pace you can read in context.",
        "hero_screen": "trend",
        "hero_alt": "TaSe trend view with recent days, monthly and annual comparisons of income and expenses.",
        "key_points": [
            "TaSe shows the recent seven days, the current week, monthly and annual trends.",
            "Monthly and annual views place the previous period beside the current one.",
            "Category totals and the calendar provide the detail behind a trend line.",
            "Recurring commitments can be reviewed separately so regular bills do not blur the picture."
        ],
        "sections": [
            {
                "eyebrow": "01 · The weekly check",
                "h2": "Seven days is short enough to act on",
                "paragraphs": [
                    "A weekly review is a small course correction, not a verdict. TaSe's recent seven days and current week views show whether spending is following the [daily allowance](page:monthly-budget-daily-allowance) or drifting in one direction, while there is still time to adjust the days ahead.",
                    "Keep this check brief. Scan the total, glance at the [category totals](page:spending-statistics), and note one thing worth knowing. A weekly habit that takes two minutes survives; a weekly report that takes an hour does not."
                ]
            },
            {
                "eyebrow": "02 · The monthly view",
                "h2": "Compare this month with the one before",
                "paragraphs": [
                    "Monthly trends in TaSe put the previous period beside the current one, which answers a more useful question than a raw total: is this month different, and by how much? A higher number is easy to read when you can see whether it came from one planned expense or a general rise.",
                    "The [budget pace](page:budget-tracker) adds the second axis. If the month is ahead of the budget, category statistics explain where; if it is behind, there is no need to invent a problem that is not there."
                ]
            },
            {
                "eyebrow": "03 · The yearly view",
                "h2": "Step back far enough to see the pattern",
                "paragraphs": [
                    "Annual trends smooth out the unusual weeks. Seasonal costs, holidays and one-off purchases stop looking like a broken routine when they sit inside twelve months of records. Income and expenses can be viewed together or separately, so the year reads as a balance rather than a single spending line.",
                    "This is also the right window for checking [recurring records](page:subscriptions-and-installments-ledger). A subscription that seemed trivial month by month becomes obvious when twelve months of deductions are added up in one place."
                ]
            },
            {
                "eyebrow": "04 · Following the line back",
                "h2": "Every number has entries behind it",
                "paragraphs": [
                    "A review only leads to a decision if you can trust what produced the number. From a trend, drill into [category statistics](page:spending-statistics) and then into the individual entries; or start from the [calendar](page:calendar-and-daily-totals) if you remember a specific date.",
                    "Because all of these views read from the same [daily ledger](page:daily-expense-tracking-habit), there is no reconciliation step between them. What changed in the trend changed in the entries, and vice versa."
                ]
            },
            {
                "eyebrow": "05 · A portable record",
                "h2": "Keep a copy of the year you reviewed",
                "paragraphs": [
                    "If a yearly review produces a note or a plan, you may also want a file you can keep outside the app. A [CSV export](page:csv-export-and-data-portability) of the period gives you the records in a standard format, with the categories, wallets and notes intact.",
                    "The point of looking back is not to judge past spending. It is to make the next week, month and year a little more legible before they happen."
                ]
            }
        ],
        "faq": [
            {
                "q": "Which time periods does TaSe show in trends?",
                "a": "Recent days, the current week, monthly and annual trend views, plus a calendar with daily totals."
            },
            {
                "q": "Can I compare one month with the previous month?",
                "a": "Yes. Monthly and annual trend views show the previous period beside the current one."
            },
            {
                "q": "Do trend charts include income?",
                "a": "Yes. Income and expenses are tracked together, and the views can show income, expenses or both."
            },
            {
                "q": "Can I export the period I reviewed?",
                "a": "Yes. TaSe can export any date range as a CSV file."
            }
        ],
        "related": [
            "spending-statistics",
            "budget-tracker",
            "where-did-the-money-go-category-statistics"
        ],
        "final": {
            "eyebrow": "TaSe · Review",
            "title": "Make sense of the month.",
            "text": "Download TaSe and keep weekly, monthly and yearly views in one calm ledger."
        }
    }
})
