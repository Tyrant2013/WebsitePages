# -*- coding: utf-8 -*-
"""Vietnamese copy for the PickPix site.

Facts come from PickPix 2.4.0: random rounds of photos, the keep and delete
swipes, the review groups (random, on this day, month, media type, album), the
related photos by date or place, the album overview with unified, bursts and
empty albums, the review calendar and the free daily rounds with a lifetime Pro
purchase. No prices or review counts are asserted.
"""

UI = {
    "skip": "Chuyển đến nội dung",
    "brand_home": "Trang chủ PickPix",
    "primary_nav": "Điều hướng chính",
    "language": "Ngôn ngữ",
    "home": "Trang chủ",
    "features": "Tính năng",
    "support": "Hỗ trợ",
    "privacy": "Quyền riêng tư",
    "store_kicker": "Tải trên",
    "store_label": "App Store",
    "learn_more": "Tìm hiểu thêm",
    "quick_answer": "Tóm lại",
    "faq_eyebrow": "Câu hỏi",
    "faq_title": "Những điều bạn có thể muốn biết",
    "related_title": "Xem tiếp",
    "final_eyebrow": "Một lượt",
    "final_title": "Giữ những tấm đáng giữ.",
    "final_text": "Tải PickPix, rút một lượt ảnh và để album nhẹ hơn lúc bạn mở nó.",
    "footer_tagline": "Ứng dụng dọn ảnh rút ra từng lượt ảnh, giữ lại những tấm đáng giữ và dọn luôn các album trống phía sau.",
    "footer_explore": "Khám phá",
    "footer_legal": "Trợ giúp",
    "rights": "© 2026 PickPix. Bảo lưu mọi quyền.",
    "breadcrumb": "Đường dẫn",
    "updated_label": "Cập nhật",
}

PAGES = {}

