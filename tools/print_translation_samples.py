#!/usr/bin/env python3
"""
FILMKIT Expanded Translation Samples Printer
Prints actual translated strings for expanded FAQ & marketing sections across all 17 non-English target locales.
"""

import json

def main():
    target_locales = [
        "vi-VN", "ja-JP", "ko-KR", "zh-CN", "zh-TW",
        "fr-FR", "de-DE", "es-419", "pt-BR", "it-IT",
        "ru-RU", "th-TH", "id-ID", "tr-TR", "nl-NL",
        "pl-PL", "ar-SA"
    ]

    for code in target_locales:
        fpath = f"tools/localization/translations/{code}.json"
        with open(fpath, "r", encoding="utf-8") as f:
            data = json.load(f)

        print(f"\n=======================================================")
        print(f" LOCALE: {code}")
        print(f"=======================================================")
        print(f"  • Purchase Heading:     {data['editorial']['purchTitle']}")
        print(f"  • Purchase Description: {data['editorial']['purchBody']}")
        print(f"  • FAQ Heading:          {data['faq']['title']}")
        print(f"  • FAQ About Category:   {data['faq']['catAbout']}")
        print(f"  • First FAQ Question:   {data['faq']['qAbout1']}")
        print(f"  • First FAQ Answer:     {data['faq']['aAbout1']}")
        print(f"  • Privacy Policy Label: {data['footer']['privacy']}")
        print(f"  • Support Label:        {data['footer']['support']}")

if __name__ == '__main__':
    main()
