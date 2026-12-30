# -*- coding: utf-8 -*-
"""English copy for the MoAppDev site.

Facts come from MoAppDev 3.0.1: the App Store Connect API key setup, the sales
report overview, the per-app detail tabs, the downloads, redownloads and
updates breakdown, the region views, the trends charts and the widget. No
prices or review counts are asserted.
"""

UI = {
    "skip": "Skip to content",
    "brand_home": "MoAppDev home",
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
    "final_eyebrow": "Open the report",
    "final_title": "Sales, without the spreadsheet.",
    "final_text": "Download MoAppDev, add your App Store Connect key, and read the day in one screen.",
    "footer_tagline": "An App Store Connect sales reader for iPhone, iPad and Mac: revenue, downloads, updates, in-app purchases and the trends behind them.",
    "footer_explore": "Explore",
    "footer_legal": "Help",
    "rights": "© 2026 MoAppDev. All rights reserved.",
    "breadcrumb": "Breadcrumb",
    "updated_label": "Updated",
}

PAGES = {}

PAGES["home"] = {
    "title": "MoAppDev — Sales and trends for App Store Connect",
    "description": "Read App Store Connect sales reports on iPhone, iPad and Mac: revenue, downloads, updates and in-app purchases per app, with trends, regions and a daily widget.",
    "keywords": "MoAppDev, App Store Connect app, sales reports app, app revenue tracker, app downloads tracker, App Store Connect API, developer widget",
    "eyebrow": "Developer tool",
    "h1": "Your sales reports,\n*readable at a glance.*",
    "lede": "MoAppDev connects to App Store Connect with your own API key, pulls the sales reports Apple already generates, and lays out each app's revenue, downloads, updates and in-app purchases in one place.",
    "hero_points": [
        "Works with the App Store Connect API",
        "Every app in the report, on one screen",
        "Day, week and month periods",
        "Trends, regions and a Home Screen widget",
    ],
    "hero_secondary": "See what MoAppDev shows",
    "hero_screen": "overview",
    "hero_alt": "MoAppDev overview with total revenue, downloads and updates above per-app cards for the last seven days.",
    "hero_badge": "Sales at a glance",
    "hero_icon": "chart",
    "strip": ["Revenue", "Downloads", "Updates", "IAP", "Regions", "Widget"],
    "features_intro": {
        "eyebrow": "Inside MoAppDev",
        "title": "Three ways to read the same report.",
        "text": "The overview answers what happened today; the app detail answers what happened to one app; the downloads view answers where it happened.",
    },
    "features": [
        {
            "icon": "chart",
            "kicker": "01 · Overview",
            "title": "The whole account, one screen",
            "text": "Total revenue, downloads and updates for the chosen period, then a card for every app with its own numbers and change.",
            "link": "sales-overview",
            "link_label": "Explore the overview",
        },
        {
            "icon": "wallet",
            "kicker": "02 · App detail",
            "title": "One app, every angle",
            "text": "Revenue, downloads, updates, in-app purchases and regions, with tabs for the overview, each metric, devices and trends.",
            "link": "app-detail",
            "link_label": "Explore the app detail",
        },
        {
            "icon": "grid",
            "kicker": "03 · Downloads and updates",
            "title": "Where the installs come from",
            "text": "First-time downloads, redownloads and updates are kept apart, with a country map and a ranked list beneath them.",
            "link": "downloads-updates",
            "link_label": "Explore downloads",
        },
    ],
    "gallery": {
        "eyebrow": "A look inside",
        "title": "Overview, app detail, downloads.",
        "text": "Real screens from the app: the seven-day overview, one app's summary and its downloads breakdown.",
        "items": [
            {"screen": "overview", "kicker": "Overview", "title": "Seven days, every app.", "alt": "MoAppDev seven-day overview with total revenue, downloads and updates and per-app cards."},
            {"screen": "app-detail", "kicker": "App detail", "title": "One app, its totals and regions.", "alt": "MoAppDev app detail with total revenue, downloads, updates, IAP transactions and regions."},
            {"screen": "downloads", "kicker": "Downloads", "title": "A map of where it landed.", "alt": "MoAppDev downloads tab with total downloads, daily average, countries and a ranked country list."},
        ],
    },
    "values": {
        "eyebrow": "The approach",
        "title": "A report reader, not another dashboard.",
        "text": "Apple already produces the numbers. MoAppDev's job is to fetch them, group them by app and get out of the way.",
        "items": [
            {"title": "The source is Apple", "text": "The app reads the Sales Reports that App Store Connect generates, so the numbers match what the developer account already shows."},
            {"title": "Keys stay local", "text": "The issuer ID, key ID, private key and vendor number are stored in the local keychain. Sales data is kept on the device."},
            {"title": "Built for a quick look", "text": "A period selector, a date stepper and a refresh button. The answer is usually one glance away."},
        ],
    },
    "trust": {
        "eyebrow": "Your data",
        "title": "Credentials stay in the keychain.",
        "text": "MoAppDev talks to App Store Connect with the API key you create, and it keeps that key and the downloaded reports on your device instead of a developer server.",
        "points": [
            {"title": "Stored locally", "text": "The issuer ID, key ID, private key and vendor number are saved in the local keychain, not in iCloud."},
            {"title": "Requests to Apple", "text": "Sales reports are requested directly from App Store Connect, and the app shows a message when the daily request quota is used up."},
            {"title": "No account", "text": "There is no MoAppDev sign-in. The Apple developer account you already have is the only account involved."},
        ],
        "link_label": "Read the privacy policy",
    },
    "faq": [
        {
            "q": "Where do the reports come from?",
            "a": "From the App Store Connect API, using the Sales Reports Apple generates for your developer account. The app does not estimate or model the numbers.",
        },
        {
            "q": "What do I need to set it up?",
            "a": "An App Store Connect API key with the Admin or Sales and Reports role, and your vendor number from the Payments and Financial Reports section.",
        },
        {
            "q": "Are the credentials uploaded?",
            "a": "No. The issuer ID, key ID, private key and vendor number are stored in the local keychain, and sales data stays on the device.",
        },
        {
            "q": "Is there a widget?",
            "a": "Yes. A Home Screen widget shows the daily sales summary, and the Mac app brings the same reports to the desktop.",
        },
    ],
    "faq_title": "A few practical questions",
    "final": {
        "eyebrow": "Start with a key",
        "title": "See the day in one screen.",
        "text": "Download MoAppDev, add your API key and vendor number, and pull the first report.",
    },
}

