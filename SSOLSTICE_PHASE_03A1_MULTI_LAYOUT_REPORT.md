# SSOLSTICE — Phase 03.A.1 Mandatory Multi-Layout Architecture Report

**Target Domain:** `https://ssolstice.dev`  
**Repository:** `ssolstice216.github.io`  
**Execution Date:** March 2026  
**Status:** Completed & Validated

---

## 1. Executive Summary

Phase 03.A.1 replaced the CSS-only theme switcher with a **Multi-Layout Engine & Presentation Architecture** (`assets/js/layout-engine.js`).

Every style now generates its own **distinct presentation structure** (tables, lists, 3-column glass bento grids, 2-column corporate showcases, dark cybernetic module racks, personal logbook lists, minimal academic document indexes, Japanese camera equipment catalogue cards, and industrial optics workspaces), while **Skin 00: Classic Software Portal (`classic-portal`)** remains 100% preserved as the default production layout.

---

## 2. Independent Presentation Structure Matrix (9 Layouts)

| Layout ID | Layout Name | Rendered Presentation Structure | Key Structural Elements |
| :--- | :--- | :--- | :--- |
| **`classic-portal`** | Classic Software Portal (Default) | 4-Column Directory Table | Blue gradient masthead, left category sidebar, 4-column directory table (`<table class="directory-table">`), beveled buttons. |
| **`web-15`** | Web 1.5 (2002–2006) | Compact Portal List Entries | Tabbed horizontal navigation bar, compact software list cards (`<div class="web15-list">`) with soft 4px rounded borders. |
| **`frutiger-metro`** | Frutiger Metro (2005–2010) | 3-Column Glass Bento Grid | Vector sky masthead, 3-column glossy bento grid (`<div class="metro-grid">`) with cyan/emerald pills and rounded buttons. |
| **`frutiger-corporate`** | Frutiger Corporate (2003–2010) | 2-Column Corporate Showcase | Corporate navy masthead, glossy tabs, 2-column showcase cards (`<div class="corporate-showcase">`) with silver borders. |
| **`y2k-futurism`** | Y2K Futurism (1998–2004) | Dark Cybernetic Module Rack | Metallic dark slate rack (`<div class="y2k-rack">`), telemetry meters `[MOD_01 // RAW]`, chrome borders, cyan buttons. |
| **`neo-geocities`** | Neo-GeoCities (1996–2003) | Handcrafted Personal Log List | Deep space purple page, paper/grid background, dashed purple borders (`<ul class="geocities-list">`), retro badges. |
| **`neo-web-10`** | Neo-Web 1.0 (Academic Minimal) | Minimal Document Index | Pure white document (`<div class="web10-doc">`), Times New Roman serif typography, simple `<hr>` lines, plain `<ul>` hypertext lists. |
| **`japanese-tech-retro`** | Japanese Tech Retro (1998–2008) | 3-Column Camera Equipment Catalogue | Ivory background, red accent (`#cc0000`), numbered product specs (`SPEC NO. 01`), 3-column camera grid (`<div class="jp-catalogue">`). |
| **`digital-industrial`** | Digital Industrial (Pro Optics) | Dark Equipment Workspace Cards | Dark graphite workspace (`<div class="industrial-workspace">`), monospace optics meters, amber buttons (`#f5c518`). |

---

## 3. Technical Architecture & Dynamic Controller

1. **Shared Single Source of Truth:** All 21 applications, package IDs, pricing tags, icons, descriptions, and direct Google Play links (`GOOGLE PLAY ↗`) are defined in `APP_DATA` inside `assets/js/layout-engine.js`.
2. **Dynamic DOM Rendering:** Selecting a layout calls `window.changeWebsiteLayout(layoutId)`, which dynamically re-renders the container `<div id="directory-content-root"></div>` using the layout's specific HTML markup generator.
3. **State Preservation:** Search text queries (`filterDirectory()`) and category selections (`setCategory()`) are preserved across all 9 presentation layouts!
4. **LocalStorage Persistence:** Layout preferences are saved under `ssolstice.website.layout` and applied prior to DOM rendering.
