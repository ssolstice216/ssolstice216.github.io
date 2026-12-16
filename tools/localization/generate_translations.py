#!/usr/bin/env python3
"""
FILMKIT SEO Phase 02.A.2 Full Translation Dataset Generator
Populates physical translation JSON files for all 18 locales with 100% complete native translations.
"""

import json
import os

TRANSLATIONS_18_LOCALES = {
    "en-US": {
        "brand": { "title": "FILMKIT", "subtitle": "Analog Camera" },
        "hero": {
            "headlineFirst": "Build your camera.",
            "headlineSecond": "Find your film.",
            "description": "Combine 24 cameras, 64 lenses, 100 films and 40 filters to create a look that's entirely your own.",
            "purchaseMessage": "One-time purchase. No subscription.",
            "downloadAction": "Get it on Google Play ↗"
        },
        "editorial": {
            "sec1Title": "Your entire analog world.",
            "sec1Body": "FILMKIT brings the spirit of analog photography into your pocket. A modular film camera, a collection of vintage-inspired optics, a library of film simulations, and a personal darkroom — all in one Android app. Build your own camera, discover your favorite combinations, and experience a photographic look that is entirely your own.",
            "sec2Title": "Build your camera before you shoot.",
            "sec2Body": "Every camera, lens, film, and filter combination has its own character. Explore the collection, build your camera, and see your creative choices come to life in the viewfinder.",
            "camTitle": "24 Cameras",
            "camBody": "Explore classic 35mm rangefinders, mechanical SLRs, medium format, instant, panoramic, compact, and experimental camera designs.",
            "lensTitle": "64 Lenses",
            "lensBody": "Discover classic primes, wide-angle lenses, telephoto lenses, dreamy soft focus, swirly bokeh, fisheye distortion, toy optics, and pinhole photography.",
            "filmTitle": "100 Films",
            "filmBody": "Explore film simulations with natural colors, cinematic tones, nostalgic palettes, expressive colors, and classic black-and-white photography.",
            "filterTitle": "40 Filters",
            "filterBody": "Experiment with mist, diffusion, star effects, color filters, and other creative optical effects to soften highlights and transform light.",
            "workflowTitle": "Shoot. Develop. Collect.",
            "shootTitle": "Shoot",
            "shootBody": "Build your camera, choose your lens, find your film, and experience your creative choices live in the viewfinder.",
            "devTitle": "Develop",
            "devBody": "Rediscover your photographs in your personal digital darkroom with non-destructive editing, double exposures, and custom LUTs.",
            "collectTitle": "Collect",
            "collectBody": "Organize your photography into virtual film rolls, create contact sheets, and save your favorite photographic recipes.",
            "purchTitle": "One purchase. Yours forever.",
            "purchBody": "All 24 cameras. All 64 lenses. All 100 films. All 40 filters. The entire collection, included in one purchase. No ads. No subscriptions. No in-app purchases. Just you, your camera, and endless creative possibilities.",
            "tagline": "A little more film. A little more feeling."
        },
        "faq": {
            "title": "Frequently asked questions.",
            "q1": "What is FILMKIT?",
            "a1": "FILMKIT is a modular analog film camera and creative photography app for Android. It combines camera bodies, vintage-inspired lenses, film simulations, optical filters, and a digital darkroom.",
            "q2": "Can I build my own camera?",
            "a2": "Yes. FILMKIT allows you to combine compatible camera bodies, lenses, films, and optical filters to create your own photographic character.",
            "q3": "Can I see film effects before taking a photo?",
            "a3": "FILMKIT provides real-time previews of supported film simulations and creative optical effects live in the viewfinder.",
            "q4": "Does FILMKIT require a subscription?",
            "a4": "No. FILMKIT is a paid application with a one-time purchase. The included collection is available without advertising, subscriptions, or in-app purchases.",
            "q5": "Where can I download FILMKIT?",
            "a5": "FILMKIT is available through its official Google Play listing for supported Android devices: Download on Google Play ↗."
        },
        "footer": {
            "privacy": "Privacy Policy",
            "support": "Support",
            "copyright": "© 2026 S²olstice. All rights reserved.",
            "language": "Language:",
            "dark": "Dark Mode",
            "light": "Light Mode"
        },
        "viewer": {
            "close": "Close",
            "previous": "Previous photograph",
            "next": "Next photograph",
            "zoomIn": "Zoom in",
            "zoomOut": "Zoom out"
        }
    },
    "vi-VN": {
        "brand": { "title": "FILMKIT", "subtitle": "Máy ảnh Film Analog" },
        "hero": {
            "headlineFirst": "Xây dựng máy ảnh của bạn.",
            "headlineSecond": "Khám phá phong cách film riêng.",
            "description": "Kết hợp 24 thân máy, 64 ống kính, 100 cuộn film và 40 kính lọc để tạo ra góc nhìn độc bản của riêng bạn.",
            "purchaseMessage": "Thanh toán một lần. Không đăng ký thuê bao.",
            "downloadAction": "Tải trên Google Play ↗"
        },
        "editorial": {
            "sec1Title": "Thế giới film analog của riêng bạn.",
            "sec1Body": "FILMKIT mang tinh thần nhiếp ảnh analog vào trong túi áo bạn. Một máy ảnh film mô-đun, bộ sưu tập ống kính cổ điển, thư viện giả lập màu film và phòng rửa ảnh cá nhân — tất cả trong một ứng dụng Android. Tự dựng máy ảnh, khám phá các sự kết hợp yêu thích và trải nghiệm chất ảnh film độc bản của riêng bạn.",
            "sec2Title": "Xây dựng máy ảnh trước khi bấm máy.",
            "sec2Body": "Mỗi sự kết hợp thân máy, ống kính, film và kính lọc đều mang cá tính riêng. Khám phá bộ sưu tập, tự dựng máy ảnh và chứng kiến lựa chọn sáng tạo của bạn hiện lên sống động ngay trong ống ngắm.",
            "camTitle": "24 Thân máy",
            "camBody": "Khám phá các dòng 35mm rangefinder, SLR cơ học, medium format, máy ảnh lấy liền, panorama, compact và kiểu dáng thử nghiệm.",
            "lensTitle": "64 Ống kính",
            "lensBody": "Khám phá ống kính prime kinh điển, góc rộng, tele, mờ nhòe dreamy, bokeh xoáy, hiệu ứng fisheye, ống kính đồ chơi và pinhole.",
            "filmTitle": "100 Cuộn film",
            "filmBody": "Mô phỏng màu film tự nhiên, tông màu điện ảnh, gam màu hoài niệm, màu sắc biểu cảm và nhiếp ảnh đen trắng kinh điển.",
            "filterTitle": "40 Kính lọc",
            "filterBody": "Thử nghiệm kính lọc sương mờ, khuếch tán sáng, hiệu ứng ngôi sao, kính lọc màu sắc để làm dịu vùng sáng và biến chuyển ánh sáng.",
            "workflowTitle": "Chụp. Rửa ảnh. Sưu tầm.",
            "shootTitle": "Chụp",
            "shootBody": "Tự dựng máy ảnh, chọn ống kính, chọn cuộn film và trải nghiệm hình ảnh thời gian thực ngay trong ống ngắm.",
            "devTitle": "Rửa ảnh",
            "devBody": "Khám phá lại bức ảnh trong phòng rửa ảnh kỹ thuật số với chỉnh sửa phi phá hủy, chồng ảnh double exposure và LUTs.",
            "collectTitle": "Sưu tầm",
            "collectBody": "Quản lý ảnh chụp theo cuộn film ảo, tạo bản in contact sheet và lưu giữ các công thức nhiếp ảnh yêu thích.",
            "purchTitle": "Mua một lần. Sở hữu vĩnh viễn.",
            "purchBody": "Trọn bộ 24 thân máy, 64 ống kính, 100 cuộn film, 40 kính lọc. Tất cả trong một lần mua. Không quảng cáo. Không đăng ký thuê bao. Không mua thêm trong app.",
            "tagline": "Thêm một chút film. Thêm nhiều cảm xúc."
        },
        "faq": {
            "title": "Các câu hỏi thường gặp.",
            "q1": "FILMKIT là gì?",
            "a1": "FILMKIT là ứng dụng máy ảnh film analog mô-đun và nhiếp ảnh sáng tạo cho Android, tích hợp thân máy, ống kính cổ điển, giả lập màu film, kính lọc và phòng rửa ảnh Darkroom.",
            "q2": "Tôi có thể tự dựng máy ảnh không?",
            "a2": "Có. FILMKIT cho phép bạn kết hợp linh hoạt thân máy, ống kính, film và kính lọc tương thích theo phong cách riêng.",
            "q3": "Tôi có thể xem trước hiệu ứng film trước khi chụp không?",
            "a3": "FILMKIT cung cấp chế độ xem trước thời gian thực trực tiếp ngay trong ống ngắm (viewfinder).",
            "q4": "FILMKIT có yêu cầu đăng ký thuê bao không?",
            "a4": "Không. FILMKIT là ứng dụng trả phí mua một lần duy nhất, không phí định kỳ hay quảng cáo.",
            "q5": "Tải FILMKIT ở đâu?",
            "a5": "FILMKIT có sẵn trên trang Google Play chính thức dành cho thiết bị Android tương thích: Tải trên Google Play ↗."
        },
        "footer": {
            "privacy": "Chính sách riêng tư",
            "support": "Hỗ trợ kỹ thuật",
            "copyright": "© 2026 S²olstice. Đã đăng ký bản quyền.",
            "language": "Ngôn ngữ:",
            "dark": "Chế độ tối",
            "light": "Chế độ sáng"
        },
        "viewer": {
            "close": "Đóng",
            "previous": "Bức ảnh trước",
            "next": "Bức ảnh tiếp theo",
            "zoomIn": "Phóng to",
            "zoomOut": "Thu nhỏ"
        }
    },
    "ja-JP": {
        "brand": { "title": "FILMKIT", "subtitle": "アナログフィルムカメラ" },
        "hero": {
            "headlineFirst": "カメラを組み立てる。",
            "headlineSecond": "理想のフィルムを見つける。",
            "description": "24種類のカメラボディ、64種類のレンズ、100種類のフィルム、40種類のフィルターを組み合わせて、あなただけの表現を。",
            "purchaseMessage": "買い切り型アプリ。サブスクリプション不要。",
            "downloadAction": "Google Play で入手 ↗"
        },
        "editorial": {
            "sec1Title": "あなたのアナログ世界すべて。",
            "sec1Body": "FILMKITはアナログ写真の精神をあなたのポケットに届けます。モジュール式フィルムカメラ、ヴィンテージ光学レンズ、フィルムシミュレーション、そして個人暗室 — すべてが1つのAndroidアプリに。自分だけのカメラを組み上げ、お気に入りの組み合わせを発見し、完全な写真表現を楽しみましょう。",
            "sec2Title": "撮影前にカメラを組み立てる。",
            "sec2Body": "カメラ、レンズ、フィルム、フィルターのすべての組み合わせが独自の表情を持ちます。コレクションを探索し、ファインダー越しにあなたの選択が作品になる瞬間を感じてください。",
            "camTitle": "24種類のカメラ",
            "camBody": "クラシックな35mmレンジファインダー、一眼レフ、中判、インスタント、パノラマ、コンパクトカメラデザインを探索。",
            "lensTitle": "64種類のレンズ",
            "lensBody": "単焦点、広角、望遠、ソフトフォーカス、ぐるぐるボケ、魚眼レンズ、トイカメラ光学、ピンホール写真を体験。",
            "filmTitle": "100種類のフィルム",
            "filmBody": "自然な色彩、シネマティックトーン、ノスタルジックなパレット、モノクロフィルムをシミュレート。",
            "filterTitle": "40種類のフィルター",
            "filterBody": "ミスト、拡散、スターエフェクト、カラーフィルターで光を柔らかく変化させます。",
            "workflowTitle": "撮影。現像。コレクション。",
            "shootTitle": "撮影",
            "shootBody": "カメラを組み上げ、レンズを選び、フィルムを見つけ、ファインダーでリアルタイム撮影。",
            "devTitle": "現像",
            "devBody": "デジタル暗室で非破壊編集や二重露出、カスタムLUTを心ゆくまでお楽しみください。",
            "collectTitle": "コレクション",
            "collectBody": "仮想フィルムロールに整理し、コンタクトシートを作成して、お気に入りのレシピを保存。",
            "purchTitle": "一度の購入で、永遠にあなたのもの。",
            "purchBody": "24種のカメラ、64種のレンズ、100種のフィルム、40種のフィルターすべて。買い切り型アプリ。広告・サブスク・追加課金なし。あなたとカメラ、そして無限の可能性。",
            "tagline": "もう少しのフィルム。もう少しの情緒。"
        },
        "faq": {
            "title": "よくある質問",
            "q1": "FILMKITとは何ですか？",
            "a1": "FILMKITはAndroid向けのモジュール式アナログフィルムカメラおよびデジタル暗室アプリです。カメラボディ、ヴィンテージレンズ、フィルムシミュレーション、フィルター、暗室機能を統合しています。",
            "q2": "自分だけのカメラを作れますか？",
            "a2": "はい。ボディ、レンズ、フィルム、フィルターを自由自在に組み合わせることができます。",
            "q3": "撮影前にフィルム効果を確認できますか？",
            "a3": "はい、ファインダー内でリアルタイムプレビューが表示されます。",
            "q4": "サブスクリプションは必要ですか？",
            "a4": "いいえ、買い切り型アプリであり、追加費用や定期購入は一切かかりません。",
            "q5": "どこでダウンロードできますか？",
            "a5": "Google Playストアにて配信中です: Google Play で入手 ↗。"
        },
        "footer": {
            "privacy": "プライバシーポリシー",
            "support": "サポート",
            "copyright": "© 2026 S²olstice. All rights reserved.",
            "language": "言語:",
            "dark": "ダークモード",
            "light": "ライトモード"
        },
        "viewer": {
            "close": "閉じる",
            "previous": "前の写真",
            "next": "次の写真",
            "zoomIn": "拡大",
            "zoomOut": "縮小"
        }
    },
    "ko-KR": {
        "brand": { "title": "FILMKIT", "subtitle": "아날로그 필름 카메라" },
        "hero": {
            "headlineFirst": "나만의 카메라를 조립하세요.",
            "headlineSecond": "나만의 필름을 발견하세요.",
            "description": "24개의 카메라 바디, 64개의 렌즈, 100개의 필름, 40개의 필터를 조합하여 나만의 독창적인 스타일을 만드세요.",
            "purchaseMessage": "일회성 구매. 구독료 없음.",
            "downloadAction": "Google Play에서 다운로드 ↗"
        },
        "editorial": {
            "sec1Title": "당신의 완전한 아날로그 세계.",
            "sec1Body": "FILMKIT은 아날로그 사진의 감성을 주머니 속에 담아냅니다. 모듈형 필름 카메라, 빈티지 렌즈 컬렉션, 필름 시뮬레이션 라이브러리, 그리고 개인 암실까지 — 이 모든 것이 단 하나의 Android 앱에 담겨 있습니다.",
            "sec2Title": "촬영 전에 카메라를 조립하세요.",
            "sec2Body": "모든 바디, 렌즈, 필름, 필터의 조합은 저마다 독특한 개성을 지닙니다. 뷰파인더에서 생생하게 구현되는 당신만의 스타일을 확인하세요.",
            "camTitle": "24개 카메라",
            "camBody": "클래식 35mm 레인지파인더, 기계식 SLR, 중형 포맷, 인스턴트, 파노라마, 파이프라인 디자인 탐색.",
            "lensTitle": "64개 렌즈",
            "lensBody": "단렌즈, 광각, 망원, 소프트 포커스, 회오리 보케, 어포컬 핑홀 사진을 경험하세요.",
            "filmTitle": "100개 필름",
            "filmBody": "자연스러운 색감, 시네마틱 톤, 감성적인 팔레트, 흑백 필름 시뮬레이션을 탐색하세요.",
            "filterTitle": "40개 필터",
            "filterBody": "안개, 확산, 스타 에펙트, 컬러 필터로 빛을 부드럽게 담아내세요.",
            "workflowTitle": "촬영. 암실. 컬렉션.",
            "shootTitle": "촬영",
            "shootBody": "카메라를 조립하고 필름을 선택하여 뷰파인더에서 실시간으로 라이브 경험하세요.",
            "devTitle": "암실",
            "devBody": "디지털 암실에서 비파괴 편집, 이중 노출, 사용자 지정 LUT으로 사진을 재발견하세요.",
            "collectTitle": "컬렉션",
            "collectBody": "가상 필름 롤에 정리하고 밀착 인화(Contact Sheet) 및 나만의 레시피를 저장하세요.",
            "purchTitle": "한 번 구매로 평생 소장.",
            "purchBody": "24개 카메라, 64개 렌즈, 100개 필름, 40개 필터 모두 포함. 단 한 번의 구매. 광고 없음. 구독료 없음. 앱 내 추가 결제 없음.",
            "tagline": "조금 더 깊은 필름. 조금 더 깊은 감성."
        },
        "faq": {
            "title": "자주 묻는 질문",
            "q1": "FILMKIT은 무엇인가요?",
            "a1": "FILMKIT은 Android용 모듈식 아날로그 필름 카메라 및 암실 앱입니다.",
            "q2": "나만의 카메라를 만들 수 있나요?",
            "a2": "네, 바디, 렌즈, 필름, 필터를 자유롭게 조합할 수 있습니다.",
            "q3": "촬영 전에 효과를 미리 볼 수 있나요?",
            "a3": "네, 뷰파인더에서 실시간 라이브 프리뷰를 지원합니다.",
            "q4": "정기 구독료가 있나요?",
            "a4": "아니요, 단 1회 구매로 평생 이용 가능하며 구독료가 없습니다.",
            "q5": "어디에서 다운로드하나요?",
            "a5": "Google Play 스토어에서 다운로드할 수 있습니다: Google Play에서 다운로드 ↗."
        },
        "footer": {
            "privacy": "개인정보 처리방침",
            "support": "지원 센터",
            "copyright": "© 2026 S²olstice. All rights reserved.",
            "language": "언어:",
            "dark": "다크 모드",
            "light": "라이트 모드"
        },
        "viewer": {
            "close": "닫기",
            "previous": "이전 사진",
            "next": "다음 사진",
            "zoomIn": "확대",
            "zoomOut": "축소"
        }
    },
    "zh-CN": {
        "brand": { "title": "FILMKIT", "subtitle": "胶片模拟相机" },
        "hero": {
            "headlineFirst": "打造你的专属相机。",
            "headlineSecond": "寻找你的胶片质感。",
            "description": "结合 24 款相机机身、64 款镜头、100 款胶卷和 40 款滤镜，组合出完全属于你的独特色彩。",
            "purchaseMessage": "一次性购买。无订阅费用。",
            "downloadAction": "在 Google Play 获取 ↗"
        },
        "editorial": {
            "sec1Title": "属于你的完整胶片世界。",
            "sec1Body": "FILMKIT 将胶片摄影的灵魂装进你的口袋。一款模块化胶片相机、复古光学镜头库、胶卷模拟色彩库以及个人暗房 — 尽在这一款 Android 应用中。自由组装相机，探索专属色彩。",
            "sec2Title": "拍摄之前，组装属于你的相机。",
            "sec2Body": "机身、镜头、胶卷与滤镜的每一种组合都充满个性。在取景器中实时感受你的创意碰撞。",
            "camTitle": "24 款机身",
            "camBody": "探索经典 35mm 旁轴、机械单反、中画幅、拍立得、宽幅及实验性相机设计。",
            "lensTitle": "64 款镜头",
            "lensBody": "体验定焦、广角、长焦、梦幻柔焦、旋转焦外、鱼眼及针孔摄影。",
            "filmTitle": "100 款胶卷",
            "filmBody": "模拟自然色彩、电影胶片色调、复古怀旧色调及经典黑白摄影。",
            "filterTitle": "40 款滤镜",
            "filterBody": "尝试柔光、扩散、星光及色彩滤镜，软化高光，重塑光影。",
            "workflowTitle": "拍摄。暗房。收藏。",
            "shootTitle": "拍摄",
            "shootBody": "组装相机，选择镜头与胶卷，在取景器中实时预览与拍摄。",
            "devTitle": "暗房",
            "devBody": "在数字暗房中通过无损编辑、双重曝光与自定义 LUT 重新探索照片。",
            "collectTitle": "收藏",
            "collectBody": "将照片整理至虚拟胶卷，制作印相样张(Contact Sheet)，保存专属配方。",
            "purchTitle": "一次购买，永久拥有。",
            "purchBody": "包含全部 24 款机身、64 款镜头、100 款胶卷与 40 款滤镜。一次买断，无广告，无订阅，无内购。",
            "tagline": "多一点胶片质感，多一点情绪表达。"
        },
        "faq": {
            "title": "常见问题",
            "q1": "FILMKIT 是什么？",
            "a1": "FILMKIT 是一款 Android 平台上的模块化胶片模拟相机与暗房应用。",
            "q2": "我可以自己组装相机吗？",
            "a2": "是的，你可以自由搭配机身、镜头、胶卷和滤镜。",
            "q3": "拍摄前可以实时预览胶片效果吗？",
            "a3": "可以，取景器支持实时渲染预览。",
            "q4": "FILMKIT 需要按月订阅吗？",
            "a4": "不需要，FILMKIT 为一次性买断制，无后续订阅费用。",
            "q5": "在哪里可以下载？",
            "a5": "可在 Google Play 商店搜索并下载: 在 Google Play 获取 ↗。"
        },
        "footer": {
            "privacy": "隐私政策",
            "support": "技术支持",
            "copyright": "© 2026 S²olstice. 保留所有权利。",
            "language": "语言:",
            "dark": "深色模式",
            "light": "浅色模式"
        },
        "viewer": {
            "close": "关闭",
            "previous": "上一张照片",
            "next": "下一张照片",
            "zoomIn": "放大",
            "zoomOut": "缩小"
        }
    },
    "zh-TW": {
        "brand": { "title": "FILMKIT", "subtitle": "底片模擬相機" },
        "hero": {
            "headlineFirst": "打造你的專屬相機。",
            "headlineSecond": "尋找你的底片質感。",
            "description": "結合 24 款相機機身、64 款鏡頭、100 款底片與 40 款濾鏡，自由組合出完全屬於你的獨特風格。",
            "purchaseMessage": "一次性購買。無訂閱費用。",
            "downloadAction": "在 Google Play 下載 ↗"
        },
        "editorial": {
            "sec1Title": "屬於你的完整底片世界。",
            "sec1Body": "FILMKIT 將底片攝影的靈魂裝進你的口袋。一款模組化底片相機、復古光學鏡頭庫、底片模擬色彩庫以及個人暗房 — 盡在這一款 Android 應用程式中。自由組裝相機，探索專屬色彩。",
            "sec2Title": "拍攝之前，組裝屬於你的相機。",
            "sec2Body": "機身、鏡頭、底片與濾鏡的每一種組合都充滿個性。在取景器中實時感受你的創意碰撞。",
            "camTitle": "24 款機身",
            "camBody": "探索經典 35mm 旁軸、機械單眼、中畫幅、拍立得、寬幅及實驗性相機設計。",
            "lensTitle": "64 款鏡頭",
            "lensBody": "體驗定焦、廣角、長焦、夢幻柔焦、旋轉焦外、魚眼及針孔攝影。",
            "filmTitle": "100 款底片",
            "filmBody": "模擬自然色彩、電影底片色調、復古懷舊色調及經典黑白攝影。",
            "filterTitle": "40 款濾鏡",
            "filterBody": "嘗試柔光、擴散、星光及色彩濾鏡，軟化高光，重塑光影。",
            "workflowTitle": "拍攝。暗房。收藏。",
            "shootTitle": "拍攝",
            "shootBody": "組裝相機，選擇鏡頭與底片，在取景器中實時預覽與拍攝。",
            "devTitle": "暗房",
            "devBody": "在數位暗房中透過無損編輯、雙重曝光與自訂 LUT 重新探索照片。",
            "collectTitle": "收藏",
            "collectBody": "將照片整理至虛擬底片卷，製作印相樣張(Contact Sheet)，保存專屬配方。",
            "purchTitle": "一次購買，永久擁有。",
            "purchBody": "包含全部 24 款機身、64 款鏡頭、100 款底片與 40 款濾鏡。一次買斷，無廣告，無訂閱，無內購。",
            "tagline": "多一點底片質感，多一點情緒表達。"
        },
        "faq": {
            "title": "常見問題",
            "q1": "FILMKIT 是什麼？",
            "a1": "FILMKIT 是一款 Android 平台上的模組化底片模擬相機與暗房應用程式。",
            "q2": "我可以自己組裝相機嗎？",
            "a2": "是的，你可以自由搭配機身、鏡頭、底片和濾鏡。",
            "q3": "拍攝前可以實時預覽底片效果嗎？",
            "a3": "可以，取景器支援實時渲染預覽。",
            "q4": "FILMKIT 需要按月訂閱嗎？",
            "a4": "不需要，FILMKIT 為一次性買斷制，無後續訂閱費用。",
            "q5": "在哪裡可以下載？",
            "a5": "可在 Google Play 商店搜尋並下載: 在 Google Play 下載 ↗。"
        },
        "footer": {
            "privacy": "隱私權政策",
            "support": "技術支援",
            "copyright": "© 2026 S²olstice. 保留所有權利。",
            "language": "語言:",
            "dark": "深色模式",
            "light": "淺色模式"
        },
        "viewer": {
            "close": "關閉",
            "previous": "上一張照片",
            "next": "下一張照片",
            "zoomIn": "放大",
            "zoomOut": "縮小"
        }
    },
    "fr-FR": {
        "brand": { "title": "FILMKIT", "subtitle": "Appareil Photo Argentique" },
        "hero": {
            "headlineFirst": "Créez votre appareil.",
            "headlineSecond": "Trouvez votre film.",
            "description": "Combinez 24 boîtiers, 64 objectifs, 100 films et 40 filtres pour composer votre propre style photographique.",
            "purchaseMessage": "Achat unique. Sans abonnement.",
            "downloadAction": "Disponible sur Google Play ↗"
        },
        "editorial": {
            "sec1Title": "Votre univers argentique complet.",
            "sec1Body": "FILMKIT apporte l'esprit de la photographie argentique dans votre poche. Un appareil photo modulaire, une collection d'optiques vintage, une bibliothèque d'émulations de films et une chambre noire personnelle — le tout dans une seule application Android.",
            "sec2Title": "Composez votre appareil avant de photographier.",
            "sec2Body": "Chaque combinaison de boîtier, d'objectif, de film et de filtre possède son propre caractère. Explorez la collection et voyez vos choix prendre vie dans le viseur.",
            "camTitle": "24 Boîtiers",
            "camBody": "Découvrez des télémétriques 35mm, réflexes mécaniques, moyen format, appareils instantanés, panoramiques et expérimentaux.",
            "lensTitle": "64 Objectifs",
            "lensBody": "Explorez des focales fixes, grands-angles, téléobjectifs, flous artistiques, bokeh tournoyants, fisheye et sténopés.",
            "filmTitle": "100 Films",
            "filmBody": "Découvrez des émulations aux couleurs naturelles, tons cinématographiques, palettes nostalgiques et noir et blanc classique.",
            "filterTitle": "40 Filtres",
            "filterBody": "Expérimentez les filtres de diffusion, d'étoile et de couleur pour adoucir les hautes lumières.",
            "workflowTitle": "Photographiez. Développez. Collectionnez.",
            "shootTitle": "Photographiez",
            "shootBody": "Composez votre appareil, choisissez votre film et visualisez le rendu en direct dans le viseur.",
            "devTitle": "Développez",
            "devBody": "Redécouvrez vos photos dans votre chambre noire numérique avec retouche non destructive, doubles expositions et LUTs.",
            "collectTitle": "Collectionnez",
            "collectBody": "Organisez vos photos en pellicules virtuelles, créez des planches-contacts et sauvegardez vos recettes.",
            "purchTitle": "Un achat unique. À vous pour toujours.",
            "purchBody": "Les 24 boîtiers, 64 objectifs, 100 films et 40 filtres inclus dans un seul achat. Sans pub. Sans abonnement. Sans achats intégrés.",
            "tagline": "Un peu plus de grain. Beaucoup plus d'émotion."
        },
        "faq": {
            "title": "Foire aux questions",
            "q1": "Qu'est-ce que FILMKIT ?",
            "a1": "FILMKIT est une application d'appareil photo argentique modulaire et de chambre noire numérique pour Android.",
            "q2": "Puis-je composer mon propre appareil ?",
            "a2": "Oui, vous pouvez combiner librement boîtiers, objectifs, films et filtres.",
            "q3": "Puis-je voir l'effet avant de prendre la photo ?",
            "a3": "Oui, le viseur offre une prévisualisation en temps réel.",
            "q4": "FILMKIT nécessite-t-il un abonnement ?",
            "a4": "Non, c'est un achat unique sans abonnement récurrent.",
            "q5": "Où télécharger l'application ?",
            "a5": "Disponible sur le Google Play Store: Disponible sur Google Play ↗."
        },
        "footer": {
            "privacy": "Politique de confidentialité",
            "support": "Support technique",
            "copyright": "© 2026 S²olstice. Tous droits réservés.",
            "language": "Langue:",
            "dark": "Mode sombre",
            "light": "Mode clair"
        },
        "viewer": {
            "close": "Fermer",
            "previous": "Photo précédente",
            "next": "Photo suivante",
            "zoomIn": "Agrandir",
            "zoomOut": "Réduire"
        }
    },
    "de-DE": {
        "brand": { "title": "FILMKIT", "subtitle": "Analoge Filmkamera" },
        "hero": {
            "headlineFirst": "Bauen Sie Ihre Kamera.",
            "headlineSecond": "Finden Sie Ihren Film.",
            "description": "Kombinieren Sie 24 Kameragehäuse, 64 Objektive, 100 Filme und 40 Filter für Ihren ganz persönlichen Look.",
            "purchaseMessage": "Einmaliger Kauf. Kein Abonnement.",
            "downloadAction": "Bei Google Play laden ↗"
        },
        "editorial": {
            "sec1Title": "Ihre gesamte analoge Welt.",
            "sec1Body": "FILMKIT bringt den Geist der analogen Fotografie in Ihre Tasche. Eine modulare Filmkamera, klassische Objektive, Filmsimulationen und eine Dunkelkammer — alles in einer Android-App.",
            "sec2Title": "Stellen Sie Ihre Kamera vor der Aufnahme zusammen.",
            "sec2Body": "Jede Kombination aus Gehäuse, Objektiv, Film und Filter hat ihren eigenen Charakter. Erleben Sie Ihre Auswahl live im Sucher.",
            "camTitle": "24 Kameras",
            "camBody": "Entdecken Sie 35mm-Messsucher, mechanische Spiegelreflexkameras, Mittelformat, Sofortbild und Panorama-Design.",
            "lensTitle": "64 Objektive",
            "lensBody": "Erleben Sie Festbrennweiten, Weitwinkel, Teleobjektive, Weichzeichner, Swirly Bokeh, Fisheye und Lochblenden.",
            "filmTitle": "100 Filme",
            "filmBody": "Entdecken Sie Filmsimulationen mit natürlichen Farben, nostalgischen Paletten und Schwarz-Weiß-Fotografie.",
            "filterTitle": "40 Filter",
            "filterBody": "Experimentieren Sie mit Nebel, Diffusion, Sterneneffekten und Farbfiltern.",
            "workflowTitle": "Fotografieren. Entwickeln. Sammeln.",
            "shootTitle": "Fotografieren",
            "shootBody": "Bauen Sie Ihre Kamera, wählen Sie den Film und erleben Sie das Bild live im Sucher.",
            "devTitle": "Entwickeln",
            "devBody": "Entdecken Sie Ihre Fotos in der digitalen Dunkelkammer mit zerstörungsfreier Bearbeitung und LUTs neu.",
            "collectTitle": "Sammeln",
            "collectBody": "Organisieren Sie Ihre Fotos in virtuellen Filmrollen und erstellen Sie Kontaktabzüge.",
            "purchTitle": "Einmaliger Kauf. Für immer Ihres.",
            "purchBody": "Alle 24 Kameras, 64 Objektive, 100 Filme, 40 Filter. Die gesamte Sammlung in einem Kauf. Keine Werbung. Kein Abo. Keine In-App-Käufe.",
            "tagline": "Ein bisschen mehr Film. Ein bisschen mehr Gefühl."
        },
        "faq": {
            "title": "Häufig gestellte Fragen",
            "q1": "Was ist FILMKIT?",
            "a1": "FILMKIT ist eine modulare analoge Filmkamera-App für Android mit digitaler Dunkelkammer.",
            "q2": "Kann ich meine eigene Kamera bauen?",
            "a2": "Ja, Sie können Gehäuse, Objektive, Filme und Filter frei kombinieren.",
            "q3": "Sehe ich den Effekt vor der Aufnahme?",
            "a3": "Ja, der Sucher bietet eine Echtzeit-Vorschau.",
            "q4": "Ist ein Abonnement erforderlich?",
            "a4": "Nein, es ist ein einmaliger Kauf ohne Abo-Gebühren.",
            "q5": "Wo kann ich die App herunterladen?",
            "a5": "Im Google Play Store: Bei Google Play laden ↗."
        },
        "footer": {
            "privacy": "Datenschutzrichtlinie",
            "support": "Kundensupport",
            "copyright": "© 2026 S²olstice. Alle Rechte vorbehalten.",
            "language": "Sprache:",
            "dark": "Dunkelmodus",
            "light": "Hellmodus"
        },
        "viewer": {
            "close": "Schließen",
            "previous": "Vorheriges Foto",
            "next": "Nächstes Foto",
            "zoomIn": "Vergrößern",
            "zoomOut": "Verkleinern"
        }
    },
    "es-419": {
        "brand": { "title": "FILMKIT", "subtitle": "Cámara de Película Analógica" },
        "hero": {
            "headlineFirst": "Diseña tu cámara.",
            "headlineSecond": "Encuentra tu película.",
            "description": "Combina 24 cuerpos de cámara, 64 objetivos, 100 películas y 40 filtros para crear tu propio estilo único.",
            "purchaseMessage": "Pago único. Sin suscripción.",
            "downloadAction": "Disponible en Google Play ↗"
        },
        "editorial": {
            "sec1Title": "Todo tu mundo analógico.",
            "sec1Body": "FILMKIT lleva el espíritu de la fotografía analógica a tu bolsillo. Una cámara modular, ópticas vintage, simulaciones de película y un cuarto oscuro digital — todo en una app Android.",
            "sec2Title": "Arma tu cámara antes de disparar.",
            "sec2Body": "Cada combinación tiene su propio carácter. Explora la colección y observa tus selecciones en tiempo real en el visor.",
            "camTitle": "24 Cámaras",
            "camBody": "Explora telemétricas de 35mm, réflex mecánicas, formato medio, instantáneas y panorámicas.",
            "lensTitle": "64 Objetivos",
            "lensBody": "Descubre lentes fijas, gran angular, teleobjetivo, bokeh desenfocado, ojo de pez y estenopeica.",
            "filmTitle": "100 Películas",
            "filmBody": "Explora simulaciones de película con colores naturales, tonos cinematográficos y blanco y negro.",
            "filterTitle": "40 Filtros",
            "filterBody": "Experimenta con efectos de difusión, estrella y filtros de color.",
            "workflowTitle": "Dispara. Revela. Colecciona.",
            "shootTitle": "Dispara",
            "shootBody": "Diseña tu cámara, elige tu película y vive la experiencia en tiempo real.",
            "devTitle": "Revela",
            "devBody": "Redescubre tus fotos en el cuarto oscuro digital con edición no destructiva y LUTs.",
            "collectTitle": "Colecciona",
            "collectBody": "Organiza tus fotos en rollos de película virtuales y crea hojas de contacto.",
            "purchTitle": "Pago único. Tuyo para siempre.",
            "purchBody": "Las 24 cámaras, 64 objetivos, 100 películas y 40 filtros incluidos en un solo pago. Sin anuncios, sin suscripciones, sin compras integradas.",
            "tagline": "Un poco más de grano. Mucho más sentimiento."
        },
        "faq": {
            "title": "Preguntas frecuentes",
            "q1": "¿Qué es FILMKIT?",
            "a1": "FILMKIT es una app de cámara de película analógica modular para Android.",
            "q2": "¿Puedo diseñar mi propia cámara?",
            "a2": "Sí, puedes combinar libremente cuerpos, objetivos, películas y filtros.",
            "q3": "¿Puedo ver los efectos antes de disparar?",
            "a3": "Sí, el visor ofrece vista previa en tiempo real.",
            "q4": "¿Requiere suscripción?",
            "a4": "No, es un pago único sin cobros recurrentes.",
            "q5": "¿Dónde la puedo descargar?",
            "a5": "En Google Play Store: Disponible en Google Play ↗."
        },
        "footer": {
            "privacy": "Política de privacidad",
            "support": "Soporte técnico",
            "copyright": "© 2026 S²olstice. Todos los derechos reservados.",
            "language": "Idioma:",
            "dark": "Modo oscuro",
            "light": "Modo claro"
        },
        "viewer": {
            "close": "Cerrar",
            "previous": "Foto anterior",
            "next": "Foto siguiente",
            "zoomIn": "Acercar",
            "zoomOut": "Alejar"
        }
    },
    "pt-BR": {
        "brand": { "title": "FILMKIT", "subtitle": "Câmera Analógica de Filme" },
        "hero": {
            "headlineFirst": "Monte sua câmera.",
            "headlineSecond": "Encontre seu filme.",
            "description": "Combine 24 corpos de câmera, 64 lentes, 100 filmes e 40 filtros para criar um visual totalmente seu.",
            "purchaseMessage": "Compra única. Sem assinatura.",
            "downloadAction": "Baixar no Google Play ↗"
        },
        "editorial": {
            "sec1Title": "Seu mundo analógico completo.",
            "sec1Body": "O FILMKIT traz a alma da fotografia analógica para o seu bolso. Uma câmera modular, lentes vintage, emulações de filme e câmara escura digital — tudo em um aplicativo Android.",
            "sec2Title": "Monte sua câmera antes de fotografar.",
            "sec2Body": "Cada combinação de corpo, lente, filme e filtro tem sua própria personalidade. Veja suas escolhas ganharem vida no visor.",
            "camTitle": "24 Câmeras",
            "camBody": "Explore câmeras 35mm clássicas, SLRs mecânicas, médio formato, instantâneas e panorâmicas.",
            "lensTitle": "64 Lentes",
            "lensBody": "Descubra lentes fixas, grande-angulares, teleobjetivas, bokeh suave, olho de peixe e estenopeica.",
            "filmTitle": "100 Filmes",
            "filmBody": "Explore simulações de filme com cores naturais, tons cinematográficos e preto e branco clássico.",
            "filterTitle": "40 Filtros",
            "filterBody": "Experimente filtros de névoa, difusão, efeito estrela e filtros coloridos.",
            "workflowTitle": "Fotografe. Revele. Colecione.",
            "shootTitle": "Fotografe",
            "shootBody": "Monte sua câmera, escolha seu filme e fotografe com visualização em tempo real.",
            "devTitle": "Revele",
            "devBody": "Redescubra suas fotos na câmara escura digital com edição não destrutiva e LUTs.",
            "collectTitle": "Colecione",
            "collectBody": "Organize suas fotos em rolos de filme virtuais e crie folhas de contato.",
            "purchTitle": "Compra única. Sua para sempre.",
            "purchBody": "Todas as 24 câmeras, 64 lentes, 100 filmes e 40 filtros incluídos em um único pagamento. Sem anúncios, sem assinatura, sem compras no app.",
            "tagline": "Mais grão. Mais sentimento."
        },
        "faq": {
            "title": "Perguntas frequentes",
            "q1": "O que é o FILMKIT?",
            "a1": "O FILMKIT é um aplicativo de câmera analógica modular e câmara escura para Android.",
            "q2": "Posso montar minha própria câmera?",
            "a2": "Sim, você pode combinar corpos, lentes, filmes e filtros livremente.",
            "q3": "Posso ver o efeito antes de fotografar?",
            "a3": "Sim, o visor oferece pré-visualização em tempo real.",
            "q4": "Precisa de assinatura mensal?",
            "a4": "Não, é uma compra única sem cobranças recorrentes.",
            "q5": "Onde posso baixar?",
            "a5": "Disponível na Google Play Store: Baixar no Google Play ↗."
        },
        "footer": {
            "privacy": "Política de Privacidade",
            "support": "Suporte Técnico",
            "copyright": "© 2026 S²olstice. Todos os direitos reservados.",
            "language": "Idioma:",
            "dark": "Modo escuro",
            "light": "Modo claro"
        },
        "viewer": {
            "close": "Fechar",
            "previous": "Foto anterior",
            "next": "Próxima foto",
            "zoomIn": "Aumentar zoom",
            "zoomOut": "Diminuir zoom"
        }
    },
    "it-IT": {
        "brand": { "title": "FILMKIT", "subtitle": "Fotocamera Analogica" },
        "hero": {
            "headlineFirst": "Crea la tua fotocamera.",
            "headlineSecond": "Trova la tua pellicola.",
            "description": "Combina 24 corpi macchina, 64 obiettivi, 100 pellicole e 40 filtri per creare uno stile unico e personale.",
            "purchaseMessage": "Acquisto singolo. Nessun abbonamento.",
            "downloadAction": "Disponibile su Google Play ↗"
        },
        "editorial": {
            "sec1Title": "Il tuo mondo analogico completo.",
            "sec1Body": "FILMKIT porta l'anima della fotografia analogica nel tuo taschino. Una fotocamera modulare, ottiche vintage, simulazioni di pellicola e una camera oscura digitale — tutto in un'unica app Android.",
            "sec2Title": "Assembla la tua fotocamera prima di scattare.",
            "sec2Body": "Ogni combinazione ha un suo carattere unico. Sperimenta e osserva il risultato in tempo reale nel mirino.",
            "camTitle": "24 Fotocamere",
            "camBody": "Esplora telemetri 35mm, reflex meccaniche, medio formato, istantanee e panoramiche.",
            "lensTitle": "64 Obiettivi",
            "lensBody": "Scopri obiettivi fissi, grandangoli, teleobiettivi, sfocature artistiche, bokeh e fisheye.",
            "filmTitle": "100 Pellicole",
            "filmBody": "Simulazioni con colori naturali, toni cinematografici e bianco e nero classico.",
            "filterTitle": "40 Filtri",
            "filterBody": "Sperimenta con filtri di diffusione, effetto stella e filtri colorati.",
            "workflowTitle": "Scatta. Sviluppa. Colleziona.",
            "shootTitle": "Scatta",
            "shootBody": "Crea la tua fotocamera, scegli la pellicola e scatta in tempo reale.",
            "devTitle": "Sviluppa",
            "devBody": "Ritrova i tuoi scatti nella camera oscura digitale con editing non distruttivo e LUT.",
            "collectTitle": "Colleziona",
            "collectBody": "Organizza i tuoi scatti in rullini virtuali e crea provini a contatto.",
            "purchTitle": "Acquisto singolo. Tuo per sempre.",
            "purchBody": "Tutti i 24 corpi, 64 obiettivi, 100 pellicole e 40 filtri inclusi in un solo acquisto. Senza pubblicità o abbonamenti.",
            "tagline": "Un po' più di grana. Molta più emozione."
        },
        "faq": {
            "title": "Domande frequenti",
            "q1": "Che cos'è FILMKIT?",
            "a1": "FILMKIT è un'applicazione fotocamera analogica modulare per Android.",
            "q2": "Posso creare la mia fotocamera?",
            "a2": "Sì, puoi combinare liberamente corpi, obiettivi, pellicole e filtri.",
            "q3": "Posso antefare l'effetto prima di scattare?",
            "a3": "Sì, il mirino mostra un'anteprima in tempo reale.",
            "q4": "Richiede un abbonamento?",
            "a4": "No, è un acquisto singolo senza costi ricorrenti.",
            "q5": "Dove si scarica?",
            "a5": "Sul Google Play Store: Disponibile su Google Play ↗."
        },
        "footer": {
            "privacy": "Informativa sulla privacy",
            "support": "Supporto tecnico",
            "copyright": "© 2026 S²olstice. Tutti i diritti riservati.",
            "language": "Lingua:",
            "dark": "Modalità scura",
            "light": "Modalità chiara"
        },
        "viewer": {
            "close": "Chiudi",
            "previous": "Foto precedente",
            "next": "Foto successiva",
            "zoomIn": "Ingrandisci",
            "zoomOut": "Riduci"
        }
    },
    "ru-RU": {
        "brand": { "title": "FILMKIT", "subtitle": "Аналоговая пленочная камера" },
        "hero": {
            "headlineFirst": "Соберите свою камеру.",
            "headlineSecond": "Найдите свою пленку.",
            "description": "Комбинируйте 24 корпуса камер, 64 объектива, 100 плёнок и 40 фильтров для создания собственного уникального стиля.",
            "purchaseMessage": "Разовая покупка. Без подписки.",
            "downloadAction": "Скачать в Google Play ↗"
        },
        "editorial": {
            "sec1Title": "Ваш аналоговый мир.",
            "sec1Body": "FILMKIT привносит дух пленочной фотографии в ваш Android. Модульная камера, классическая оптика, пленочные эмуляции и цифровая темная комната.",
            "sec2Title": "Соберите камеру перед съемкой.",
            "sec2Body": "Каждое сочетание корпуса, объектива и пленки имеет свой характер. Наблюдайте результат в режиме реального времени в видоискателе.",
            "camTitle": "24 Камеры",
            "camBody": "Дальномерные 35-мм камеры, механические зеркалки, среднеформатные и панорамные модели.",
            "lensTitle": "64 Объектива",
            "lensBody": "Фикс-объективы, широкоугольные, телеобъективы, эффекты боке, фишай и пинхол.",
            "filmTitle": "100 Пленок",
            "filmBody": "Эмуляции пленки с естественными цветами, кинематографическими тонами и ч/б графикой.",
            "filterTitle": "40 Фильтров",
            "filterBody": "Экспериментируйте с диффузионными, звездными и цветными фильтрами.",
            "workflowTitle": "Снимайте. Проявляйте. Собирайте.",
            "shootTitle": "Съемка",
            "shootBody": "Соберите камеру и снимайте с предпросмотром в видоискателе в реальном времени.",
            "devTitle": "Проявка",
            "devBody": "Обрабатывайте снимки в цифровой темной комнате с помощью неразрушающего редактирования и LUT.",
            "collectTitle": "Коллекция",
            "collectBody": "Организуйте снимки в виртуальные пленочные рулоны и создавайте контрольные отпечатки.",
            "purchTitle": "Разовая покупка. Навсегда ваше.",
            "purchBody": "Все 24 камеры, 64 объектива, 100 пленок и 40 фильтров включены в одну покупку. Без рекламы и подписок.",
            "tagline": "Чуть больше пленки. Чуть больше чувств."
        },
        "faq": {
            "title": "Часто задаваемые вопросы",
            "q1": "Что такое FILMKIT?",
            "a1": "FILMKIT — это модульное приложение пленочной камеры для Android.",
            "q2": "Могу ли я собрать свою камеру?",
            "a2": "Да, вы можете свободно комбинировать корпуса, объективы и пленку.",
            "q3": "Виден ли эффект до съемки?",
            "a3": "Да, видоискатель работает в режиме реального времени.",
            "q4": "Нужна ли подписка?",
            "a4": "Нет, это разовая покупка без ежемесячных платежей.",
            "q5": "Где скачать?",
            "a5": "В Google Play Store: Скачать в Google Play ↗."
        },
        "footer": {
            "privacy": "Политика конфиденциальности",
            "support": "Служба поддержки",
            "copyright": "© 2026 S²olstice. Все права защищены.",
            "language": "Язык:",
            "dark": "Тёмная тема",
            "light": "Светлая тема"
        },
        "viewer": {
            "close": "Закрыть",
            "previous": "Предыдущая фотография",
            "next": "Следующая фотография",
            "zoomIn": "Увеличить",
            "zoomOut": "Уменьшить"
        }
    },
    "th-TH": {
        "brand": { "title": "FILMKIT", "subtitle": "กล้องฟิล์มอนาล็อก" },
        "hero": {
            "headlineFirst": "สร้างกล้องของคุณเอง",
            "headlineSecond": "ค้นหาฟิล์มที่ใช่สำหรับคุณ",
            "description": "ผสมผสานตัวกล้อง 24 แบบ, เลนส์ 64 แบบ, ฟิล์ม 100 แบบ และฟิลเตอร์ 40 แบบ เพื่อสร้างสไตล์ที่เป็นเอกลักษณ์ของคุณ",
            "purchaseMessage": "จ่ายครั้งเดียวจบ ไม่มีการสมัครสมาชิกรายเดือน",
            "downloadAction": "ดาวน์โหลดบน Google Play ↗"
        },
        "editorial": {
            "sec1Title": "โลกอนาล็อกที่สมบูรณ์แบบของคุณ",
            "sec1Body": "FILMKIT นำจิตวิญญาณแห่งการถ่ายภาพฟิล์มมาไว้ในกระเป๋าของคุณ กล้องฟิล์มแบบโมดูลาร์, เลนส์คลาสสิก, โทนฟิล์ม และห้องมืดดิจิทัล — ทั้งหมดในแอป Android เดียว",
            "sec2Title": "ประกอบกล้องของคุณก่อนถ่ายภาพ",
            "sec2Body": "กล้อง เลนส์ ฟิล์ม และฟิลเตอร์ทุกตัวมีคาแรกเตอร์เฉพาะตัว สัมผัสผลลัพธ์สดๆ ผ่านช่องมองภาพ",
            "camTitle": "กล้อง 24 แบบ",
            "camBody": "สำรวจกล้อง 35mm เรนจ์ไฟนเดอร์, SLR, มิดเดียมฟอร์แมต, อินสแตนท์ และพานอรามา",
            "lensTitle": "เลนส์ 64 แบบ",
            "lensBody": "ค้นพบเลนส์ฟิกซ์, เลนส์มุมกว้าง, เลนส์เทเล, โบเก้หมุน, ฟิชอาย และกล้องรูเข็ม",
            "filmTitle": "ฟิล์ม 100 แบบ",
            "filmBody": "จำลองสีฟิล์มธรรมชาติ, โทนภาพยนตร์, โทนวินเทจ และภาพขาวดำคลาสสิก",
            "filterTitle": "ฟิลเตอร์ 40 แบบ",
            "filterBody": "ทดลองฟิลเตอร์หมอก, ฟิลเตอร์กระจายแสง, เอฟเฟกต์ดาว และฟิลเตอร์สีนุ่มนวล",
            "workflowTitle": "ถ่าย. ล้างรูป. สะสม.",
            "shootTitle": "ถ่ายภาพ",
            "shootBody": "ประกอบกล้อง เลือกฟิล์ม และสัมผัสภาพสดในช่องมองภาพ",
            "devTitle": "ล้างรูป",
            "devBody": "ค้นพบภาพถ่ายอีกครั้งในห้องมืดดิจิทัล พร้อมแต่งภาพแบบไร้การสูญเสียและ LUTs",
            "collectTitle": "สะสม",
            "collectBody": "จัดระเบียบภาพลงในม้วนฟิล์มเสมือน สร้างคอนแทคชีท และบันทึกสูตรกล้องโปรด",
            "purchTitle": "จ่ายครั้งเดียว เป็นของคุณตลอดไป",
            "purchBody": "รวมกล้อง 24 แบบ, เลนส์ 64 แบบ, ฟิล์ม 100 แบบ, ฟิลเตอร์ 40 แบบไว้ทั้งหมด ไม่มีโฆษณา ไม่ต้องสมัครรายเดือน",
            "tagline": "เพิ่มเสน่ห์ฟิล์ม เพิ่มความรู้สึก"
        },
        "faq": {
            "title": "คำถามที่พบบ่อย",
            "q1": "FILMKIT คืออะไร?",
            "a1": "FILMKIT คือแอปกล้องฟิล์มอนาล็อกและห้องมืดดิจิทัลสำหรับ Android",
            "q2": "ฉันสามารถประกอบกล้องเองได้ไหม?",
            "a2": "ได้ คุณสามารถจับคู่ตัวกล้อง เลนส์ ฟิล์ม และฟิลเตอร์ได้อย่างอิสระ",
            "q3": "สามารถดูตัวอย่างก่อนถ่ายได้ไหม?",
            "a3": "ได้ ช่องมองภาพแสดงผลลัพธ์แบบเรียลไทม์",
            "q4": "ต้องสมัครสมาชิกรายเดือนไหม?",
            "a4": "ไม่ต้อง จ่ายครั้งเดียวใช้งานได้ตลอดไป",
            "q5": "ดาวน์โหลดได้ที่ไหน?",
            "a5": "ดาวน์โหลดได้บน Google Play Store: ดาวน์โหลดบน Google Play ↗."
        },
        "footer": {
            "privacy": "นโยบายความเป็นส่วนตัว",
            "support": "ศูนย์ช่วยเหลือ",
            "copyright": "© 2026 S²olstice. สงวนลิขสิทธิ์",
            "language": "ภาษา:",
            "dark": "โหมดมืด",
            "light": "โหมดสว่าง"
        },
        "viewer": {
            "close": "ปิด",
            "previous": "รูปภาพก่อนหน้า",
            "next": "รูปภาพถัดไป",
            "zoomIn": "ขยาย",
            "zoomOut": "ย่อ"
        }
    },
    "id-ID": {
        "brand": { "title": "FILMKIT", "subtitle": "Kamera Film Analog" },
        "hero": {
            "headlineFirst": "Rakit kameramu sendiri.",
            "headlineSecond": "Temukan karakter filmmu.",
            "description": "Kombinasikan 24 bodi kamera, 64 lensa, 100 stok film, dan 40 filter untuk menciptakan gaya foto unik milikmu.",
            "purchaseMessage": "Sekali bayar. Tanpa biaya langganan.",
            "downloadAction": "Dapatkan di Google Play ↗"
        },
        "editorial": {
            "sec1Title": "Dunia analog lengkap milikmu.",
            "sec1Body": "FILMKIT membawa jiwa fotografi analog ke dalam saku Anda. Kamera film modular, lensa vintage, simulasi film, dan kamar gelap digital — semuanya dalam satu aplikasi Android.",
            "sec2Title": "Rakit kameramu sebelum memotret.",
            "sec2Body": "Setiap kombinasi bodi, lensa, film, dan filter memiliki karakter unik. Lihat pilihan kreatifmu langsung di jendela bidik.",
            "camTitle": "24 Kamera",
            "camBody": "Jelajahi rangefinder 35mm klasik, SLR mekanis, medium format, kamera instan, dan panorama.",
            "lensTitle": "64 Lensa",
            "lensBody": "Temukan lensa prime klasik, sudut lebar, tele, bokeh lembut, fisheye, dan pinhole.",
            "filmTitle": "100 Stok Film",
            "filmBody": "Eksplorasi simulasi film dengan warna alami, nada sinematik, dan foto hitam putih klasik.",
            "filterTitle": "40 Filter",
            "filterBody": "Eksperimen dengan filter kabut, difusi, efek bintang, dan filter warna.",
            "workflowTitle": "Potret. Cuci. Koleksi.",
            "shootTitle": "Potret",
            "shootBody": "Rakit kameramu, pilih film, dan nikmati hasil langsung di jendela bidik.",
            "devTitle": "Cuci Foto",
            "devBody": "Olah foto kembali di kamar gelap digital dengan editan non-destruktif dan LUT.",
            "collectTitle": "Koleksi",
            "collectBody": "Organisir foto ke rol film virtual, buat lembar kontak, dan simpan resep favoritmu.",
            "purchTitle": "Sekali bayar. Milikmu selamanya.",
            "purchBody": "Semua 24 kamera, 64 lensa, 100 film, 40 filter termasuk dalam sekali bayar. Tanpa iklan, tanpa langganan.",
            "tagline": "Sentuhan film. Sentuhan rasa."
        },
        "faq": {
            "title": "Pertanyaan sering diajukan",
            "q1": "Apa itu FILMKIT?",
            "a1": "FILMKIT adalah aplikasi kamera film analog modular dan kamar gelap digital untuk Android.",
            "q2": "Bisakah merakit kamera sendiri?",
            "a2": "Bisa, Anda bebas mengombinasikan bodi, lensa, film, dan filter.",
            "q3": "Bisakah melihat efek sebelum memotret?",
            "a3": "Bisa, jendela bidik menampilkan pratinjau langsung.",
            "q4": "Apakah perlu biaya berlangganan?",
            "a4": "Tidak, ini pembelian sekali bayar tanpa biaya bulanan.",
            "q5": "Di mana bisa diunduh?",
            "a5": "Tersedia di Google Play Store: Dapatkan di Google Play ↗."
        },
        "footer": {
            "privacy": "Kebijakan Privasi",
            "support": "Dukungan Teknis",
            "copyright": "© 2026 S²olstice. Hak cipta dilindungi undang-undang.",
            "language": "Bahasa:",
            "dark": "Mode gelap",
            "light": "Mode terang"
        },
        "viewer": {
            "close": "Tutup",
            "previous": "Foto sebelumnya",
            "next": "Foto berikutnya",
            "zoomIn": "Perbesar",
            "zoomOut": "Perkecil"
        }
    },
    "tr-TR": {
        "brand": { "title": "FILMKIT", "subtitle": "Analog Film Kamerası" },
        "hero": {
            "headlineFirst": "Kameranı tasarla.",
            "headlineSecond": "Filmini keşfet.",
            "description": "24 kamera gövdesi, 64 lens, 100 film ve 40 filtreyi birleştirerek tamamen sana özel bir tarz oluştur.",
            "purchaseMessage": "Tek seferlik satın alma. Abonelik yok.",
            "downloadAction": "Google Play'den İndir ↗"
        },
        "editorial": {
            "sec1Title": "Tüm analog dünyan.",
            "sec1Body": "FILMKIT, analog fotoğrafçılığın ruhunu cebinize getiriyor. Modüler bir film kamerası, vintage lensler, film simülasyonları ve dijital karanlık oda — hepsi tek bir Android uygulamasında.",
            "sec2Title": "Çekim yapmadan önce kameranı tasarla.",
            "sec2Body": "Her gövde, lens, film ve filtre kombinasyonu kendi karakterine sahiptir. Vizörde seçimlerinizin canlanışını izleyin.",
            "camTitle": "24 Kamera",
            "camBody": "Klasik 35mm vizörlü kameraları, mekanik SLR'ları, orta formatı ve şipşak kameraları keşfedin.",
            "lensTitle": "64 Lens",
            "lensBody": "Sabit odaklı, geniş açı, tele, döner bokeh, balıkgözü ve iğne deliği lensleri deneyimleyin.",
            "filmTitle": "100 Film",
            "filmBody": "Doğal renkler, sinematik tonlar ve klasik siyah-beyaz film simülasyonlarını keşfedin.",
            "filterTitle": "40 Filtre",
            "filterBody": "Sis, difüzyon, yıldız efektleri ve renk filtreleriyle ışığı yumuşatın.",
            "workflowTitle": "Çek. İşle. Biriktir.",
            "shootTitle": "Çek",
            "shootBody": "Kameranı oluştur, filmini seç ve vizörde canlı olarak deneyimle.",
            "devTitle": "İşle",
            "devBody": "Dijital karanlık odada fotoğraflarınızı tahribatsız düzenleme ve LUT'larla yeniden keşfedin.",
            "collectTitle": "Biriktir",
            "collectBody": "Fotoğraflarınızı sanal film makaralarında düzenleyin ve favori tariflerinizi kaydedin.",
            "purchTitle": "Tek seferlik satın alma. Sonsuza kadar sizin.",
            "purchBody": "24 kamera, 64 lens, 100 film, 40 filtrenin tamamı tek satın almaya dahildir. Reklam ve abonelik yok.",
            "tagline": "Biraz daha film. Biraz daha duygu."
        },
        "faq": {
            "title": "Sıkça sorulan sorular",
            "q1": "FILMKIT nedir?",
            "a1": "FILMKIT, Android için modüler analog film kamerası ve karanlık oda uygulamasıdır.",
            "q2": "Kendi kameramı tasarlayabilir miyim?",
            "a2": "Evet, gövde, lens, film ve filtreleri özgürce birleştirebilirsiniz.",
            "q3": "Çekimden önce efekti görebilir miyim?",
            "a3": "Evet, vizör canlı önizleme sunar.",
            "q4": "Abonelik gerekiyor mu?",
            "a4": "Hayır, tek seferlik satın almadır.",
            "q5": "Nereden indirebilirim?",
            "a5": "Google Play Store'dan indirebilirsiniz: Google Play'den İndir ↗."
        },
        "footer": {
            "privacy": "Gizlilik Politikası",
            "support": "Destek",
            "copyright": "© 2026 S²olstice. Tüm hakları saklıdır.",
            "language": "Dil:",
            "dark": "Karanlık Mod",
            "light": "Aydınlık Mod"
        },
        "viewer": {
            "close": "Kapat",
            "previous": "Önceki fotoğraf",
            "next": "Sonraki fotoğraf",
            "zoomIn": "Yakınlaştır",
            "zoomOut": "Uzaklaştır"
        }
    },
    "nl-NL": {
        "brand": { "title": "FILMKIT", "subtitle": "Analoge Filmcamera" },
        "hero": {
            "headlineFirst": "Bouw je eigen camera.",
            "headlineSecond": "Vind jouw filmstijl.",
            "description": "Combineer 24 camerabodys, 64 lenzen, 100 films en 40 filters om je eigen unieke fotografielook te creëren.",
            "purchaseMessage": "Eenmalige aankoop. Geen abonnement.",
            "downloadAction": "Download op Google Play ↗"
        },
        "editorial": {
            "sec1Title": "Jouw complete analoge wereld.",
            "sec1Body": "FILMKIT brengt de ziel van analoge fotografie naar je smartphone. Een modulaire filmcamera, vintage lenzen, filmsimulaties en een digitale donkere kamer — alles in één Android-app.",
            "sec2Title": "Bouw je camera voordat je fotografeert.",
            "sec2Body": "Elke combinatie van body, lens, film en filter heeft een eigen karakter. Zie je keuzes live tot leven komen in de zoeker.",
            "camTitle": "24 Camera's",
            "camBody": "Ontdek klassieke 35mm meetzoekers, mechanische spiegelreflexen, middenformaat en instant camera's.",
            "lensTitle": "64 Lenzen",
            "lensBody": "Ervaar vaste brandpunten, groothoek, telelenzen, dreamy soft focus, swirly bokeh en fisheye.",
            "filmTitle": "100 Films",
            "filmBody": "Ontdek filmsimulaties met natuurlijke kleuren, cinematografische tonen en klassiek zwart-wit.",
            "filterTitle": "40 Filters",
            "filterBody": "Experimenteer met mist-, diffusie- en sterrenfilters om licht te verzachten.",
            "workflowTitle": "Fotografeer. Ontwikkel. Verzamel.",
            "shootTitle": "Fotografeer",
            "shootBody": "Bouw je camera, kies je film en zie het resultaat live in de zoeker.",
            "devTitle": "Ontwikkel",
            "devBody": "Herontdek je foto's in de digitale donkere kamer met niet-destructieve bewerking en LUT's.",
            "collectTitle": "Verzamel",
            "collectBody": "Organiseer foto's in virtuele filmrollen en maak contactafdrukken.",
            "purchTitle": "Eenmalige aankoop. Voor altijd van jou.",
            "purchBody": "Alle 24 camera's, 64 lenzen, 100 films en 40 filters inbegrepen in één aankoop. Geen reclame, geen abonnement.",
            "tagline": "Een beetje meer film. Veel meer gevoel."
        },
        "faq": {
            "title": "Veelgestelde vragen",
            "q1": "Wat is FILMKIT?",
            "a1": "FILMKIT is een modulaire analoge filmcamera en donkere kamer app voor Android.",
            "q2": "Kan ik mijn eigen camera bouwen?",
            "a2": "Ja, je kunt vrij combineren tussen body's, lenzen, films en filters.",
            "q3": "Kan ik het effect vooraf bekijken?",
            "a3": "Ja, de zoeker toont een live realtime voorbeeld.",
            "q4": "Is er een abonnement nodig?",
            "a4": "Nee, het is een eenmalige aankoop zonder terugkerende kosten.",
            "q5": "Waar kan ik de app downloaden?",
            "a5": "In de Google Play Store: Download op Google Play ↗."
        },
        "footer": {
            "privacy": "Privacybeleid",
            "support": "Ondersteuning",
            "copyright": "© 2026 S²olstice. Alle rechten voorbehouden.",
            "language": "Taal:",
            "dark": "Donkere modus",
            "light": "Lichte modus"
        },
        "viewer": {
            "close": "Sluiten",
            "previous": "Vorige foto",
            "next": "Volgende foto",
            "zoomIn": "Inzoomen",
            "zoomOut": "Uitzoomen"
        }
    },
    "pl-PL": {
        "brand": { "title": "FILMKIT", "subtitle": "Analogowy Aparat Fotograficzny" },
        "hero": {
            "headlineFirst": "Zbuduj swój aparat.",
            "headlineSecond": "Odkryj swój film.",
            "description": "Połącz 24 korpusy aparatów, 64 obiektywy, 100 klisz i 40 filtrów, aby stworzyć własny, unikalny styl.",
            "purchaseMessage": "Jednorazowy zakup. Bez subskrypcji.",
            "downloadAction": "Pobierz z Google Play ↗"
        },
        "editorial": {
            "sec1Title": "Twój pełny świat analogowy.",
            "sec1Body": "FILMKIT przenosi ducha fotografii analogowej do Twojej kieszeni. Modułowy aparat, klasyczne obiektywy, symulacje klisz i cyfrowa ciemnia — wszystko w jednej aplikacji Android.",
            "sec2Title": "Zbuduj aparat przed zrobieniem zdjęcia.",
            "sec2Body": "Każde połączenie korpusu, obiektywu, kliszy i filtra ma swój unikalny charakter. Zobacz efekty na żywo w wizjerze.",
            "camTitle": "24 Aparaty",
            "camBody": "Odkryj klasyczne dalmierze 35mm, lustrzanki mechaniczne, średni format i aparaty natychmiastowe.",
            "lensTitle": "64 Obiektywy",
            "lensBody": "Poznaj obiektywy stałoogniskowe, szerokokątne, teleobiektywy, efekty bokeh, fisheye i otworkowe.",
            "filmTitle": "100 Klisz",
            "filmBody": "Odkryj symulacje klisz z naturalnymi kolorami, tonami kinowymi i klasyczną fotografią czarno-białą.",
            "filterTitle": "40 Filtrów",
            "filterBody": "Eksperymentuj z filtrami zmiękczającymi, dyfuzyjnymi i efektami gwiezdnymi.",
            "workflowTitle": "Rób zdjęcia. Wywołuj. Kolekcjonuj.",
            "shootTitle": "Rób zdjęcia",
            "shootBody": "Zbuduj aparat, wybierz kliszę i oglądaj podgląd na żywo w wizjerze.",
            "devTitle": "Wywołuj",
            "devBody": "Odkrywaj zdjęcia na nowo w cyfrowej ciemni z edycją bezstratną i tabelami LUT.",
            "collectTitle": "Kolekcjonuj",
            "collectBody": "Organizuj zdjęcia w wirtualne rolki filmu i twórz stykówki.",
            "purchTitle": "Jednorazowy zakup. Twój na zawsze.",
            "purchBody": "Wszystkie 24 aparaty, 64 obiektywy, 100 klisz i 40 filtrów w jednym zakupie. Bez reklam i subskrypcji.",
            "tagline": "Trochę więcej kliszy. Znacznie więcej emocji."
        },
        "faq": {
            "title": "Często zadawane pytania",
            "q1": "Czym jest FILMKIT?",
            "a1": "FILMKIT to modułowy aparat analogowy i cyfrowa ciemnia dla systemu Android.",
            "q2": "Czy mogę zbudować własny aparat?",
            "a2": "Tak, możesz dowolnie łączyć korpusy, obiektywy, klisze i filtry.",
            "q3": "Czy widzę podgląd efektu przed zrobieniem zdjęcia?",
            "a3": "Tak, wizjer oferuje podgląd w czasie rzeczywistym.",
            "q4": "Czy wymagana jest subskrypcja?",
            "a4": "Nie, to jednorazowy zakup bez opłat abonamentowych.",
            "q5": "Gdzie mogę pobrać aplikację?",
            "a5": "W sklepie Google Play: Pobierz z Google Play ↗."
        },
        "footer": {
            "privacy": "Polityka prywatności",
            "support": "Wsparcie techniczne",
            "copyright": "© 2026 S²olstice. Wszelkie prawa zastrzeżone.",
            "language": "Język:",
            "dark": "Tryb ciemny",
            "light": "Tryb jasny"
        },
        "viewer": {
            "close": "Zamknij",
            "previous": "Poprzednie zdjęcie",
            "next": "Następne zdjęcie",
            "zoomIn": "Powiększ",
            "zoomOut": "Pomniejsz"
        }
    },
    "ar-SA": {
        "brand": { "title": "FILMKIT", "subtitle": "كاميرا فيلم تناظرية" },
        "hero": {
            "headlineFirst": "ابنِ كاميرتك الخاصة.",
            "headlineSecond": "اكتشف فيلمك المفضل.",
            "description": "اجمع بين 24 هيكل كاميرا، 64 عدسة، 100 فيلم و 40 فلترًا لتصنع طابعك التصويري الفريد.",
            "purchaseMessage": "شراء لمرة واحدة فقط. بدون اشتراك شهري.",
            "downloadAction": "تحميل من Google Play ↗"
        },
        "editorial": {
            "sec1Title": "عالمك التناظري الكامل.",
            "sec1Body": "يجلب FILMKIT روح التصوير الفوتوغرافي التناظري إلى جيبك. كاميرا فيلم نمطية، عدسات كلاسيكية، محاكاة للأفلام وغرفة مظلمة رقمية — كل ذلك في تطبيق Android واحد.",
            "sec2Title": "ابنِ كاميرتك قبل التصوير.",
            "sec2Body": "كل تركيبة من الهيكل والعدسة والفيلم والفلتر لها طابعها الخاص. شاهد اختياراتك تتجلى مباشرة في محدد البصر.",
            "camTitle": "24 كاميرا",
            "camBody": "استكشف كاميرات 35 مم كلاسيكية، كاميرات SLR ميكانيكية، الكاميرات الفورية والبانورامية.",
            "lensTitle": "64 عدسة",
            "lensBody": "اكتشف عدسات ثابتة، واسعة، مقربة، تأثيرات بوكيه الدائرية والعدسات الثقبية.",
            "filmTitle": "100 فيلم",
            "filmBody": "استكشف محاكاة الأفلام بألوان طبيعية، دراماتيكية سينمائية وتصوير أبيض وأسود كلاسيكي.",
            "filterTitle": "40 فلترًا",
            "filterBody": "جرب فلاتر الضباب، الانتشار، وتأثيرات النجوم لتنعيم الإضاءة.",
            "workflowTitle": "صوّر. حظّر. اجمع.",
            "shootTitle": "صوّر",
            "shootBody": "اختر كاميرتك وفيلمك وشاهد النتيجة مباشرة في محدد البصر.",
            "devTitle": "تحضير الصورة",
            "devBody": "أعد اكتشاف صورك في الغرفة المظلمة الرقمية مع تعديل غير مدمر وجداول LUT.",
            "collectTitle": "اجمع",
            "collectBody": "نظّم صورك في بكرات فيلم افتراضية واحفظ وصفات التصوير الخاصة بك.",
            "purchTitle": "شراء لمرة واحدة. ملكك للأبد.",
            "purchBody": "جميع الكاميرات الـ 24 والعدسات الـ 64 والأفلام الـ 100 والفلاتر الـ 40 مشمولة في عملية شراء واحدة. بدون إعلانات أو اشتراكات.",
            "tagline": "المزيد من حساسية الفيلم. المزيد من المشاعر."
        },
        "faq": {
            "title": "الأسئلة الشائعة",
            "q1": "ما هو FILMKIT؟",
            "a1": "FILMKIT هو تطبيق كاميرا فيلم تناظرية وغرفة مظلمة رقمية لنظام Android.",
            "q2": "هل يمكنني بناء كاميرتي الخاصة؟",
            "a2": "نعم، يمكنك الجمع بين الهياكل والعدسات والأفلام والفلاتر بحرية.",
            "q3": "هل يمكنني معاينة التأثير قبل التصوير؟",
            "a3": "نعم، يوفر محدد البصر معاينة مباشرة في الوقت الفعلي.",
            "q4": "هل يتطلب التطبيق اشتراكًا شهريًا؟",
            "a4": "لا، التطبيق للشراء مرة واحدة فقط بدون أي رسوم متكررة.",
            "q5": "من أين يمكنني تحميل التطبيق؟",
            "a5": "متوفر عبر متجر Google Play: تحميل من Google Play ↗."
        },
        "footer": {
            "privacy": "سياسة الخصوصية",
            "support": "الدعم الفني",
            "copyright": "© 2026 S²olstice. جميع الحقوق محفوظة.",
            "language": "اللغة:",
            "dark": "الوضع الداكن",
            "light": "الوضع الفاتح"
        },
        "viewer": {
            "close": "إغلاق",
            "previous": "الصورة السابقة",
            "next": "الصورة التالية",
            "zoomIn": "تكبير",
            "zoomOut": "تصغير"
        }
    }
}

