#!/usr/bin/env python3
"""
Generates expanded SVG vector artwork assets for FILMKIT Collections:
- 16 Cameras (cam_01.svg .. cam_16.svg)
- 24 Lenses (lens_01.svg .. lens_24.svg)
- 20 Filters (filter_01.svg .. filter_20.svg)
And copies 32 authentic WebP Film Roll assets into filmkit/assets/images/collection/films/.
"""

import os
import shutil

def create_svg(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip())

# --- 16 CAMERAS ---
CAMERAS_16 = [
    # 1. 35mm Rangefinder
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="12" width="56" height="32" rx="3"/><rect x="8" y="12" width="16" height="6"/><circle cx="36" cy="28" r="10"/><circle cx="36" cy="28" r="6"/><circle cx="14" cy="18" r="2"/><rect x="46" y="16" width="8" height="5" rx="1"/></svg>''',
    # 2. Mechanical SLR
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M 4 15 H 60 V 42 H 4 Z"/><path d="M 22 15 L 28 6 H 36 L 42 15 Z"/><circle cx="32" cy="28" r="11"/><circle cx="32" cy="28" r="7"/><circle cx="10" cy="10" r="3"/><rect x="48" y="9" width="6" height="6" rx="1"/></svg>''',
    # 3. Medium Format 6x6
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="14" y="6" width="36" height="38" rx="3"/><circle cx="32" cy="16" r="6"/><circle cx="32" cy="32" r="7"/><circle cx="32" cy="32" r="4"/><path d="M 6 18 H 14 V 32 H 6 Z"/><circle cx="46" cy="10" r="2.5"/></svg>''',
    # 4. Instant Camera
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M 10 14 L 18 6 H 46 L 54 14 V 42 H 10 Z"/><circle cx="32" cy="26" r="10"/><circle cx="32" cy="26" r="5"/><rect x="14" y="10" width="8" height="4"/><circle cx="48" cy="18" r="2.5" fill="currentColor" opacity="0.3"/></svg>''',
    # 5. Panoramic 21:9
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="14" width="60" height="26" rx="2"/><ellipse cx="32" cy="27" rx="12" ry="8"/><ellipse cx="32" cy="27" rx="7" ry="4.5"/><rect x="8" y="14" width="12" height="4"/><circle cx="52" cy="20" r="2"/></svg>''',
    # 6. Compact Toy Camera
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="10" width="52" height="32" rx="6"/><circle cx="32" cy="26" r="9"/><circle cx="32" cy="26" r="4"/><circle cx="16" cy="18" r="3"/><rect x="42" y="16" width="10" height="5" rx="2"/></svg>''',
    # 7. Twin Lens Reflex (TLR)
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="16" y="4" width="32" height="40" rx="4"/><circle cx="32" cy="15" r="6"/><circle cx="32" cy="31" r="7"/><line x1="16" y1="23" x2="48" y2="23"/><rect x="22" y="6" width="20" height="3"/></svg>''',
    # 8. Folding Bellows Camera
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="8" width="16" height="32" rx="2"/><polygon points="20,12 44,18 44,30 20,36"/><rect x="44" y="14" width="16" height="20" rx="2"/><circle cx="52" cy="24" r="6"/></svg>''',
    # 9. Half Frame Camera
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="12" width="52" height="30" rx="3"/><circle cx="26" cy="27" r="9"/><rect x="42" y="18" width="10" height="18" rx="1"/><rect x="10" y="16" width="6" height="4"/></svg>''',
    # 10. Large Format Monorail
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><line x1="6" y1="38" x2="58" y2="38"/><rect x="10" y="10" width="10" height="28"/><rect x="44" y="10" width="10" height="28"/><line x1="20" y1="14" x2="44" y2="14"/><line x1="20" y1="34" x2="44" y2="34"/><circle cx="49" cy="24" r="4"/></svg>''',
    # 11. Press Field Camera
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="8" width="52" height="34" rx="2"/><circle cx="32" cy="25" r="10"/><circle cx="32" cy="25" r="5"/><rect x="12" y="12" width="8" height="6"/><rect x="44" y="12" width="8" height="6"/></svg>''',
    # 12. Stereo 3D Dual Lens
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="12" width="56" height="30" rx="4"/><circle cx="20" cy="27" r="7"/><circle cx="44" cy="27" r="7"/><rect x="26" y="16" width="12" height="6" rx="1"/></svg>''',
    # 13. Subminiature Spy Camera
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="10" y="16" width="44" height="20" rx="2"/><circle cx="24" cy="26" r="5"/><rect x="40" y="20" width="8" height="12" rx="1"/><line x1="14" y1="16" x2="14" y2="36"/></svg>''',
    # 14. Metal Point & Shoot
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="14" width="52" height="28" rx="4"/><circle cx="32" cy="28" r="8"/><circle cx="32" cy="28" r="4"/><rect x="44" y="18" width="8" height="4"/><circle cx="12" cy="20" r="2"/></svg>''',
    # 15. Electronic SLR (90s)
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M 4 16 C 4 14 6 12 10 12 H 22 L 28 6 H 36 L 42 12 H 54 C 58 12 60 14 60 16 V 40 C 60 42 58 44 54 44 H 10 C 6 44 4 42 4 40 Z"/><circle cx="32" cy="28" r="10"/><circle cx="32" cy="28" r="6"/></svg>''',
    # 16. Modular System Back
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="12" y="8" width="40" height="34" rx="2"/><circle cx="32" cy="25" r="11"/><circle cx="32" cy="25" r="7"/><line x1="12" y1="18" x2="52" y2="18" stroke-dasharray="2 2"/><rect x="44" y="10" width="6" height="6"/></svg>'''
]

# --- 24 LENSES ---
LENSES_24 = [
    # 1. Classic Prime 50mm
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="32" cy="24" r="20"/><circle cx="32" cy="24" r="15"/><circle cx="32" cy="24" r="9"/><circle cx="32" cy="24" r="4" fill="currentColor" opacity="0.2"/></svg>''',
    # 2. Wide Angle 28mm
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="32" cy="24" r="21"/><circle cx="32" cy="24" r="17" stroke-dasharray="3 3"/><circle cx="32" cy="24" r="11"/></svg>''',
    # 3. Telephoto 85mm
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="12" y="8" width="40" height="32" rx="4"/><line x1="22" y1="8" x2="22" y2="40"/><line x1="32" y1="8" x2="32" y2="40"/><line x1="42" y1="8" x2="42" y2="40"/></svg>''',
    # 4. Soft Focus
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="32" cy="24" r="20" stroke-opacity="0.4"/><circle cx="32" cy="24" r="16" stroke-opacity="0.7"/><circle cx="32" cy="24" r="11"/><circle cx="32" cy="24" r="5" fill="currentColor" opacity="0.25"/></svg>''',
    # 5. Swirly Bokeh
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="32" cy="24" r="20"/><path d="M 32 10 A 14 14 0 0 1 46 24 A 14 14 0 0 1 32 38 A 14 14 0 0 1 18 24 Z"/><circle cx="32" cy="24" r="3"/></svg>''',
    # 6. Fisheye 180
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="32" cy="24" r="21"/><path d="M 11 24 C 11 12 53 12 53 24 C 53 36 11 36 11 24 Z"/><circle cx="32" cy="24" r="8" fill="currentColor" opacity="0.2"/></svg>''',
    # 7. Toy Optics
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="32" cy="24" r="19"/><polygon points="32,8 37,19 49,19 39,26 43,38 32,30 21,38 25,26 15,19 27,19" opacity="0.4"/><circle cx="32" cy="24" r="7"/></svg>''',
    # 8. Pinhole
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="6" width="48" height="36" rx="4"/><circle cx="32" cy="24" r="20" stroke-dasharray="2 4"/><circle cx="32" cy="24" r="2.5" fill="currentColor"/></svg>''',
]

# Generate remaining 16 lens variations
for i in range(9, 25):
    r1 = 20 - (i % 5)
    r2 = 13 - (i % 4)
    LENSES_24.append(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="32" cy="24" r="{r1}"/><circle cx="32" cy="24" r="{r2}"/><circle cx="32" cy="24" r="6"/><line x1="12" y1="24" x2="20" y2="24"/><line x1="44" y1="24" x2="52" y2="24"/></svg>''')

