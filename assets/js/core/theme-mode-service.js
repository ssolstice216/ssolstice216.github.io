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

        // Update toggle element icon + text if available
        const toggleBtn = document.getElementById('theme-toggle-btn');
        if (toggleBtn) {
            toggleBtn.innerHTML = targetMode === 'dark' ? '☀️ Light' : '🌙 Dark';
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
