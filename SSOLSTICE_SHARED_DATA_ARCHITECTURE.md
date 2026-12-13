# SSOLSTICE — Shared Data Architecture Specification (Phase 09.A)

**Target Module:** `assets/js/core/app-repository.js` & `data-validator.js`  
**Execution Date:** March 2026  
**Status:** Completed & Validated

---

## 1. Executive Summary

The Shared Data Architecture establishes a presentation-independent source of truth for S²olstice Studio's 21 applications. It ensures data normalization, asset path resolution, and validation across all nine website styles.

---

## 2. Authoritative Dataset Contract (21 Apps)

Each application in the authoritative repository conforms to the following schema:

```json
{
  "id": "wtfc-camera",
  "name": "WTFC: RAW & Manual Camera",
  "packageId": "com.s2.camera",
  "category": "camera",
  "pricing": "FREE / PRO",
  "tagClass": "tag-freepro",
  "icon": "wtfc_icon.svg",
  "googlePlayUrl": "https://play.google.com/store/apps/details?id=com.s2.camera",
  "description": "Free unlimited RAW DNG capture, manual camera controls, video HDR, zebra exposure monitoring & LUT color library."
}
```

---

## 3. Data Layer API Methods

- **`getAllApplications()`:** Returns a shallow copy of the normalized 21-application dataset.
- **`getApplicationById(id)`:** Performs lookup by stable application ID or package ID.
- **`getApplicationsByCategory(categoryId)`:** Returns filtered subset matching the requested category ID (`camera`, `film`, `field`, `reading`, `utility`).
- **`getApplicationCount()`:** Returns total count (`21`).
- **`DataValidator.validateDataset(dataset)`:** Validates dataset array integrity, unique IDs, category references, and Google Play URL formatting.
