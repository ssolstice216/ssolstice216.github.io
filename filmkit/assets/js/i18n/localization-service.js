/* FILMKIT LOCALIZATION SERVICE (DICTIONARY LOADER & DOM APPLIER) */

(function(root) {
    let currentLocale = 'en-US';
    let currentTranslations = {};

    function getNestedTranslation(obj, path) {
        return path.split('.').reduce((prev, curr) => (prev && prev[curr] !== undefined) ? prev[curr] : null, obj);
    }

    async function loadLocale(localeCode) {
        const canonical = root.LocaleRegistry ? root.LocaleRegistry.normalizeLocale(localeCode) : localeCode;
        currentLocale = canonical;

        // Path resolution helper for root/subfolder access
        const basePath = window.location.pathname.includes('/filmkit/') ? '' : 'filmkit/';
        const jsonPath = `${basePath}assets/locales/${canonical}.json`;

        try {
            const resp = await fetch(jsonPath);
            if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
            currentTranslations = await resp.json();
        } catch (e) {
            console.warn(`[FILMKIT i18n] Failed to load ${jsonPath}, falling back to en-US`, e);
            if (canonical !== 'en-US') {
                return loadLocale('en-US');
            }
        }

        applyTranslations();
        updateDocumentMetadata();
    }

    function applyTranslations() {
        const elements = document.querySelectorAll('[data-i18n]');
        elements.forEach(el => {
            const key = el.getAttribute('data-i18n');
            const translation = getNestedTranslation(currentTranslations, key);
            if (translation) {
                if (el.tagName === 'INPUT' || el.tagName === 'TEXTAREA') {
                    el.placeholder = translation;
                } else {
                    el.innerHTML = translation;
                }
            }
        });
    }

    function updateDocumentMetadata() {
        const info = root.LocaleRegistry ? root.LocaleRegistry.getLocaleInfo(currentLocale) : { dir: 'ltr' };
        document.documentElement.setAttribute('lang', currentLocale);
        document.documentElement.setAttribute('dir', info.dir || 'ltr');

        if (info.dir === 'rtl') {
            document.body.classList.add('rtl-layout');
        } else {
            document.body.classList.remove('rtl-layout');
        }
    }

    function changeLanguage(localeCode) {
        const norm = root.LocalePreferences ? root.LocalePreferences.saveLocale(localeCode) : localeCode;

        // Update URL parameter ?lang= without reload if supported
        try {
            const url = new URL(window.location.href);
            url.searchParams.set('lang', norm);
            window.history.replaceState({}, '', url.toString());
        } catch (e) {}

        loadLocale(norm);
    }

    function getCurrentLocale() {
        return currentLocale;
    }

    function getTranslation(key) {
        return getNestedTranslation(currentTranslations, key);
    }

    const LocalizationService = {
        loadLocale,
        changeLanguage,
        getCurrentLocale,
        getTranslation,
        applyTranslations
    };

    if (typeof module !== 'undefined' && module.exports) {
        module.exports = LocalizationService;
    } else {
        root.LocalizationService = LocalizationService;
    }

    document.addEventListener('DOMContentLoaded', function() {
        const initialLocale = root.LocalePreferences ? root.LocalePreferences.getSavedLocale() : 'en-US';
        loadLocale(initialLocale);
    });
})(typeof window !== 'undefined' ? window : this);
