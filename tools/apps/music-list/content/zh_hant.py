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