PAGES["home"] = {
    "title": "PickPix — dọn ảnh bằng cách giữ điều đáng giữ",
    "description": "Rút ảnh ngẫu nhiên, hôm nay năm trước, theo tháng, loại hay album, rồi giữ hoặc xóa bằng một cú vuốt. Dọn album trống và xem ảnh liên quan cùng nhau.",
    "keywords": "PickPix, ứng dụng dọn ảnh, ảnh ngẫu nhiên, sắp xếp album, album trống, ảnh trùng, xem lại ảnh, dọn ảnh iPhone",
    "eyebrow": "Dọn ảnh",
    "h1": "Giữ những tấm\n*đáng giữ.*",
    "lede": "PickPix chia cả thư viện ảnh thành những lượt nhỏ. Mỗi lượt là một quyết định nhanh, và album nhẹ dần mà không cần rà từng thư mục một.",
    "hero_points": [
        "Rút ảnh từ toàn bộ thư viện",
        "Vuốt để giữ hoặc xóa, có hoàn tác",
        "Dọn album trống và nhóm chụp liên tục",
        "Xem ảnh liên quan cùng một chỗ",
    ],
    "hero_secondary": "Xem một lượt hoạt động thế nào",
    "hero_screen": "home",
    "hero_alt": "Trang chủ PickPix với chồng thẻ ảnh, nhãn Random và hai nút Organize và Albums.",
    "hero_badge": "Từng lượt một",
    "hero_icon": "stack",
    "strip": ["Lượt ngẫu nhiên", "Vuốt dọn", "Album", "Ảnh liên quan", "Theo tháng", "Pro"],
    "features_intro": {
        "eyebrow": "Bên trong PickPix",
        "title": "Bốn cách đi qua một thư viện.",
        "text": "Một lượt ảnh, vài nhóm xem lại, danh sách album và những tấm ảnh thuộc cùng một khoảnh khắc — mỗi trang theo một cách.",
    },
    "features": [
        {
            "icon": "stack",
            "kicker": "01 · Dọn ảnh",
            "title": "Quyết định bằng một cú vuốt",
            "text": "Giữ tấm ở lại, xóa tấm không cần, và hoàn tác cú giữ khi ngón tay đi quá nhanh.",
            "link": "photo-cleanup",
            "link_label": "Xem cách dọn ảnh",
        },
        {
            "icon": "shuffle",
            "kicker": "02 · Nhóm xem lại",
            "title": "Ngẫu nhiên, hôm nay, một tháng",
            "text": "Rút từ toàn bộ thư viện, từ ngày này các năm trước, từ một tháng, một loại hay một album.",
            "link": "random-photo-review",
            "link_label": "Xem các nhóm",
        },
        {
            "icon": "folder",
            "kicker": "03 · Album",
            "title": "Mỗi album, kèm tiến độ",
            "text": "Xem mỗi album đã xem lại bao nhiêu, tìm album trống và đưa ảnh giữ lại vào album.",
            "link": "photo-albums",
            "link_label": "Xem album",
        },
        {
            "icon": "link",
            "kicker": "04 · Ảnh liên quan",
            "title": "Cùng khoảnh khắc, cạnh nhau",
            "text": "Ảnh cùng ngày hoặc cùng địa điểm hiện cùng nhau, để giữ một tấm và xóa phần còn lại ngay tại đó.",
            "link": "related-photos",
            "link_label": "Xem ảnh liên quan",
        },
    ],
    "gallery": {
        "eyebrow": "Nhìn vào bên trong",
        "title": "Chồng ảnh, nhóm xem lại, album.",
        "text": "Màn hình thật từ ứng dụng: một lượt ngẫu nhiên, menu xem lại, ảnh liên quan và danh sách album.",
        "items": [
            {"screen": "home", "kicker": "Trang chủ", "title": "Một chồng ảnh chờ quyết định.", "alt": "Trang chủ PickPix với ba thẻ ảnh xếp chồng và hai nút Organize, Albums."},
            {"screen": "menu", "kicker": "Nhóm", "title": "Năm lối vào thư viện.", "alt": "Menu xem lại PickPix với Random, On This Day, Pick a month, Media Type và Pick an album."},
            {"screen": "related", "kicker": "Liên quan", "title": "Cùng một ngày, đặt cạnh nhau.", "alt": "Lưới ảnh liên quan của PickPix với ảnh cùng ngày và gợi ý giữ, xóa."},
            {"screen": "albums", "kicker": "Album", "title": "Tất cả, chụp liên tục và album trống.", "alt": "Màn hình album PickPix với các mục Unified, Bursts, Empty Albums và album của bạn bên dưới."},
        ],
    },
    "values": {
        "eyebrow": "Cách làm",
        "title": "Quyết định nhỏ tốt hơn một cuộc tổng rà soát.",
        "text": "Không ai muốn xem lại mười nghìn tấm ảnh. PickPix chia đơn vị đủ nhỏ để hoàn thành trong lúc chờ đợi.",
        "items": [
            {"title": "Một lượt, không phải dự án", "text": "Ảnh đến từng nhóm nhỏ. Lượt kết thúc khi hết ảnh, lượt sau có thể đợi."},
            {"title": "Xóa vẫn có chủ đích", "text": "Cú giữ có thể hoàn tác, ảnh yêu thích hỏi lại trước khi xóa, và số ảnh đã xóa hiện trước khi lượt kết thúc."},
            {"title": "Thư viện vẫn là của bạn", "text": "Ảnh được đọc và thay đổi qua thư viện ảnh hệ thống. Không có tài khoản PickPix và không tải lên."},
        ],
    },
    "pro": {
        "eyebrow": "PickPix Pro",
        "title": "Không giới hạn lượt, một lần mua.",
        "text": "Bản miễn phí cho phép một số lượt xem lại mỗi ngày. Pro bỏ giới hạn đó bằng một lần mua trọn đời, hiển thị trên màn hình mua của App Store.",
        "bullets": [
            "Không giới hạn lượt xem lại",
            "Một lần mua trọn đời",
            "Khôi phục trên máy mới với cùng tài khoản Apple",
        ],
        "link_label": "Xem PickPix trên App Store",
        "icon": "spark",
    },
    "trust": {
        "eyebrow": "Ảnh của bạn",
        "title": "Ảnh vẫn ở trong thư viện.",
        "text": "PickPix làm việc qua thư viện ảnh mà iOS đã quản lý. Ảnh không được sao chép lên máy chủ của PickPix, và ảnh trên iCloud chỉ được tải khi cần hiển thị.",
        "points": [
            {"title": "Xin quyền trước", "text": "Ứng dụng xin quyền truy cập thư viện ảnh trước khi rút lượt đầu tiên và giải thích sẽ đọc gì."},
            {"title": "Hiểu iCloud", "text": "Ảnh chỉ có trên iCloud được tải kèm tiến độ khi ảnh thu nhỏ hiện ra, và có thể hủy."},
            {"title": "Xóa là thao tác hệ thống", "text": "Xóa đi qua thư viện ảnh hệ thống, nên iOS giữ bản trong album Gần đây đã xóa và quy tắc xác nhận riêng."},
        ],
        "link_label": "Đọc chính sách quyền riêng tư",
    },
    "faq": [
        {
            "q": "Một lượt diễn ra thế nào?",
            "a": "PickPix rút một nhóm ảnh nhỏ và hiển thị thành chồng. Vuốt một hướng để giữ, hướng còn lại để xóa; lượt kết thúc khi nhóm ảnh đã được xem hết.",
        },
        {
            "q": "Có thể hoàn tác khi xóa không?",
            "a": "Cú giữ có thể hoàn tác. Ảnh đã xóa đi qua thư viện ảnh hệ thống, nơi iOS giữ album Gần đây đã xóa.",
        },
        {
            "q": "Có bản miễn phí không?",
            "a": "Có. Bản miễn phí cho phép một số lượt xem lại mỗi ngày, và Pro bỏ giới hạn đó bằng một lần mua trọn đời.",
        },
        {
            "q": "PickPix có tải ảnh lên không?",
            "a": "Không. Ảnh được đọc và thay đổi qua thư viện ảnh hệ thống; ảnh trên iCloud chỉ được tải để hiển thị trong một lượt.",
        },
    ],
    "faq_title": "Vài câu hỏi thực tế",
    "final": {
        "eyebrow": "Bắt đầu một lượt",
        "title": "Album nhẹ hơn, từng tấm một.",
        "text": "Tải PickPix, chọn một nhóm và giữ tấm ảnh đầu tiên vẫn còn ý nghĩa.",
    },
}

