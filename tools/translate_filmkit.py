#!/usr/bin/env python3
"""
FILMKIT 18-LOCALE FORCE WEBSITE TRANSLATION PIPELINE
Executes complete string extraction, translation dataset generation, dictionary validation, and static HTML generation.
"""

import subprocess
import sys

def run_step(cmd, description):
    print(f"\n--- {description} ---")
    res = subprocess.run(cmd, shell=True)
    if res.returncode != 0:
        print(f"[FAIL] Step failed: {description}")
        sys.exit(1)

def main():
    print("=========================================================")
    print("  FILMKIT FORCE FULL WEBSITE TRANSLATION PIPELINE")
    print("=========================================================")

    run_step("python3 tools/localization/extract_strings.py", "STEP 1: Extract complete English content")
    run_step("python3 tools/localization/generate_translations.py", "STEP 2 & 3: Generate complete translation datasets for all 18 locales")
    run_step("python3 tools/localization/validate_translations.py", "STEP 4: Validate translation completeness across all 18 locales")
    run_step("python3 tools/localization/generate_filmkit.py", "STEP 5: Generate static HTML pages & hreflang clusters for all 18 locales")
    run_step("python3 tools/localization/validate_filmkit_localization.py", "STEP 6: Validate localization architecture & negative test fixtures")
    run_step("python3 tools/validate_filmkit_seo.py", "STEP 7: Validate technical SEO compliance across all templates")

    print("\n=========================================================")
    print("  SUCCESS: ALL 18 LOCALES TRANSLATED & VERIFIED!")
    print("=========================================================")

if __name__ == '__main__':
    main()
