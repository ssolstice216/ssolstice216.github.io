#!/usr/bin/env python3
"""
Generates clean, transparent SVG vector artwork assets for FILMKIT Collections:
- 6 Cameras
- 8 Lenses
- 8 Filters
The SVGs use stroke="currentColor" and neutral fills to dynamically adapt to both Light and Dark themes.
"""

import os

def create_svg(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip())
    print(f"[CREATED] {path}")

# --- CAMERAS (6 Artworks) ---
CAMERAS = {
    "cam_35mm_rangefinder.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  <rect x="4" y="12" width="56" height="32" rx="3" />
  <rect x="8" y="12" width="16" height="6" />
  <circle cx="36" cy="28" r="10" />
  <circle cx="36" cy="28" r="6" />
  <circle cx="14" cy="18" r="2" />
  <rect x="46" y="16" width="8" height="5" rx="1" />
</svg>''',

    "cam_mechanical_slr.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  <path d="M 4 15 H 60 V 42 H 4 Z" />
  <path d="M 22 15 L 28 6 H 36 L 42 15 Z" />
  <circle cx="32" cy="28" r="11" />
  <circle cx="32" cy="28" r="7" />
  <circle cx="10" cy="10" r="3" />
  <rect x="48" y="9" width="6" height="6" rx="1" />
</svg>''',

    "cam_medium_format.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  <rect x="14" y="6" width="36" height="38" rx="3" />
  <circle cx="32" cy="16" r="6" />
  <circle cx="32" cy="32" r="7" />
  <circle cx="32" cy="32" r="4" />
  <path d="M 6 18 H 14 V 32 H 6 Z" />
  <circle cx="46" cy="10" r="2.5" />
</svg>''',

    "cam_instant.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  <path d="M 10 14 L 18 6 H 46 L 54 14 V 42 H 10 Z" />
  <circle cx="32" cy="26" r="10" />
  <circle cx="32" cy="26" r="5" />
  <rect x="14" y="10" width="8" height="4" />
  <circle cx="48" cy="18" r="2.5" fill="currentColor" opacity="0.3" />
</svg>''',

    "cam_panoramic.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  <rect x="2" y="14" width="60" height="26" rx="2" />
  <ellipse cx="32" cy="27" rx="12" ry="8" />
  <ellipse cx="32" cy="27" rx="7" ry="4.5" />
  <rect x="8" y="14" width="12" height="4" />
  <circle cx="52" cy="20" r="2" />
</svg>''',

    "cam_compact_toy.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  <rect x="6" y="10" width="52" height="32" rx="6" />
  <circle cx="32" cy="26" r="9" />
  <circle cx="32" cy="26" r="4" />
  <circle cx="16" cy="18" r="3" />
  <rect x="42" y="16" width="10" height="5" rx="2" />
</svg>'''
}

# --- LENSES (8 Artworks) ---
LENSES = {
    "lens_classic_prime_50mm.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  <circle cx="32" cy="24" r="20" />
  <circle cx="32" cy="24" r="15" />
  <circle cx="32" cy="24" r="9" />
  <path d="M 32 4 A 20 20 0 0 1 48 12" />
  <circle cx="32" cy="24" r="4" fill="currentColor" opacity="0.2" />
</svg>''',

    "lens_wide_angle_28mm.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  <circle cx="32" cy="24" r="21" />
  <circle cx="32" cy="24" r="17" stroke-dasharray="3 3" />
  <circle cx="32" cy="24" r="11" />
  <path d="M 18 18 Q 32 10 46 18 Q 32 26 18 18 Z" opacity="0.6" />
</svg>''',

    "lens_telephoto_85mm.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  <rect x="12" y="8" width="40" height="32" rx="4" />
  <line x1="22" y1="8" x2="22" y2="40" />
  <line x1="32" y1="8" x2="32" y2="40" />
  <line x1="42" y1="8" x2="42" y2="40" />
  <circle cx="12" cy="24" r="4" />
</svg>''',

    "lens_soft_focus.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  <circle cx="32" cy="24" r="20" stroke-opacity="0.4" />
  <circle cx="32" cy="24" r="16" stroke-opacity="0.7" />
  <circle cx="32" cy="24" r="11" />
  <circle cx="32" cy="24" r="5" fill="currentColor" opacity="0.25" />
</svg>''',

    "lens_swirly_bokeh.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  <circle cx="32" cy="24" r="20" />
  <path d="M 32 10 A 14 14 0 0 1 46 24 A 14 14 0 0 1 32 38 A 14 14 0 0 1 18 24 Z" />
  <path d="M 32 16 A 8 8 0 0 1 40 24 A 8 8 0 0 1 32 32 A 8 8 0 0 1 24 24 Z" />
  <circle cx="32" cy="24" r="3" />
</svg>''',

    "lens_fisheye_180.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  <circle cx="32" cy="24" r="21" />
  <path d="M 11 24 C 11 12 53 12 53 24 C 53 36 11 36 11 24 Z" />
  <circle cx="32" cy="24" r="8" fill="currentColor" opacity="0.2" />
</svg>''',

    "lens_toy_optics.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  <circle cx="32" cy="24" r="19" />
  <polygon points="32,8 37,19 49,19 39,26 43,38 32,30 21,38 25,26 15,19 27,19" opacity="0.4" />
  <circle cx="32" cy="24" r="7" />
</svg>''',

    "lens_pinhole.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  <rect x="8" y="6" width="48" height="36" rx="4" />
  <circle cx="32" cy="24" r="20" stroke-dasharray="2 4" />
  <circle cx="32" cy="24" r="2.5" fill="currentColor" />
</svg>'''
}

