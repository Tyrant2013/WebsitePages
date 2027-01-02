# -*- coding: utf-8 -*-
"""Music-list 官網繁體中文文案。

事實來自 Music-list 1.1.2：帶日期與星期的大號數字時鐘、專輯封面模糊背景、
Apple Music 連線與播放控制、最近播放與推薦歌單、Default 與 Colorful 兩種
小工具及三種尺寸、一次性買斷會員。不寫價格與評分。
"""

UI = {
    "skip": "跳到正文",
    "brand_home": "Music-list 首頁",
    "primary_nav": "主導航",
    "language": "語言",
    "home": "首頁",
    "features": "功能",
    "support": "支援",
    "privacy": "隱私",
    "store_kicker": "下載於",
    "store_label": "App Store",
    "learn_more": "瞭解更多",
    "quick_answer": "一句話概括",
    "faq_eyebrow": "常見問題",
    "faq_title": "你可能想知道",
    "related_title": "繼續瞭解",
    "final_eyebrow": "放上桌面",
    "final_title": "時間與音樂，同一屏。",
    "final_text": "下載 Music-list，連線 Apple Music，讓時鐘接管這塊螢幕。",
    "footer_tagline": "一塊會播放 Apple Music 的 iPhone 數字時鐘，並用小工具把當前歌曲與播放控制留在主螢幕。",
    "footer_explore": "瀏覽",
    "footer_legal": "幫助",
    "rights": "© 2026 Music-list. 保留所有權利。",
    "breadcrumb": "麵包屑導航",
    "updated_label": "更新於",
}

PAGES = {}

PAGES["home"] = {
    "title": "Music-list — 會播放 Apple Music 的數字時鐘",
    "description": "大號數字時鐘顯示日期、星期與當前歌曲，兩種風格的主螢幕小工具自帶播放控制，不開啟應用也能切歌。",
    "keywords": "Music-list, 翻頁時鐘, 數字時鐘, Apple Music 小工具, 音樂小工具, iPhone 時鐘",
    "eyebrow": "時鐘與音樂",
    "h1": "桌上的時鐘，\n*手邊的音樂。*",
    "lede": "Music-list 用一塊大號數字時鐘佔滿螢幕，顯示日期與正在播放的歌曲，再把同一套控制放進主螢幕小工具。",
    "hero_points": [
        "帶日期與星期的數字時鐘",
        "同一屏上的 Apple Music 播放",
        "兩種風格、三種尺寸的小工具",
        "當前封面決定背景顏色",
    ],
    "hero_secondary": "看看 Music-list 顯示什麼",
    "hero_screen": "clock",
    "hero_alt": "Music-list 時鐘介面：大號數字時間、日期與星期、當前歌曲與播放控制。",
    "hero_badge": "時鐘與控制",
    "hero_icon": "clock",
    "strip": ["時鐘", "小工具", "Apple Music", "歌單", "喜歡", "會員"],
    "features_intro": {
        "eyebrow": "走進 Music-list",
        "title": "一塊時鐘、一個小工具、一個播放器。",
        "text": "時鐘介面是讓應用一直開著的理由，小工具是讓你關掉它的理由，播放器把兩者連在一起。",
    },
    "features": [
        {
            "icon": "clock",
            "kicker": "01 · 時鐘",
            "title": "隔著房間也能看清的數字",
            "text": "日期、星期與逐秒跳動的翻牌式時間，背景由當前專輯封面模糊而成。",
            "link": "flip-clock",
            "link_label": "瞭解時鐘",
        },
        {
            "icon": "widget",
            "kicker": "02 · 小工具",
            "title": "控制離開應用",
            "text": "Default 與 Colorful 兩種風格，小、中、大三種尺寸，都帶著當前歌曲與播放控制。",
            "link": "music-widget",
            "link_label": "瞭解小工具",
        },
        {
            "icon": "note",
            "kicker": "03 · Apple Music",
            "title": "一次點選：播放、切歌或喜歡",
            "text": "播放與暫停、上一首與下一首、喜歡當前歌曲，音符圖示背後還有最近播放與推薦歌單。",
            "link": "now-playing",
            "link_label": "瞭解播放",
        },
    ],
    "gallery": {
        "eyebrow": "介面一覽",
        "title": "錶盤、小工具、連線頁。",
        "text": "來自應用的真實介面：時鐘表盤、主螢幕小工具，以及 Apple Music 連線頁。",
        "items": [
            {"screen": "clock", "kicker": "時鐘", "title": "大號數字、日期與星期。", "alt": "Music-list 時鐘介面，大號數字時間、日期與星期、當前歌曲與控制按鈕。"},
            {"screen": "widgets", "kicker": "小工具", "title": "主螢幕上的中號與小號。", "alt": "iPhone 主螢幕，中號 Music-list 小工具顯示封面與控制，下方是小號方形元件。"},
            {"screen": "connect", "kicker": "連線", "title": "通往 Apple Music 的門。", "alt": "Music-list 連線頁，請求訪問音樂資料庫，並提供音樂按鈕。"},
        ],
    },
    "values": {
        "eyebrow": "設計取捨",
        "title": "一臺剛好能放歌的桌面時鐘。",
        "text": "Music-list 不是資料庫管理器。它是一塊可以立在桌上的時鐘，帶著足夠維持房間氣氛的播放控制。",
        "items": [
            {"title": "先可讀", "text": "時間是螢幕上最大的元素，日期與星期隨後，音樂在下方。"},
            {"title": "一種背景", "text": "當前封面被模糊後鋪在時鐘背後，螢幕隨歌曲變化，又不遮住數字。"},
            {"title": "控制在手邊", "text": "同一套播放控制出現在主螢幕小工具上，暫停不必先開啟應用。"},
        ],
    },
    "pro": {
        "eyebrow": "Music-list 會員",
        "title": "一次買斷，不是訂閱。",
        "text": "會員購買之前可以先試用；試用用完後，播放與小工具會要求完成 App Store 購買頁所示的一次性買斷。",
        "bullets": [
            "一次性買斷",
            "試用結束後繼續播放與使用小工具",
            "在新裝置上用同一 Apple 賬戶恢復購買",
        ],
        "link_label": "在 App Store 檢視 Music-list",
        "icon": "spark",
    },
    "trust": {
        "eyebrow": "你的資料",
        "title": "音樂仍然由 Apple Music 管理。",
        "text": "Music-list 透過 Apple 的 MusicKit 讀取當前播放佇列，讓時鐘、小工具與控制保持同步。沒有 Music-list 賬號。",
        "points": [
            {"title": "先請求許可權", "text": "在顯示或控制歌曲之前，應用會先申請音樂資料庫許可權，連線頁也說明了用途。"},
            {"title": "使用系統播放器", "text": "播放交給系統音樂播放器，所以時鐘顯示的內容與 iPhone 正在播放的一致。"},
            {"title": "購買經由 Apple", "text": "一次性會員由 App Store 處理，應用只確認購買是否有效。"},
        ],
        "link_label": "閱讀隱私政策",
    },
    "faq": [
        {
            "q": "使用 Music-list 需要 Apple Music 訂閱嗎？",
            "a": "應用透過 MusicKit 連線 Apple Music。沒有訂閱時，曲庫播放可能受 Apple 限制，應用也可能彈出 Apple Music 訂閱頁。",
        },
        {
            "q": "小工具支援哪些尺寸？",
            "a": "Default 與 Colorful 兩種風格都支援主螢幕的小、中、大三種尺寸。",
        },
        {
            "q": "可以在小工具裡控制播放嗎？",
            "a": "可以。小工具自帶播放控制，不必開啟應用就能暫停、繼續或切歌。",
        },
        {
            "q": "這是訂閱制嗎？",
            "a": "不是。會員是透過 App Store 完成的一次性買斷，購買前可以試用。",
        },
    ],
    "faq_title": "幾個實際問題",
    "final": {
        "eyebrow": "把螢幕放下",
        "title": "時間與音樂，在一起。",
        "text": "下載 Music-list，連線 Apple Music，把時鐘留在桌面。",
    },
}

PAGES["flip-clock"] = {
    "title": "帶日期與星期的翻牌式數字時鐘 | Music-list",
    "description": "把 iPhone 變成大號數字時鐘：日期、星期與逐秒跳動的時間表盤，下方是當前歌曲與播放控制。",
    "keywords": "翻頁時鐘, 數字時鐘, iPhone 桌面時鐘, 帶日期時鐘, Music-list",
    "eyebrow": "時鐘表盤",
    "h1": "大號數字，少一點打擾。",
    "lede": "時鐘表盤是 Music-list 開啟後看到的第一樣東西：大號時間、日期與星期，還有真正會走動的秒數。",
    "quick": [
        "內建時鐘字型的數字表盤。",
        "數字上方是日期與星期。",
        "當前封面模糊後鋪滿背景。",
    ],
    "hero_screen": "clock",
    "hero_alt": "Music-list 時鐘介面，大號數字時間、日期與星期，以及播放控制。",
    "section_screen": "widgets",
    "section_alt": "iPhone 主螢幕，中號 Music-list 小工具帶封面與播放控制，下方為小號方形元件。",
    "section_caption": "同一首歌與同一套控制，縮小成小工具。",
    "sections": [
        {
            "eyebrow": "錶盤",
            "h2": "隔著房間也能讀的時間。",
            "paragraphs": [
                "時間使用應用內建的時鐘字型繪製，所以在任何裝置上都保持分段翻牌的觀感。錶盤每秒重新整理，而不是每分鐘。",
                "數字上方是日期與星期，使用同一種字型。這個佈局在支架和桌面上都保持清晰，也正是應用通常待著的位置。",
            ],
        },
        {
            "eyebrow": "顏色",
            "h2": "封面決定背景。",
            "paragraphs": [
                "白色數字背後，當前歌曲的封面被拉伸、模糊後鋪滿螢幕。時鐘隨音樂換色，而不是套用一套固定主題。",
                "模糊同時保住了對比度：數字保持白色，背景保持安靜，下方的文字也不會與時間搶注意力。",
            ],
        },
        {
            "eyebrow": "房間",
            "h2": "值得一直亮著的螢幕。",
            "paragraphs": [
                "時鐘介面隱藏狀態列，於是這臺手機看起來像一塊時鐘，而不是一個應用。頂欄只留歌單與設定兩個小圖示，播放控制放在底部。",
                "佈局會隨可用寬度調整，所以在 iPad 與 iPhone 上數字都不會變形。",
            ],
            "bullets": [
                "逐秒跳動的數字時間。",
                "日期、星期與模糊封面背景。",
                "歌單與設定圖示收在角落。",
            ],
        },
    ],
    "faq": [
        {
            "q": "時鐘顯示秒數嗎？",
            "a": "錶盤每秒重新整理，應用開啟時秒數會持續走動。",
        },
        {
            "q": "螢幕會自動常亮嗎？",
            "a": "Music-list 不修改系統的自動鎖定設定。如果需要更長時間亮屏，可以把手機接上電源，或在 iOS 設定中調整自動鎖定。",
        },
        {
            "q": "可以更換時鐘顏色嗎？",
            "a": "背景來自當前封面並模糊後鋪在數字後面，所以顏色隨歌曲變化，而不是由配色設定決定。",
        },
    ],
    "faq_title": "關於時鐘",
    "related": ["music-widget", "now-playing"],
    "nav_label": "時鐘表盤",
    "card_title": "翻頁時鐘",
    "card_text": "大號數字、日期、星期與背後的封面。",
    "updated": "2026-12-30",
    "final": {
        "eyebrow": "把它放上支架",
        "title": "把時間放大。",
        "text": "下載 Music-list，把時鐘介面留在桌面上。",
    },
}