PAGES["sales-overview"] = {
    "title": "App Store Connect Sales Overview by Day | MoAppDev",
    "description": "See total revenue, downloads and updates for one day, a week, 30 days, this week or this month, then every app's own numbers on the same screen.",
    "keywords": "App Store Connect sales overview, app sales report, daily revenue, app downloads report, MoAppDev",
    "eyebrow": "Sales overview",
    "h1": "The day, the week, the month. One screen.",
    "lede": "The overview is the first screen after a refresh. It totals the period, then breaks the same period down app by app, so the account and its parts sit together.",
    "quick": [
        "One day, seven days, 30 days, this week or this month.",
        "Total revenue, downloads and updates for the period.",
        "A card per app with revenue, downloads, updates and IAP.",
    ],
    "hero_screen": "overview",
    "hero_alt": "MoAppDev overview with period tabs, total revenue, downloads and updates and per-app cards.",
    "section_screen": "app-detail",
    "section_alt": "MoAppDev app detail with total revenue, downloads, updates, IAP transactions and regions.",
    "section_caption": "Tapping a card opens the same period for one app.",
    "sections": [
        {
            "eyebrow": "The source",
            "h2": "Apple's reports, read as they are.",
            "paragraphs": [
                "MoAppDev uses the App Store Connect API to request the Sales Reports that Apple already prepares for the developer account. A key is created in App Store Connect under Users and Access, with the Admin or Sales and Reports role, and the vendor number comes from the financial reports.",
                "Because the source is the report itself, the totals are the ones the account already uses. The app groups them; it does not estimate them.",
            ],
        },
        {
            "eyebrow": "The period",
            "h2": "Five ranges and two arrows.",
            "paragraphs": [
                "The period selector offers one day, seven days, 30 days, this week and this month. The arrows move to the previous or next day, and the refresh button fetches the latest report.",
                "Each card shows the change against the previous period, so a flat day and a falling week are told apart without opening a chart.",
            ],
        },
        {
            "eyebrow": "The cards",
            "h2": "Every app with the same four numbers.",
            "paragraphs": [
                "Each app card keeps revenue, downloads, updates and in-app purchase transactions in the same order. The arrangement makes it easy to compare an app against its own last week and against the other apps in the account.",
                "In-app purchases are counted separately because a download and a purchase tell different stories. Both are visible on the overview, before opening an app.",
            ],
            "bullets": [
                "Period totals for the whole account.",
                "A uniform card for every app in the report.",
                "In-app purchases beside downloads and updates.",
            ],
        },
    ],
    "faq": [
        {
            "q": "Which period is selected first?",
            "a": "The app opens on a period that shows recent days. Use the selector to switch to one day, seven days, 30 days, this week or this month.",
        },
        {
            "q": "Why does a card show zero revenue?",
            "a": "The sales report only contains what Apple has generated for that period. An app without sales, or a period that Apple has not reported yet, shows zero rather than an estimate.",
        },
        {
            "q": "Can I move to another day?",
            "a": "Yes. The date arrows move to the previous or next day. The refresh button fetches the newest report.",
        },
    ],
    "faq_title": "About the overview",
    "related": ["app-detail", "downloads-updates"],
    "nav_label": "Sales overview",
    "card_title": "Sales overview",
    "card_text": "Period totals, then every app with the same four numbers.",
    "updated": "2026-12-30",
    "final": {
        "eyebrow": "Read the totals",
        "title": "Start with the account.",
        "text": "Download MoAppDev and open the first sales report on the overview.",
    },
}