PAGES["photo-cleanup"] = {
    "title": "Vuốt để giữ hoặc xóa ảnh | PickPix",
    "description": "Một lượt ảnh trên màn hình: vuốt để giữ, vuốt để xóa, hoàn tác cú giữ và hỏi lại trước khi xóa ảnh yêu thích.",
    "keywords": "dọn ảnh bằng vuốt, xóa ảnh nhanh, sắp xếp ảnh, dọn dung lượng iPhone, PickPix",
    "eyebrow": "Dọn ảnh",
    "h1": "Một tấm ảnh, một cú vuốt.",
    "lede": "Màn hình dọn ảnh chỉ có một chồng ảnh. Ngày chụp ở trên, số ảnh đã xóa ở dưới, và quyết định nằm ở một ngón tay.",
    "quick": [
        "Mỗi lượt một chồng ảnh.",
        "Một hướng giữ, hướng kia xóa.",
        "Ảnh yêu thích hỏi lại trước khi xóa.",
    ],
    "hero_screen": "organize",
    "hero_alt": "Màn hình dọn ảnh PickPix với một tấm ảnh, ngày ở trên, nút xóa và gợi ý vuốt ở dưới.",
    "section_screen": "albums-empty",
    "section_alt": "Màn hình album trống của PickPix liệt kê một album trống và nút Done.",
    "section_caption": "Album trống được dọn ở màn hình riêng.",
    "sections": [
        {
            "eyebrow": "Lượt ảnh",
            "h2": "Một chồng ảnh có thể xem hết.",
            "paragraphs": [
                "Mỗi lượt gồm một nhóm ảnh nhỏ, rút từ nhóm đã chọn ở trang chủ. Ảnh phủ kín màn hình, ngày chụp nằm trong viên thuốc ở trên, và gợi ý ở dưới giải thích hai hướng vuốt.",
                "Lượt kết thúc khi nhóm ảnh đã xem hết. Không cần cuộn lại toàn bộ thư viện và không có lượt thứ hai, trừ khi bạn mở lượt mới.",
            ],
        },
        {
            "eyebrow": "An toàn",
            "h2": "Nhanh, nhưng không cẩu thả.",
            "paragraphs": [
                "Cú giữ có thể hoàn tác, nên một cú vuốt sai hướng không phải là quyết định cuối. Ảnh đã nằm trong mục yêu thích sẽ hỏi lại trước khi xóa, vì trái tim cũng là một quyết định.",
                "Việc xóa đi qua thư viện ảnh hệ thống, nên iOS giữ album Gần đây đã xóa của riêng nó. Ứng dụng hiện số ảnh đã xóa trước khi lượt kết thúc.",
            ],
        },
        {
            "eyebrow": "Phần còn lại",
            "h2": "Album trống và nhóm chụp liên tục.",
            "paragraphs": [
                "Sau khi xử lý ảnh, danh sách album vẫn còn những chiếc hộp: album không còn gì bên trong và nhóm chụp liên tục với nhiều khung gần giống nhau. Cả hai có mục riêng, kèm số lượng.",
                "Một nhóm chụp liên tục có thể giữ lại đúng khung đáng giữ và xóa phần còn lại trong một thao tác, thay vì từng ảnh một.",
            ],
            "bullets": [
                "Hai hướng vuốt để giữ và xóa.",
                "Hoàn tác cú giữ, hỏi lại với ảnh yêu thích.",
                "Dọn album trống và nhóm chụp liên tục theo lô.",
            ],
        },
    ],
    "faq": [
        {
            "q": "Hướng nào để giữ ảnh?",
            "a": "Gợi ý ở cuối màn hình dọn ảnh hiện hai hướng trước cú vuốt đầu tiên: một hướng giữ ảnh, hướng kia xóa.",
        },
        {
            "q": "Ảnh đã xóa đi đâu?",
            "a": "Ảnh được xóa qua thư viện ảnh hệ thống, nơi album Gần đây đã xóa còn giữ nó một thời gian, nên vẫn có thể khôi phục ở đó.",
        },
        {
            "q": "Có thể hoàn tác cú giữ không?",
            "a": "Có. Trước khi lượt kết thúc, vuốt ngược lại để hoàn tác cú giữ vừa rồi.",
        },
    ],
    "faq_title": "Về việc dọn ảnh",
    "related": ["random-photo-review", "photo-albums", "related-photos"],
    "nav_label": "Dọn ảnh",
    "card_title": "Dọn ảnh bằng vuốt",
    "card_text": "Giữ hoặc xóa bằng một cú vuốt, có hoàn tác phía sau.",
    "updated": "2026-12-30",
    "final": {
        "eyebrow": "Cầm điện thoại lên",
        "title": "Từng cú vuốt một.",
        "text": "Tải PickPix và xong một lượt trong lúc chờ nước sôi.",
    },
}

