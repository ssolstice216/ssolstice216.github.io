# SSOLSTICE — Production Design System Architecture

**Design System Identifier:** Concept B Classic Software Portal  
**Stylesheet:** [assets/css/portal.css](file:///Users/phung/Documents/Workspace/google-play/ssolstice216.github.io/assets/css/portal.css)

---

## 1. Design Tokens & Custom Properties

```css
:root {
  --portal-bg: #ece9d8;          /* Classic Windows/Portal Cream Gray */
  --portal-surface: #ffffff;     /* Pure Table Surface */
  --portal-sidebar: #f4f3ee;     /* Sidebar Surface */
  --portal-header-start: #0055cc;/* Header Blue Start Gradient */
  --portal-header-end: #003399;  /* Header Blue End Gradient */
  --portal-header-blue: #0046a6; /* Accent Section Title Blue */
  --portal-border: #7f9db9;      /* Structural Thin Border */
  --portal-gray-bar: #e0ded0;    /* Filter Bar Surface */
  --portal-link: #0000cc;        /* Classic Blue Hyperlink */
  --portal-link-hover: #ff0000;  /* Hyperlink Hover Red */
  --font-main: Tahoma, Verdana, Arial, sans-serif;
  --font-mono: Consolas, "Courier New", monospace;
  --max-width: 1040px;
}
```

---

## 2. Reusable Component Definitions

1. **`.portal-container`:** Primary 1040px centered portal wrapper with subtle shadow (`box-shadow: 3px 3px 10px rgba(0,0,0,0.15)`).
2. **`.portal-header`:** Classic blue gradient masthead displaying studio title and developer profile link.
3. **`.portal-filter-bar`:** Instant search input field + quick category tab filter buttons.
4. **`.directory-table`:** Dense software archive table featuring alternating row colors (`#fcfbf7` / `#ffffff`) and hover highlighting (`#f0f6ff`).
5. **`.tag-badge`:** Distinct status tags (`.tag-free`, `.tag-pro`, `.tag-enterprise`).
6. **`.btn-dl`:** Beveled software action button with 1px white inset shadow.