PAGES["app-detail"] = {
    "title": "One App's Revenue, Downloads and Regions | MoAppDev",
    "description": "Open any app for total revenue, downloads, updates, in-app purchases and regions, with tabs for each metric, devices and daily, weekly or monthly trends.",
    "keywords": "app revenue detail, app downloads detail, IAP transactions, revenue by region, app trends, MoAppDev",
    "eyebrow": "App detail",
    "h1": "One app, from every angle it has.",
    "lede": "The overview tells you which app moved. The detail screen tells you why: the same period, split into revenue, downloads, updates, purchases and regions.",
    "quick": [
        "Overview, Revenue, Downloads, Devices and Trends tabs.",
        "Totals with the change against the last period.",
        "In-app purchases and the top regions by revenue.",
    ],
    "hero_screen": "app-detail",
    "hero_alt": "MoAppDev app detail with the app header, Overview, Revenue, Downloads, Devices and Trends tabs, total revenue, downloads, updates, IAP transactions and regions.",
    "section_screen": "overview",
    "section_alt": "MoAppDev overview with per-app cards, each with revenue, downloads, updates and IAP.",
    "section_caption": "The card in the overview opens this screen for the same period.",
    "sections": [
        {
            "eyebrow": "The tabs",
            "h2": "The summary first, the detail one tap away.",
            "paragraphs": [
                "An app opens on its overview: the icon, the date range, and five tabs across the top for Overview, Revenue, Downloads, Devices and Trends. Switching tabs keeps the app and the period in place.",
                "The summary keeps the four numbers together: revenue, downloads, updates and in-app purchase transactions. Each one can then be opened on its own tab when the total is not enough.",
            ],
        },
        {
            "eyebrow": "The comparison",
            "h2": "A total is only useful with a before.",
            "paragraphs": [
                "The revenue card shows the total for the period and the change against the previous one. A green figure and a red figure describe different weeks, and the same card makes that visible without a chart.",
                "Below the four numbers, the regions summary lists the top regions by revenue. It is the quickest way to see whether a change came from one storefront or from everywhere at once.",
            ],
        },
        {
            "eyebrow": "The trends",
            "h2": "Daily, weekly and monthly.",
            "paragraphs": [
                "The Trends tab keeps the longer view: daily revenue, daily downloads, daily updates and daily in-app purchase trends, with weekly and monthly variants for the same metrics.",
                "Those charts are built from the same reports as the totals, so a spike on a chart can be traced back to the day it happened rather than to a separate export.",
            ],
            "bullets": [
                "Five tabs for one app and one period.",
                "Change against the previous period on the total.",
                "Top regions by revenue and trend charts.",
            ],
        },
    ],
    "faq": [
        {
            "q": "What does the Devices tab show?",
            "a": "The device split for the same app and period, alongside the other tabs, so the numbers can be read by device without leaving the app.",
        },
        {
            "q": "Can I see in-app purchases for one app?",
            "a": "Yes. In-app purchase transactions are one of the four totals on the app overview, and they have their own place in the detail and trend views.",
        },
        {
            "q": "Which regions are listed?",
            "a": "The regions with revenue in the selected period, ordered by revenue. The downloads tab has its own country list and map.",
        },
    ],
    "faq_title": "About app detail",
    "related": ["sales-overview", "downloads-updates"],
    "nav_label": "App detail",
    "card_title": "App detail",
    "card_text": "Revenue, downloads, purchases, regions and trends for one app.",
    "updated": "2026-12-30",
    "final": {
        "eyebrow": "Open one app",
        "title": "Find out what moved.",
        "text": "Download MoAppDev and open an app from the overview to read its detail.",
    },
}

