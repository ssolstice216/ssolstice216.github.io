/* SSOLSTICE GLOBAL DARK/LIGHT MODE THEME SERVICE */

(function(root) {
    const STORAGE_KEY = 'ssolstice.theme.mode';

    function getSystemPreference() {
        if (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) {
            return 'dark';
        }
        return 'light';
    }

    function getSavedThemeMode() {
        try {
            const saved = localStorage.getItem(STORAGE_KEY);
            if (saved === 'dark' || saved === 'light') {
                return saved;
            }
        } catch (e) {}
        return getSystemPreference();
    }

    function applyThemeMode(mode) {
        const targetMode = (mode === 'dark' || mode === 'light') ? mode : getSystemPreference();
        document.documentElement.setAttribute('data-theme', targetMode);

        // Update toggle element icon (monochrome SVG)
        const toggleBtn = document.getElementById('theme-toggle-btn');
        if (toggleBtn) {
            const moonSvg = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path></svg>';
            const sunSvg = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="5"></circle><line x1="12" y1="1" x2="12" y2="3"></line><line x1="12" y1="21" x2="12" y2="23"></line><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"></line><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"></line><line x1="1" y1="12" x2="3" y2="12"></line><line x1="21" y1="12" x2="23" y2="12"></line><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"></line><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"></line></svg>';
            toggleBtn.innerHTML = targetMode === 'dark' ? sunSvg : moonSvg;
            toggleBtn.setAttribute('title', `Switch to ${targetMode === 'dark' ? 'Light' : 'Dark'} Mode`);
            toggleBtn.setAttribute('aria-label', `Switch to ${targetMode === 'dark' ? 'Light' : 'Dark'} Mode`);
        }
        return targetMode;
    }

    function setThemeMode(mode) {
        const applied = applyThemeMode(mode);
        try {
            localStorage.setItem(STORAGE_KEY, applied);
        } catch (e) {}
    }

    function toggleThemeMode() {
        const current = getSavedThemeMode();
        const next = current === 'dark' ? 'light' : 'dark';
        setThemeMode(next);
    }

    // Apply preference immediately on script load to prevent flash of unstyled theme
    const initialMode = getSavedThemeMode();
    applyThemeMode(initialMode);

    // Listen for system theme changes if user has no explicit override
    if (window.matchMedia) {
        window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', function(e) {
            try {
                if (!localStorage.getItem(STORAGE_KEY)) {
                    applyThemeMode(e.matches ? 'dark' : 'light');
                }
            } catch (err) {
                applyThemeMode(e.matches ? 'dark' : 'light');
            }
        });
    }

    const ThemeModeService = {
        getThemeMode: getSavedThemeMode,
        setThemeMode,
        toggleThemeMode,
        applyThemeMode
    };

    if (typeof module !== 'undefined' && module.exports) {
        module.exports = ThemeModeService;
    } else {
        root.ThemeModeService = ThemeModeService;
    }

    document.addEventListener('DOMContentLoaded', function() {
        applyThemeMode(getSavedThemeMode());
    });
})(typeof window !== 'undefined' ? window : this);
