#!/usr/bin/env python3
"""
Generates FILMKIT_KEYWORD_CONTENT_MAPPING.csv for Phase 02.B
"""

import csv
import os

def generate_mapping_csv():
    os.makedirs("docs/seo/phase-02b", exist_ok=True)
    csv_path = "docs/seo/phase-02b/FILMKIT_KEYWORD_CONTENT_MAPPING.csv"

    headers = [
        "Keyword Cluster", "Search Intent", "Target Page / Section",
        "Current Content Status", "Optimization Strategy",
        "Internal Linking Anchor Text", "Target Keywords"
    ]

    data = [
        ("Modular Cameras & Camera App", "Commercial / Transactional", "index.html#hero & editorial", "Optimized", "Highlight 24 camera bodies, 64 lenses, 100 films, 40 filters in hero and editorial copy.", "Build your camera", "modular film camera app, build your own camera app, custom camera app android"),
        ("Film Simulations & Film Stocks", "Commercial / Informational", "index.html#editorial (100 Films section)", "Optimized", "Explicitly mention Kodak Portra 400, CineStill 800T, Tri-X 400, Fuji Superia simulations.", "100 Film Stocks", "kodak portra 400 film simulation android, cinestill 800t preset camera app"),
        ("35mm & Vintage Photography", "Commercial / Informational", "index.html#editorial (24 Cameras section)", "Optimized", "Detail 35mm rangefinders, mechanical SLRs, medium format, instant, panoramic designs.", "24 Camera Bodies", "35mm rangefinder camera simulator, retro 35mm film photography app"),
        ("Optical Lenses & Diffusion Filters", "Commercial / Informational", "index.html#editorial (64 Lenses & 40 Filters)", "Optimized", "Detail prime, telephoto, fisheye, pinhole, swirly bokeh, and Black Mist diffusion filters.", "64 Lenses & 40 Filters", "vintage lens simulation app, swirly bokeh camera effect, black mist filter app"),
        ("Digital Darkroom & Workflows", "Commercial / Informational", "index.html#editorial (Darkroom section)", "Optimized", "Explain non-destructive editing, custom LUTs, Film Rolls, Contact Sheets, and Recipes.", "Digital Darkroom", "digital darkroom app android, non destructive photo editing app, custom lut camera app"),
        ("Monetization & Value Proposition", "Transactional", "index.html#hero & editorial", "Optimized", "Emphasize One-time purchase, no ads, no subscriptions, no in-app purchases.", "One-time purchase", "no subscription film camera app, buy once camera app android, no ads retro camera app"),
        ("Competitor Alternatives", "Commercial", "index.html & support.html", "Optimized", "Position FILMKIT as the modular buy-once alternative to subscription-based film apps.", "FILMKIT Alternative", "dazz cam android alternative, nomo cam android alternative, rollies app alternative"),
        ("Support & Troubleshooting", "Informational", "support.html", "Optimized", "Provide clear support, GPA order refund instructions, response times, device compatibility.", "FILMKIT Support", "filmkit support, filmkit refund google play, filmkit android compatibility"),
        ("Privacy & Data Safety", "Informational", "privacy.html (English Only)", "Optimized", "Detail on-device local image processing, zero cloud uploads, privacy controls.", "Privacy Policy", "filmkit privacy policy, local image processing camera app")
    ]

    with open(csv_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(data)

    print(f"[SUCCESS] Wrote {len(data)} mapping rows to {csv_path}")

if __name__ == "__main__":
    generate_mapping_csv()