# --- 20 FILTERS ---
FILTERS_20 = [
    # 1. Black Mist
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="32" cy="24" r="19"/><circle cx="32" cy="24" r="15" stroke-dasharray="1 3"/><circle cx="24" cy="18" r="1.5" fill="currentColor"/><circle cx="40" cy="22" r="1.5" fill="currentColor"/><circle cx="28" cy="30" r="1.5" fill="currentColor"/></svg>''',
    # 2. Soft Diffusion
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="32" cy="24" r="20"/><circle cx="32" cy="24" r="14" stroke-opacity="0.5"/><circle cx="32" cy="24" r="8" stroke-opacity="0.3" fill="currentColor" opacity="0.15"/></svg>''',
    # 3. Starburst 4X
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="32" cy="24" r="20"/><line x1="32" y1="8" x2="32" y2="40"/><line x1="16" y1="24" x2="48" y2="24"/><circle cx="32" cy="24" r="3" fill="currentColor"/></svg>''',
    # 4. Warm Amber
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="32" cy="24" r="20"/><path d="M 16 12 L 48 36"/><path d="M 12 24 L 36 42"/><path d="M 28 6 L 52 24"/></svg>''',
    # 5. Cool Blue
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="32" cy="24" r="20"/><path d="M 12 36 L 48 12"/><path d="M 12 24 L 36 6"/><path d="M 28 42 L 52 24"/></svg>''',
    # 6. Prism Refraction
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="32" cy="24" r="20"/><polygon points="32,10 46,34 18,34"/><line x1="10" y1="24" x2="18" y2="24"/></svg>''',
    # 7. Polarizer Linear
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="32" cy="24" r="20"/><line x1="20" y1="8" x2="20" y2="40"/><line x1="26" y1="5" x2="26" y2="43"/><line x1="32" y1="4" x2="32" y2="44"/><line x1="38" y1="5" x2="38" y2="43"/><line x1="44" y1="8" x2="44" y2="40"/></svg>''',
    # 8. Color Gradient
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="32" cy="24" r="20"/><path d="M 12 24 H 52"/><path d="M 14 18 H 50" opacity="0.7"/><path d="M 18 12 H 46" opacity="0.4"/></svg>'''
]

