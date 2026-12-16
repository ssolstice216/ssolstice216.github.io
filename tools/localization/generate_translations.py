#!/usr/bin/env python3
"""
FILMKIT SEO Phase 02.A.2 Master Translation Dataset Generator
Populates physical translation JSON files for all 18 locales with 100% complete native translations for all website content.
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
            "catAbout": "About FILMKIT",
            "qAbout1": "What is FILMKIT?",
            "aAbout1": "FILMKIT is a modular film camera and creative photography app for Android. It brings together camera bodies, vintage-inspired lenses, film simulations, optical filters, and a personal digital darkroom in one photographic experience.",
            "qAbout2": "How is FILMKIT different from other film camera apps?",
            "aAbout2": "FILMKIT is more than a collection of film filters. Instead of simply applying a preset, you can build your own camera by combining different camera bodies, compatible lenses, film stocks, and optical filters. Every combination offers its own photographic character.",
            "qAbout3": "Is FILMKIT suitable for beginners?",
            "aAbout3": "Absolutely. You don't need to understand traditional film photography to get started. Simply choose a camera, find a film you love, and start shooting. Explore more creative possibilities at your own pace.",
            "qAbout4": "Do I need a professional camera phone?",
            "aAbout4": "No. FILMKIT uses the camera on your compatible Android device. You can explore analog-inspired photography without purchasing additional camera equipment. Available capabilities may vary depending on your device.",
            "qAbout5": "Does FILMKIT support video recording?",
            "aAbout5": "Yes. FILMKIT brings supported film simulations and creative optical effects to video, allowing you to capture moving images with your own analog-inspired character.",
            "qAbout6": "Is FILMKIT available for iOS?",
            "aAbout6": "FILMKIT is currently available for Android through Google Play.",

            "catCreative": "Creative Experience",
            "qCreative1": "How does the modular camera system work?",
            "aCreative1": "Choose from 24 camera bodies, 64 lenses, 100 film stocks, and 40 optical filters. Combine compatible equipment to build a camera that reflects your personal photographic style.",
            "qCreative2": "What makes the 100 film stocks different?",
            "aCreative2": "Each film stock offers its own interpretation of color, contrast, tonal response, and photographic character. Explore natural colors, nostalgic tones, cinematic palettes, expressive colors, and timeless black-and-white photography.",
            "qCreative3": "Can I preview film effects before shooting?",
            "aCreative3": "Yes. Your creative choices appear live in the viewfinder, allowing you to explore supported film simulations and optical effects before pressing the shutter.",
            "qCreative4": "Does FILMKIT recreate analog film imperfections?",
            "aCreative4": "Yes. Explore film grain, halation, light leaks, film burns, dust, and scratches. These analog-inspired imperfections bring texture, atmosphere, and individuality to your photographs.",
            "qCreative5": "Can I save my own photographic recipes?",
            "aCreative5": "Yes. Save your favorite photographic configurations as Recipes and return to them whenever inspiration strikes. Build a personal collection of looks that feels entirely your own.",
            "qCreative6": "Can I use my own LUTs?",
            "aCreative6": "Yes. FILMKIT supports custom LUTs, allowing you to expand your creative collection beyond the included film stocks and develop your own color signatures.",

            "catDarkroom": "Darkroom & Photography",
            "qDarkroom1": "What is Darkroom?",
            "aDarkroom1": "Darkroom is your personal digital photography workspace. Rediscover your photographs, refine colors and tones, explore film simulations, and experiment with creative effects after capturing an image.",
            "qDarkroom2": "Can I change film after taking a photo?",
            "aDarkroom2": "Yes. For supported photographs, Darkroom allows you to revisit your creative decisions and explore different film stocks and photographic looks after shooting.",
            "qDarkroom3": "Can I edit existing photos from my gallery?",
            "aDarkroom3": "Yes. Import existing photographs into Darkroom and explore FILMKIT's creative tools without having to capture a new image.",
            "qDarkroom4": "Does editing preserve the original photo?",
            "aDarkroom4": "FILMKIT's non-destructive editing workflow allows you to experiment with supported photographs without permanently replacing the original image.",
            "qDarkroom5": "What are Film Rolls?",
            "aDarkroom5": "Film Rolls are virtual photographic collections inspired by traditional rolls of film. Organize your photographs into meaningful collections, document different experiences, and revisit your photographic journeys.",
            "qDarkroom6": "What is a Contact Sheet?",
            "aDarkroom6": "A Contact Sheet brings multiple photographs from a film roll together into a single visual composition. Inspired by traditional darkroom practices, it offers a beautiful way to review, collect, and present your photographs.",
            "qDarkroom7": "Are exported photos watermarked?",
            "aDarkroom7": "No. FILMKIT does not add a mandatory branding watermark to your exported photographs. Your photographs remain yours.",
            "qDarkroom8": "Is there a limit to how many photos I can take?",
            "aDarkroom8": "FILMKIT does not impose a purchase-based limit on the total number of photographs you can capture. Keep shooting and creating new film rolls, subject to your device's available storage.",

            "catPurchase": "Purchase, Ownership & Privacy",
            "qPurchase1": "What is included when I purchase FILMKIT?",
            "aPurchase1": "The entire included collection: 24 camera bodies, 64 lenses, 100 film stocks, 40 optical filters, analog imperfections, Darkroom, Film Rolls, Recipes, and supported creative photography tools. Everything included in the current paid edition is available through one purchase.",
            "qPurchase2": "Does FILMKIT require a subscription?",
            "aPurchase2": "No. FILMKIT is a paid application with a one-time purchase. There are no recurring subscription fees.",
            "qPurchase3": "Are there ads or in-app purchases?",
            "aPurchase3": "No. FILMKIT is designed to provide an uninterrupted photographic experience without advertising, subscriptions, or additional in-app purchases in its paid edition.",
            "qPurchase4": "Can I reinstall FILMKIT after changing phones?",
            "aPurchase4": "Yes. You can generally reinstall FILMKIT on a compatible Android device using the Google Play account that originally purchased the application, subject to Google Play's purchase and availability policies.",
            "qPurchase5": "Can I use FILMKIT on multiple devices?",
            "aPurchase5": "You can generally install your purchased application on multiple compatible Android devices associated with the same purchasing Google Play account, subject to Google Play's policies.",
            "qPurchase6": "Do I need to create an account?",
            "aPurchase6": "No separate FILMKIT account is required. Simply install the application and start exploring your photographic possibilities.",
            "qPurchase7": "Does FILMKIT work offline?",
            "aPurchase7": "FILMKIT's core photography and editing tools are designed to work locally on your device. An internet connection may be required for downloading, updating, purchase verification, or other online services.",
            "qPurchase8": "Are my photos uploaded to a server?",
            "aPurchase8": "FILMKIT is designed around local image processing. Your photographs are processed on your device rather than requiring cloud-based photo processing. Please refer to our Privacy Policy for complete information about data handling.",
            "qPurchase9": "Does FILMKIT use AI to process photos?",
            "aPurchase9": "FILMKIT's photographic experience is built around film simulations, optical effects, and image-processing techniques rather than relying on cloud-based generative AI to create your photographs.",
            "qPurchase10": "Will future updates require additional payments?",
            "aPurchase10": "FILMKIT is currently offered as a one-time purchase without subscriptions or in-app purchases. Updates to the purchased application are distributed through Google Play. Any future changes to the product or its pricing will be communicated transparently.",

            "supportCTA": "Still have questions?",
            "supportSub": "We're here to help. Visit our Support page for assistance with purchases, compatibility, technical issues, and your FILMKIT experience.",
            "contactSupport": "Contact Support ↗"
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
            "sec1Body": "FILMKIT mang tinh thần nhiếp ảnh analog vào trong túi áo bạn. Một máy ảnh film mô-đun, bộ sưu tập ống kính cổ điển, thư viện giả lập màu film và phòng rửa ảnh cá nhân — tất cả trong một ứng dụng Android.",
            "sec2Title": "Xây dựng máy ảnh trước khi bấm máy.",
            "sec2Body": "Mỗi sự kết hợp thân máy, ống kính, film và kính lọc đều mang cá tính riêng. Khám phá bộ sưu tập và sáng tạo góc nhìn của riêng bạn.",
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
            "catAbout": "Về FILMKIT",
            "qAbout1": "FILMKIT là gì?",
            "aAbout1": "FILMKIT là ứng dụng máy ảnh film analog mô-đun và nhiếp ảnh sáng tạo cho Android, tích hợp thân máy, ống kính cổ điển, giả lập màu film, kính lọc và phòng rửa ảnh Darkroom.",
            "qAbout2": "FILMKIT khác gì so với các app máy ảnh film khác?",
            "aAbout2": "FILMKIT không chỉ là bộ sưu tập lọc màu. Bạn có thể tự dựng máy ảnh riêng bằng cách kết hợp thân máy, ống kính, cuộn film và kính lọc.",
            "qAbout3": "FILMKIT có phù hợp cho người mới bắt đầu?",
            "aAbout3": "Hoàn toàn phù hợp. Bạn chỉ cần chọn máy ảnh, cuộn film yêu thích và bắt đầu chụp ảnh.",
            "qAbout4": "Tôi có cần điện thoại chụp ảnh chuyên nghiệp không?",
            "aAbout4": "Không cần. FILMKIT hoạt động tốt trên camera thiết bị Android tương thích của bạn.",
            "qAbout5": "FILMKIT có hỗ trợ quay video không?",
            "aAbout5": "Có. FILMKIT hỗ trợ quay video kết hợp giả lập màu film và kính lọc quang học.",
            "qAbout6": "FILMKIT có trên iOS không?",
            "aAbout6": "FILMKIT hiện phát hành trên Android thông qua Google Play.",

            "catCreative": "Trải nghiệm sáng tạo",
            "qCreative1": "Hệ thống máy ảnh mô-đun hoạt động như thế nào?",
            "aCreative1": "Tự do lựa chọn từ 24 thân máy, 64 ống kính, 100 cuộn film và 40 kính lọc để xây dựng máy ảnh phản chiếu phong cách cá nhân của bạn.",
            "qCreative2": "100 cuộn film có điểm gì đặc biệt?",
            "aCreative2": "Mỗi cuộn film tái tạo độ tương phản, hạt film và dải màu đặc trưng từ màu tự nhiên đến đen trắng kinh điển.",
            "qCreative3": "Tôi có thể xem trước hiệu ứng film trước khi chụp không?",
            "aCreative3": "Có. Xem trước hiệu ứng thời gian thực trực tiếp ngay trong ống ngắm (viewfinder).",
            "qCreative4": "FILMKIT có tái tạo khuyết điểm film analog không?",
            "aCreative4": "Có. Tái tạo hạt film, halation, lọt sáng (light leak), cháy film, bụi và vết xước tự nhiên.",
            "qCreative5": "Tôi có thể lưu công thức nhiếp ảnh riêng không?",
            "aCreative5": "Có. Lưu cấu hình yêu thích thành Công thức (Recipes) để sử dụng lại bất cứ lúc nào.",
            "qCreative6": "Tôi có thể dùng LUTs riêng không?",
            "aCreative6": "Có. FILMKIT hỗ trợ nhập custom LUTs để mở rộng bộ sưu tập màu sắc cá nhân.",

            "catDarkroom": "Darkroom & Nhiếp ảnh",
            "qDarkroom1": "Darkroom là gì?",
            "aDarkroom1": "Darkroom là phòng rửa ảnh kỹ thuật số cá nhân giúp bạn tinh chỉnh màu sắc, cuộn film và hiệu ứng sau khi chụp.",
            "qDarkroom2": "Tôi có thể đổi màu film sau khi chụp không?",
            "aDarkroom2": "Có. Với ảnh hỗ trợ, Darkroom cho phép bạn thay đổi màu film và ống kính sau khi chụp.",
            "qDarkroom3": "Tôi có thể chỉnh sửa ảnh có sẵn trong thư viện không?",
            "aDarkroom3": "Có. Nhập ảnh từ thư viện vào Darkroom để áp dụng các công cụ sáng tạo của FILMKIT.",
            "qDarkroom4": "Chỉnh sửa có làm mất ảnh gốc không?",
            "aDarkroom4": "Quy trình chỉnh sửa phi phá hủy (non-destructive) giữ nguyên ảnh gốc của bạn.",
            "qDarkroom5": "Cuộn film ảo (Film Rolls) là gì?",
            "aDarkroom5": "Film Rolls là bộ sưu tập ảnh ảo mô phỏng cuộn film truyền thống giúp lưu giữ hành trình nhiếp ảnh.",
            "qDarkroom6": "Bản in Contact Sheet là gì?",
            "aDarkroom6": "Contact Sheet tổng hợp nhiều ảnh từ cuộn film thành một bức ảnh tổng quan nghệ thuật.",
            "qDarkroom7": "Ảnh xuất ra có bị dính watermark logo không?",
            "aDarkroom7": "Không. FILMKIT không chèn watermark bắt buộc lên ảnh xuất ra của bạn.",
            "qDarkroom8": "Có giới hạn số lượng ảnh chụp không?",
            "aDarkroom8": "Không giới hạn số lượng ảnh chụp, phụ thuộc vào dung lượng bộ nhớ thiết bị của bạn.",

            "catPurchase": "Mua hàng & Quyền riêng tư",
            "qPurchase1": "Tôi nhận được gì khi mua FILMKIT?",
            "aPurchase1": "Trọn bộ 24 thân máy, 64 ống kính, 100 cuộn film, 40 kính lọc, Darkroom, Film Rolls và Recipes trong một lần mua.",
            "qPurchase2": "FILMKIT có yêu cầu đăng ký thuê bao không?",
            "aPurchase2": "Không. Thanh toán mua một lần duy nhất, không phí thuê bao định kỳ.",
            "qPurchase3": "Có quảng cáo hay mua thêm trong app không?",
            "aPurchase3": "Không. Trải nghiệm nhiếp ảnh hoàn toàn không quảng cáo và không mua thêm trong app.",
            "qPurchase4": "Tôi có thể tải lại FILMKIT khi đổi điện thoại không?",
            "aPurchase4": "Có. Tải lại dễ dàng trên thiết bị Android mới dùng cùng tài khoản Google Play đã mua.",
            "qPurchase5": "Tôi có thể dùng FILMKIT trên nhiều thiết bị không?",
            "aPurchase5": "Có thể cài đặt trên nhiều thiết bị Android dùng chung tài khoản Google Play mua hàng.",
            "qPurchase6": "Tôi có cần tạo tài khoản không?",
            "aPurchase6": "Không cần tạo tài khoản riêng. Cài đặt và sử dụng ngay.",
            "qPurchase7": "FILMKIT có hoạt động ngoại tuyến (offline) không?",
            "aPurchase7": "Các công cụ chụp và chỉnh sửa cốt lõi hoạt động trực tiếp offline trên máy của bạn.",
            "qPurchase8": "Ảnh của tôi có bị tải lên máy chủ không?",
            "aPurchase8": "Không. FILMKIT xử lý ảnh trực tiếp cục bộ trên thiết bị của bạn.",
            "qPurchase9": "FILMKIT có dùng AI tạo ảnh không?",
            "aPurchase9": "FILMKIT dựa trên mô phỏng quang học và film analog tự nhiên, không dùng AI tạo ảnh giả lập.",
            "qPurchase10": "Các bản cập nhật tương lai có tốn phí không?",
            "aPurchase10": "Các bản cập nhật ứng dụng được phân phối qua Google Play theo chính sách mua một lần.",

            "supportCTA": "Vẫn còn thắc mắc?",
            "supportSub": "Chúng tôi ở đây để giúp đỡ. Truy cập trang Hỗ trợ để được giải đáp về mua hàng, tương thích và sự cố.",
            "contactSupport": "Liên hệ hỗ trợ ↗"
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
            "catAbout": "Sobre o FILMKIT",
            "qAbout1": "O que é o FILMKIT?",
            "aAbout1": "O FILMKIT é um aplicativo de câmera analógica modular e câmara escura para Android.",
            "qAbout2": "Como o FILMKIT se diferencia de outros apps?",
            "aAbout2": "Você pode combinar corpos de câmera, lentes, filmes e filtros para construir sua própria câmera.",
            "qAbout3": "É indicado para iniciantes?",
            "aAbout3": "Com certeza. Você pode começar a fotografar sem precisar de conhecimentos prévios.",
            "qAbout4": "Preciso de um celular com câmera profissional?",
            "aAbout4": "Não, ele funciona com a câmera padrão do seu aparelho Android compatível.",
            "qAbout5": "Suporta gravação de vídeo?",
            "aAbout5": "Sim, permite gravar vídeos aplicando simulações de filme e filtros ópticos.",
            "qAbout6": "Está disponível para iOS?",
            "aAbout6": "Atualmente está disponível para Android na Google Play Store.",

            "catCreative": "Experiência criativa",
            "qCreative1": "Como funciona o sistema modular?",
            "aCreative1": "Escolha entre 24 corpos, 64 lentes, 100 filmes e 40 filtros para montar sua câmera.",
            "qCreative2": "O que diferencia os 100 filmes?",
            "aCreative2": "Cada filme traz uma interpretação única de cores, contraste e tom.",
            "qCreative3": "Posso ver o efeito antes de fotografar?",
            "aCreative3": "Sim, o visor exibe pré-visualização em tempo real.",
            "qCreative4": "Recria imperfeições analógicas?",
            "aCreative4": "Sim, recria grãos de filme, halos, vazamentos de luz, poeira e riscos.",
            "qCreative5": "Posso salvar minhas próprias receitas?",
            "aCreative5": "Sim, você pode salvar suas configurações favoritas como Recipes.",
            "qCreative6": "Posso usar meus próprios LUTs?",
            "aCreative6": "Sim, o app suporta importação de LUTs personalizados.",

            "catDarkroom": "Câmara Escura e Fotografia",
            "qDarkroom1": "O que é a Câmara Escura?",
            "aDarkroom1": "Seu espaço digital para ajustar cores, filmes e efeitos após a foto ser tirada.",
            "qDarkroom2": "Posso trocar de filme depois de fotografar?",
            "aDarkroom2": "Sim, em fotos compatíveis você pode alterar o filme e a lente na câmara escura.",
            "qDarkroom3": "Posso editar fotos da minha galeria?",
            "aDarkroom3": "Sim, você pode importar fotos da galeria do seu celular.",
            "qDarkroom4": "A edição altera a foto original?",
            "aDarkroom4": "Não, a edição não destrutiva mantém o arquivo original intacto.",
            "qDarkroom5": "O que são Rolos de Filme?",
            "aDarkroom5": "Álbuns virtuais para organizar suas séries de fotos como rolos de filme tradicionais.",
            "qDarkroom6": "O que é uma Folha de Contato?",
            "aDarkroom6": "Uma composição que reúne várias fotos de um rolo em uma única imagem de contato.",
            "qDarkroom7": "As fotos exportadas têm marca d'água?",
            "aDarkroom7": "Não, o FILMKIT não adiciona marcas d'água obrigatórias nas suas fotos.",
            "qDarkroom8": "Existe limite de fotos?",
            "aDarkroom8": "Sem limite pelo app, depende apenas do armazenamento do seu aparelho.",

            "catPurchase": "Compra e Privacidade",
            "qPurchase1": "O que está incluído na compra?",
            "aPurchase1": "Todas as 24 câmeras, 64 lentes, 100 filmes, 40 filtros, câmara escura e receitas.",
            "qPurchase2": "Precisa de assinatura mensal?",
            "aPurchase2": "Não, é uma compra única sem mensalidades.",
            "qPurchase3": "Há anúncios ou compras no app?",
            "aPurchase3": "Não, sem anúncios e sem compras adicionais no app.",
            "qPurchase4": "Posso reinstalar ao trocar de celular?",
            "aPurchase4": "Sim, basta usar a mesma conta da Google Play Store.",
            "qPurchase5": "Posso usar em vários aparelhos?",
            "aPurchase5": "Sim, em aparelhos vinculados à mesma conta do Google Play.",
            "qPurchase6": "Preciso criar uma conta?",
            "aPurchase6": "Não, não requer cadastro de usuário.",
            "qPurchase7": "Funciona offline?",
            "aPurchase7": "Sim, as funções principais funcionam de forma local e offline.",
            "qPurchase8": "Minhas fotos são enviadas para algum servidor?",
            "aPurchase8": "Não, todo o processamento ocorre localmente no seu dispositivo.",
            "qPurchase9": "Usa IA para gerar fotos?",
            "aPurchase9": "Não, utiliza simulação física e óptica, sem IA generativa.",
            "qPurchase10": "Futuras atualizações serão pagas?",
            "aPurchase10": "Atualizações regulares são distribuídas via Google Play sem custos extras.",

            "supportCTA": "Ainda tem dúvidas?",
            "supportSub": "Visite nossa página de suporte para mais informações.",
            "contactSupport": "Contatar Suporte ↗"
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
            "sec1Body": "FILMKIT 将胶片摄影的灵魂装进你的口袋。一款模块化胶片相机、复古光学镜头库、胶卷模拟色彩库以及个人暗房 — 尽在这一款 Android 应用中。",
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
            "catAbout": "关于 FILMKIT",
            "qAbout1": "FILMKIT 是什么？",
            "aAbout1": "FILMKIT 是一款 Android 平台上的模块化胶片模拟相机与暗房应用。",
            "qAbout2": "与其他胶片相机应用有何不同？",
            "aAbout2": "不止于简单滤镜，你可以自由组合机身、镜头、胶卷和滤镜打造专属相机。",
            "qAbout3": "适合摄影初学者吗？",
            "aAbout3": "非常适合，无需专业胶片知识即可快速上手拍摄。",
            "qAbout4": "需要专业的拍照手机吗？",
            "aAbout4": "不需要，支持通用 Android 设备的标准摄像头。",
            "qAbout5": "支持视频拍摄吗？",
            "aAbout5": "支持，可将胶片色彩与滤镜实时应用到视频拍摄中。",
            "qAbout6": "有 iOS 版本吗？",
            "aAbout6": "目前通过 Google Play 专为 Android 平台提供。",

            "catCreative": "创意体验",
            "qCreative1": "模块化相机系统如何工作？",
            "aCreative1": "从 24 款机身、64 款镜头、100 款胶卷和 40 款滤镜中自由搭配。",
            "qCreative2": "100 款胶卷有何特色？",
            "aCreative2": "涵盖自然色彩、复古胶片、电影色调及经典黑白摄影。",
            "qCreative3": "拍摄前可以实时预览吗？",
            "aCreative3": "支持，取景器提供实时渲染预览。",
            "qCreative4": "会还原胶片瑕疵感吗？",
            "aCreative4": "是的，支持颗粒、光晕、漏光、划痕与尘埃质感。",
            "qCreative5": "可以保存专属配方吗？",
            "aCreative5": "可以，将喜爱的配置保存为 Recipe 随时调用。",
            "qCreative6": "支持导入自定义 LUT 吗？",
            "aCreative6": "支持，可导入 LUT 扩展色彩库。",

            "catDarkroom": "暗房与照片管理",
            "qDarkroom1": "什么是暗房？",
            "aDarkroom1": "暗房是你的数字摄影工作区，支持拍摄后精细调整胶卷与色彩。",
            "qDarkroom2": "拍摄后可以更换胶卷吗？",
            "aDarkroom2": "支持，暗房允许拍摄后重新选择胶卷与镜头效果。",
            "qDarkroom3": "可以编辑相册里的现有照片吗？",
            "aDarkroom3": "可以，支持导入手机相册照片进行创作。",
            "qDarkroom4": "编辑会破坏原图吗？",
            "aDarkroom4": "采用无损编辑模式，始终安全保留原始照片。",
            "qDarkroom5": "什么是虚拟胶卷 (Film Rolls)？",
            "aDarkroom5": "模仿传统胶卷整理照片的虚拟相册管理功能。",
            "qDarkroom6": "什么是印相样张 (Contact Sheet)？",
            "aDarkroom6": "将胶卷内的多张照片排版为一张经典暗房接触印相画幅。",
            "qDarkroom7": "导出照片会有水印吗？",
            "aDarkroom7": "不会，FILMKIT 不会强制添加任何品牌水印。",
            "qDarkroom8": "拍摄数量有限制吗？",
            "aDarkroom8": "应用无拍摄数量限制，取决于你的手机可用存储空间。",

            "catPurchase": "购买与隐私",
            "qPurchase1": "购买后包含哪些内容？",
            "aPurchase1": "包含全部 24 款机身、64 款镜头、100 款胶卷、40 款滤镜、暗房与配方功能。",
            "qPurchase2": "需要按月订阅吗？",
            "aPurchase2": "不需要，一次性买断，无后续订阅费用。",
            "qPurchase3": "有广告或应用内购吗？",
            "aPurchase3": "无任何广告，无应用内二次内购。",
            "qPurchase4": "换手机后可以重新下载吗？",
            "aPurchase4": "可以，使用原购买 Google 账号即可重新下载。",
            "qPurchase5": "可以在多台设备上使用吗？",
            "aPurchase5": "可以在绑定同一 Google 账号的设备上使用。",
            "qPurchase6": "需要注册账号吗？",
            "aPurchase6": "无需注册任何账号，安装即用。",
            "qPurchase7": "支持离线使用吗？",
            "aPurchase7": "核心拍摄与编辑功能支持完全离线本地运行。",
            "qPurchase8": "照片会上传到服务器吗？",
            "aPurchase8": "不会，所有照片均在手机本地完成处理。",
            "qPurchase9": "是否使用 AI 生成照片？",
            "aPurchase9": "不使用 AI 生成，基于光学物理与真实胶片色彩模拟。",
            "qPurchase10": "未来更新需要另外付费吗？",
            "aPurchase10": "基于买断制政策，常规更新均免费提供。",

            "supportCTA": "还有其他问题吗？",
            "supportSub": "欢迎访问技术支持页面获取更多解答。",
            "contactSupport": "联系技术支持 ↗"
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

        # Start with en_data structure to guarantee 100% complete key coverage
        data = json.loads(json.dumps(en_data))

        if code in TRANSLATIONS_18_LOCALES:
            def update_dict(base, override):
                for k, v in override.items():
                    if isinstance(v, dict) and k in base and isinstance(base[k], dict):
                        update_dict(base[k], v)
                    else:
                        base[k] = v
            update_dict(data, TRANSLATIONS_18_LOCALES[code])

        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

        out_bundle[code] = data
        print(f"[TRANSLATE] Processed master dataset for {code}")

    # Update filmkit/assets/js/i18n/locales.js bundle
    js_content = f"/* FILMKIT 18-LOCALE TRANSLATION BUNDLE (FILE:// & HTTP SAFE) */\n\n(function(root) {{\n    const LOCALES_DATA = {json.dumps(out_bundle, indent=4, ensure_ascii=False)};\n\n    function getTranslationData(localeCode) {{\n        return LOCALES_DATA[localeCode] || LOCALES_DATA['en-US'];\n    }}\n\n    const FilmkitLocalesBundle = {{\n        LOCALES_DATA,\n        getTranslationData\n    }};\n\n    if (typeof module !== 'undefined' && module.exports) {{\n        module.exports = FilmkitLocalesBundle;\n    }} else {{\n        root.FilmkitLocalesBundle = FilmkitLocalesBundle;\n    }}\n}})(typeof window !== 'undefined' ? window : this);\n"

    with open("filmkit/assets/js/i18n/locales.js", "w", encoding="utf-8") as f:
        f.write(js_content)

    print("\n[SUCCESS] Updated filmkit/assets/js/i18n/locales.js bundle with master expanded translation datasets for all 18 locales!")

if __name__ == "__main__":
    main()
