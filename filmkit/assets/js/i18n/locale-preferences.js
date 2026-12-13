/* FILMKIT LOCALE PREFERENCE & DETECTION SERVICE */

(function(root) {
    const STORAGE_KEY = 'filmkit.website.locale';
    const DEFAULT_LOCALE = 'en-US';

    function getURLParamLocale() {
        try {
            const params = new URLSearchParams(window.location.search);
            const lang = params.get('lang');
            if (lang && root.LocaleRegistry) {
                return root.LocaleRegistry.normalizeLocale(lang);
            }
        } catch (e) {}
        return null;
    }

    function getBrowserLocale() {
        try {
            const langs = navigator.languages || [navigator.language || navigator.userLanguage];
            for (let i = 0; i < langs.length; i++) {
                if (langs[i] && root.LocaleRegistry) {
                    const norm = root.LocaleRegistry.normalizeLocale(langs[i]);
                    if (norm !== DEFAULT_LOCALE) return norm;
                }
            }
        } catch (e) {}
        return DEFAULT_LOCALE;
    }

    function getSavedLocale() {
        // Priority: 1. URL parameter ?lang= 2. localStorage 3. Browser language 4. en-US
        const urlLocale = getURLParamLocale();
        if (urlLocale) return urlLocale;

        try {
            const saved = localStorage.getItem(STORAGE_KEY);
            if (saved && root.LocaleRegistry) {
                return root.LocaleRegistry.normalizeLocale(saved);
            }
        } catch (e) {}

        return getBrowserLocale();
    }

    function saveLocale(localeCode) {
        const norm = root.LocaleRegistry ? root.LocaleRegistry.normalizeLocale(localeCode) : localeCode;
        try {
            localStorage.setItem(STORAGE_KEY, norm);
        } catch (e) {}
        return norm;
    }

    const LocalePreferences = {
        getSavedLocale,
        saveLocale,
        STORAGE_KEY
    };

    if (typeof module !== 'undefined' && module.exports) {
        module.exports = LocalePreferences;
    } else {
        root.LocalePreferences = LocalePreferences;
    }
})(typeof window !== 'undefined' ? window : this);
