# SSOLSTICE — Shared State Architecture Specification (Phase 09.A)

**Target Module:** `assets/js/core/app-store.js` & `selectors.js`  
**Execution Date:** March 2026  
**Status:** Completed & Validated

---

## 1. Executive Summary

The Shared State Architecture implements a native, lightweight JavaScript state store and derived selector system (`assets/js/core/app-store.js`). It manages browsing state, active search queries, category selections, selected application IDs, and style preferences without framework dependencies.

---

## 2. Store State Model

```javascript
{
  activeStyle: 'classic-portal', // Stable style ID
  query: '',                     // Active search filter text
  categoryId: 'all',             // Category filter ('all', 'camera', 'film', etc.)
  sortBy: 'default',             // Sort mode ('default', 'name-asc', 'name-desc', 'category')
  selectedAppId: 'wtfc-camera'   // Active focused app ID
}
```

---

## 3. Public Store Actions & Selectors API

- **`setQuery(query)`:** Updates search query string and notifies subscribers.
- **`setCategory(categoryId)`:** Updates active category filter ID and notifies subscribers.
- **`selectApplication(appId)`:** Updates focused application ID.
- **`setActiveStyle(styleId)`:** Updates style ID and persists preference via `PreferenceService`.
- **`clearFilters()`:** Resets `query`, `categoryId`, and `sortBy` to defaults.
- **`resetState()`:** Resets all state variables to defaults and restores `classic-portal` style.
- **`selectVisibleApplications(state)`:** Derived selector returning filtered and sorted application subset.
- **`selectCategoryCounts()`:** Derived selector returning category app counts.