# Generate remaining 12 filter variations
for i in range(9, 21):
    FILTERS_20.append(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="32" cy="24" r="20"/><circle cx="32" cy="24" r="{18 - i%6}" stroke-dasharray="{i%4 + 1} {i%3 + 2}"/><circle cx="{24 + i%10}" cy="{18 + i%8}" r="2" fill="currentColor"/></svg>''')

def main():
    base_dir = "filmkit/assets/images/collection"

    # 1. Write Cameras (16)
    for idx, svg in enumerate(CAMERAS_16, 1):
        create_svg(os.path.join(base_dir, "cameras", f"cam_{idx:02d}.svg"), svg)

    # 2. Write Lenses (24)
    for idx, svg in enumerate(LENSES_24, 1):
        create_svg(os.path.join(base_dir, "lenses", f"lens_{idx:02d}.svg"), svg)

    # 3. Write Filters (20)
    for idx, svg in enumerate(FILTERS_20, 1):
        create_svg(os.path.join(base_dir, "filters", f"filter_{idx:02d}.svg"), svg)

    # 4. Copy 32 Films from FILROLL2
    src_dir = "/Users/phung/Documents/Workspace/google-play/FILROLL2/app/src/main/res/drawable-nodpi"
    dst_dir = os.path.join(base_dir, "films")
    os.makedirs(dst_dir, exist_ok=True)

    film_names = [
        "roll_kodak_portra_400.webp", "roll_cinestill_800t.webp", "roll_kodak_gold_200.webp", "roll_fuji_superia_400.webp",
        "roll_ilford_delta_hp5_400.webp", "roll_kodak_tri_x_400.webp", "roll_agfa_vista_200.webp", "roll_kodak_ektar_100.webp",
        "roll_lomography_800.webp", "roll_polaroid_690.webp", "roll_agfa_precisa_100.webp", "roll_fuji_provia_100.webp",
        "roll_fuji_velvia_50.webp", "roll_kodak_kodachrome_64.webp", "roll_kodak_tmax_400.webp", "roll_ilford_delta_100.webp",
        "roll_agfa_apx_100.webp", "roll_fuji_astia_100f.webp", "roll_fuji_reala500d.webp", "roll_fuji_sensia_100.webp",
        "roll_ilford_fp4_plus_125.webp", "roll_ilford_xp2.webp", "roll_kodak_color_plus_200.webp", "roll_kodak_ektachrome.webp",
        "roll_kodak_portra_160.webp", "roll_kodak_portra_800.webp", "roll_kodak_ultramax_400.webp", "roll_kodak_vision3.webp",
        "roll_lomography_negative_400.webp", "roll_lomography_redscale_100.webp", "roll_polaroid_667_bw.webp", "roll_rollei_retro_80s.webp"
    ]

    for fn in film_names:
        src = os.path.join(src_dir, fn)
        dst = os.path.join(dst_dir, fn)
        if os.path.exists(src):
            shutil.copyfile(src, dst)
            print(f"[COPIED FILM] {fn}")

if __name__ == "__main__":
    main()