PAGES["downloads-updates"] = {
    "title": "Downloads, Redownloads and Updates by Country | MoAppDev",
    "description": "Keep first-time downloads, redownloads and updates apart, see the daily average and country count, and read the map and ranking behind the numbers.",
    "keywords": "app downloads by country, redownloads, app updates report, App Store Connect downloads, MoAppDev",
    "eyebrow": "Downloads and updates",
    "h1": "Where the installs actually landed.",
    "lede": "A download total hides three different events. MoAppDev keeps first-time downloads, redownloads and updates separate, then shows the countries behind them.",
    "quick": [
        "Downloads, redownloads and updates as separate views.",
        "Total, daily average and country count.",
        "A country map and a ranked list.",
    ],
    "hero_screen": "downloads",
    "hero_alt": "MoAppDev downloads tab with total downloads, daily average, countries, a country bubble map and the top countries list.",
    "section_screen": "app-detail",
    "section_alt": "MoAppDev app detail with the Downloads tab selected and the summary numbers above.",
    "section_caption": "The same app and period, cut by the kind of download.",
    "sections": [
        {
            "eyebrow": "The three events",
            "h2": "A new install is not an update.",
            "paragraphs": [
                "The Downloads tab splits the period into Downloads, Redownloads and Updates, each with its own subtotal. A week of strong updates and a week of new users look different once the three are separated.",
                "The summary above the list keeps total downloads, the daily average and the number of countries for the selected view, so the size of the period is clear before the detail.",
            ],
        },
        {
            "eyebrow": "The map",
            "h2": "Bubbles first, ranks second.",
            "paragraphs": [
                "The country map places a bubble on each country with activity in the period; the bubble carries the count, so the shape of the week is visible before reading any list.",
                "Underneath, the top countries are ranked with a bar for each one. The ranking answers the follow-up question the map raises: which market is doing the work.",
            ],
        },
        {
            "eyebrow": "The use",
            "h2": "A release week, read properly.",
            "paragraphs": [
                "After a release, updates climb first and downloads follow. Keeping them apart shows whether a spike came from existing users updating or from new users arriving, which is the difference between a maintenance release and a launch.",
                "The daily average sits beside the total for the same reason: a single large day and a steady week can end with the same number.",
            ],
            "bullets": [
                "Downloads, redownloads and updates kept apart.",
                "Total, daily average and countries.",
                "Country map and ranked country list.",
            ],
        },
    ],
    "faq": [
        {
            "q": "What is a redownload?",
            "a": "A download by someone who already owns the app. It is counted separately from a first-time download, so the two are not mixed into one total.",
        },
        {
            "q": "Does the map show every country?",
            "a": "The map shows the countries with activity in the selected period. The ranked list below it shows the top countries with their counts.",
        },
        {
            "q": "Is the daily average based on the period?",
            "a": "Yes. The daily average is calculated for the selected view and period, next to the total and the country count.",
        },
    ],
    "faq_title": "About downloads",
    "related": ["sales-overview", "app-detail"],
    "nav_label": "Downloads",
    "card_title": "Downloads and updates",
    "card_text": "New installs, redownloads and updates, with a country map.",
    "updated": "2026-12-30",
    "final": {
        "eyebrow": "Look at the map",
        "title": "See where it landed.",
        "text": "Download MoAppDev and open the downloads tab for the last seven days.",
    },
}