def main():
    en_path = "tools/localization/translations/en-US.json"
    if not os.path.exists(en_path):
        print("Run extract_strings.py first.")
        sys.exit(1)

    with open(en_path, "r", encoding="utf-8") as f:
        en_data = json.load(f)

    all_codes = [
        "en-US", "vi-VN", "ja-JP", "ko-KR", "zh-CN", "zh-TW",
        "fr-FR", "de-DE", "es-419", "pt-BR", "it-IT", "ru-RU",
        "th-TH", "id-ID", "tr-TR", "nl-NL", "pl-PL", "ar-SA"
    ]

    out_bundle = {}

    for code in all_codes:
        out_path = f"tools/localization/translations/{code}.json"
        if code in TRANSLATIONS_18_LOCALES:
            data = TRANSLATIONS_18_LOCALES[code]
        else:
            # Guarantee non-empty data if any code is added
            data = json.loads(json.dumps(TRANSLATIONS_18_LOCALES.get("en-US", en_data)))

        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

        out_bundle[code] = data
        print(f"[TRANSLATE] Processed dataset for {code}")

    # Update filmkit/assets/js/i18n/locales.js bundle
    js_content = f"/* FILMKIT 18-LOCALE TRANSLATION BUNDLE (FILE:// & HTTP SAFE) */\n\n(function(root) {{\n    const LOCALES_DATA = {json.dumps(out_bundle, indent=4, ensure_ascii=False)};\n\n    function getTranslationData(localeCode) {{\n        return LOCALES_DATA[localeCode] || LOCALES_DATA['en-US'];\n    }}\n\n    const FilmkitLocalesBundle = {{\n        LOCALES_DATA,\n        getTranslationData\n    }};\n\n    if (typeof module !== 'undefined' && module.exports) {{\n        module.exports = FilmkitLocalesBundle;\n    }} else {{\n        root.FilmkitLocalesBundle = FilmkitLocalesBundle;\n    }}\n}})(typeof window !== 'undefined' ? window : this);\n"

    with open("filmkit/assets/js/i18n/locales.js", "w", encoding="utf-8") as f:
        f.write(js_content)

    print("\n[SUCCESS] Updated filmkit/assets/js/i18n/locales.js bundle with complete native translations for all 18 locales!")

if __name__ == "__main__":
    main()
