#!/usr/bin/env python3
"""
FILMKIT Translation Samples Printer
Prints actual translated strings for key sections across all 17 non-English target locales.
"""

import json

def main():
    target_locales = [
        "vi-VN", "ja-JP", "ko-KR", "zh-CN", "zh-TW",
        "fr-FR", "de-DE", "es-419", "pt-BR", "it-IT",
        "ru-RU", "th-TH", "id-ID", "tr-TR", "nl-NL",
        "pl-PL", "ar-SA"
    ]

    with open("filmkit/assets/js/i18n/locales.js", "r", encoding="utf-8") as f:
        content = f.read()

    # Load from translations JSON directly for clean inspection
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
        print(f"  • First FAQ Question:   {data['faq']['q1']}")
        print(f"  • First FAQ Answer:     {data['faq']['a1']}")
        print(f"  • Privacy Policy Label: {data['footer']['privacy']}")
        print(f"  • Support Label:        {data['footer']['support']}")

if __name__ == '__main__':
    main()
