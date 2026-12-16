#!/usr/bin/env python3
"""
Generates FILMKIT_INTERNATIONAL_MARKET_OPPORTUNITIES.csv for Phase 02.B
"""

import csv
import os

def generate_international_csv():
    os.makedirs("docs/seo/phase-02b", exist_ok=True)
    csv_path = "docs/seo/phase-02b/FILMKIT_INTERNATIONAL_MARKET_OPPORTUNITIES.csv"

    headers = [
        "Market / Country", "Language code", "Primary target terms",
        "Market opportunity score", "Search volume potential", "Competition level",
        "Product-market fit", "Priority"
    ]

    data = [
        ("Japan", "ja-JP", "フィルムカメラ アプリ おすすめ android, オールドレンズ シミュレーション", "98/100", "Very High", "High", "High (Strong analog & film culture)", "Tier 1 (Highest)"),
        ("United States", "en-US", "modular film camera app, 35mm rangefinder camera simulator", "95/100", "Very High", "High", "High (Strong creator & retro camera trend)", "Tier 1 (Highest)"),
        ("Vietnam", "vi-VN", "app máy ảnh film android, máy ảnh film mô đun, mua một lần", "92/100", "High", "Medium", "High (High Android market share & Gen Z film craze)", "Tier 1 (Highest)"),
        ("South Korea", "ko-KR", "필름 카메라 앱 추천 안드로이드, 포트라 400 필름 카메라", "90/100", "High", "High", "High (Strong aesthetic & mobile photography focus)", "Tier 1 (Highest)"),
        ("China / Simplified Chinese", "zh-CN", "Dazz Cam 安卓替代软件, 一次性买断 胶片相机 软件", "88/100", "Very High", "High", "High (Huge demand for Dazz Cam/NOMO alternatives on Android)", "Tier 1 (Highest)"),
        ("Taiwan / Hong Kong", "zh-TW", "底片相機 App 推薦 安卓, 一次買斷 底片相機", "86/100", "Medium-High", "Medium", "High (Strong street photography & film culture)", "Tier 2 (High)"),
        ("Brazil", "pt-BR", "app de câmera analógica para android, alternativa ao dazz cam", "85/100", "High", "Medium", "High (Massive Android userbase & willingness to buy paid apps)", "Tier 2 (High)"),
        ("Indonesia", "id-ID", "kamera film 35mm klasik android, aplikasi pengganti dazz cam", "83/100", "High", "Medium", "High (Rapidly growing mobile creator market)", "Tier 2 (High)"),
        ("Thailand", "th-TH", "แอปกล้องฟิล์ม android แนะนำ, กล้อง ฟิล์ม ซื้อ ครั้ง เดียว", "82/100", "High", "Medium", "High (Strong social media & aesthetic cafe culture)", "Tier 2 (High)"),
        ("Germany", "de-DE", "analoge filmkamera app android, einmalkauf filmkamera app", "80/100", "Medium", "Medium", "High (High appreciation for quality & privacy-first software)", "Tier 2 (High)"),
        ("France", "fr-FR", "application appareil photo argentique android, simulation film", "78/100", "Medium", "Medium", "High (Strong artistic & photographic tradition)", "Tier 2 (High)"),
        ("Latin America (Spanish)", "es-419", "aplicación cámara analógica android, cámara retro 35mm", "77/100", "High", "Medium", "High (Strong demand for vintage filter alternatives)", "Tier 2 (High)"),
        ("United Kingdom", "en-GB", "best analog film camera app android, no subscription camera", "76/100", "Medium", "Medium", "High (Strong film photography enthusiast base)", "Tier 2 (High)"),
        ("Russia", "ru-RU", "приложение пленочная камера андроид, аналог dazz cam", "75/100", "High", "Medium", "High (High Android market share)", "Tier 3 (Medium)"),
        ("Turkey", "tr-TR", "35mm retro film kamerası android, tek seferlik satın alma", "72/100", "Medium", "Low", "Medium", "Tier 3 (Medium)"),
        ("Poland", "pl-PL", "jednorazowy zakup aparat analogowy app, symulacja kliszy 35mm", "70/100", "Medium", "Low", "Medium", "Tier 3 (Medium)"),
        ("Netherlands", "nl-NL", "eenmalige aankoop filmcamera app, analoge fotocamera", "68/100", "Low-Medium", "Low", "Medium", "Tier 3 (Medium)"),
        ("Saudi Arabia / Arabic", "ar-SA", "تطبيق كاميرا فيلم تناظرية, كاميرا ريترو 35 مم", "65/100", "Medium", "Low", "Medium", "Tier 3 (Medium)")
    ]

    with open(csv_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(data)

    print(f"[SUCCESS] Wrote {len(data)} markets to {csv_path}")

if __name__ == "__main__":
    generate_international_csv()
