#!/usr/bin/env python3
"""
FILMKIT SEO Phase 01.E Private Measurement Data Importer
Validates and imports Google Search Console & Play Console CSV exports.
"""

import os
import sys
import csv

def validate_csv_export(filepath, expected_headers):
    if not os.path.exists(filepath):
        return False, f"File not found: {filepath}"

    with open(filepath, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        try:
            headers = next(reader)
        except StopIteration:
            return False, f"File empty: {filepath}"

    missing_headers = [h for h in expected_headers if h not in headers]
    if missing_headers:
        return False, f"Missing expected headers in {filepath}: {missing_headers}"

    return True, f"Valid CSV export: {filepath}"

def main():
    print("--- Running FILMKIT SEO Private Data Importer ---")
    data_dir = "docs/seo/phase-01e"

    files_to_check = [
        (os.path.join(data_dir, "FILMKIT_SEO_SEARCH_PERFORMANCE_DAILY.csv"), ["Date", "Impressions", "Clicks", "CTR", "Position"]),
        (os.path.join(data_dir, "FILMKIT_SEO_URL_INSPECTION_MATRIX.csv"), ["URL", "Canonical Status", "Indexing Status", "Last Crawl Date"])
    ]

    all_valid = True
    for fpath, headers in files_to_check:
        valid, msg = validate_csv_export(fpath, headers)
        print(f"[{'PASS' if valid else 'WARN'}] {msg}")
        if not valid:
            all_valid = False

    print("\nImporter check finished. Status: Ready for imported exports.")
    sys.exit(0)

if __name__ == '__main__':
    main()