PAGES["random-photo-review"] = {
    "title": "Xem lại ảnh ngẫu nhiên theo tháng, loại, album | PickPix",
    "description": "Chọn ngẫu nhiên, hôm nay năm trước, một tháng, một loại phương tiện hay một album để PickPix rút ảnh; lịch xem lại cho biết bạn đã đi đến đâu.",
    "keywords": "xem lại ảnh ngẫu nhiên, ảnh hôm nay năm trước, xem lại theo tháng, lọc theo loại, lịch xem lại, PickPix",
    "eyebrow": "Nhóm xem lại",
    "h1": "Năm lối vào một thư viện cũ.",
    "lede": "Cả thư viện quá lớn để bắt đầu. PickPix hỏi muốn rút từ phần nào, rồi tiếp tục rút từ phần đó cho đến khi xem hết.",
    "quick": [
        "Ngẫu nhiên, hôm nay, tháng, loại hoặc album.",
        "Danh sách tháng kèm số ảnh từng tháng.",
        "Lịch xem lại và tiến độ theo năm chụp.",
    ],
    "hero_screen": "menu",
    "hero_alt": "Menu xem lại PickPix với Random, On This Day, Pick a month, Media Type và Pick an album bên cạnh chồng ảnh.",
    "section_screen": "month-picker",
    "section_alt": "Màn hình xem lại theo tháng của PickPix liệt kê các tháng với tổng số và số chưa xem.",
    "section_caption": "Danh sách tháng cho biết mỗi tháng còn lại bao nhiêu.",
    "sections": [
        {
            "eyebrow": "Năm nhóm",
            "h2": "Bắt đầu ở nơi quen thuộc.",
            "paragraphs": [
                "Ngẫu nhiên rút từ mọi thứ. Hôm nay quay lại đúng ngày này các năm trước. Một tháng thu hẹp vào một tháng. Loại phương tiện tách ảnh, video và Live Photo. Album chỉ ở trong một album.",
                "Lựa chọn quyết định nguồn rút cho những lượt tiếp theo, nên một buổi có thể ở lại trong một tháng cho đến khi xong thay vì nhảy khắp thư viện.",
            ],
        },
        {
            "eyebrow": "Danh sách tháng",
            "h2": "Một con số bên cạnh mỗi tháng.",
            "paragraphs": [
                "Màn hình xem lại theo tháng nhóm thư viện theo năm, rồi liệt kê từng tháng với tổng số ảnh và số chưa xem lại. Tháng có nhiều ảnh chưa xem nhất là nơi nên bắt đầu.",
                "Album dùng cùng cách: mỗi album hiện tổng số và đã xem lại bao nhiêu.",
            ],
        },
        {
            "eyebrow": "Lịch",
            "h2": "Bằng chứng rằng việc đó đã xảy ra.",
            "paragraphs": [
                "Lịch xem lại đánh dấu những ngày đã xong ít nhất một lượt, và màn hình tiến độ so sánh số ngày, tuần, tháng đã xem với số ngày, tuần, tháng có ảnh.",
                "Tiến độ theo năm chụp trả lời câu hỏi khác: những năm nào của thư viện chưa từng được mở.",
            ],
            "bullets": [
                "Năm nguồn rút cho lượt kế tiếp.",
                "Danh sách tháng với số chưa xem.",
                "Lịch xem lại và tiến độ theo năm chụp.",
            ],
        },
    ],
    "faq": [
        {
            "q": "Hôm nay hiển thị gì?",
            "a": "Ảnh chụp cùng ngày này trong những năm trước, nên lượt xem quay lại một ngày trong lịch sử thư viện.",
        },
        {
            "q": "Có thể chỉ xem lại video không?",
            "a": "Có. Loại phương tiện tách ảnh, video và Live Photo, và loại đã chọn trở thành nguồn rút cho các lượt tiếp theo.",
        },
        {
            "q": "Lịch xem lại đếm gì?",
            "a": "Nó đánh dấu những ngày đã xong ít nhất một lượt, và màn hình tiến độ so sánh với những ngày, tuần, tháng có ảnh.",
        },
    ],
    "faq_title": "Về nhóm xem lại",
    "related": ["photo-cleanup", "photo-albums", "related-photos"],
    "nav_label": "Nhóm xem lại",
    "card_title": "Xem lại ngẫu nhiên",
    "card_text": "Ngẫu nhiên, hôm nay, một tháng, một loại hoặc album.",
    "updated": "2026-12-30",
    "final": {
        "eyebrow": "Chọn một phần",
        "title": "Bắt đầu với một tháng.",
        "text": "Tải PickPix và mở tháng có nhiều ảnh chưa xem nhất.",
    },
}

