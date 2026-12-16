#!/usr/bin/env python3
"""
FILMKIT SEO Phase 02.A.2 Translation Completeness Validator
Strictly validates key presence and value non-emptiness across all 18 locale dictionaries.
"""

import json
import os
import sys

def check_keys_recursive(en_dict, target_dict, path=""):
    missing = []
    for k, v in en_dict.items():
        curr_path = f"{path}.{k}" if path else k
        if k not in target_dict:
            missing.append(curr_path)
        elif isinstance(v, dict):
            if not isinstance(target_dict[k], dict):
                missing.append(curr_path)
            else:
                missing.extend(check_keys_recursive(v, target_dict[k], curr_path))
        else:
            val = str(target_dict[k]).strip()
            if not val:
                missing.append(f"{curr_path} (Empty Value)")
    return missing

def main():
    print("--- Running FILMKIT Translation Completeness Validation ---")
    en_path = "tools/localization/translations/en-US.json"
    if not os.path.exists(en_path):
        print("Error: en-US.json not found.")
        sys.exit(1)

    with open(en_path, "r", encoding="utf-8") as f:
        en_data = json.load(f)

    all_codes = [
        "en-US", "vi-VN", "ja-JP", "ko-KR", "zh-CN", "zh-TW",
        "fr-FR", "de-DE", "es-419", "pt-BR", "it-IT", "ru-RU",
        "th-TH", "id-ID", "tr-TR", "nl-NL", "pl-PL", "ar-SA"
    ]

    all_passed = True
    for code in all_codes:
        t_path = f"tools/localization/translations/{code}.json"
        if not os.path.exists(t_path):
            print(f"[FAIL] Missing dictionary file for {code}")
            all_passed = False
            continue

        with open(t_path, "r", encoding="utf-8") as f:
            t_data = json.load(f)

        missing = check_keys_recursive(en_data, t_data)
        if missing:
            print(f"[FAIL] {code} missing keys/values: {missing}")
            all_passed = False
        else:
            print(f"[PASS] {code} dictionary 100% complete.")

    if all_passed:
        print("\nALL 18 TRANSLATION DICTIONARIES ARE 100% COMPLETE AND VALIDATED!")
        sys.exit(0)
    else:
        print("\nTRANSLATION VALIDATION FAILED!")
        sys.exit(1)

if __name__ == "__main__":
    main()