PAGES["music-widget"] = {
    "title": "帶播放控制的 Apple Music 小工具 | Music-list",
    "description": "Default 與 Colorful 小工具，支援小、中、大三種尺寸：封面、當前歌曲，以及主螢幕上的播放、上一首與下一首控制。",
    "keywords": "Apple Music 小工具, 音樂小工具, 主螢幕小工具, 播放控制小工具, 正在播放小工具, Music-list",
    "eyebrow": "小工具",
    "h1": "控制離開應用。",
    "lede": "小工具是 Music-list 留在主螢幕上的那部分：封面、當前歌曲，以及足夠改變播放內容的控制。",
    "quick": [
        "Default 與 Colorful 兩種風格。",
        "小、中、大三種尺寸。",
        "小工具內直接播放控制。",
    ],
    "hero_screen": "widgets",
    "hero_alt": "iPhone 主螢幕，中號 Music-list 小工具顯示封面與播放控制，下方是小號方形元件。",
    "section_screen": "clock",
    "section_alt": "Music-list 時鐘介面，顯示當前歌曲與控制按鈕。",
    "section_caption": "小工具與時鐘讀取同一個播放佇列。",
    "sections": [
        {
            "eyebrow": "兩種風格",
            "h2": "樸素的，或彩色的。",
            "paragraphs": [
                "Default 風格把封面與控制放在深色底上。Colorful 風格讓整塊小工具隨封面變色，適合一塊本來就要被觀看的主螢幕。",
                "兩種風格都像普通小工具一樣從元件庫新增，放上主螢幕之後還可以繼續配置。",
            ],
        },
        {
            "eyebrow": "三種尺寸",
            "h2": "方形、條狀，或一大塊。",
            "paragraphs": [
                "小號保留封面與曲名；中號加一排播放控制；大號給封面與控制更多空間。",
                "同一首歌與同一套控制在每種尺寸裡都出現，所以尺寸只是主螢幕空間的選擇，而不是功能的取捨。",
            ],
        },
        {
            "eyebrow": "控制",
            "h2": "不開啟任何東西也能切歌。",
            "paragraphs": [
                "小工具按鈕把播放意圖交給應用，再由應用轉給系統音樂播放器。暫停、繼續、上一首與下一首都可以在主螢幕完成。",
                "歌曲切換時，小工具會請求重新整理，所以主螢幕上的封面跟著歌曲走，而不是等到下一次定時重新整理。",
            ],
            "bullets": [
                "Default 與 Colorful 兩種風格。",
                "小、中、大三種主螢幕尺寸。",
                "跟隨佇列的封面與播放控制。",
            ],
        },
    ],
    "faq": [
        {
            "q": "怎麼新增小工具？",
            "a": "長按主螢幕進入元件庫，找到 Music-list，選擇風格與尺寸。放上主螢幕後仍可修改配置。",
        },
        {
            "q": "沒有會員可以使用小工具嗎？",
            "a": "可以先試用。試用用完後，小工具會要求完成一次性買斷才會繼續更新。",
        },
        {
            "q": "小工具為什麼顯示舊歌？",
            "a": "小工具按 iOS 安排的節奏重新整理。歌曲切換時應用會請求重新整理，開啟應用則能立刻看到當前狀態。",
        },
    ],
    "faq_title": "關於小工具",
    "related": ["flip-clock", "now-playing"],
    "nav_label": "小工具",
    "card_title": "音樂小工具",
    "card_text": "兩種風格、三種尺寸，自帶播放控制。",
    "updated": "2026-12-30",
    "final": {
        "eyebrow": "新增一次",
        "title": "把控制留在手邊。",
        "text": "下載 Music-list，把小工具放上主螢幕。",
    },
}

PAGES["now-playing"] = {
    "title": "Apple Music 的正在播放、歌單與喜歡 | Music-list",
    "description": "連線 Apple Music 後，在當前歌曲下方播放、暫停與切歌，喜歡正在播放的歌，並開啟最近播放與推薦歌單。",
    "keywords": "Apple Music 播放器, 正在播放, 音樂歌單, 喜歡歌曲, MusicKit, Music-list",
    "eyebrow": "播放",
    "h1": "歌曲也是時鐘的一部分。",
    "lede": "Music-list 把 Apple Music 當作播放器。當前歌曲在時間下方，同一個佇列同時供給時鐘、小工具與歌單介面。",
    "quick": [
        "一頁許可權說明後連線 Apple Music。",
        "時鐘上直接上一首、播放或暫停、下一首。",
        "最近播放、推薦歌單與喜歡。",
    ],
    "hero_screen": "connect",
    "hero_alt": "Music-list 連線頁，請求訪問音樂資料庫，並提供音樂按鈕。",
    "section_screen": "clock",
    "section_alt": "Music-list 時鐘介面，顯示當前歌曲名稱與播放控制。",
    "section_caption": "連線之後，佇列出現在時間下方。",
    "sections": [
        {
            "eyebrow": "連線",
            "h2": "聽歌之前的一頁說明。",
            "paragraphs": [
                "首次啟動會說明應用要做什麼：讀取當前正在播放的音樂，並在應用與小工具中控制與展示。音樂按鈕會開啟系統許可權請求。",
                "開始播放時如果沒有佇列，Music-list 會載入最近播放的歌曲；沒有歷史記錄時，則退回到個人推薦。",
            ],
        },
        {
            "eyebrow": "控制",
            "h2": "三個按鈕，沒有選單。",
            "paragraphs": [
                "控制欄只有一個上一首、一個大號播放或暫停按鈕、一個下一首。它們驅動系統音樂播放器，所以鎖屏與控制中心的狀態保持一致。",
                "曲名旁的心形按鈕用於喜歡當前歌曲。這一切發生時，時鐘的尺寸保持不變。",
            ],
        },
        {
            "eyebrow": "資料庫",
            "h2": "音符圖示背後的歌單。",
            "paragraphs": [
                "頂欄的音符圖示開啟推薦歌單介面，可以進入歌單並播放。最近播放與喜歡的歌曲各有獨立介面。",
                "設定圖示開啟連線、反饋與會員入口，試用結束後的續購也在那裡。",
            ],
            "bullets": [
                "先解釋用途，再請求音樂許可權。",
                "時鐘上的上一首、播放或暫停、下一首。",
                "最近、推薦與喜歡分開展示。",
            ],
        },
    ],
    "faq": [
        {
            "q": "為什麼應用要申請音樂訪問許可權？",
            "a": "MusicKit 需要許可權才能讀取當前佇列並控制播放。沒有許可權時，時鐘可以走，但曲名與控制無法工作。",
        },
        {
            "q": "沒有佇列時會播放什麼？",
            "a": "Music-list 會載入最近播放的歌曲；沒有最近記錄時，使用個人推薦。",
        },
        {
            "q": "心形按鈕會改動我的 Apple Music 資料庫嗎？",
            "a": "心形會透過音樂資料庫喜歡當前歌曲，所以這個變化跟隨 Apple Music 賬戶，而不是隻留在 Music-list 裡。",
        },
    ],
    "faq_title": "關於播放",
    "related": ["flip-clock", "music-widget"],
    "nav_label": "播放",
    "card_title": "正在播放",
    "card_text": "時鐘上的 Apple Music，帶歌單與喜歡。",
    "updated": "2026-12-30",
    "final": {
        "eyebrow": "連線資料庫",
        "title": "讓時鐘開始放歌。",
        "text": "下載 Music-list，在首屏允許訪問 Apple Music。",
    },
}