PAGES["photo-albums"] = {
    "title": "Dọn album trống và nhóm chụp liên tục | PickPix",
    "description": "Xem mỗi album với số ảnh đã xem, tìm album trống và nhóm chụp liên tục, rồi đưa ảnh giữ lại vào album có sẵn hoặc album mới.",
    "keywords": "dọn album ảnh, album trống, ảnh chụp liên tục, sắp xếp album, thêm vào album, PickPix",
    "eyebrow": "Album",
    "h1": "Danh sách album, kèm phần thừa.",
    "lede": "Ảnh chỉ là một nửa thư viện. Nửa còn lại là những chiếc hộp: album trống, nhóm chụp liên tục lặp lại, và album nhiều năm chưa mở.",
    "quick": [
        "Ba mục: tất cả, chụp liên tục, album trống.",
        "Mỗi album có tổng số và số đã xem.",
        "Đưa ảnh giữ lại vào album cũ hoặc mới.",
    ],
    "hero_screen": "albums",
    "hero_alt": "Màn hình album PickPix với các mục Unified, Bursts, Empty Albums và album của bạn kèm số đã xem.",
    "section_screen": "album-detail",
    "section_alt": "Chi tiết album PickPix với khoảng ngày, số ảnh và lưới ảnh.",
    "section_caption": "Mở album là lưới ảnh và con số của riêng nó.",
    "sections": [
        {
            "eyebrow": "Ba mục",
            "h2": "Tất cả, chụp liên tục, album trống.",
            "paragraphs": [
                "Tất cả gom toàn bộ thư viện vào một nguồn. Chụp liên tục liệt kê những nhóm khung hình mô tả cùng một giây. Album trống liệt kê những album không còn gì bên trong.",
                "Mỗi mục có một con số, nên biết trước khối lượng cần dọn. Album trống có thể xóa gọn trong màn hình riêng bằng một nút Done.",
            ],
        },
        {
            "eyebrow": "Album",
            "h2": "Đã xem và chưa xem, theo từng album.",
            "paragraphs": [
                "Bên dưới ba mục là album của bạn, kèm tổng số ảnh và số chưa xem lại. Danh sách có thể sắp xếp, và mỗi album mở ra lưới ảnh riêng với khoảng ngày và số lượng.",
                "Nhờ vậy một album cũ trở thành nhóm xem lại hợp lý: mở nó, rút ảnh từ đó, và nhìn số chưa xem giảm xuống.",
            ],
        },
        {
            "eyebrow": "Nơi ở mới",
            "h2": "Đưa ảnh giữ lại đến nơi hữu ích.",
            "paragraphs": [
                "Một tấm ảnh sống sót qua lượt xem có thể được thêm vào album ngay trên màn hình dọn ảnh. Trình chọn album tìm kiếm album có sẵn, đánh dấu album đã chứa ảnh đó và có thể tạo album mới tại chỗ.",
                "Ảnh cũng có thể để chưa xếp; mục ảnh chưa xếp giữ mọi thứ không thuộc album nào.",
            ],
            "bullets": [
                "Tất cả, chụp liên tục và album trống kèm số lượng.",
                "Danh sách album với tiến độ xem lại.",
                "Thêm vào album có sẵn hoặc tạo mới.",
            ],
        },
    ],
    "faq": [
        {
            "q": "Mục Tất cả là gì?",
            "a": "Nó gom toàn bộ thư viện ảnh vào một nguồn, để một lượt có thể rút từ mọi thứ thay vì chỉ một album.",
        },
        {
            "q": "Xóa album trống thế nào?",
            "a": "Màn hình album trống liệt kê những album không có ảnh, và xóa chúng cùng lúc bằng một nút Done.",
        },
        {
            "q": "PickPix có tạo album mới không?",
            "a": "Có. Trình chọn album có mục tạo album mới, và ảnh có thể được thêm ngay vào đó.",
        },
    ],
    "faq_title": "Về album",
    "related": ["photo-cleanup", "random-photo-review", "related-photos"],
    "nav_label": "Album",
    "card_title": "Album",
    "card_text": "Tất cả, chụp liên tục và album trống, kèm tiến độ từng album.",
    "updated": "2026-12-30",
    "final": {
        "eyebrow": "Mở danh sách album",
        "title": "Dọn cả những chiếc hộp.",
        "text": "Tải PickPix và xóa những album không còn gì bên trong.",
    },
}

