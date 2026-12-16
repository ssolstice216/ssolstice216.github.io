#!/usr/bin/env python3
"""
FILMKIT SEO Phase 01.C Upgraded Regression & Negative Test Validator
"""

import xml.etree.ElementTree as ET
import json
import re
import os
import sys

def validate_sitemap():
    sitemap_path = 'sitemap.xml'
    if not os.path.exists(sitemap_path):
        return False, "sitemap.xml not found"

    tree = ET.parse(sitemap_path)
    root = tree.getroot()
    namespace = {'sm': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
    urls = [elem.text for elem in root.findall('sm:url/sm:loc', namespace)]

    required_urls = [
        'https://ssolstice.dev/filmkit/',
        'https://ssolstice.dev/filmkit/privacy.html',
        'https://ssolstice.dev/filmkit/support.html'
    ]

    missing = [u for u in required_urls if u not in urls]
    if missing:
        return False, f"Missing URLs in sitemap: {missing}"

    return True, f"Sitemap valid with {len(urls)} total URLs"

def validate_html(filepath, expected_canonical):
    if not os.path.exists(filepath):
        return False, f"File not found: {filepath}"

    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Check Canonical Tag
    canonical_match = re.search(r'<link\s+rel="canonical"\s+href="([^"]+)"', content)
    if not canonical_match or canonical_match.group(1) != expected_canonical:
        return False, f"Canonical tag mismatch in {filepath}: found {canonical_match.group(1) if canonical_match else 'None'}, expected {expected_canonical}"

    # Check OG Title & Description
    if 'og:title' not in content or 'og:description' not in content:
        return False, f"Missing Open Graph tags in {filepath}"

    # Check Twitter Card
    if 'twitter:card' not in content:
        return False, f"Missing Twitter Card metadata in {filepath}"

    # Check JSON-LD
    json_ld_match = re.search(r'<script type="application/ld\+json">(.*?)</script>', content, re.DOTALL)
    if not json_ld_match:
        return False, f"Missing JSON-LD structured data in {filepath}"

    try:
        json.loads(json_ld_match.group(1))
    except Exception as e:
        return False, f"Invalid JSON-LD syntax in {filepath}: {e}"

    return True, f"Validation passed for {filepath}"

def run_negative_tests():
    print("--- Running Negative Test Fixtures ---")
    fixtures_dir = 'docs/seo/phase-01c/fixtures'
    os.makedirs(fixtures_dir, exist_ok=True)

    # Fixture 1: Missing Canonical
    f1_path = os.path.join(fixtures_dir, 'missing_canonical.html')
    with open(f1_path, 'w') as f:
        f.write('<html><head><title>Test</title><meta name="description" content="test"/></head></html>')

    passed_neg_1, _ = validate_html(f1_path, 'https://ssolstice.dev/filmkit/')
    if not passed_neg_1:
        print("[PASS] Negative Test 1 Passed: Correctly rejected HTML missing canonical")
    else:
        print("[FAIL] Negative Test 1 Failed: Accepted HTML missing canonical")
        return False

    return True

def main():
    print("--- Running FILMKIT SEO Phase 01.C Regression Validator ---")
    results = []

    res_sm, msg_sm = validate_sitemap()
    results.append(res_sm)
    print(f"[{'PASS' if res_sm else 'FAIL'}] {msg_sm}")

    res_idx, msg_idx = validate_html('filmkit/index.html', 'https://ssolstice.dev/filmkit/')
    results.append(res_idx)
    print(f"[{'PASS' if res_idx else 'FAIL'}] {msg_idx}")

    res_prv, msg_prv = validate_html('filmkit/privacy.html', 'https://ssolstice.dev/filmkit/privacy.html')
    results.append(res_prv)
    print(f"[{'PASS' if res_prv else 'FAIL'}] {msg_prv}")

    res_sup, msg_sup = validate_html('filmkit/support.html', 'https://ssolstice.dev/filmkit/support.html')
    results.append(res_sup)
    print(f"[{'PASS' if res_sup else 'FAIL'}] {msg_sup}")

    res_neg = run_negative_tests()
    results.append(res_neg)

    if all(results):
        print("\nIMPLEMENTATION COMPLETE — ALL TECHNICAL SEO & REGRESSION TESTS PASSED!")
        sys.exit(0)
    else:
        print("\nVALIDATION FAILED — FIX DEFECTS BEFORE PROCEEDING!")
        sys.exit(1)

if __name__ == '__main__':
    main()