PAGES["support"] = {
    "title": "Music-list 支援 — Apple Music 與小工具",
    "description": "獲取 Music-list 幫助：連線 Apple Music、佇列為空、小工具不重新整理、試用結束與恢復一次性購買。",
    "keywords": "Music-list 支援, Apple Music 許可權, 小工具不更新, 恢復購買, Music-list 幫助",
    "eyebrow": "支援",
    "h1": "郵件由真人閱讀。",
    "lede": "如果時鐘、連線或小工具不太對勁，請寫信給開發者。請附上應用版本、iOS 版本，以及當時螢幕顯示的內容。",
    "contact_eyebrow": "聯絡",
    "contact_title": "告訴我們發生了什麼。",
    "contact_text": "郵件是 Music-list 的支援渠道。附一張介面截圖會有幫助，也請說明當時正在播放的歌曲。",
    "sections": [
        {
            "h2": "連線 Apple Music",
            "paragraphs": [
                "首次啟動會顯示連線頁。如果許可權被拒絕，請到 iOS 設定裡找到 Music-list，允許訪問音樂資料庫，然後重新開啟應用。",
                "如果佇列為空，應用會載入最近播放的歌曲。沒有收聽歷史的裝置，需要先在 Apple Music 裡播放點什麼。",
            ],
        },
        {
            "h2": "試用與小工具",
            "paragraphs": [
                "會員是一次性買斷。試用結束後會出現購買頁，恢復購買可以在新裝置上用同一個 Apple 賬戶找回。",
                "小工具按系統節奏重新整理。封面滯後時，開啟一次應用即可；歌曲切換時應用也會請求重新整理。",
            ],
        },
    ],
    "faq": [
        {
            "q": "應用找不到我的音樂，應該檢查什麼？",
            "a": "在 iOS 設定中允許訪問音樂資料庫，並確認裝置已登入 Apple Music。然後在 Apple Music 裡播放一首，再重新開啟 Music-list。",
        },
        {
            "q": "怎麼恢復一次性購買？",
            "a": "開啟 Music-list 的購買頁，用購買時的 Apple 賬戶登入後選擇恢復購買。",
        },
        {
            "q": "播放為什麼停止了？",
            "a": "試用按收聽次數計算，可能已經結束。購買頁會說明當前狀態，並提供一次性購買或恢復購買。",
        },
        {
            "q": "小工具為什麼顯示另一首歌？",
            "a": "小工具按系統節奏更新。開啟應用會立即同步當前佇列，歌曲切換時應用也會請求更新。",
        },
    ],
    "faq_title": "常見問題",
    "final": {
        "eyebrow": "還是沒解決？",
        "title": "把細節發過來。",
        "text": "寫信到 knowtimefeeback@163.com，並附上應用版本與問題的簡短描述。",
    },
}

PAGES["privacy"] = {
    "title": "Music-list 隱私政策",
    "description": "Music-list 如何使用 Apple Music 訪問許可權並儲存設定：透過 MusicKit 讀取資料庫、播放交給系統播放器，沒有賬號。",
    "keywords": "Music-list 隱私, MusicKit 許可權, Apple Music 資料, 小工具資料",
    "eyebrow": "隱私",
    "h1": "音樂仍然留在 Apple Music 裡。",
    "lede": "Music-list 讀取並控制音樂資料庫，才能讓時鐘與小工具工作。這一頁說明這項訪問的範圍，以及這個網站本身做了什麼。",
    "updated": "2026-12-30",
    "website_notice": {
        "title": "關於這個網站",
        "paragraphs": [
            "這個網站是靜態站點。它不設定廣告或統計 Cookie，不載入第三方指令碼，也不要求你註冊賬號。託管服務商可能會處理常規技術日誌，例如請求的頁面與請求時間，用於提供並保護網站。",
            "唯一的直接聯絡方式是電子郵件。如果你寫信給支援郵箱，郵件會由參與傳送與接收的郵件服務商處理。",
        ],
    },
    "blocks": [
        {"type": "heading", "text": "Music-list 會訪問什麼"},
        {"type": "paragraph", "text": "在獲得許可權後，應用讀取當前播放佇列、當前歌曲封面、最近播放的歌曲，以及介面所需的歌單。同一份資料同時供給時鐘與小工具。"},
        {"type": "paragraph", "text": "應用也會儲存自己的設定、試用狀態與會員狀態。它不會建立 Music-list 賬號，也不會為了廣告、畫像或出售而收集關於你的資訊。"},
        {"type": "heading", "text": "Apple Music 與 MusicKit"},
        {"type": "paragraph", "text": "音樂訪問由 Apple 透過 MusicKit 提供，播放使用系統音樂播放器。音樂本身、收聽歷史與喜歡都屬於你的 Apple Music 賬戶，並留在 Apple 那裡。"},
        {"type": "heading", "text": "小工具"},
        {"type": "paragraph", "text": "小工具從共享的應用資料中讀取當前歌曲，以便在主螢幕顯示封面與控制。應用內的時鐘使用同一個佇列。"},
        {"type": "heading", "text": "購買"},
        {"type": "paragraph", "text": "一次性會員由 Apple 透過 App Store 處理。應用使用購買管理服務確認會員是否有效；開發者不會收到你的支付資訊。"},
        {"type": "heading", "text": "聯絡"},
        {"type": "paragraph", "text": "與隱私有關的問題可以傳送到 knowtimefeeback@163.com。"},
    ],
}

# Daily Vlog series
UI.update({
    "nav_vlog": "Vlog",
    "vlog_read_more": "閱讀文章",
    "vlog_in_this": "本文內容",
    "vlog_updated": "更新於",
    "vlog_note_title": "關於本文",
    "vlog_note_text": "Music-list 是一款帶 Apple Music 控制的 iPhone / iPad 時鐘。它透過 MusicKit 連線音樂資料庫，不需要自己的賬號，會員為一次性購買而非訂閱。",
    "vlog_home_eyebrow": "Vlog",
    "vlog_home_title": "關於時間與音樂的筆記",
    "vlog_home_text": "時鐘、小元件、播放控制，以及專輯封面如何為螢幕著色。",
    "vlog_home_all": "檢視全部文章"
})