PAGES["related-photos"] = {
    "title": "Ảnh liên quan theo ngày và địa điểm | PickPix",
    "description": "Ảnh cùng ngày hoặc cùng địa điểm hiện cùng nhau, để giữ một khung và xóa những tấm gần giống ngay trong cùng màn hình.",
    "keywords": "ảnh liên quan, ảnh trùng, ảnh cùng ngày, ảnh chụp liên tục, xem lại theo địa điểm, PickPix",
    "eyebrow": "Ảnh liên quan",
    "h1": "Cùng khoảnh khắc, đặt cạnh nhau.",
    "lede": "Phần lớn ảnh “trùng” không phải bản sao. Đó là năm khung của cùng một giây và mười hai tấm của cùng một buổi chiều. PickPix đặt chúng cạnh nhau trước khi hỏi giữ tấm nào.",
    "quick": [
        "Nhóm theo cùng ngày hoặc cùng địa điểm.",
        "Giữ một tấm, xóa phần còn lại cùng lúc.",
        "Địa điểm có thể mở trong Maps.",
    ],
    "hero_screen": "related",
    "hero_alt": "Lưới ảnh liên quan của PickPix với ảnh cùng ngày và gợi ý giữ, xóa.",
    "section_screen": "albums",
    "section_alt": "Màn hình album PickPix với các mục Tất cả, Chụp liên tục và Album trống.",
    "section_caption": "Chụp liên tục là nơi những khung gần giống đang chờ.",
    "sections": [
        {
            "eyebrow": "Nhóm ảnh",
            "h2": "Cùng ngày, cùng địa điểm.",
            "paragraphs": [
                "Ảnh liên quan tập hợp những tấm chia sẻ ngày chụp hoặc vị trí. Thay vì gặp lại từng tấm trong một lượt ngẫu nhiên, chúng hiện thành lưới, nơi phần lặp lại dễ thấy.",
                "Lưới giữ gợi ý giữ và xóa của màn hình dọn ảnh, nên quyết định vẫn là cú vuốt đó, chỉ có thêm ngữ cảnh.",
            ],
        },
        {
            "eyebrow": "Chụp liên tục",
            "h2": "Giữ một, xóa phần còn lại.",
            "paragraphs": [
                "Nhóm chụp liên tục là dạng thuần khiết nhất của vấn đề: vài khung của cùng một giây. PickPix hiện cả nhóm và cho phép xóa những khung còn lại sau khi đã chọn một tấm.",
                "Một thao tác đó dọn những tấm gần trùng lẽ ra sẽ sống sót qua mọi lượt ngẫu nhiên, vì trước khi được đặt cạnh nhau, tấm nào cũng giống một bức ảnh khác.",
            ],
        },
        {
            "eyebrow": "Địa điểm",
            "h2": "Một dấu chân, không phải thư mục.",
            "paragraphs": [
                "Ảnh có vị trí có thể được xem lại theo địa điểm, và địa điểm có thể mở trong Maps để nhớ lại buổi chiều đó. Những nơi còn ảnh chờ xem lại hiện trong danh sách riêng.",
                "Với du lịch, địa điểm là đơn vị hợp lý hơn thư mục: một chuyến đi, một buổi chiều, một nhóm ảnh thuộc cùng một ký ức.",
            ],
            "bullets": [
                "Ảnh liên quan theo ngày hoặc địa điểm.",
                "Nhóm chụp liên tục rút về một khung.",
                "Địa điểm mở trong Maps để có ngữ cảnh.",
            ],
        },
    ],
    "faq": [
        {
            "q": "Hai tấm ảnh được coi là liên quan khi nào?",
            "a": "Khi cùng ngày chụp hoặc cùng vị trí. PickPix nhóm chúng để so sánh những tấm gần giống trong một màn hình.",
        },
        {
            "q": "Có tìm ra bản sao chính xác không?",
            "a": "Nhóm được tạo từ chụp liên tục, ngày và địa điểm chứ không phải mã băm tệp, nên kết quả nói về cùng một khoảnh khắc thay vì tệp giống hệt.",
        },
        {
            "q": "Có xem được ảnh chụp ở đâu không?",
            "a": "Với ảnh có vị trí, địa điểm có thể mở trong Maps từ màn hình xem lại.",
        },
    ],
    "faq_title": "Về ảnh liên quan",
    "related": ["photo-cleanup", "photo-albums", "random-photo-review"],
    "nav_label": "Ảnh liên quan",
    "card_title": "Ảnh liên quan",
    "card_text": "Cùng ngày hoặc địa điểm, giữ hay xóa theo nhóm.",
    "updated": "2026-12-30",
    "final": {
        "eyebrow": "Mở một buổi chiều",
        "title": "Giữ khung đẹp nhất.",
        "text": "Tải PickPix và để mục ảnh liên quan cho thấy buổi chiều đó thật sự thế nào.",
    },
}

