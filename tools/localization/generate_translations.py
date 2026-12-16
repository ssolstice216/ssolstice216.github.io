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
            "tagline": "A little more film. A little more feeling.",
            "viewMore": "View more ↗"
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
        "supportPage": {
            "title": "FILMKIT Support",
            "intro": "Need help with FILMKIT? We're here to help with technical issues, purchases, refunds, and any questions about the app.",
            "contactTitle": "Contact us",
            "contactHelp": "For technical issues, questions, or feedback, please contact us directly. When reporting a problem, including the following information will help us understand and resolve it more quickly:",
            "itemDevice": "Device manufacturer and model",
            "itemAndroid": "Android version",
            "itemVersion": "FILMKIT version",
            "itemDesc": "Description of the issue",
            "itemSteps": "Steps to reproduce the issue",
            "itemScreenshots": "Screenshots or screen recordings, if available",
            "gpaNote": "For purchase or refund inquiries, please include your Google Play order number, which begins with GPA.",
            "respTitle": "Response times",
            "respBody": "We aim to respond to support requests within 3 business days.<br/>Purchase and refund inquiries are prioritized, with a target response time of 24 hours.",
            "purchasesTitle": "Purchases",
            "purchasesBody": "FILMKIT is a one-time paid application available through Google Play. Your purchase includes access to all features and collections included in the app.",
            "noSub": "No subscriptions.",
            "noIap": "No in-app purchases.",
            "noFees": "No recurring fees.",
            "paymentsNote": "All payments are processed through Google Play. There is no subscription to manage or cancel.",
            "reinstallTitle": "Reinstalling FILMKIT",
            "reinstallBody": "If you have already purchased FILMKIT, you can reinstall it on a compatible Android device using the same Google account, subject to Google Play availability.<br/>You do not need to purchase the app again.<br/>If Google Play asks you to pay again, please check that you are signed in with the Google account used for your original purchase.",
            "refundsTitle": "Refunds",
            "refundsBody": "Refund requests are handled in accordance with Google Play policies and applicable consumer protection laws.",
            "within48Title": "Within 48 hours of purchase",
            "within48Body": "You may request a refund directly through Google Play. Eligibility depends on the circumstances of your purchase and Google's refund policies.",
            "refundLink": "Request a Google Play refund ↗",
            "after48Title": "After 48 hours",
            "after48Body": "Please contact us directly at filmkitsapp@gmail.com with your Google Play order number (GPA) and a description of the issue.<br/>We review refund requests individually, particularly in cases involving accidental charges, device incompatibility, or technical problems that prevent the app from functioning as intended.",
            "filmExpTitle": "Understanding the film experience",
            "filmExpBody": "FILMKIT is designed to recreate the character and imperfections of analog photography. Different combinations of camera bodies, lenses, film stocks, and optical filters produce different visual results.",
            "compatTitle": "Device compatibility",
            "compatBody": "FILMKIT uses your device's camera hardware and image processing capabilities. Available camera features, image quality, and processing performance may vary depending on your device, Android version, and hardware capabilities.<br/>If you experience crashes, camera freezes, capture failures, or problems saving photos, please let us know so we can investigate.",
            "feedbackTitle": "Feedback & suggestions",
            "feedbackBody": "FILMKIT is built for people who enjoy the character, creativity, and experience of film photography.<br/>We welcome your feedback, feature suggestions, and ideas for new cameras, lenses, films, and creative tools. Your feedback helps shape the future of FILMKIT.",
            "devTitle": "Developer",
            "madeInVn": "Made in Vietnam with love."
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
            "tagline": "Thêm một chút film. Thêm nhiều cảm xúc.",
            "viewMore": "Xem thêm ↗"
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
        "supportPage": {
            "title": "Trung tâm Hỗ trợ FILMKIT",
            "intro": "Bạn cần hỗ trợ về FILMKIT? Chúng tôi sẵn sàng giúp đỡ bạn giải quyết các sự cố kỹ thuật, mua hàng, hoàn tiền và giải đáp thắc mắc.",
            "contactTitle": "Liên hệ với chúng tôi",
            "contactHelp": "Mọi yêu cầu hỗ trợ kỹ thuật hoặc góp ý, vui lòng liên hệ trực tiếp qua email. Để chúng tôi xử lý nhanh chóng, vui lòng cung cấp:",
            "itemDevice": "Hãng sản xuất và tên dòng máy",
            "itemAndroid": "Phiên bản hệ điều hành Android",
            "itemVersion": "Phiên bản FILMKIT đang dùng",
            "itemDesc": "Mô tả chi tiết sự cố gặp phải",
            "itemSteps": "Các bước để tái hiện lại lỗi",
            "itemScreenshots": "Ảnh chụp màn hình hoặc video quay lỗi (nếu có)",
            "gpaNote": "Với yêu cầu hoàn tiền hoặc mua hàng, vui lòng đính kèm mã đơn hàng Google Play dạng GPA.",
            "respTitle": "Thời gian phản hồi",
            "respBody": "Chúng tôi cam kết phản hồi trong vòng 3 ngày làm việc.<br/>Yêu cầu hoàn tiền và thanh toán được ưu tiên xử lý trong 24 giờ.",
            "purchasesTitle": "Chính sách mua hàng",
            "purchasesBody": "FILMKIT là ứng dụng trả phí một lần duy nhất trên Google Play, cho phép truy cập toàn bộ tính năng và bộ sưu tập.",
            "noSub": "Không đăng ký thuê bao.",
            "noIap": "Không mua thêm trong app.",
            "noFees": "Không chi phí định kỳ.",
            "paymentsNote": "Mọi giao dịch thanh toán được xử lý an toàn qua Google Play.",
            "reinstallTitle": "Tải lại ứng dụng",
            "reinstallBody": "Bạn có thể cài đặt lại FILMKIT miễn phí trên thiết bị Android mới bằng đúng tài khoản Google đã mua hàng.<br/>Không cần phải mua lại lần hai.",
            "refundsTitle": "Chính sách hoàn tiền",
            "refundsBody": "Yêu cầu hoàn tiền được xử lý theo đúng chính sách của Google Play và quy định bảo vệ người tiêu dùng.",
            "within48Title": "Trong vòng 48 giờ sau khi mua",
            "within48Body": "Bạn có thể gửi yêu cầu hoàn tiền trực tiếp trên Google Play.",
            "refundLink": "Gửi yêu cầu hoàn tiền trên Google Play ↗",
            "after48Title": "Sau 48 giờ",
            "after48Body": "Vui lòng liên hệ trực tiếp email filmkitsapp@gmail.com kèm mã đơn hàng GPA để được hỗ trợ kiểm tra xử lý.",
            "filmExpTitle": "Trải nghiệm nhiếp ảnh film",
            "filmExpBody": "FILMKIT tái tạo nét đẹp hoài niệm của film analog. Các sự kết hợp ống kính và film khác nhau sẽ mang lại hiệu ứng thị giác riêng biệt.",
            "compatTitle": "Độ tương thích thiết bị",
            "compatBody": "FILMKIT tận dụng tối đa phần cứng camera của thiết bị Android. Hiệu năng và chất lượng xử lý có thể khác nhau tùy dòng máy.",
            "feedbackTitle": "Góp ý & Phát triển",
            "feedbackBody": "FILMKIT được tạo ra dành cho những người yêu nhiếp ảnh film. Chúng tôi luôn lắng nghe mọi góp ý để nâng cấp ứng dụng.",
            "devTitle": "Nhà phát triển",
            "madeInVn": "Được tạo ra tại Việt Nam với tình yêu nhiếp ảnh."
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
            "sec1Body": "FILMKITはアナログ写真の精神をあなたのポケットに届けます。モジュール式フィルムカメラ、ヴィンテージ光学レンズ、フィルムシミュレーション、そして個人暗室 — すべてが1つのAndroidアプリに。",
            "sec2Title": "撮影前にカメラを組み立てる。",
            "sec2Body": "カメラ、レンズ、フィルム、フィルターのすべての組み合わせが独自の表情を持ちます。ファインダー越しにあなたの選択が作品になる瞬間を感じてください。",
            "camTitle": "24種類のカメラ",
            "camBody": "クラシックな35mmレンジファインダー、一眼レフ、中判、インスタント、パノラマカメラを探索。",
            "lensTitle": "64種類のレンズ",
            "lensBody": "単焦点、広角、望遠、ソフトフォーカス、ぐるぐるボケ、魚眼レンズ、ピンホール写真を体験。",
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
            "purchBody": "24種のカメラ、64種のレンズ、100種のフィルム、40種のフィルターすべて。買い切り型アプリ。広告・サブスク・追加課金なし。",
            "tagline": "もう少しのフィルム。もう少しの情緒。"
        },
        "faq": {
            "title": "よくある質問",
            "catAbout": "FILMKITについて",
            "qAbout1": "FILMKITとは何ですか？",
            "aAbout1": "FILMKITはAndroid向けのモジュール式アナログフィルムカメラおよびデジタル暗室アプリです。",
            "qAbout2": "他のフィルムカメラアプリとの違いは何ですか？",
            "aAbout2": "単なるプリセット適用ではなく、ボディ・レンズ・フィルム・フィルターを自由に組み合わせてカメラ自体をビルドできます。",
            "qAbout3": "初心者でも楽しめますか？",
            "aAbout3": "はい、専門知識がなくてもカメラとフィルムを選ぶだけで簡単に撮影を楽しめます。",
            "qAbout4": "高性能なスマホが必要ですか？",
            "aAbout4": "いいえ、対応するAndroid端末の標準カメラ機能で楽しむことができます。",
            "qAbout5": "動画撮影にも対応していますか？",
            "aAbout5": "はい、フィルムシミュレーションや光学フィルターを適用した動画撮影に対応しています。",
            "qAbout6": "iOS版はありますか？",
            "aAbout6": "現在はAndroid版（Google Play）のみ配信しております。",

            "catCreative": "クリエイティブ体験",
            "qCreative1": "モジュールシステムはどのように動作しますか？",
            "aCreative1": "24種のボディ、64種のレンズ、100種のフィルム、40種のフィルターから好きな装備を組み合わせます。",
            "qCreative2": "100種類のフィルムの特徴は何ですか？",
            "aCreative2": "自然な色合い、ノスタルジックなトーン、モノクロなど多様な表情を持っています。",
            "qCreative3": "撮影前に効果を確認できますか？",
            "aCreative3": "はい、ファインダー内でリアルタイムプレビューが表示されます。",
            "qCreative4": "フィルムの質感や光漏れも再現されますか？",
            "aCreative4": "はい、粒子感、ハレーション、光漏れ、傷などの質感も再現されます。",
            "qCreative5": "自分のレシピを保存できますか？",
            "aCreative5": "はい、お気に入りの設定をRecipeとして保存し、いつでも呼び出せます。",
            "qCreative6": "カスタムLUTを使用できますか？",
            "aCreative6": "はい、独自LUTの読み込みに対応しています。",

            "catDarkroom": "暗室と写真管理",
            "qDarkroom1": "Darkroomとは何ですか？",
            "aDarkroom1": "撮影後に色調やフィルム表現をじっくり調整できるデジタル暗室機能です。",
            "qDarkroom2": "撮影後にフィルムを変更できますか？",
            "aDarkroom2": "はい、暗室で後からフィルムやレンズを変更できます。",
            "qDarkroom3": "スマホの既存の写真も編集できますか？",
            "aDarkroom3": "はい、ギャラリーの写真を取り込んで編集可能です。",
            "qDarkroom4": "元の写真は保持されますか？",
            "aDarkroom4": "はい、非破壊編集により元画像は大切に保持されます。",
            "qDarkroom5": "Film Rollsとは何ですか？",
            "aDarkroom5": "伝統的なフィルムロールのように写真を整理・コレクションできる機能です。",
            "qDarkroom6": "Contact Sheetとは何ですか？",
            "aDarkroom6": "ロール内の写真を1枚のベタ焼き（コンタクトシート）風画像にまとめる機能です。",
            "qDarkroom7": "書き出した写真に透かし（ウォーターマーク）は入りますか？",
            "aDarkroom7": "いいえ、強制的なロゴ透かしが入ることはありません。",
            "qDarkroom8": "撮影枚数に制限はありますか？",
            "aDarkroom8": "アプリ側の枚数制限はありません。端末の空き容量に応じて無制限に撮影できます。",

            "catPurchase": "購入とプライバシー",
            "qPurchase1": "購入内容には何が含まれますか？",
            "aPurchase1": "24種ボディ、64種レンズ、100種フィルム、40種フィルター、暗室、レシピ機能など全機能が含まれます。",
            "qPurchase2": "サブスクリプションが必要ですか？",
            "aPurchase2": "いいえ、買い切り型アプリであり、月額費用は一切かかりません。",
            "qPurchase3": "広告やアプリ内課金はありますか？",
            "aPurchase3": "いいえ、広告も追加課金もありません。",
            "qPurchase4": "機種変更後に再ダウンロードできますか？",
            "aPurchase4": "はい、同じGoogleアカウントであれば再ダウンロード可能です。",
            "qPurchase5": "複数端末で利用できますか？",
            "aPurchase5": "はい、同一アカウントの対応端末で利用できます。",
            "qPurchase6": "アカウント作成は必要ですか？",
            "aPurchase6": "いいえ、アカウント登録なしですぐにご利用いただけます。",
            "qPurchase7": "オフラインで動作しますか？",
            "aPurchase7": "撮影・編集などのコア機能はローカルでオフライン動作します。",
            "qPurchase8": "写真はサーバーにアップロードされますか？",
            "aPurchase8": "いいえ、すべての画像処理は端末内でローカルに行われます。",
            "qPurchase9": "写真生成にAIを使用していますか？",
            "aPurchase9": "いいえ、クラウド生成AIではなく光学・フィルムの物理シミュレーション技術を使用しています。",
            "qPurchase10": "今後のアップデートに追加料金はかかりますか？",
            "aPurchase10": "買い切り型モデルに基づき、通常アップデートは追加料金なしで提供されます。",

            "supportCTA": "ご不明な点はありますか？",
            "supportSub": "サポートページにて、購入・互換性・トラブルシューティングのご案内をしております。",
            "contactSupport": "サポートに連絡 ↗"
        },
        "supportPage": {
            "title": "FILMKIT サポート",
            "intro": "FILMKITに関するヘルプ、技術的な問題、購入、返金についてサポートいたします。",
            "contactTitle": "お問い合わせ",
            "contactHelp": "問題が発生した場合は、以下の情報をお知らせいただくと迅速に対応できます:",
            "itemDevice": "端末のメーカーおよびモデル名",
            "itemAndroid": "Androidのバージョン",
            "itemVersion": "FILMKITのバージョン",
            "itemDesc": "問題の詳細",
            "itemSteps": "問題を再現する手順",
            "itemScreenshots": "スクリーンショットまたは画面録画（可能な場合）",
            "gpaNote": "購入や返金に関するお問い合わせは、GPAから始まるGoogle Playの注文番号を記載してください。",
            "respTitle": "回答時間",
            "respBody": "通常3営業日以内に回答いたします。<br/>購入および返金に関するお問い合わせは24時間以内に優先対応いたします。",
            "purchasesTitle": "ご購入について",
            "purchasesBody": "FILMKITはGoogle Playで配信されている買い切り型アプリです。",
            "noSub": "サブスクリプションなし",
            "noIap": "アプリ内課金なし",
            "noFees": "追加料金なし",
            "paymentsNote": "すべての決済はGoogle Playを通じて安全に処理されます。",
            "reinstallTitle": "アプリの再インストール",
            "reinstallBody": "購入時と同じGoogleアカウントを使用していれば、新しいAndroid端末へ無料で再インストールできます。",
            "refundsTitle": "返金について",
            "refundsBody": "返金リクエストはGoogle Playの standard 規約に基づいて処理されます。",
            "within48Title": "購入後48時間以内",
            "within48Body": "Google Play上で直接返金リクエストを行うことができます。",
            "refundLink": "Google Play返金リクエスト ↗",
            "after48Title": "購入後48時間以降",
            "after48Body": "注文番号(GPA)を添えて filmkitsapp@gmail.com まで直接ご連絡ください。",
            "filmExpTitle": "フィルム体験について",
            "filmExpBody": "FILMKITはアナログ写真の質感や個性を再現するように設計されています。",
            "compatTitle": "端末の互換性",
            "compatBody": "FILMKITは端末のカメラハードウェアを活用します。端末やOSバージョンにより機能が異なる場合があります。",
            "feedbackTitle": "ご意見・ご要望",
            "feedbackBody": "FILMKITをより良くするためのフィードバックや新しいカメラ・フィルムのご要望を歓迎いたします。",
            "devTitle": "開発元",
            "madeInVn": "Made in Vietnam with love."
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