# --- FILTERS (8 Artworks) ---
FILTERS = {
    "filter_black_mist.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  <circle cx="32" cy="24" r="19" />
  <circle cx="32" cy="24" r="15" stroke-dasharray="1 3" />
  <circle cx="24" cy="18" r="1.5" fill="currentColor" />
  <circle cx="40" cy="22" r="1.5" fill="currentColor" />
  <circle cx="28" cy="30" r="1.5" fill="currentColor" />
  <circle cx="36" cy="14" r="1" fill="currentColor" />
  <circle cx="20" cy="28" r="1" fill="currentColor" />
</svg>''',

    "filter_soft_diffusion.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  <circle cx="32" cy="24" r="20" />
  <circle cx="32" cy="24" r="14" stroke-opacity="0.5" />
  <circle cx="32" cy="24" r="8" stroke-opacity="0.3" fill="currentColor" opacity="0.15" />
</svg>''',

    "filter_starburst_4x.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  <circle cx="32" cy="24" r="20" />
  <line x1="32" y1="8" x2="32" y2="40" />
  <line x1="16" y1="24" x2="48" y2="24" />
  <line x1="20" y1="12" x2="44" y2="36" stroke-dasharray="2 2" opacity="0.6" />
  <line x1="44" y1="12" x2="20" y2="36" stroke-dasharray="2 2" opacity="0.6" />
  <circle cx="32" cy="24" r="3" fill="currentColor" />
</svg>''',

    "filter_warm_amber.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  <circle cx="32" cy="24" r="20" />
  <path d="M 16 12 L 48 36" />
  <path d="M 12 24 L 36 42" />
  <path d="M 28 6 L 52 24" />
</svg>''',

    "filter_cool_blue.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  <circle cx="32" cy="24" r="20" />
  <path d="M 12 36 L 48 12" />
  <path d="M 12 24 L 36 6" />
  <path d="M 28 42 L 52 24" />
</svg>''',

    "filter_prism_refraction.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  <circle cx="32" cy="24" r="20" />
  <polygon points="32,10 46,34 18,34" />
  <line x1="10" y1="24" x2="18" y2="24" />
  <line x1="46" y1="24" x2="54" y2="18" />
  <line x1="46" y1="24" x2="54" y2="24" />
  <line x1="46" y1="24" x2="54" y2="30" />
</svg>''',

    "filter_polarizer_linear.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  <circle cx="32" cy="24" r="20" />
  <line x1="20" y1="8" x2="20" y2="40" />
  <line x1="26" y1="5" x2="26" y2="43" />
  <line x1="32" y1="4" x2="32" y2="44" />
  <line x1="38" y1="5" x2="38" y2="43" />
  <line x1="44" y1="8" x2="44" y2="40" />
</svg>''',

    "filter_color_gradient.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  <circle cx="32" cy="24" r="20" />
  <path d="M 12 24 H 52" />
  <path d="M 14 18 H 50" opacity="0.7" />
  <path d="M 18 12 H 46" opacity="0.4" />
  <path d="M 24 7 H 40" opacity="0.2" />
</svg>'''
}

def main():
    base_dir = "filmkit/assets/images/collection"

    for filename, content in CAMERAS.items():
        create_svg(os.path.join(base_dir, "cameras", filename), content)

    for filename, content in LENSES.items():
        create_svg(os.path.join(base_dir, "lenses", filename), content)

    for filename, content in FILTERS.items():
        create_svg(os.path.join(base_dir, "filters", filename), content)

if __name__ == "__main__":
    main()