PAGES["support"] = {
    "title": "Hỗ trợ PickPix — Ảnh, iCloud và Pro",
    "description": "Nhận trợ giúp cho PickPix: quyền truy cập ảnh, tải ảnh iCloud, số lượt miễn phí mỗi ngày, khôi phục Pro và tìm lại ảnh đã xóa.",
    "keywords": "hỗ trợ PickPix, quyền truy cập ảnh, ảnh iCloud, khôi phục Pro, tìm lại ảnh đã xóa",
    "eyebrow": "Hỗ trợ",
    "h1": "Thư do người thật đọc.",
    "lede": "Nếu một lượt xem, một quyền truy cập hay một giao dịch không ổn, hãy viết cho nhà phát triển. Kèm phiên bản ứng dụng, phiên bản iOS và màn hình bạn đang ở.",
    "contact_eyebrow": "Liên hệ",
    "contact_title": "Cho chúng tôi biết chuyện gì đã xảy ra.",
    "contact_text": "Email là kênh hỗ trợ của PickPix. Một ảnh chụp màn hình sẽ giúp ích, kèm tên album hoặc tháng liên quan.",
    "sections": [
        {
            "h2": "Ảnh, iCloud và màn hình trống",
            "paragraphs": [
                "PickPix cần quyền truy cập thư viện ảnh trước khi rút một lượt. Nếu quyền bị từ chối, hãy mở Cài đặt iOS, tìm PickPix, cho phép truy cập ảnh rồi mở lại ứng dụng.",
                "Ảnh chỉ có trên iCloud sẽ được tải khi ảnh thu nhỏ hiện ra, kèm tiến độ. Nếu mạng chậm, ảnh có thể tạm là ô giữ chỗ cho đến khi tải xong.",
            ],
        },
        {
            "h2": "Lượt miễn phí và Pro",
            "paragraphs": [
                "Bản miễn phí cho phép một số lượt xem lại mỗi ngày, và bộ đếm hiện trên trang chủ. Pro bỏ giới hạn này bằng một lần mua trọn đời; mục khôi phục đưa nó trở lại trên máy mới với cùng tài khoản Apple.",
                "Ảnh đã xóa đi qua thư viện ảnh hệ thống, nên album Gần đây đã xóa trong ứng dụng Ảnh là nơi đầu tiên cần xem trước khi hệ thống xóa vĩnh viễn.",
            ],
        },
    ],
    "faq": [
        {
            "q": "Ứng dụng không hiện ảnh. Cần kiểm tra gì?",
            "a": "Hãy cho phép PickPix truy cập ảnh trong Cài đặt iOS và chắc rằng thư viện không trống. Ảnh chỉ có trên iCloud cần mạng trước khi ảnh thu nhỏ hiện ra.",
        },
        {
            "q": "Vì sao đã đạt giới hạn lượt?",
            "a": "Bản miễn phí cho phép một số lượt mỗi ngày. Bộ đếm trên trang chủ cho biết còn bao nhiêu; Pro bỏ giới hạn đó.",
        },
        {
            "q": "Làm sao khôi phục Pro?",
            "a": "Mở màn hình mua và chọn khôi phục khi đang đăng nhập bằng tài khoản Apple đã dùng để mua.",
        },
        {
            "q": "Có thể lấy lại ảnh đã xóa bằng PickPix không?",
            "a": "Việc xóa đi qua thư viện ảnh hệ thống, nên album Gần đây đã xóa trong ứng dụng Ảnh còn giữ ảnh một thời gian trước khi xóa vĩnh viễn.",
        },
    ],
    "faq_title": "Câu hỏi thường gặp",
    "final": {
        "eyebrow": "Vẫn chưa ổn?",
        "title": "Gửi chi tiết.",
        "text": "Viết tới knowtimefeeback@163.com kèm phiên bản ứng dụng và mô tả ngắn về vấn đề.",
    },
}