PAGES.update({
    "vlog": {
        "title": "Music-list Vlog — 數字時鐘、音樂小元件與播放控制",
        "description": "瞭解 Music-list 的數字時鐘、主螢幕音樂小元件、正在播放、播放控制、封面背景與 MusicKit 許可權。",
        "keywords": "Music-list Vlog, 翻牌時鐘 Apple Music, 音樂小元件, 正在播放時鐘, iPhone 桌面時鐘",
        "updated": "2027-01-01",
        "eyebrow": "Vlog",
        "h1": "關於時間，\n以及正在播放的歌。",
        "lede": "Music-list 的時鐘、小元件與 Apple Music 控制如何在同一塊螢幕上配合。",
        "list_eyebrow": "系列文章",
        "list_title": "全部故事",
        "issue_label": "MUSIC-LIST 手記",
        "issue_number": "10",
        "issue_topic": "音樂",
        "issue_note": "時鐘 · 小元件 · Apple Music",
        "related": [
            "flip-clock",
            "music-widget",
            "now-playing"
        ],
        "final": {
            "eyebrow": "Music-list · Vlog",
            "title": "時間與音樂，同一屏。",
            "text": "下載 Music-list，讓時鐘同時顯示正在播放的歌。"
        }
    },
    "flip-clock-with-apple-music": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "2027年1月1日",
        "reading_time": "約 6 分鐘",
        "eyebrow": "Vlog · 時鐘",
        "title": "一塊會播放 Apple Music 的翻牌時鐘 | Music-list",
        "description": "大號數字時鐘顯示日期、星期與當前歌曲，下方是 Apple Music 播放控制，當前封面模糊後鋪滿背景。",
        "keywords": "翻牌時鐘 Apple Music, 帶音樂的數字時鐘, iPhone 音樂時鐘, 桌面播放控制, Music-list",
        "h1": "一塊知道\n正在播什麼的鐘。",
        "lede": "Music-list 把時間、日期和當前歌曲放在同一屏，擺在桌上的手機於是同時成了時鐘和一臺小小的音樂播放器。",
        "card_title": "時間與歌曲，待在同一屏",
        "card_text": "大號數字、日期星期、模糊封面，下方是播放控制。",
        "hero_screen": "clock",
        "hero_alt": "Music-list 顯示大號數字時鐘、日期星期、模糊專輯封面以及當前歌曲與播放控制。",
        "key_points": [
            "內建時鐘字型的大號數字表盤逐秒重新整理。",
            "數字上方顯示日期與星期。",
            "當前專輯封面模糊後鋪滿整個背景。",
            "當前歌曲與播放控制位於時間下方。"
        ],
        "sections": [
            {
                "eyebrow": "01 · 一塊螢幕",
                "h2": "時間與音樂為什麼該在一起",
                "paragraphs": [
                    "當作桌面時鐘的手機，本來就在音箱或耳機旁邊。把當前歌曲顯示在同一塊螢幕上，就省去了為了看歌名或切歌而專門開啟音樂 App 的小動作。",
                    "這正是 Music-list [翻牌式數字時鐘](page:flip-clock)的想法：時間保持大而清楚，歌曲與控制就在下方，兩者都不必切到別的標籤頁才能看到。"
                ]
            },
            {
                "eyebrow": "02 · 數字",
                "h2": "隔著房間也讀得清的時鐘",
                "paragraphs": [
                    "數字表盤採用內建時鐘字型，逐秒重新整理，畫面有輕微的呼吸感，而不是停在分鐘刻度之間。日期與星期排在大號數字上方，通常是桌面所需的全部日曆資訊。",
                    "因為[時鐘是主介面](page:flip-clock)，數字佔據最多空間，歌曲資訊退居其次。先讀到時間，再順帶看見音樂，順序很自然。"
                ]
            },
            {
                "eyebrow": "03 · 封面",
                "h2": "背景由正在播的歌決定",
                "paragraphs": [
                    "Music-list 沒有固定配色主題，而是把當前專輯封面模糊後鋪在整塊螢幕後面。換一首歌，螢幕色調就跟著變；不需要單獨調色，因為音樂本身提供了配色。",
                    "這也讓[封面模糊背景](page:album-artwork-colored-background)在每個歌單裡都不一樣，一塊熟悉的桌面時鐘不會整天一成不變。"
                ]
            },
            {
                "eyebrow": "04 · 控制",
                "h2": "數字下方直接播放、暫停與切歌",
                "paragraphs": [
                    "歌名與播放控制就在時鐘下方，透過 MusicKit 連線 Apple Music。上一首、播放或暫停、下一首都不必離開時鐘畫面；想看佇列和歌單時，再進入[正在播放](page:now-playing)即可。",
                    "同樣的控制也出現在[主螢幕小元件](page:apple-music-home-screen-widget)裡，即使沒有開啟時鐘 App 也能隨手切歌。"
                ],
                "bullets": [
                    "把手機放在螢幕能長期看見的桌面上。",
                    "從數字上方讀取日期與星期。",
                    "讓當前封面決定背景色調。",
                    "用時間下方的控制直接暫停或切歌。"
                ]
            },
            {
                "eyebrow": "05 · 螢幕常亮",
                "h2": "關於讓螢幕一直亮著",
                "paragraphs": [
                    "Music-list 不會修改系統自動鎖定設定。想讓時鐘與歌曲持續顯示在桌上，可以讓手機連線充電器，並在 iOS 設定中調整自動鎖定；也可參考[桌面音樂工作流](page:desk-clock-music-workflow)。",
                    "Apple Music 播放由系統播放器透過 MusicKit 完成，應用負責讀取佇列併傳送控制指令，本身不需要賬號。"
                ]
            }
        ],
        "faq": [
            {
                "q": "Music-list 的時鐘顯示秒數嗎？",
                "a": "顯示。應用開啟時，數字時間表盤逐秒重新整理。"
            },
            {
                "q": "Music-list 會讓螢幕保持常亮嗎？",
                "a": "不會。應用不修改 iOS 自動鎖定設定；想讓螢幕亮得更久，請連線充電器或在 iOS 設定中調整自動鎖定。"
            },
            {
                "q": "可以更換時鐘顏色嗎？",
                "a": "沒有單獨的顏色設定。當前專輯封面會模糊後鋪在數字背後，顏色隨歌曲變化。"
            },
            {
                "q": "使用時鐘需要 Apple Music 嗎？",
                "a": "時鐘本身可以獨立執行；要顯示當前歌曲和使用播放控制，則需要透過 MusicKit 連線 Apple Music。"
            }
        ],
        "related": [
            "flip-clock",
            "now-playing",
            "album-artwork-colored-background",
            "apple-music-home-screen-widget"
        ],
        "final": {
            "eyebrow": "Music-list · 時鐘",
            "title": "讓時鐘顯示正在播的歌。",
            "text": "下載 Music-list，把時間與音樂放在同一屏。"
        }
    },
    "apple-music-home-screen-widget": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "2027年1月1日",
        "reading_time": "約 6 分鐘",
        "eyebrow": "Vlog · 小元件",
        "title": "自帶播放控制的 Apple Music 小元件 | Music-list",
        "description": "在主螢幕新增 Default 或 Colorful 風格的 Music-list 小元件，小、中、大尺寸均含封面、歌名與播放控制。",
        "keywords": "Apple Music 小元件, 帶播放控制的小元件, 主螢幕音樂小元件, iPhone 歌曲小元件, Music-list",
        "h1": "當前這首歌，\n就在主螢幕上。",
        "lede": "時鐘小元件顯示時間，Music-list 的小元件把時間和音樂放在一起，還能不開啟 App 就暫停或切歌。",
        "card_title": "自帶播放控制的音樂小元件",
        "card_text": "Default 與 Colorful 兩種風格，小、中、大三種尺寸。",
        "hero_screen": "widgets",
        "hero_alt": "Music-list 兩種風格的小元件，顯示專輯封面、當前歌曲與播放控制。",
        "key_points": [
            "Default 與 Colorful 兩種風格，均支援小、中、大尺寸。",
            "封面、歌名與播放控制都在小元件內。",
            "在主螢幕即可播放、暫停與切歌。",
            "新增之後仍可重新調整風格與尺寸。"
        ],
        "sections": [
            {
                "eyebrow": "01 · 兩種風格",
                "h2": "Default 與 Colorful",
                "paragraphs": [
                    "[音樂小元件](page:music-widget)有兩種風格。Default 保持克制，讓封面與歌名承擔畫面；Colorful 更靠近封面的顏色，讓主螢幕更鮮活。",
                    "兩種風格都支援小、中、大尺寸，因此選風格關乎頁面氣質，而不是功能取捨。放置後若不合適，長按即可重新配置。"
                ]
            },
            {
                "eyebrow": "02 · 控制",
                "h2": "不開啟 App 就能暫停與切歌",
                "paragraphs": [
                    "讓小元件不止於展示的，是內建其中的播放控制。播放、上一首與下一首就在封面與歌名旁邊，遇到不想聽的歌，在主螢幕點一下就能跳過。",
                    "這與[數字時鐘](page:flip-clock)下方的控制是同一套，只是搬到了你每次解鎖都會看到的介面上。"
                ]
            },
            {
                "eyebrow": "03 · 新增",
                "h2": "在 iOS 上放置小元件",
                "paragraphs": [
                    "長按主螢幕進入編輯模式，開啟小元件庫，找到 Music-list 並選擇風格與尺寸。若想讓手機與桌面保持一致，可搭配[封面配色時鐘](page:album-artwork-colored-background)，讓同一張封面同時影響兩處畫面。",
                    "小元件按 iOS 的節奏重新整理；歌曲切換時應用會請求重新整理，若偶爾顯示上一首，開啟 App 即可同步當前狀態。"
                ]
            },
            {
                "eyebrow": "04 · 會員",
                "h2": "試用與一次性購買",
                "paragraphs": [
                    "可以先試用。試用結束後，小元件會要求一次性會員購買才會繼續更新。Music-list 不是按月續費的訂閱制，會員透過 App Store 一次性購買。",
                    "播放本身仍由 Apple Music 透過 MusicKit 提供，訂閱相關規則由 Apple 決定；兩者的邊界見[許可權與隱私說明](page:musickit-access-and-privacy)。"
                ],
                "bullets": [
                    "想要剋制選 Default，想呼應封面配色選 Colorful。",
                    "選一個按鈕點起來舒服的尺寸。",
                    "新增後長按小元件可隨時改風格與尺寸。",
                    "若小元件慢了半拍，開啟一次 App 即可重新整理。"
                ]
            },
            {
                "eyebrow": "05 · 更完整的檢視",
                "h2": "想看佇列與歌單時",
                "paragraphs": [
                    "小元件適合快速控制。想瀏覽最近播放、推薦歌單或喜歡時，App 內的[正在播放](page:now-playing)提供更大的檢視，仍沿用同一條 Apple Music 連線。",
                    "兩者覆蓋兩種時刻：路過主螢幕時的一下輕點，以及真正要挑下一首歌時的從容瀏覽。"
                ]
            }
        ],
        "faq": [
            {
                "q": "怎麼新增 Music-list 小元件？",
                "a": "長按主螢幕進入編輯模式，開啟小元件庫，找到 Music-list 並選擇風格與尺寸，之後也可長按重新配置。"
            },
            {
                "q": "可以在小元件裡控制播放嗎？",
                "a": "可以。播放、暫停、上一首與下一首都內建在小元件中，不必開啟 App。"
            },
            {
                "q": "支援哪些尺寸？",
                "a": "Default 與 Colorful 兩種風格都支援小、中、大三種主螢幕尺寸。"
            },
            {
                "q": "小元件為什麼有時顯示舊歌？",
                "a": "小元件按 iOS 安排重新整理；歌曲變化時應用會請求重新整理，開啟 App 可強制顯示當前狀態。"
            }
        ],
        "related": [
            "music-widget",
            "small-medium-large-music-widgets",
            "flip-clock",
            "now-playing"
        ],
        "final": {
            "eyebrow": "Music-list · 小元件",
            "title": "把控制放到看得見的地方。",
            "text": "下載 Music-list，在主螢幕新增帶播放控制的音樂小元件。"
        }
    },
    "now-playing-on-your-clock": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "2027年1月1日",
        "reading_time": "約 6 分鐘",
        "eyebrow": "Vlog · 正在播放",
        "title": "在 iPhone 時鐘上檢視正在播放的歌 | Music-list",
        "description": "透過 MusicKit 連線 Apple Music，在時鐘上顯示當前曲目、控制播放、喜歡歌曲，並開啟最近播放與推薦歌單。",
        "keywords": "正在播放時鐘 iPhone, Apple Music 當前歌曲顯示, 音樂時鐘 App, 最近播放歌單, Music-list",
        "h1": "不用移開視線，\n就知道在播哪首。",
        "lede": "Music-list 透過 MusicKit 連線 Apple Music，把當前歌曲顯示在時鐘下方，控制也就在旁邊。",
        "card_title": "時間下方，就是正在播放",
        "card_text": "一次連線 Apple Music，隨後檢視、控制與喜歡當前歌曲。",
        "hero_screen": "connect",
        "hero_alt": "Music-list 的 Apple Music 連線介面，把時鐘與播放連在一起。",
        "key_points": [
            "一頁許可權說明即可透過 MusicKit 連線 Apple Music。",
            "上一首、播放或暫停、下一首就在時鐘數字下方。",
            "心形按鈕會在 Apple Music 資料庫中喜歡當前歌曲。",
            "應用內可檢視最近播放與推薦歌單。"
        ],
        "sections": [
            {
                "eyebrow": "01 · 連線",
                "h2": "一頁許可權說明",
                "paragraphs": [
                    "Music-list 透過 MusicKit 讀取當前佇列並控制播放，因此只需一次性授予音樂訪問許可權。沒有這項許可權時，時鐘仍能走時，但歌名與播放控制不會出現。",
                    "[正在播放檢視](page:now-playing)把這條連線留在後臺：播放交給系統播放器，Music-list 負責顯示它正在做什麼。"
                ]
            },
            {
                "eyebrow": "02 · 歌曲",
                "h2": "數字下方會出現什麼",
                "paragraphs": [
                    "在[翻牌式數字時鐘](page:flip-clock)上，當前歌曲與控制位於大號時間下方，封面模糊後鋪在數字後面。不必開啟別的 App 或回到佇列頁，就能知道換了哪首歌。",
                    "如果沒有佇列，Music-list 會載入最近播放的歌曲；沒有最近記錄時則使用個人推薦，螢幕不會空著。"
                ]
            },
            {
                "eyebrow": "03 · 控制",
                "h2": "播放、暫停、切歌與喜歡",
                "paragraphs": [
                    "上一首、播放或暫停、下一首是日常操作；心形按鈕則透過音樂資料庫喜歡當前歌曲，改動會跟隨你的 Apple Music 賬號，而不是留在 Music-list 裡。",
                    "想從別的介面快速控制時，[主螢幕小元件](page:apple-music-home-screen-widget)帶有同樣的播放與切歌按鈕。"
                ]
            },
            {
                "eyebrow": "04 · 發現",
                "h2": "最近播放與推薦歌單",
                "paragraphs": [
                    "時鐘負責「現在在播什麼」，瀏覽負責「接下來聽什麼」。Music-list 的[正在播放](page:now-playing)提供最近播放與推薦歌單，是一個圍繞已有音樂的小範圍瀏覽介面，而不是完整的音樂商店。",
                    "它與時鐘在同一個應用裡，從一首熟悉的歌換到別的歌單，不必來回切換 App。"
                ],
                "bullets": [
                    "一次授予音樂許可權，即可顯示歌名與控制。",
                    "用數字下方的按鈕暫停或切歌。",
                    "點心形按鈕把喜歡寫回 Apple Music 資料庫。",
                    "想換風格時開啟最近播放或推薦歌單。"
                ]
            },
            {
                "eyebrow": "05 · 邊界",
                "h2": "Music-list 不是音樂服務",
                "paragraphs": [
                    "播放來自 Apple Music，曲庫可用性取決於你的 Apple Music 訂閱與地區。Music-list 提供的是時鐘、封面背景、控制與小元件這一層。",
                    "關於透過 MusicKit 讀取了什麼、哪些內容留在裝置上，見[許可權與隱私](page:musickit-access-and-privacy)。"
                ]
            }
        ],
        "faq": [
            {
                "q": "為什麼應用要申請音樂訪問許可權？",
                "a": "MusicKit 需要許可權讀取當前佇列並控制播放；沒有它，時鐘可以執行，但歌名與控制無法顯示。"
            },
            {
                "q": "沒有佇列時會播放什麼？",
                "a": "Music-list 會載入最近播放的歌曲；沒有最近記錄時使用個人推薦。"
            },
            {
                "q": "心形按鈕會改動我的 Apple Music 資料庫嗎？",
                "a": "會。喜歡操作透過音樂資料庫完成，改動跟隨你的 Apple Music 賬號，而不是留在 Music-list 內部。"
            },
            {
                "q": "不開啟 App 也能切歌嗎？",
                "a": "可以。時鐘下方的控制與主螢幕小元件都提供上一首與下一首。"
            }
        ],
        "related": [
            "now-playing",
            "flip-clock",
            "like-songs-from-the-clock",
            "apple-music-home-screen-widget"
        ],
        "final": {
            "eyebrow": "Music-list · 正在播放",
            "title": "看見歌名，也看得見時間。",
            "text": "下載 Music-list，連線 Apple Music，讓正在播放走上時鐘。"
        }
    },
    "play-pause-skip-from-widget": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "2027年1月1日",
        "reading_time": "約 5 分鐘",
        "eyebrow": "Vlog · 控制",
        "title": "不開啟音樂 App 也能播放、暫停與切歌 | Music-list",
        "description": "Music-list 的時鐘與主螢幕小元件內建播放控制，一次輕點即可暫停、繼續或跳過 Apple Music 歌曲。",
        "keywords": "從小元件切歌, 主螢幕暫停音樂, Apple Music 控制小元件, iPhone 播放控制, Music-list",
        "h1": "一下輕點，\n不必繞進 App。",
        "lede": "音樂裡最頻繁的動作往往只是暫停或跳過。Music-list 把這些按鈕放在時鐘和小元件上。",
        "card_title": "按鈕就在拇指已經到達的地方",
        "card_text": "在主螢幕或時鐘上暫停、繼續與跳過 Apple Music。",
        "hero_screen": "widgets",
        "hero_alt": "Music-list 小元件顯示封面、歌名與播放控制。",
        "key_points": [
            "小元件內建播放、暫停、上一首與下一首。",
            "時鐘數字下方是同一套控制。",
            "播放透過 MusicKit 交給 Apple Music 系統播放器。",
            "小元件按 iOS 節奏重新整理，開啟 App 可強制同步。"
        ],
        "sections": [
            {
                "eyebrow": "01 · 小動作",
                "h2": "暫停與切歌值得只花一次輕點",
                "paragraphs": [
                    "挑一張專輯是認真挑選的事；有人說話時暫停一下、跳過不合時宜的一首，並不是。這類小動作更適合由眼前現成的按鈕完成，而不是開啟完整的音樂 App。",
                    "Music-list 把上一首、播放或暫停、下一首同時放進[主螢幕音樂小元件](page:apple-music-home-screen-widget)和[數字時鐘](page:flip-clock)下方，兩處都夠用。"
                ]
            },
            {
                "eyebrow": "02 · 主螢幕",
                "h2": "做別的事時順手控制",
                "paragraphs": [
                    "手機拿在手裡時，小元件往往比 App 更快。封面告訴你正在播什麼，旁邊的按鈕讓你暫停或切到下一首，不必進入佇列頁。",
                    "Default 與 Colorful 兩種風格都帶播放控制，小、中、大三種尺寸都有；[尺寸指南](page:small-medium-large-music-widgets)可幫你挑一個按鈕點起來最舒服的佈局。"
                ]
            },
            {
                "eyebrow": "03 · 時鐘",
                "h2": "手機擺在桌上時也能遙控",
                "paragraphs": [
                    "手機支在書桌上時，[時鐘畫面](page:flip-clock)就是遙控器：上面是時間，下面是歌曲與控制。特別適合廚房或工作臺，不必把手機拿起來。",
                    "想喜歡或瀏覽歌單時，[正在播放](page:now-playing)再進一步；單純暫停和切歌不需要離開時鐘。"
                ]
            },
            {
                "eyebrow": "04 · 背後發生了什麼",
                "h2": "MusicKit 與系統播放器",
                "paragraphs": [
                    "Music-list 不自己跑一套播放引擎，而是透過 MusicKit 向 Apple Music 系統播放器傳送指令。因此無論你在時鐘、小元件還是別的 Apple Music 介面上點按，同一首歌都會連續播放。",
                    "由於 iOS 安排小元件重新整理，偶爾會短暫顯示上一首；歌曲變化時應用會請求重新整理，開啟 App 則立即同步。"
                ],
                "bullets": [
                    "手機在手時用小元件，擺在桌上時用時鐘控制。",
                    "想記住某首歌就點時鐘上的心形按鈕。",
                    "若小元件慢了半拍，開啟一次 App 即可重新整理。",
                    "時鐘、小元件與 App 控制的是同一個佇列。"
                ]
            },
            {
                "eyebrow": "05 · 更少打斷",
                "h2": "少繞路，音樂照舊",
                "paragraphs": [
                    "把控制放在幾處，並不是堆功能，而是縮短「聽見」到「反應」之間的距離。時鐘、小元件與 App 都指向同一條 Apple Music 佇列。",
                    "如果你正把手機佈置成桌面的音樂時鐘，[桌面工作流](page:desk-clock-music-workflow)還覆蓋了擺放與亮屏的注意事項。"
                ]
            }
        ],
        "faq": [
            {
                "q": "能從小元件直接切歌嗎？",
                "a": "可以。Default 與 Colorful 的小、中、大尺寸都內建播放、暫停、上一首與下一首。"
            },
            {
                "q": "從時鐘控制時播放會中斷嗎？",
                "a": "不會。Music-list 透過 MusicKit 控制 Apple Music 系統播放器，歌曲在各個介面之間連續播放。"
            },
            {
                "q": "小元件為什麼有時會慢一首？",
                "a": "iOS 安排小元件重新整理時機；歌曲變化時應用會請求重新整理，開啟 App 可強制顯示當前狀態。"
            },
            {
                "q": "能從時鐘喜歡當前歌曲嗎？",
                "a": "可以。正在播放檢視裡的心形按鈕會把喜歡寫入你的 Apple Music 資料庫。"
            }
        ],
        "related": [
            "music-widget",
            "flip-clock",
            "small-medium-large-music-widgets",
            "now-playing"
        ],
        "final": {
            "eyebrow": "Music-list · 控制",
            "title": "切歌不用切應用。",
            "text": "下載 Music-list，把播放控制放到時鐘與主螢幕上。"
        }
    },
    "album-artwork-colored-background": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "2027年1月1日",
        "reading_time": "約 5 分鐘",
        "eyebrow": "Vlog · 外觀",
        "title": "專輯封面如何為時鐘背景著色 | Music-list",
        "description": "Music-list 把當前專輯封面模糊後鋪在數字背後，螢幕色調隨歌曲變化，無需手動選擇時鐘顏色。",
        "keywords": "專輯封面時鐘背景, 音樂時鐘顏色, 模糊封面背景 iPhone, 歌曲封面背景, Music-list",
        "h1": "封面替時鐘\n挑好了顏色。",
        "lede": "Music-list 裡沒有顏色選擇器。當前專輯封面被模糊後鋪在數字背後，成為時鐘的背景。",
        "card_title": "跟著音樂變化的背景",
        "card_text": "模糊封面鋪在大號數字背後，換一首歌就換一種色調。",
        "hero_screen": "clock",
        "hero_alt": "Music-list 時鐘，模糊的專輯封面鋪在大號數字與日期背後。",
        "key_points": [
            "當前封面模糊後鋪滿整個螢幕背景。",
            "日期與星期在數字上方，歌曲在下方。",
            "背景隨歌曲變化，而非由顏色設定決定。",
            "Colorful 小元件把同樣的封面配色帶到主螢幕。"
        ],
        "sections": [
            {
                "eyebrow": "01 · 沒有調色盤",
                "h2": "配色來自正在聽的歌",
                "paragraphs": [
                    "許多時鐘 App 提供一組強調色讓你挑。Music-list 走了另一條路：把當前歌曲的封面模糊，把數字疊在上面。於是螢幕的氣質屬於正在聽的音樂，而不是某個一次性選好的設定。",
                    "在[翻牌式數字時鐘](page:flip-clock)上，日期與星期在數字上方，歌曲和控制在下方，模糊封面把這幾層畫面輕輕託在一起。"
                ]
            },
            {
                "eyebrow": "02 · 可讀性",
                "h2": "為什麼要把封面模糊",
                "paragraphs": [
                    "清晰的封面若和大號數字搶注意力，時間反而不好讀。模糊讓封面成為一片色彩與形狀，時鐘仍是第一眼看到的東西，歌曲則負責給螢幕定調。",
                    "換歌時背景平緩地變化，不需要搶眼的動畫。正因如此，[封面背景](page:flip-clock)適合手機長時間擺在桌上的場景。"
                ]
            },
            {
                "eyebrow": "03 · 主螢幕",
                "h2": "Colorful 小元件延續同一想法",
                "paragraphs": [
                    "[音樂小元件](page:apple-music-home-screen-widget)的 Colorful 風格把封面配色更明顯地帶到主螢幕，Default 則保持克制。兩種風格都顯示封面、歌名與播放控制。",
                    "若希望桌面時鐘和主螢幕看起來是一套，把 Colorful 小元件與[時鐘畫面](page:flip-clock)搭配，同一首歌的顏色就會同時出現在兩處。"
                ]
            },
            {
                "eyebrow": "04 · 不同的歌，不同的桌面",
                "h2": "一下午緩慢變化的顏色",
                "paragraphs": [
                    "封面各異的歌單會讓桌面時鐘在一下午裡慢慢換色調，一張安靜的專輯則讓螢幕更沉穩。這些都不必配置，只跟著[正在播放](page:now-playing)走。",
                    "這也溫和地提醒你：時鐘和播放器本來就是同一個介面，而不是兩個互不相干的 App。"
                ],
                "bullets": [
                    "換歌時背景會跟著改變，無需手動調色。",
                    "模糊處理保證大號數字依然清楚。",
                    "想讓主螢幕也帶封面配色，選 Colorful 風格。",
                    "沒有單獨的時鐘顏色設定需要維護。"
                ]
            },
            {
                "eyebrow": "05 · 許可權",
                "h2": "封面從哪裡來",
                "paragraphs": [
                    "專輯封面隨 Apple Music 佇列透過 MusicKit 提供。授予音樂訪問許可權後，時鐘就能把封面鋪在數字背後、把歌名顯示在下方；具體讀取範圍見[許可權與隱私](page:musickit-access-and-privacy)。",
                    "沒有佇列時，Music-list 會取最近播放歌曲或推薦內容，它們同樣帶著各自的封面。"
                ]
            }
        ],
        "faq": [
            {
                "q": "能修改 Music-list 的時鐘顏色嗎？",
                "a": "沒有單獨的顏色設定。當前專輯封面模糊後鋪在數字背後，顏色隨歌曲變化。"
            },
            {
                "q": "模糊封面會影響讀時間嗎？",
                "a": "不會。封面被模糊成一片色彩與形狀，作為大號數字的背景，不與時間爭搶注意力。"
            },
            {
                "q": "小元件也用同一張封面嗎？",
                "a": "是的。Default 與 Colorful 都顯示當前封面，Colorful 更強調封面配色。"
            },
            {
                "q": "沒有佇列時背景會怎樣？",
                "a": "Music-list 會載入最近播放歌曲或個人推薦，時鐘仍有歌曲與對應封面。"
            }
        ],
        "related": [
            "flip-clock",
            "music-widget",
            "now-playing",
            "desk-clock-music-workflow"
        ],
        "final": {
            "eyebrow": "Music-list · 外觀",
            "title": "讓音樂替時鐘上色。",
            "text": "下載 Music-list，看時鐘隨每一首歌改變色調。"
        }
    },
    "recent-tracks-and-recommended-playlists": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "2027年1月1日",
        "reading_time": "約 5 分鐘",
        "eyebrow": "Vlog · 發現",
        "title": "Music-list 裡的最近播放與推薦歌單 | Music-list",
        "description": "沒有播放佇列時，Music-list 會載入最近播放歌曲與個人推薦，讓時鐘下方始終有音樂可顯示。",
        "keywords": "最近播放 Apple Music, 推薦歌單, 空佇列放什麼, Apple Music 時鐘, Music-list",
        "h1": "佇列空著時，\n時鐘仍有歌可播。",
        "lede": "多數時候手機並不處在精心排好的佇列裡。Music-list 用最近播放與推薦內容填補時鐘下方的空白。",
        "card_title": "沒有佇列時會放什麼",
        "card_text": "優先最近播放，沒有歷史記錄時使用個人推薦。",
        "hero_screen": "connect",
        "hero_alt": "Music-list 的 Apple Music 連線檢視，把最近播放與歌單帶到時鐘上。",
        "key_points": [
            "沒有佇列時，Music-list 載入最近播放的歌曲。",
            "沒有最近歷史時使用個人推薦。",
            "應用內可瀏覽最近播放與推薦歌單。",
            "這些歌曲的封面同樣會為時鐘背景著色。"
        ],
        "sections": [
            {
                "eyebrow": "01 · 空佇列",
                "h2": "一個常見狀態，安靜地處理好",
                "paragraphs": [
                    "大多數時間，手機並不在一條認真排好的播放佇列中間。如果每次停下播放，時鐘下方就空出一行，它一天裡會有很長時間顯得沒做完。",
                    "Music-list 的處理方式是載入[最近播放的歌曲](page:now-playing)；沒有最近歷史時則給出個人推薦。[數字時鐘](page:flip-clock)於是始終有歌名、封面和控制，不必先手動建一個歌單。"
                ]
            },
            {
                "eyebrow": "02 · 最近播放",
                "h2": "從熟悉的歌開始",
                "paragraphs": [
                    "最近播放是最省心的起點：熟悉的曲子、熟悉的封面，不需要先做決定。它們也讓[封面配色背景](page:album-artwork-colored-background)繼續工作，時鐘仍 reflects 你的資料庫。",
                    "因為這些歌來自你自己的收聽記錄並透過 MusicKit 讀取，時鐘更像一塊屬於你的螢幕，而不是一塊通用的電臺屏。"
                ]
            },
            {
                "eyebrow": "03 · 歌單",
                "h2": "想換口味時看推薦歌單",
                "paragraphs": [
                    "真正想挑點別的聽時，[正在播放](page:now-playing)裡有推薦歌單，與最近播放並列。這是一個收攏的小瀏覽介面，不把你帶進龐大的音樂商店。",
                    "歌單與時鐘在同一個應用裡，從一首熟歌延伸到一段更長的聆聽，不必換 App。"
                ]
            },
            {
                "eyebrow": "04 · 控制",
                "h2": "從發現到播放，一路順手",
                "paragraphs": [
                    "歌曲一旦開始播放，數字下方的控制與[主螢幕小元件](page:apple-music-home-screen-widget)就接管操作。上一首、播放或暫停、下一首在每一處都可用，因為播放跑在 Apple Music 系統播放器上。",
                    "如果偶然聽到喜歡的歌，也可以直接從時鐘點心形按鈕，把喜歡寫回 Apple Music 資料庫。"
                ],
                "bullets": [
                    "沒有設定佇列時，預期看到最近播放的歌曲。",
                    "沒有收聽歷史時，由個人推薦補上。",
                    "想換一段較長的聆聽，開啟推薦歌單。",
                    "用主螢幕小元件快速暫停或切歌。"
                ]
            },
            {
                "eyebrow": "05 · 邊界",
                "h2": "內容來自 Apple Music",
                "paragraphs": [
                    "最近歷史與推薦都來自 Apple Music，透過 MusicKit 提供。Music-list 只負責把這些內容安排在時鐘與控制周圍，不另建音樂目錄或賬號。",
                    "讀取範圍見[許可權與隱私](page:musickit-access-and-privacy)。"
                ]
            }
        ],
        "faq": [
            {
                "q": "Music-list 沒有佇列時會播放什麼？",
                "a": "會載入最近播放的歌曲；沒有最近歷史時使用個人推薦。"
            },
            {
                "q": "能在 Music-list 裡瀏覽歌單嗎？",
                "a": "可以。正在播放區域包含最近播放與推薦歌單。"
            },
            {
                "q": "音樂存在 Music-list 裡面嗎？",
                "a": "不存在。播放與推薦來自 Apple Music 的 MusicKit，Music-list 提供時鐘、控制與小元件。"
            },
            {
                "q": "最近播放的歌也有封面背景嗎？",
                "a": "有。當前歌曲的專輯封面會模糊後鋪在時鐘數字背後。"
            }
        ],
        "related": [
            "now-playing",
            "flip-clock",
            "album-artwork-colored-background",
            "musickit-access-and-privacy"
        ],
        "final": {
            "eyebrow": "Music-list · 發現",
            "title": "總有下一首適合此刻的歌。",
            "text": "下載 Music-list，讓時鐘跟著你的收聽記錄走。"
        }
    },
    "like-songs-from-the-clock": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "2027年1月1日",
        "reading_time": "約 5 分鐘",
        "eyebrow": "Vlog · 喜歡",
        "title": "在時鐘上喜歡一首歌，會發生什麼 | Music-list",
        "description": "Music-list 的心形按鈕透過 Apple Music 資料庫喜歡當前歌曲，改動跟隨你的 Apple Music 賬號，而不是留在應用內。",
        "keywords": "從時鐘喜歡歌曲, Apple Music 心形按鈕, 收藏歌曲 iPhone 時鐘, MusicKit 資料庫, Music-list",
        "h1": "時鐘上的一顆心，\n寫進你的資料庫。",
        "lede": "Music-list 讓你在顯示時間的同一屏喜歡當前歌曲。這個喜歡會回到 Apple Music，而不是存進一張單獨的清單。",
        "card_title": "不開啟 App 也能喜歡當前歌曲",
        "card_text": "心形按鈕透過 Apple Music 賬號寫回音樂資料庫。",
        "hero_screen": "connect",
        "hero_alt": "Music-list 的 Apple Music 連線介面，啟用播放控制與歌曲喜歡。",
        "key_points": [
            "心形按鈕透過音樂資料庫喜歡當前曲目。",
            "改動跟隨 Apple Music 賬號，而非留在 Music-list 內部。",
            "喜歡與播放控制位於同一個正在播放檢視。",
            "資料庫操作需要 MusicKit 許可權。"
        ],
        "sections": [
            {
                "eyebrow": "01 · 一次輕點",
                "h2": "喜歡該發生在聽見的那一下",
                "paragraphs": [
                    "喜歡一首歌最有用的時刻，就是聽到它的當下。事後另開播放器、找回曲目再點心形，步驟一多，這個念頭往往就過去了。Music-list 把心形按鈕與[正在播放控制](page:now-playing)放在一起。",
                    "手機擺在桌上時，這意味著你可以直接從[時鐘](page:flip-clock)標記一首歌，不必把它拿起來或切換應用。"
                ]
            },
            {
                "eyebrow": "02 · 改動去了哪裡",
                "h2": "它跟隨你的 Apple Music 賬號",
                "paragraphs": [
                    "這顆心不是 Music-list 的私人書籤。它透過音樂資料庫喜歡當前歌曲，改動會出現在你的 Apple Music 賬號裡，並跟著賬號走。",
                    "之所以能做到，是因為 Music-list 透過 MusicKit 讀取佇列併傳送資料庫操作，播放本身則由系統播放器完成；[許可權與隱私說明](page:musickit-access-and-privacy)把這條邊界寫得很清楚。"
                ]
            },
            {
                "eyebrow": "03 · 周圍的控制",
                "h2": "喜歡、切歌、暫停在同一處",
                "paragraphs": [
                    "心形按鈕旁邊就是上一首、播放或暫停、下一首，對一首歌做出反應只需在同一塊小區域完成。想在不開啟 App 時快速暫停或跳過，[主螢幕小元件](page:apple-music-home-screen-widget)仍然夠用。",
                    "時鐘、小元件與 App 都作用於同一條 Apple Music 佇列，在任一處點的喜歡都會寫回資料庫。"
                ]
            },
            {
                "eyebrow": "04 · 日常",
                "h2": "一塊漸漸瞭解你口味的桌面鍾",
                "paragraphs": [
                    "時間一長，你在時鐘上點過喜歡的歌會成為 Apple Music 歷史與推薦的一部分。佇列為空時，Music-list 又會取[最近播放與推薦歌單](page:recent-tracks-and-recommended-playlists)，於是這些小小的反應悄悄影響了之後出現的內容。",
                    "與此同時，[封面背景](page:album-artwork-colored-background)仍隨著下一首歌變化。"
                ],
                "bullets": [
                    "在正在播放介面點心形按鈕喜歡當前歌曲。",
                    "預期改動出現在 Apple Music，而非 Music-list 的獨立列表。",
                    "需要授予 MusicKit 許可權才能傳送資料庫操作。",
                    "快速暫停與切歌可交給主螢幕小元件。"
                ]
            },
            {
                "eyebrow": "05 · 許可權",
                "h2": "應用被允許做什麼",
                "paragraphs": [
                    "Music-list 申請音樂訪問，是為了讀取當前佇列、控制播放併傳送喜歡操作。你可以隨時在 iOS 設定裡檢視或更改；關閉許可權後時鐘仍能走時，但歌名、控制和心形按鈕都無法工作。",
                    "完整範圍見[許可權與隱私](page:musickit-access-and-privacy)。"
                ]
            }
        ],
        "faq": [
            {
                "q": "心形按鈕會改動我的 Apple Music 資料庫嗎？",
                "a": "會。喜歡操作透過音樂資料庫完成，改動跟隨你的 Apple Music 賬號，而不是留在 Music-list 內。"
            },
            {
                "q": "能直接從時鐘喜歡歌曲嗎？",
                "a": "可以。心形按鈕就在時鐘上的正在播放控制裡。"
            },
            {
                "q": "喜歡歌曲需要許可權嗎？",
                "a": "需要。MusicKit 要獲得音樂訪問許可權，才能讀取佇列併傳送資料庫操作。"
            },
            {
                "q": "關掉音樂訪問會怎樣？",
                "a": "時鐘仍可顯示時間，但當前歌曲、播放控制與喜歡按鈕要等重新授權後才能工作。"
            }
        ],
        "related": [
            "now-playing",
            "flip-clock",
            "musickit-access-and-privacy",
            "recent-tracks-and-recommended-playlists"
        ],
        "final": {
            "eyebrow": "Music-list · 喜歡",
            "title": "聽見就記下，不必等回頭。",
            "text": "下載 Music-list，把心形按鈕放在時鐘旁邊。"
        }
    },
    "small-medium-large-music-widgets": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "2027年1月1日",
        "reading_time": "約 6 分鐘",
        "eyebrow": "Vlog · 佈局",
        "title": "小、中、大音樂小元件怎麼選 | Music-list",
        "description": "對比 Music-list Default 與 Colorful 風格的小、中、大尺寸，按主螢幕留白與播放控制的易用度挑選。",
        "keywords": "小中大音樂小元件, iPhone 小元件尺寸, 主螢幕音樂佈局, Colorful 小元件, Music-list",
        "h1": "三種尺寸，\n兩種風格，一首歌。",
        "lede": "Music-list 的兩種小元件風格都支援小、中、大尺寸。怎麼挑一版既貼合頁面、按鈕又好點？",
        "card_title": "選一個適合頁面的尺寸",
        "card_text": "Default 與 Colorful，從小到大，每種都帶播放控制。",
        "hero_screen": "widgets",
        "hero_alt": "Music-list 多種尺寸與風格的音樂小元件，含封面與播放控制。",
        "key_points": [
            "Default 與 Colorful 兩種風格都支援小、中、大尺寸。",
            "每種尺寸都包含封面、當前歌曲與播放控制。",
            "大尺寸給封面更多空間，小尺寸是緊湊的控制入口。",
            "新增後可隨時重新選擇風格與尺寸。"
        ],
        "sections": [
            {
                "eyebrow": "01 · 組合",
                "h2": "兩種風格，三種尺寸",
                "paragraphs": [
                    "[音樂小元件](page:music-widget)的選擇很簡單：風格在 Default 與 Colorful 之間，尺寸在小、中、大之間。Default 畫面剋制，讓封面與歌名安靜地待著；Colorful 更貼近封面色彩，主螢幕更明快。",
                    "播放控制屬於每一種尺寸，因此挑尺寸只關乎空間與視覺重心，不必擔心少了功能。"
                ]
            },
            {
                "eyebrow": "02 · 小尺寸",
                "h2": "塞在圖示之間的緊湊控制",
                "paragraphs": [
                    "頁面已經比較滿、只想要快速暫停或切歌時，小尺寸正合適。封面與控制收得緊湊，能與其他 App 並排而不佔滿整頁。",
                    "如果時鐘已經擺在桌上，手機上的小元件就是[時鐘控制](page:flip-clock)的隨身版本。"
                ]
            },
            {
                "eyebrow": "03 · 中尺寸",
                "h2": "日常最平衡的一檔",
                "paragraphs": [
                    "中尺寸留出了看清封面與歌名的空間，播放按鈕也仍然好點。對多數主螢幕布局來說，它是最容易長期相處的一檔。",
                    "想讓封面配色同時出現在手機和桌面，可把中尺寸設為 Colorful，與[封面背景時鐘](page:album-artwork-colored-background)呼應。"
                ]
            },
            {
                "eyebrow": "04 · 大尺寸",
                "h2": "讓音樂獨佔一頁",
                "paragraphs": [
                    "大尺寸給封面充分呼吸空間，把一頁主螢幕變成小小的聆聽介面。適合專門留作音樂的一頁，尤其旁邊還有[正在播放](page:now-playing)可看歌單與喜歡。",
                    "無論從哪一檔開始，長按小元件都能改風格與尺寸，選擇並不鎖定。"
                ],
                "bullets": [
                    "小：擁擠頁面裡的緊湊播放控制。",
                    "中：封面、歌名與按鈕都舒服的平衡檔。",
                    "大：以封面為主角的音樂頁。",
                    "Default 偏剋制，Colorful 呼應封面配色。"
                ]
            },
            {
                "eyebrow": "05 · 重新整理與會員",
                "h2": "保持當前狀態",
                "paragraphs": [
                    "小元件按 iOS 的安排重新整理；歌曲變化時應用會請求重新整理，開啟一次 App 可強制同步當前狀態。試用結束後，小元件會要求一次性會員購買才會繼續更新。",
                    "從主螢幕到時鐘的完整控制路徑，見[不開啟 App 也能播放、暫停與切歌](page:play-pause-skip-from-widget)。"
                ]
            }
        ],
        "faq": [
            {
                "q": "Music-list 支援哪些小元件尺寸？",
                "a": "Default 與 Colorful 兩種風格都支援小、中、大三種主螢幕尺寸。"
            },
            {
                "q": "每種尺寸都有播放控制嗎？",
                "a": "都有。封面、當前歌曲與播放、上一首、下一首都包含在內。"
            },
            {
                "q": "新增後還能修改嗎？",
                "a": "可以。長按主螢幕上的小元件即可重新選擇風格與尺寸。"
            },
            {
                "q": "小元件為什麼有時顯示舊歌？",
                "a": "iOS 安排重新整理節奏；歌曲變化時應用會請求重新整理，開啟 App 可強制顯示當前狀態。"
            }
        ],
        "related": [
            "music-widget",
            "apple-music-home-screen-widget",
            "play-pause-skip-from-widget",
            "album-artwork-colored-background"
        ],
        "final": {
            "eyebrow": "Music-list · 小元件",
            "title": "找到適合那一頁的尺寸。",
            "text": "下載 Music-list，把帶播放控制的音樂小元件放到主螢幕。"
        }
    },
    "musickit-access-and-privacy": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "2027年1月1日",
        "reading_time": "約 6 分鐘",
        "eyebrow": "Vlog · 隱私",
        "title": "Music-list 的 MusicKit 許可權與隱私邊界 | Music-list",
        "description": "Music-list 如何透過 MusicKit 讀取 Apple Music 佇列、把播放交給系統播放器，並在不設自己賬號的情況下把設定留在裝置本機。",
        "keywords": "MusicKit 隱私, Apple Music 許可權, 無賬號音樂時鐘, 音樂小元件隱私, Music-list",
        "h1": "音樂訪問，\n守在自己的邊界裡。",
        "lede": "Music-list 圍繞 Apple Music 而存在，並不取代它。這裡說清音樂許可權用來做什麼，哪些內容留在裝置上。",
        "card_title": "一項範圍明確的音樂許可權",
        "card_text": "MusicKit 讀取佇列並控制播放；設定留在裝置本機，無需 Music-list 賬號。",
        "hero_screen": "connect",
        "hero_alt": "Music-list 的 Apple Music 許可權與連線畫面。",
        "key_points": [
            "透過一頁許可權說明使用 MusicKit 讀取音樂資料庫。",
            "播放交給 Apple Music 系統播放器。",
            "Music-list 沒有自己的賬號。",
            "應用設定儲存在裝置本機。"
        ],
        "sections": [
            {
                "eyebrow": "01 · 許可權",
                "h2": "音樂訪問用來做什麼",
                "paragraphs": [
                    "要在時鐘下顯示當前歌曲並放上控制按鈕，Music-list 需要知道 Apple Music 正在播什麼。它透過 MusicKit 在一頁許可權說明中請求訪問，用這項許可權讀取當前佇列併傳送播放指令。",
                    "沒有許可權時，[時鐘](page:flip-clock)依然走時，但歌名、封面背景與控制不會出現。這項決定隨時可以在 iOS 設定裡更改。"
                ]
            },
            {
                "eyebrow": "02 · 播放器",
                "h2": "播放屬於系統",
                "paragraphs": [
                    "Music-list 不另建播放引擎，也不維護一套音樂目錄。播放跑在 Apple Music 系統播放器上，所以從時鐘切到[主螢幕小元件](page:apple-music-home-screen-widget)或別的 Apple Music 介面時，同一首歌會連續播下去。",
                    "喜歡歌曲等資料庫操作同樣回到 Apple Music 賬號，見[在時鐘上喜歡一首歌](page:like-songs-from-the-clock)。"
                ]
            },
            {
                "eyebrow": "03 · 本機",
                "h2": "不需要賬號的設定",
                "paragraphs": [
                    "Music-list 沒有賬號、登入或個人資料，設定儲存在裝置本機。會員是透過 App Store 的一次性購買，試用在前，不是繫結身份的週期訂閱。",
                    "這種分工在共用手機或放在廚房的 iPad 上很實用：時鐘可以顯示時間和當前歌曲，卻不需要你在 Music-list 裡建立任何東西。"
                ]
            },
            {
                "eyebrow": "04 · Apple Music",
                "h2": "訂閱的邊界",
                "paragraphs": [
                    "Apple Music 本身是另一項服務。沒有 Apple Music 訂閱時，曲庫播放可能受 Apple 限制，應用也可能顯示 Apple Music 的訂閱頁面；Music-list 的小元件則在試用結束後要求一次性會員購買才會繼續更新。",
                    "[小元件指南](page:apple-music-home-screen-widget)詳述這一流程，[正在播放](page:now-playing)則說明許可權開啟了哪些時鐘功能。"
                ],
                "bullets": [
                    "一次授予音樂訪問，把時鐘連到 Apple Music。",
                    "播放由系統播放器完成，不發生在 Music-list 內部。",
                    "隨時可在 iOS 設定中檢視或撤銷許可權。",
                    "無需 Music-list 賬號，設定留在裝置本機。"
                ]
            },
            {
                "eyebrow": "05 · 準確範圍",
                "h2": "閱讀隱私政策",
                "paragraphs": [
                    "應用的隱私政策準確說明了 Apple Music 訪問與設定儲存的處理方式。如果你打算把手機長期擺在音箱旁當[桌面音樂時鐘](page:desk-clock-music-workflow)，值得在賦予它這個固定角色前先看一眼。",
                    "邊界很簡單：Apple Music 提供音樂，系統負責播放，Music-list 提供時鐘、封面背景與控制。"
                ]
            }
        ],
        "faq": [
            {
                "q": "為什麼 Music-list 要申請音樂訪問許可權？",
                "a": "MusicKit 需要許可權讀取當前佇列並控制播放，這樣時鐘才能顯示歌曲與控制按鈕。"
            },
            {
                "q": "Music-list 有自己的賬號嗎？",
                "a": "沒有。無需賬號或登入，設定儲存在裝置本機。"
            },
            {
                "q": "播放是在 Music-list 裡進行的嗎？",
                "a": "不是。播放由 Apple Music 系統播放器完成，Music-list 顯示狀態併傳送控制指令。"
            },
            {
                "q": "沒有 Apple Music 訂閱會怎樣？",
                "a": "時鐘仍能執行，但曲庫播放可能受 Apple 限制，應用也可能顯示 Apple Music 訂閱頁面。"
            }
        ],
        "related": [
            "now-playing",
            "flip-clock",
            "like-songs-from-the-clock",
            "apple-music-home-screen-widget"
        ],
        "final": {
            "eyebrow": "Music-list · 隱私",
            "title": "給音樂訪問劃一條清楚的線。",
            "text": "下載 Music-list，自己決定時鐘可以看到什麼。"
        }
    },
    "desk-clock-music-workflow": {
        "published": "2027-01-01",
        "updated": "2027-01-01",
        "updated_display": "2027年1月1日",
        "reading_time": "約 6 分鐘",
        "eyebrow": "Vlog · 工作流",
        "title": "把 iPhone 佈置成工作時的音樂桌面時鐘 | Music-list",
        "description": "用 Music-list 把時間與音樂放在一張桌面上：大號數字、封面背景、播放控制，以及關於自動鎖定與充電的實際說明。",
        "keywords": "iPhone 音樂桌面時鐘, 工作時聽歌時鐘, 桌面音樂設定, 手機當時鍾放音箱旁, Music-list",
        "h1": "一塊會放音樂的\n桌面時鐘。",
        "lede": "把手機放在看得見時間與歌曲的位置。Music-list 讓桌面時鐘順便成為一塊安靜的 Apple Music 控制面板。",
        "card_title": "時間與音樂共用一張桌面",
        "card_text": "數字、日期、封面背景與播放控制集中在一塊螢幕。",
        "hero_screen": "clock",
        "hero_alt": "Music-list 數字時鐘顯示日期星期、模糊封面、當前歌曲與播放控制。",
        "key_points": [
            "大號數字與日期星期位於當前歌曲上方。",
            "數字下方的控制免去開啟音樂 App 的步驟。",
            "模糊封面讓長時間擺放的螢幕保持柔和。",
            "Music-list 不修改自動鎖定，充電與系統設定需要一起考慮。"
        ],
        "sections": [
            {
                "eyebrow": "01 · 位置",
                "h2": "給手機一個看得見的位置",
                "paragraphs": [
                    "桌面時鐘最好放在視線自然落到的地方：顯示器旁、音箱邊，或做飯時的廚房檯面。Music-list 正是為這個距離設計的，[大號數字](page:flip-clock)上方還有日期與星期。",
                    "歌曲與控制就在數字下方，手機不再是需要拿起來檢視的裝置，而成了時間與聲音共用的小面板。"
                ]
            },
            {
                "eyebrow": "02 · 控制",
                "h2": "不打斷手頭的事就能回應一首歌",
                "paragraphs": [
                    "工作時最常用的動作很小：來電話時暫停、跳過打斷了專注的歌、遇到喜歡的順手點個喜歡。它們都在[正在播放控制](page:now-playing)裡，就在時鐘數字下方。",
                    "拿起手機時，[主螢幕小元件](page:apple-music-home-screen-widget)同樣提供暫停與切歌，適合時鐘沒有開啟的片刻。"
                ]
            },
            {
                "eyebrow": "03 · 背景",
                "h2": "讓封面柔化桌面",
                "paragraphs": [
                    "[模糊封面背景](page:album-artwork-colored-background)隨每首歌緩慢變化，一塊亮上幾個小時的螢幕因此不會顯得呆板，又不至於像一塊刺眼的廣告牌。",
                    "沒有佇列時，Music-list 會用[最近播放與推薦](page:recent-tracks-and-recommended-playlists)補上，桌面設定無需事先準備歌單就能工作。"
                ]
            },
            {
                "eyebrow": "04 · 亮屏",
                "h2": "自動鎖定、充電與一句實話",
                "paragraphs": [
                    "Music-list 不會修改 iOS 自動鎖定設定。若希望時鐘與歌曲在整個工作時段都可見，請保持手機連線充電器，並在 iOS 設定中把自動鎖定調長，或抬眼時輕觸喚醒螢幕。",
                    "持續點亮的螢幕會耗電，全天擺在桌上的最簡單辦法，是沿桌揹走一根充電線。這與自帶常亮開關的專用時鐘不同：它依賴系統設定，而不是應用內的一個按鈕。"
                ],
                "bullets": [
                    "放在音箱或顯示器旁，確保數字清晰可讀。",
                    "長時間擺放時連線電源，按需調整 iOS 自動鎖定。",
                    "用時鐘下方的控制暫停、切歌與喜歡。",
                    "搭配主螢幕小元件，帶走手機時也能快速控制。"
                ]
            },
            {
                "eyebrow": "05 · 前提",
                "h2": "音樂、會員與隱私",
                "paragraphs": [
                    "時鐘本身可獨立執行，但封面、播放與喜歡需要 MusicKit 音樂訪問。Apple Music 訂閱規則由 Apple 決定；Music-list 提供試用和 App Store 一次性會員購買，不是週期訂閱。",
                    "兩者之間的準確分工見[許可權與隱私](page:musickit-access-and-privacy)。"
                ]
            }
        ],
        "faq": [
            {
                "q": "Music-list 會讓桌面時鐘螢幕一直亮著嗎？",
                "a": "不會。它不修改系統自動鎖定設定；想讓螢幕亮得更久，請連線充電器並在 iOS 設定裡調整自動鎖定。"
            },
            {
                "q": "不開啟 App 也能控制播放嗎？",
                "a": "可以。時鐘下方的控制與主螢幕小元件都提供播放、暫停、上一首與下一首。"
            },
            {
                "q": "沒有佇列時桌面時鐘會顯示什麼？",
                "a": "會載入最近播放的歌曲；沒有最近歷史時使用個人推薦。"
            },
            {
                "q": "桌面設定需要 Music-list 賬號嗎？",
                "a": "不需要。Music-list 沒有自己的賬號，設定留在裝置本機，音樂透過 MusicKit 來自 Apple Music。"
            }
        ],
        "related": [
            "flip-clock",
            "now-playing",
            "play-pause-skip-from-widget",
            "musickit-access-and-privacy"
        ],
        "final": {
            "eyebrow": "Music-list · 桌面設定",
            "title": "把時間與音樂一起放上桌。",
            "text": "下載 Music-list，讓一塊螢幕同時照看時間與歌單。"
        }
    }
})
