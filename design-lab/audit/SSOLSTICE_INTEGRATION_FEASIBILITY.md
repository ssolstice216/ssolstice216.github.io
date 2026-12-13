# SSOLSTICE — Multi-Layout Integration Feasibility Assessment (Phase 08.A)

**Target Scope:** Future Multi-Layout Engine Architecture & Shared Data Integration  
**Execution Date:** March 2026  
**Status:** Completed & Validated

---

## 1. Executive Summary

This report evaluates the technical feasibility of integrating all 9 standalone presentation layouts into a unified, client-side **Multi-Layout Engine** for production deployment on static GitHub Pages.

---

## 2. Recommended Integration Architecture

```
                               ┌─────────────────────────────┐
                               │     Shared Dataset (21)     │
                               │   (APP_DATA Array in JS)    │
                               └──────────────┬──────────────┘
                                              │
                               ┌──────────────▼──────────────┐
                               │ Multi-Layout Switcher Engine│
                               │   (assets/js/layout.js)     │
                               └──────────────┬──────────────┘
                                              │
      ┌──────────────────┬────────────────────┼──────────────────┬──────────────────┐
      │                  │                    │                  │                  │
┌─────▼──────┐    ┌──────▼──────┐      ┌──────▼──────┐    ┌──────▼──────┐    ┌──────▼──────┐
│  Classic   │    │  Web 1.5    │      │  Frutiger   │    │   Japanese  │    │ Y2K Terminal│
│ Portal 00  │    │  Portal 01  │      │  Metro 02   │    │   Tech 04   │    │  Shell 07   │
└────────────┘    └─────────────┘      └─────────────┘    └─────────────┘    └─────────────┘
```

### Key Architectural Principles:

1. **Shared Dataset Single Source of Truth:** `APP_DATA` JavaScript array containing the authoritative 21-app inventory.
2. **Independent Presentation Renderers:** Each layout module (`renderClassicPortal`, `renderWeb15`, `renderFrutigerMetro`, `renderFrutigerCorporate`, `renderY2K`, `renderNeoGeoCities`, `renderNeoWeb10`, `renderJapaneseTech`, `renderDigitalIndustrial`) generates its own distinct HTML DOM tree into `<div id="directory-content-root"></div>`.
3. **Root Data Attribute Routing:** Selecting a layout updates `<html data-skin="layout-id">`, triggering cascading CSS variable overrides in `assets/css/portal.css`.
4. **State Preservation:** Search text queries (`filterDirectory()`) and category selections (`setCategory()`) persist seamlessly when switching between different layout renderers.
5. **LocalStorage Persistence:** Saved under key `ssolstice.website.layout` and restored instantly on DOM load to prevent flashes of unstyled content.
6. **Zero Framework Overhead:** 100% vanilla JavaScript & CSS. Full static GitHub Pages compatibility.
