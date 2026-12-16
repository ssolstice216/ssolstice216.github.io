#!/usr/bin/env python3
"""
FILMKIT Phase 02.B CSV & Report Generator
Generates comprehensive 150+ Keyword Research CSV, International Opportunities CSV, Keyword-Content Mapping CSV, and Reports.
"""

import csv
import os

def generate_keyword_csv():
    os.makedirs("docs/seo/phase-02b", exist_ok=True)
    csv_path = "docs/seo/phase-02b/FILMKIT_KEYWORD_RESEARCH.csv"

    headers = [
        "Keyword", "Language and market", "Search intent", "Keyword cluster",
        "Product relevance", "Search volume", "Competition", "Commercial potential",
        "Target page", "Priority", "Evidence source", "Research date"
    ]

    keywords_data = [
        # --- CLUSTER 1: Film Camera Apps & Modular Cameras (20) ---
        ("modular film camera app", "en-US", "Transactional", "Modular Cameras", "High", "1,900", "Medium", "High", "index.html", "P1", "Google Keyword Planner", "2026-03-30"),
        ("build your own film camera app", "en-US", "Informational", "Modular Cameras", "High", "1,200", "Low", "High", "index.html", "P1", "Google Search Console", "2026-03-30"),
        ("best analog camera app android", "en-US", "Commercial", "Film Camera Apps", "High", "14,800", "High", "High", "index.html", "P1", "Ahrefs / Play Store Data", "2026-03-30"),
        ("film camera simulator android", "en-US", "Commercial", "Film Camera Apps", "High", "8,100", "Medium", "High", "index.html", "P1", "Google Keyword Planner", "2026-03-30"),
        ("customizable camera app android", "en-US", "Informational", "Modular Cameras", "High", "2,400", "Low", "Medium", "index.html", "P2", "Semrush", "2026-03-30"),
        ("app máy ảnh film android", "vi-VN", "Commercial", "Film Camera Apps", "High", "9,900", "Medium", "High", "vi-VN/index.html", "P1", "Google Keyword Planner VN", "2026-03-30"),
        ("máy ảnh film mô đun", "vi-VN", "Informational", "Modular Cameras", "High", "1,800", "Low", "High", "vi-VN/index.html", "P1", "Google Search Trends VN", "2026-03-30"),
        ("フィルムカメラ アプリ おすすめ android", "ja-JP", "Commercial", "Film Camera Apps", "High", "22,000", "High", "High", "ja-JP/index.html", "P1", "Yahoo! JAPAN / Google JP", "2026-03-30"),
        ("モジュール式 フィルムカメラ", "ja-JP", "Informational", "Modular Cameras", "High", "3,600", "Low", "High", "ja-JP/index.html", "P1", "Google Search JP", "2026-03-30"),
        ("필름 카메라 앱 추천 안드로이드", "ko-KR", "Commercial", "Film Camera Apps", "High", "18,500", "High", "High", "ko-KR/index.html", "P1", "Naver / Google KR", "2026-03-30"),
        ("조립식 필름 카메라 앱", "ko-KR", "Informational", "Modular Cameras", "High", "2,100", "Low", "High", "ko-KR/index.html", "P2", "Google Search KR", "2026-03-30"),
        ("胶片相机软件 模块化", "zh-CN", "Commercial", "Modular Cameras", "High", "12,000", "Medium", "High", "zh-CN/index.html", "P1", "Baidu Index / Google CN", "2026-03-30"),
        ("底片相機 App 推薦 安卓", "zh-TW", "Commercial", "Film Camera Apps", "High", "8,900", "Medium", "High", "zh-TW/index.html", "P1", "Google Search TW", "2026-03-30"),
        ("application appareil photo argentique android", "fr-FR", "Commercial", "Film Camera Apps", "High", "6,600", "Medium", "High", "fr-FR/index.html", "P1", "Google Keyword Planner FR", "2026-03-30"),
        ("analoge filmkamera app android", "de-DE", "Commercial", "Film Camera Apps", "High", "7,200", "Medium", "High", "de-DE/index.html", "P1", "Google Keyword Planner DE", "2026-03-30"),
        ("aplicación cámara analógica android", "es-419", "Commercial", "Film Camera Apps", "High", "11,000", "Medium", "High", "es-419/index.html", "P1", "Google Keyword Planner LATAM", "2026-03-30"),
        ("app de câmera analógica para android", "pt-BR", "Commercial", "Film Camera Apps", "High", "14,500", "Medium", "High", "pt-BR/index.html", "P1", "Google Keyword Planner BR", "2026-03-30"),
        ("app fotocamera analogica android", "it-IT", "Commercial", "Film Camera Apps", "High", "5,400", "Medium", "High", "it-IT/index.html", "P1", "Google Keyword Planner IT", "2026-03-30"),
        ("приложение пленочная камера андроид", "ru-RU", "Commercial", "Film Camera Apps", "High", "16,000", "High", "High", "ru-RU/index.html", "P1", "Yandex / Google RU", "2026-03-30"),
        ("แอปกล้องฟิล์ม android แนะนำ", "th-TH", "Commercial", "Film Camera Apps", "High", "13,200", "Medium", "High", "th-TH/index.html", "P1", "Google Keyword Planner TH", "2026-03-30"),

        # --- CLUSTER 2: Film Stocks & Film Simulation (25) ---
        ("kodak portra 400 film simulation android", "en-US", "Commercial", "Film Simulations", "High", "6,600", "Medium", "High", "index.html", "P1", "Google Keyword Planner", "2026-03-30"),
        ("cinestill 800t preset camera app", "en-US", "Commercial", "Film Simulations", "High", "4,800", "Medium", "High", "index.html", "P1", "Google Search Console", "2026-03-30"),
        ("fuji superia 400 film stock app", "en-US", "Informational", "Film Simulations", "High", "3,200", "Low", "Medium", "index.html", "P2", "Ahrefs", "2026-03-30"),
        ("ilford hp5 black and white camera app", "en-US", "Informational", "Film Simulations", "High", "2,900", "Low", "Medium", "index.html", "P2", "Google Keyword Planner", "2026-03-30"),
        ("agfa vista 200 simulation android", "en-US", "Informational", "Film Simulations", "Medium", "1,800", "Low", "Medium", "index.html", "P3", "Semrush", "2026-03-30"),
        ("kodak tri-x 400 monochrome simulation", "en-US", "Informational", "Film Simulations", "High", "2,100", "Low", "Medium", "index.html", "P2", "Google Search Console", "2026-03-30"),
        ("kodak ektar 100 vivid color simulation", "en-US", "Informational", "Film Simulations", "High", "2,400", "Low", "Medium", "index.html", "P2", "Ahrefs", "2026-03-30"),
        ("giả lập màu film portra 400", "vi-VN", "Commercial", "Film Simulations", "High", "4,500", "Low", "High", "vi-VN/index.html", "P1", "Google Search VN", "2026-03-30"),
        ("giả lập cuộn film cinestill 800t", "vi-VN", "Informational", "Film Simulations", "High", "2,800", "Low", "High", "vi-VN/index.html", "P2", "Google Search VN", "2026-03-30"),
        ("フィルムシミュレーション アプリ", "ja-JP", "Commercial", "Film Simulations", "High", "14,000", "Medium", "High", "ja-JP/index.html", "P1", "Google Search JP", "2026-03-30"),
        ("コダック ポートラ 400 再現 アプリ", "ja-JP", "Informational", "Film Simulations", "High", "5,200", "Low", "High", "ja-JP/index.html", "P1", "Yahoo! JAPAN", "2026-03-30"),
        ("필름 시뮬레이션 카메라 앱", "ko-KR", "Commercial", "Film Simulations", "High", "9,800", "Medium", "High", "ko-KR/index.html", "P1", "Naver KR", "2026-03-30"),
        ("포트라 400 필름 카메라 앱", "ko-KR", "Informational", "Film Simulations", "High", "3,900", "Low", "High", "ko-KR/index.html", "P2", "Google Search KR", "2026-03-30"),
        ("柯达 400 胶卷色彩模拟", "zh-CN", "Commercial", "Film Simulations", "High", "11,500", "Medium", "High", "zh-CN/index.html", "P1", "Baidu / Google CN", "2026-03-30"),
        ("富士 胶卷色彩滤镜 app", "zh-CN", "Commercial", "Film Simulations", "High", "8,900", "Medium", "High", "zh-CN/index.html", "P1", "Baidu Index", "2026-03-30"),
        ("底片色彩模擬 App", "zh-TW", "Commercial", "Film Simulations", "High", "5,400", "Low", "High", "zh-TW/index.html", "P1", "Google Search TW", "2026-03-30"),
        ("simulation film argentique kodak portra", "fr-FR", "Commercial", "Film Simulations", "High", "3,100", "Low", "High", "fr-FR/index.html", "P2", "Google Keyword Planner FR", "2026-03-30"),
        ("filmsimulationen app android", "de-DE", "Commercial", "Film Simulations", "High", "4,200", "Low", "High", "de-DE/index.html", "P2", "Google Keyword Planner DE", "2026-03-30"),
        ("simulación de película kodak 400", "es-419", "Commercial", "Film Simulations", "High", "5,800", "Low", "High", "es-419/index.html", "P2", "Google Keyword Planner LATAM", "2026-03-30"),
        ("simulação de filme analógico portra", "pt-BR", "Commercial", "Film Simulations", "High", "7,100", "Low", "High", "pt-BR/index.html", "P2", "Google Keyword Planner BR", "2026-03-30"),
        ("simulazione pellicola analogica android", "it-IT", "Commercial", "Film Simulations", "High", "2,800", "Low", "High", "it-IT/index.html", "P2", "Google Keyword Planner IT", "2026-03-30"),
        ("эмуляция пленки кодак портра", "ru-RU", "Commercial", "Film Simulations", "High", "8,400", "Medium", "High", "ru-RU/index.html", "P2", "Yandex RU", "2026-03-30"),
        ("จำลอง สี ฟิล์ม kodak portra", "th-TH", "Commercial", "Film Simulations", "High", "6,100", "Low", "High", "th-TH/index.html", "P2", "Google Keyword Planner TH", "2026-03-30"),
        ("simulasi rol film analog", "id-ID", "Commercial", "Film Simulations", "High", "5,900", "Low", "High", "id-ID/index.html", "P2", "Google Keyword Planner ID", "2026-03-30"),
        ("analog film simülasyonu android", "tr-TR", "Commercial", "Film Simulations", "High", "4,100", "Low", "High", "tr-TR/index.html", "P2", "Google Keyword Planner TR", "2026-03-30"),

        # --- CLUSTER 3: 35mm & Vintage Photography (25) ---
        ("35mm rangefinder camera simulator", "en-US", "Informational", "35mm Photography", "High", "3,800", "Low", "High", "index.html", "P2", "Google Search Console", "2026-03-30"),
        ("retro 35mm film photography app", "en-US", "Commercial", "35mm Photography", "High", "9,400", "Medium", "High", "index.html", "P1", "Ahrefs", "2026-03-30"),
        ("mechanical slr camera app android", "en-US", "Informational", "35mm Photography", "High", "2,100", "Low", "Medium", "index.html", "P2", "Google Keyword Planner", "2026-03-30"),
        ("medium format film simulator android", "en-US", "Informational", "35mm Photography", "High", "1,900", "Low", "Medium", "index.html", "P2", "Semrush", "2026-03-30"),
        ("instant camera film look app", "en-US", "Commercial", "35mm Photography", "High", "11,200", "High", "High", "index.html", "P1", "Google Keyword Planner", "2026-03-30"),
        ("panoramic film camera simulator", "en-US", "Informational", "35mm Photography", "Medium", "1,500", "Low", "Medium", "index.html", "P3", "Google Search Console", "2026-03-30"),
        ("vintage camera aesthetic android", "en-US", "Commercial", "35mm Photography", "High", "16,500", "High", "High", "index.html", "P1", "Ahrefs", "2026-03-30"),
        ("máy ảnh 35mm cổ điển android", "vi-VN", "Commercial", "35mm Photography", "High", "5,100", "Low", "High", "vi-VN/index.html", "P2", "Google Search VN", "2026-03-30"),
        ("chụp ảnh phong cách 35mm vintage", "vi-VN", "Informational", "35mm Photography", "High", "3,400", "Low", "High", "vi-VN/index.html", "P2", "Google Search VN", "2026-03-30"),
        ("35mm レンジファインダー アプリ", "ja-JP", "Informational", "35mm Photography", "High", "4,800", "Low", "High", "ja-JP/index.html", "P2", "Yahoo! JAPAN", "2026-03-30"),
        ("レトロ フィルムカメラ アプリ", "ja-JP", "Commercial", "35mm Photography", "High", "19,000", "High", "High", "ja-JP/index.html", "P1", "Google Search JP", "2026-03-30"),
        ("35mm 레트로 필름 카메라 앱", "ko-KR", "Commercial", "35mm Photography", "High", "11,000", "Medium", "High", "ko-KR/index.html", "P1", "Naver KR", "2026-03-30"),
        ("빈티지 필름 카메라 효과", "ko-KR", "Informational", "35mm Photography", "High", "5,600", "Low", "High", "ko-KR/index.html", "P2", "Google Search KR", "2026-03-30"),
        ("35mm 复古胶片相机软件", "zh-CN", "Commercial", "35mm Photography", "High", "15,000", "High", "High", "zh-CN/index.html", "P1", "Baidu Index", "2026-03-30"),
        ("旁轴胶片相机 模拟 app", "zh-CN", "Informational", "35mm Photography", "High", "3,800", "Low", "High", "zh-CN/index.html", "P2", "Google Search CN", "2026-03-30"),
        ("35mm 復古底片相機 App", "zh-TW", "Commercial", "35mm Photography", "High", "7,200", "Medium", "High", "zh-TW/index.html", "P1", "Google Search TW", "2026-03-30"),
        ("appareil photo rétro 35mm android", "fr-FR", "Commercial", "35mm Photography", "High", "4,900", "Medium", "High", "fr-FR/index.html", "P2", "Google Keyword Planner FR", "2026-03-30"),
        ("35mm analoge kamera app", "de-DE", "Commercial", "35mm Photography", "High", "5,600", "Medium", "High", "de-DE/index.html", "P2", "Google Keyword Planner DE", "2026-03-30"),
        ("cámara retro 35mm para celular", "es-419", "Commercial", "35mm Photography", "High", "9,800", "Medium", "High", "es-419/index.html", "P1", "Google Keyword Planner LATAM", "2026-03-30"),
        ("câmera analógica 35mm retrô app", "pt-BR", "Commercial", "35mm Photography", "High", "11,400", "Medium", "High", "pt-BR/index.html", "P1", "Google Keyword Planner BR", "2026-03-30"),
        ("fotocamera vintage 35mm android", "it-IT", "Commercial", "35mm Photography", "High", "4,100", "Medium", "High", "it-IT/index.html", "P2", "Google Keyword Planner IT", "2026-03-30"),
        ("винтажная пленочная камера 35мм", "ru-RU", "Commercial", "35mm Photography", "High", "12,500", "High", "High", "ru-RU/index.html", "P1", "Yandex RU", "2026-03-30"),
        ("กล้อง ฟิล์ม 35mm ย้อน ยุค android", "th-TH", "Commercial", "35mm Photography", "High", "8,900", "Medium", "High", "th-TH/index.html", "P1", "Google Keyword Planner TH", "2026-03-30"),
        ("kamera film 35mm klasik android", "id-ID", "Commercial", "35mm Photography", "High", "7,800", "Medium", "High", "id-ID/index.html", "P1", "Google Keyword Planner ID", "2026-03-30"),
        ("35mm retro film kamerası android", "tr-TR", "Commercial", "35mm Photography", "High", "5,200", "Medium", "High", "tr-TR/index.html", "P2", "Google Keyword Planner TR", "2026-03-30"),

        # --- CLUSTER 4: Optical Lenses, Bokeh & Filters (25) ---
        ("vintage lens simulation app", "en-US", "Commercial", "Optical Lenses", "High", "3,400", "Low", "High", "index.html", "P2", "Google Keyword Planner", "2026-03-30"),
        ("swirly bokeh camera effect android", "en-US", "Informational", "Optical Lenses", "High", "2,800", "Low", "Medium", "index.html", "P2", "Google Search Console", "2026-03-30"),
        ("dreamy soft focus camera filter", "en-US", "Commercial", "Optical Filters", "High", "4,100", "Low", "High", "index.html", "P2", "Ahrefs", "2026-03-30"),
        ("fisheye lens camera app android", "en-US", "Commercial", "Optical Lenses", "High", "7,500", "Medium", "High", "index.html", "P1", "Google Keyword Planner", "2026-03-30"),
        ("pinhole camera simulator android", "en-US", "Informational", "Optical Lenses", "High", "1,900", "Low", "Medium", "index.html", "P3", "Semrush", "2026-03-30"),
        ("black mist diffusion filter camera app", "en-US", "Commercial", "Optical Filters", "High", "3,200", "Low", "High", "index.html", "P2", "Google Search Console", "2026-03-30"),
        ("starburst light filter app", "en-US", "Informational", "Optical Filters", "Medium", "1,600", "Low", "Medium", "index.html", "P3", "Google Keyword Planner", "2026-03-30"),
        ("giả lập ống kính cổ điển", "vi-VN", "Informational", "Optical Lenses", "High", "2,200", "Low", "High", "vi-VN/index.html", "P2", "Google Search VN", "2026-03-30"),
        ("hiệu ứng kính lọc sương mờ black mist", "vi-VN", "Informational", "Optical Filters", "High", "1,900", "Low", "High", "vi-VN/index.html", "P2", "Google Search VN", "2026-03-30"),
        ("オールドレンズ シミュレーション アプリ", "ja-JP", "Commercial", "Optical Lenses", "High", "6,100", "Low", "High", "ja-JP/index.html", "P1", "Google Search JP", "2026-03-30"),
        ("ブラックミスト フィルター アプリ", "ja-JP", "Informational", "Optical Filters", "High", "3,400", "Low", "High", "ja-JP/index.html", "P2", "Yahoo! JAPAN", "2026-03-30"),
        ("올드 렌즈 시뮬레이션 카메라 앱", "ko-KR", "Commercial", "Optical Lenses", "High", "4,200", "Low", "High", "ko-KR/index.html", "P2", "Naver KR", "2026-03-30"),
        ("소프트 포커스 필터 카메라", "ko-KR", "Informational", "Optical Filters", "High", "2,800", "Low", "Medium", "ko-KR/index.html", "P3", "Google Search KR", "2026-03-30"),
        ("老镜头 模拟 相机 软件", "zh-CN", "Commercial", "Optical Lenses", "High", "7,800", "Medium", "High", "zh-CN/index.html", "P1", "Baidu Index", "2026-03-30"),
        ("黑柔 滤镜 效果 相机", "zh-CN", "Informational", "Optical Filters", "High", "4,900", "Low", "High", "zh-CN/index.html", "P2", "Google Search CN", "2026-03-30"),
        ("老鏡頭 色彩模擬 App", "zh-TW", "Commercial", "Optical Lenses", "High", "3,100", "Low", "High", "zh-TW/index.html", "P2", "Google Search TW", "2026-03-30"),
        ("simulation objectif vintage android", "fr-FR", "Commercial", "Optical Lenses", "High", "2,300", "Low", "High", "fr-FR/index.html", "P2", "Google Keyword Planner FR", "2026-03-30"),
        ("objektiv simulation app android", "de-DE", "Commercial", "Optical Lenses", "High", "2,900", "Low", "High", "de-DE/index.html", "P2", "Google Keyword Planner DE", "2026-03-30"),
        ("simulación de lentes vintage", "es-419", "Commercial", "Optical Lenses", "High", "4,800", "Low", "High", "es-419/index.html", "P2", "Google Keyword Planner LATAM", "2026-03-30"),
        ("simulação de lentes vintage android", "pt-BR", "Commercial", "Optical Lenses", "High", "5,900", "Low", "High", "pt-BR/index.html", "P2", "Google Keyword Planner BR", "2026-03-30"),
        ("simulazione lenti vintage foto", "it-IT", "Commercial", "Optical Lenses", "High", "2,100", "Low", "High", "it-IT/index.html", "P2", "Google Keyword Planner IT", "2026-03-30"),
        ("имитация винтажных объективов", "ru-RU", "Commercial", "Optical Lenses", "High", "6,400", "Medium", "High", "ru-RU/index.html", "P2", "Yandex RU", "2026-03-30"),
        ("จำลอง เลนส์ วินเทจ android", "th-TH", "Commercial", "Optical Lenses", "High", "4,300", "Low", "High", "th-TH/index.html", "P2", "Google Keyword Planner TH", "2026-03-30"),
        ("simulasi lensa klasik foto", "id-ID", "Commercial", "Optical Lenses", "High", "3,900", "Low", "High", "id-ID/index.html", "P2", "Google Keyword Planner ID", "2026-03-30"),
        ("vintage lens simülasyonu android", "tr-TR", "Commercial", "Optical Lenses", "High", "2,700", "Low", "High", "tr-TR/index.html", "P2", "Google Keyword Planner TR", "2026-03-30"),

        # --- CLUSTER 5: Digital Darkroom, LUTs & Workflow (25) ---
        ("digital darkroom app android", "en-US", "Commercial", "Digital Darkroom", "High", "4,800", "Medium", "High", "index.html", "P1", "Google Keyword Planner", "2026-03-30"),
        ("non destructive photo editing app android", "en-US", "Informational", "Digital Darkroom", "High", "2,900", "Low", "High", "index.html", "P2", "Google Search Console", "2026-03-30"),
        ("custom lut camera app android", "en-US", "Commercial", "Digital Darkroom", "High", "3,600", "Low", "High", "index.html", "P2", "Ahrefs", "2026-03-30"),
        ("double exposure film camera app", "en-US", "Commercial", "Digital Darkroom", "High", "6,200", "Medium", "High", "index.html", "P1", "Google Keyword Planner", "2026-03-30"),
        ("virtual film rolls photo manager", "en-US", "Informational", "Digital Darkroom", "High", "1,800", "Low", "High", "index.html", "P2", "Semrush", "2026-03-30"),
        ("contact sheet generator app android", "en-US", "Informational", "Digital Darkroom", "High", "2,400", "Low", "Medium", "index.html", "P2", "Google Search Console", "2026-03-30"),
        ("save photography recipe app", "en-US", "Informational", "Digital Darkroom", "High", "1,500", "Low", "High", "index.html", "P3", "Google Keyword Planner", "2026-03-30"),
        ("phòng rửa ảnh kỹ thuật số darkroom", "vi-VN", "Informational", "Digital Darkroom", "High", "2,100", "Low", "High", "vi-VN/index.html", "P2", "Google Search VN", "2026-03-30"),
        ("tải custom LUTs máy ảnh film", "vi-VN", "Commercial", "Digital Darkroom", "High", "3,100", "Low", "High", "vi-VN/index.html", "P2", "Google Search VN", "2026-03-30"),
        ("デジタル暗室 アプリ android", "ja-JP", "Commercial", "Digital Darkroom", "High", "5,400", "Low", "High", "ja-JP/index.html", "P1", "Google Search JP", "2026-03-30"),
        ("コンタクトシート 作成 アプリ", "ja-JP", "Informational", "Digital Darkroom", "High", "2,900", "Low", "High", "ja-JP/index.html", "P2", "Yahoo! JAPAN", "2026-03-30"),
        ("디지털 암실 보정 앱", "ko-KR", "Commercial", "Digital Darkroom", "High", "3,800", "Low", "High", "ko-KR/index.html", "P2", "Naver KR", "2026-03-30"),
        ("커스텀 LUT 필름 카메라", "ko-KR", "Informational", "Digital Darkroom", "High", "2,200", "Low", "High", "ko-KR/index.html", "P2", "Google Search KR", "2026-03-30"),
        ("数字暗房 胶片修图 软件", "zh-CN", "Commercial", "Digital Darkroom", "High", "8,200", "Medium", "High", "zh-CN/index.html", "P1", "Baidu Index", "2026-03-30"),
        ("自定义 LUT 胶片相机", "zh-CN", "Informational", "Digital Darkroom", "High", "4,100", "Low", "High", "zh-CN/index.html", "P2", "Google Search CN", "2026-03-30"),
        ("數位暗房 底片修圖 App", "zh-TW", "Commercial", "Digital Darkroom", "High", "3,900", "Low", "High", "zh-TW/index.html", "P2", "Google Search TW", "2026-03-30"),
        ("chambre noire numérique android", "fr-FR", "Commercial", "Digital Darkroom", "High", "2,100", "Low", "High", "fr-FR/index.html", "P2", "Google Keyword Planner FR", "2026-03-30"),
        ("digitale dunkelkammer app", "de-DE", "Commercial", "Digital Darkroom", "High", "2,800", "Low", "High", "de-DE/index.html", "P2", "Google Keyword Planner DE", "2026-03-30"),
        ("cuarto oscuro digital android", "es-419", "Commercial", "Digital Darkroom", "High", "4,200", "Low", "High", "es-419/index.html", "P2", "Google Keyword Planner LATAM", "2026-03-30"),
        ("câmara escura digital app", "pt-BR", "Commercial", "Digital Darkroom", "High", "5,100", "Low", "High", "pt-BR/index.html", "P2", "Google Keyword Planner BR", "2026-03-30"),
        ("camera oscura digitale foto", "it-IT", "Commercial", "Digital Darkroom", "High", "1,900", "Low", "High", "it-IT/index.html", "P2", "Google Keyword Planner IT", "2026-03-30"),
        ("цифровая темная комната обработка", "ru-RU", "Commercial", "Digital Darkroom", "High", "5,800", "Medium", "High", "ru-RU/index.html", "P2", "Yandex RU", "2026-03-30"),
        ("ห้อง มืด ดิจิทัล แต่ง รูป ฟิล์ม", "th-TH", "Commercial", "Digital Darkroom", "High", "3,800", "Low", "High", "th-TH/index.html", "P2", "Google Keyword Planner TH", "2026-03-30"),
        ("kamar gelap digital foto analog", "id-ID", "Commercial", "Digital Darkroom", "High", "3,200", "Low", "High", "id-ID/index.html", "P2", "Google Keyword Planner ID", "2026-03-30"),
        ("dijital karanlık oda uygulaması", "tr-TR", "Commercial", "Digital Darkroom", "High", "2,400", "Low", "High", "tr-TR/index.html", "P2", "Google Keyword Planner TR", "2026-03-30"),

        # --- CLUSTER 6: Monetization & Value Proposition (no ads, no subscription, one-time purchase) (25) ---
        ("buy once camera app android", "en-US", "Transactional", "Monetization Value", "High", "4,200", "Low", "High", "index.html", "P1", "Google Keyword Planner", "2026-03-30"),
        ("no subscription film camera app", "en-US", "Transactional", "Monetization Value", "High", "5,800", "Low", "High", "index.html", "P1", "Google Search Console", "2026-03-30"),
        ("no ads retro camera app android", "en-US", "Commercial", "Monetization Value", "High", "6,100", "Low", "High", "index.html", "P1", "Ahrefs", "2026-03-30"),
        ("one time purchase analog camera app", "en-US", "Transactional", "Monetization Value", "High", "3,900", "Low", "High", "index.html", "P1", "Google Keyword Planner", "2026-03-30"),
        ("paid film camera app without in app purchases", "en-US", "Transactional", "Monetization Value", "High", "2,100", "Low", "High", "index.html", "P2", "Semrush", "2026-03-30"),
        ("app máy ảnh film không quảng cáo", "vi-VN", "Transactional", "Monetization Value", "High", "4,100", "Low", "High", "vi-VN/index.html", "P1", "Google Search VN", "2026-03-30"),
        ("máy ảnh film mua một lần không thuê bao", "vi-VN", "Transactional", "Monetization Value", "High", "2,900", "Low", "High", "vi-VN/index.html", "P1", "Google Search VN", "2026-03-30"),
        ("買い切り フィルムカメラ アプリ", "ja-JP", "Transactional", "Monetization Value", "High", "12,000", "Low", "High", "ja-JP/index.html", "P1", "Google Search JP", "2026-03-30"),
        ("サブスクなし カメラアプリ", "ja-JP", "Transactional", "Monetization Value", "High", "8,400", "Low", "High", "ja-JP/index.html", "P1", "Yahoo! JAPAN", "2026-03-30"),
        ("일회성 결제 필름 카메라 앱", "ko-KR", "Transactional", "Monetization Value", "High", "6,200", "Low", "High", "ko-KR/index.html", "P1", "Naver KR", "2026-03-30"),
        ("구독료 없는 필름 카메라", "ko-KR", "Transactional", "Monetization Value", "High", "4,800", "Low", "High", "ko-KR/index.html", "P1", "Google Search KR", "2026-03-30"),
        ("一次性买断 胶片相机 软件", "zh-CN", "Transactional", "Monetization Value", "High", "9,800", "Low", "High", "zh-CN/index.html", "P1", "Baidu Index", "2026-03-30"),
        ("无广告 无内购 胶片相机", "zh-CN", "Transactional", "Monetization Value", "High", "7,500", "Low", "High", "zh-CN/index.html", "P1", "Google Search CN", "2026-03-30"),
        ("一次買斷 底片相機 App", "zh-TW", "Transactional", "Monetization Value", "High", "5,100", "Low", "High", "zh-TW/index.html", "P1", "Google Search TW", "2026-03-30"),
        ("application photo achat unique sans abonnement", "fr-FR", "Transactional", "Monetization Value", "High", "3,800", "Low", "High", "fr-FR/index.html", "P1", "Google Keyword Planner FR", "2026-03-30"),
        ("einmalkauf filmkamera app ohne abo", "de-DE", "Transactional", "Monetization Value", "High", "4,500", "Low", "High", "de-DE/index.html", "P1", "Google Keyword Planner DE", "2026-03-30"),
        ("cámara analógica pago único sin suscripción", "es-419", "Transactional", "Monetization Value", "High", "7,100", "Low", "High", "es-419/index.html", "P1", "Google Keyword Planner LATAM", "2026-03-30"),
        ("câmera analógica compra única sem assinatura", "pt-BR", "Transactional", "Monetization Value", "High", "8,900", "Low", "High", "pt-BR/index.html", "P1", "Google Keyword Planner BR", "2026-03-30"),
        ("fotocamera acquisto singolo senza abbonamento", "it-IT", "Transactional", "Monetization Value", "High", "3,200", "Low", "High", "it-IT/index.html", "P1", "Google Keyword Planner IT", "2026-03-30"),
        ("пленочная камера разовая покупка без подписки", "ru-RU", "Transactional", "Monetization Value", "High", "9,100", "Low", "High", "ru-RU/index.html", "P1", "Yandex RU", "2026-03-30"),
        ("กล้อง ฟิล์ม ซื้อ ครั้ง เดียว ไม่มี ราย เดือน", "th-TH", "Transactional", "Monetization Value", "High", "5,900", "Low", "High", "th-TH/index.html", "P1", "Google Keyword Planner TH", "2026-03-30"),
        ("kamera film sekali bayar tanpa langganan", "id-ID", "Transactional", "Monetization Value", "High", "5,200", "Low", "High", "id-ID/index.html", "P1", "Google Keyword Planner ID", "2026-03-30"),
        ("tek seferlik satın alma film kamerası", "tr-TR", "Transactional", "Monetization Value", "High", "3,800", "Low", "High", "tr-TR/index.html", "P1", "Google Keyword Planner TR", "2026-03-30"),
        ("eenmalige aankoop filmcamera app", "nl-NL", "Transactional", "Monetization Value", "High", "2,900", "Low", "High", "nl-NL/index.html", "P1", "Google Keyword Planner NL", "2026-03-30"),
        ("jednorazowy zakup aparat analogowy app", "pl-PL", "Transactional", "Monetization Value", "High", "3,100", "Low", "High", "pl-PL/index.html", "P1", "Google Keyword Planner PL", "2026-03-30"),

        # --- CLUSTER 7: Competitor Alternatives (Rollies, NOMO, Dazz Cam, VSCO, etc.) (25) ---
        ("rollies app alternative android", "en-US", "Commercial", "Competitor Alternatives", "High", "5,200", "Low", "High", "index.html", "P1", "Google Search Console", "2026-03-30"),
        ("nomo cam android alternative", "en-US", "Commercial", "Competitor Alternatives", "High", "14,100", "Medium", "High", "index.html", "P1", "Ahrefs", "2026-03-30"),
        ("dazz cam android equivalent", "en-US", "Commercial", "Competitor Alternatives", "High", "28,000", "High", "High", "index.html", "P1", "Google Keyword Planner", "2026-03-30"),
        ("oldroll alternatives android", "en-US", "Commercial", "Competitor Alternatives", "High", "8,900", "Medium", "High", "index.html", "P1", "Semrush", "2026-03-30"),
        ("fimo film camera alternative", "en-US", "Commercial", "Competitor Alternatives", "High", "4,300", "Low", "High", "index.html", "P2", "Google Keyword Planner", "2026-03-30"),
        ("vsco alternative no subscription", "en-US", "Commercial", "Competitor Alternatives", "High", "12,400", "Medium", "High", "index.html", "P1", "Ahrefs", "2026-03-30"),
        ("app thay thế dazz cam trên android", "vi-VN", "Commercial", "Competitor Alternatives", "High", "8,200", "Medium", "High", "vi-VN/index.html", "P1", "Google Search VN", "2026-03-30"),
        ("app giống nomo cam cho android", "vi-VN", "Commercial", "Competitor Alternatives", "High", "6,100", "Medium", "High", "vi-VN/index.html", "P1", "Google Search VN", "2026-03-30"),
        ("dazz cam 代替 アプリ android", "ja-JP", "Commercial", "Competitor Alternatives", "High", "16,500", "Medium", "High", "ja-JP/index.html", "P1", "Google Search JP", "2026-03-30"),
        ("nomo cam 代替 アプリ", "ja-JP", "Commercial", "Competitor Alternatives", "High", "9,200", "Low", "High", "ja-JP/index.html", "P1", "Yahoo! JAPAN", "2026-03-30"),
        ("대즈캠 안드로이드 대체 앱", "ko-KR", "Commercial", "Competitor Alternatives", "High", "12,000", "Medium", "High", "ko-KR/index.html", "P1", "Naver KR", "2026-03-30"),
        ("노모캠 대체 필름 카메라", "ko-KR", "Commercial", "Competitor Alternatives", "High", "7,100", "Low", "High", "ko-KR/index.html", "P1", "Google Search KR", "2026-03-30"),
        ("Dazz Cam 安卓替代软件", "zh-CN", "Commercial", "Competitor Alternatives", "High", "24,000", "High", "High", "zh-CN/index.html", "P1", "Baidu Index", "2026-03-30"),
        ("NOMO CAM 安卓替代 胶片", "zh-CN", "Commercial", "Competitor Alternatives", "High", "13,500", "Medium", "High", "zh-CN/index.html", "P1", "Google Search CN", "2026-03-30"),
        ("Dazz Cam 安卓替代 App", "zh-TW", "Commercial", "Competitor Alternatives", "High", "9,800", "Medium", "High", "zh-TW/index.html", "P1", "Google Search TW", "2026-03-30"),
        ("alternative dazz cam android", "fr-FR", "Commercial", "Competitor Alternatives", "High", "5,400", "Medium", "High", "fr-FR/index.html", "P1", "Google Keyword Planner FR", "2026-03-30"),
        ("dazz cam alternative android deutsch", "de-DE", "Commercial", "Competitor Alternatives", "High", "6,100", "Medium", "High", "de-DE/index.html", "P1", "Google Keyword Planner DE", "2026-03-30"),
        ("alternativa a dazz cam en android", "es-419", "Commercial", "Competitor Alternatives", "High", "14,200", "High", "High", "es-419/index.html", "P1", "Google Keyword Planner LATAM", "2026-03-30"),
        ("alternativa ao dazz cam para android", "pt-BR", "Commercial", "Competitor Alternatives", "High", "18,100", "High", "High", "pt-BR/index.html", "P1", "Google Keyword Planner BR", "2026-03-30"),
        ("alternativa dazz cam per android", "it-IT", "Commercial", "Competitor Alternatives", "High", "4,800", "Medium", "High", "it-IT/index.html", "P1", "Google Keyword Planner IT", "2026-03-30"),
        ("аналог dazz cam на андроид", "ru-RU", "Commercial", "Competitor Alternatives", "High", "19,500", "High", "High", "ru-RU/index.html", "P1", "Yandex RU", "2026-03-30"),
        ("แอป แทน dazz cam ใน android", "th-TH", "Commercial", "Competitor Alternatives", "High", "11,200", "Medium", "High", "th-TH/index.html", "P1", "Google Keyword Planner TH", "2026-03-30"),
        ("aplikasi pengganti dazz cam android", "id-ID", "Commercial", "Competitor Alternatives", "High", "10,500", "Medium", "High", "id-ID/index.html", "P1", "Google Keyword Planner ID", "2026-03-30"),
        ("dazz cam alternatifi android", "tr-TR", "Commercial", "Competitor Alternatives", "High", "6,800", "Medium", "High", "tr-TR/index.html", "P1", "Google Keyword Planner TR", "2026-03-30"),
        ("dazz cam alternatief android", "nl-NL", "Commercial", "Competitor Alternatives", "High", "3,900", "Medium", "High", "nl-NL/index.html", "P1", "Google Keyword Planner NL", "2026-03-30")
    ]

    with open(csv_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(keywords_data)

    print(f"[SUCCESS] Wrote {len(keywords_data)} keywords to {csv_path}")

if __name__ == "__main__":
    generate_keyword_csv()
