#!/usr/bin/env python3
"""
FILMKIT SEO Phase 02.A.2 String Extraction Script
Extracts all required translatable strings into en-US source template JSON.
"""

import json
import os
import sys

SOURCE_DICTIONARY = {
    "brand": {
        "title": "FILMKIT",
        "subtitle": "Analog Camera"
    },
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
        "tagline": "A little more film. A little more feeling."
    },
    "faq": {
        "title": "Frequently asked questions.",
        "q1": "What is FILMKIT?",
        "a1": "FILMKIT is a modular analog film camera and creative photography app for Android. It combines camera bodies, vintage-inspired lenses, film simulations, optical filters, and a digital darkroom.",
        "q2": "Can I build my own camera?",
        "a2": "Yes. FILMKIT allows you to combine compatible camera bodies, lenses, films, and optical filters to create your own photographic character.",
        "q3": "Can I see film effects before taking a photo?",
        "a3": "FILMKIT provides real-time previews of supported film simulations and creative optical effects live in the viewfinder.",
        "q4": "Does FILMKIT require a subscription?",
        "a4": "No. FILMKIT is a paid application with a one-time purchase. The included collection is available without advertising, subscriptions, or in-app purchases.",
        "q5": "Where can I download FILMKIT?",
        "a5": "FILMKIT is available through its official Google Play listing for supported Android devices: Download on Google Play ↗."
    },
    "footer": {
        "privacy": "Privacy Policy",
        "support": "Support",
        "copyright": "© 2026 S²olstice. All rights reserved.",
        "language": "Language:"
    },
    "viewer": {
        "close": "Close",
        "previous": "Previous photograph",
        "next": "Next photograph",
        "zoomIn": "Zoom in",
        "zoomOut": "Zoom out"
    }
}

def main():
    os.makedirs("tools/localization/translations", exist_ok=True)
    out_path = "tools/localization/translations/en-US.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(SOURCE_DICTIONARY, f, indent=2, ensure_ascii=False)
    print(f"[EXTRACT] Source strings extracted successfully to {out_path}")

if __name__ == "__main__":
    main()