PAGES["support"] = {
    "title": "MoAppDev Support — API Keys and Common Questions",
    "description": "Set up an App Store Connect API key, fix a missing vendor number or an empty report, understand the request quota and find where credentials are stored.",
    "keywords": "MoAppDev support, App Store Connect API key, vendor number, sales report empty, request quota",
    "eyebrow": "Support",
    "h1": "A real person reads the mail.",
    "lede": "If a key, a report or a widget is not behaving, write to the developer. Include the app version, the platform, and what the overview showed at the time.",
    "contact_eyebrow": "Contact",
    "contact_title": "Tell us what happened.",
    "contact_text": "Email is the support channel for MoAppDev. A screenshot of the error helps. Please do not send the private key or the full issuer ID in an email.",
    "sections": [
        {
            "h2": "Creating the API key",
            "paragraphs": [
                "In App Store Connect, open Users and Access, then Integrations, and create a key with the Admin or Sales and Reports role. MoAppDev needs the issuer ID, the key ID and the .p8 private key, together with the vendor number from the financial reports.",
                "The fields are checked before saving: the issuer ID must look like a UUID, the key ID must be ten letters or digits, and the vendor number must contain digits only. The private key is stored in the local keychain.",
            ],
        },
        {
            "h2": "Empty reports and quotas",
            "paragraphs": [
                "If a period is empty, change the date range or wait for App Store Connect to generate the report. If the app reports that today's request quota is used up, try again later; the quota belongs to the API key, not to MoAppDev.",
                "Clearing the local cache deletes the downloaded report data and fetches it again the next time the app opens.",
            ],
        },
    ],
    "faq": [
        {
            "q": "Why does the app say the vendor number is missing?",
            "a": "The vendor number is required for sales reports. Copy it from the Payments and Financial Reports section of App Store Connect and enter it with digits only.",
        },
        {
            "q": "Why is a report empty?",
            "a": "The report may not exist yet for that period, or the key may not have access to that account. Try another date range, then check the key's role in App Store Connect.",
        },
        {
            "q": "What happens when the request quota runs out?",
            "a": "The App Store Connect API limits requests per day. The app shows a message and the report can be fetched again after the quota resets.",
        },
        {
            "q": "Where are my credentials stored?",
            "a": "In the local keychain. They are not uploaded and not synced through iCloud. The downloaded sales data stays on the device as well.",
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
    "title": "MoAppDev Privacy Policy",
    "description": "How MoAppDev handles App Store Connect credentials and sales data: kept in the local keychain and on the device, requested from Apple, never uploaded.",
    "keywords": "MoAppDev privacy, App Store Connect API key, keychain, sales data privacy",
    "eyebrow": "Privacy",
    "h1": "The key and the report stay with you.",
    "lede": "MoAppDev reads sales reports that belong to your developer account. This page explains where the key goes, where the data goes, and what this website does.",
    "updated": "2026-12-30",
    "website_notice": {
        "title": "About this website",
        "paragraphs": [
            "This website is a static site. It does not set advertising or analytics cookies, does not load third-party scripts, and does not ask you to create an account. The hosting provider may process ordinary technical logs, such as the requested page and the time of the request, to serve and protect the site.",
            "The only direct contact channel is email. If you write to support, your message is handled by the mail providers involved in sending and receiving it.",
        ],
    },
    "blocks": [
        {"type": "heading", "text": "What MoAppDev stores"},
        {"type": "paragraph", "text": "MoAppDev stores the App Store Connect issuer ID, key ID, private key and vendor number, together with the sales reports it downloads and the settings you choose. The credentials are kept in the local keychain; the reports are kept in the app's local storage."},
        {"type": "paragraph", "text": "The app does not create a MoAppDev account and does not collect information about you for advertising, profiling or sale."},
        {"type": "heading", "text": "Requests to Apple"},
        {"type": "paragraph", "text": "Reports are requested directly from the App Store Connect API using the key you created. The app does not send the key or the reports to a developer-operated server. Apple may apply its own request quotas to the key."},
        {"type": "heading", "text": "iCloud and widgets"},
        {"type": "paragraph", "text": "The credentials are not written to iCloud. The widget reads the sales summary the app has already stored, so it can show the daily numbers without asking for the key again."},
        {"type": "heading", "text": "Deleting data"},
        {"type": "paragraph", "text": "An API key can be deleted in the app's key management screen. Clearing the cache removes the downloaded reports. Deleting the app removes its local data."},
        {"type": "heading", "text": "Contact"},
        {"type": "paragraph", "text": "Questions about privacy can be sent to knowtimefeeback@163.com."},
    ],
}