PAGES["privacy"] = {
    "title": "Chính sách quyền riêng tư của PickPix",
    "description": "PickPix làm việc với thư viện ảnh thế nào: ảnh được đọc và thay đổi qua PhotoKit, ảnh iCloud tải khi cần, không có tài khoản và không tải lên.",
    "keywords": "quyền riêng tư PickPix, quyền thư viện ảnh, PhotoKit, ảnh iCloud, xóa ảnh",
    "eyebrow": "Quyền riêng tư",
    "h1": "Ảnh không rời khỏi thư viện.",
    "lede": "PickPix đọc thư viện ảnh để rút một lượt và xóa qua chính thư viện đó. Trang này giải thích phạm vi truy cập và những gì website này làm.",
    "updated": "2026-12-30",
    "website_notice": {
        "title": "Về website này",
        "paragraphs": [
            "Đây là một website tĩnh. Website không đặt cookie quảng cáo hay phân tích, không tải script của bên thứ ba và không yêu cầu tạo tài khoản. Nhà cung cấp hosting có thể xử lý nhật ký kỹ thuật thông thường, như trang được yêu cầu và thời điểm yêu cầu, để phục vụ và bảo vệ website.",
            "Kênh liên hệ trực tiếp duy nhất là email. Nếu bạn viết tới hộp thư hỗ trợ, thư được xử lý bởi các nhà cung cấp dịch vụ email tham gia gửi và nhận.",
        ],
    },
    "blocks": [
        {"type": "heading", "text": "PickPix truy cập những gì"},
        {"type": "paragraph", "text": "Khi được cấp quyền, ứng dụng đọc ảnh, video và Live Photo trong thư viện, cùng ngày chụp, vị trí và album chứa chúng, vì các nhóm xem lại được tạo từ những thông tin đó. Cùng quyền này được dùng để xóa ảnh hoặc thêm ảnh vào album."},
        {"type": "paragraph", "text": "Ứng dụng cũng lưu cài đặt của mình, tiến độ xem lại và trạng thái Pro. Ứng dụng không tạo tài khoản PickPix và không thu thập thông tin về bạn cho quảng cáo, lập hồ sơ hay bán."},
        {"type": "heading", "text": "Ảnh trên iCloud"},
        {"type": "paragraph", "text": "Ảnh chỉ lưu trên iCloud được tải khi một lượt cần hiển thị, kèm tiến độ trên ảnh thu nhỏ; có thể hủy tải. Ảnh vẫn ở iCloud và ứng dụng không giữ bản sao thứ hai."},
        {"type": "heading", "text": "Xóa ảnh"},
        {"type": "paragraph", "text": "Việc xóa được thực hiện qua thư viện ảnh hệ thống. iOS áp dụng quy tắc xác nhận của nó và giữ album Gần đây đã xóa, nơi ảnh còn lưu một thời gian."},
        {"type": "heading", "text": "Mua hàng"},
        {"type": "paragraph", "text": "Pro là giao dịch mua trọn đời do Apple xử lý qua App Store. Ứng dụng đọc giao dịch để kiểm tra Pro còn hiệu lực hay không; nhà phát triển không nhận thông tin thanh toán của bạn."},
        {"type": "heading", "text": "Liên hệ"},
        {"type": "paragraph", "text": "Câu hỏi về quyền riêng tư có thể gửi tới knowtimefeeback@163.com."},
    ],
}
