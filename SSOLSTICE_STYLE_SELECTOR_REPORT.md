# SSOLSTICE — Website Style Selector Specification (Phase 09.C)

**Target Control:** `#global-skin-select` & Footer Switcher Bar  
**Execution Date:** March 2026  
**Status:** Completed & Validated

---

## 1. Selector Interface & Options

The website style selector control is placed in the footer:

```html
<div class="skin-switcher-bar">
    <span>Website Style:</span>
    <select id="global-skin-select" class="skin-select" onchange="changeWebsiteStyle(this.value)">
        <option value="classic-portal">Classic Software Portal (Default)</option>
        <option value="web-15">Web 1.5 Internet Portal</option>
        <option value="frutiger-metro">Frutiger Metro Vector</option>
        <option value="frutiger-corporate">Frutiger Corporate Ecosystem</option>
        <option value="y2k-futurism">Y2K Futurism Digital Terminal</option>
        <option value="neo-geocities">Neo-GeoCities Personal Log</option>
        <option value="neo-web-10">Neo-Web 1.0 Minimal Document</option>
        <option value="japanese-tech">Japanese Tech Retro Catalogue</option>
        <option value="digital-industrial">Digital Industrial Workspace</option>
    </select>
    <button class="btn-dl" onclick="resetWebsiteStyle()">Reset Style</button>
</div>
```

---

## 2. Accessibility & Keyboard Navigation

- **Native Select Control:** Accessible via standard keyboard navigation (`Tab`, `Arrow Keys`, `Enter`).
- **Synchronized State:** Automatically reflects active style ID on page load and style change.
- **Reset Button:** `resetWebsiteStyle()` restores `classic-portal` instantly.
