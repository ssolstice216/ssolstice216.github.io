/* FILMKIT LOCALIZATION SERVICE (FILE:// & HTTP SAFE ENGINE) */

(function(root) {
    let currentLocale = 'en-US';
    let currentTranslations = {};

    function getNestedTranslation(obj, path) {
        if (!obj || !path) return null;
        return path.split('.').reduce((prev, curr) => (prev && prev[curr] !== undefined) ? prev[curr] : null, obj);
    }

    function loadLocaleSync(localeCode) {
        const canonical = root.LocaleRegistry ? root.LocaleRegistry.normalizeLocale(localeCode) : localeCode;
        currentLocale = canonical;

        if (root.FilmkitLocalesBundle) {
            currentTranslations = root.FilmkitLocalesBundle.getTranslationData(canonical);
        } else {
            console.warn(`[FILMKIT i18n] Locales bundle not loaded for ${canonical}`);
            currentTranslations = {};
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

        // Trigger custom event for external components (like PhotoViewer)
        try {
            window.dispatchEvent(new CustomEvent('filmkitLanguageChanged', { detail: { locale: currentLocale } }));
        } catch (e) {}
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

        loadLocaleSync(norm);
    }

    function getCurrentLocale() {
        return currentLocale;
    }

    function getTranslation(key) {
        return getNestedTranslation(currentTranslations, key);
    }

    const LocalizationService = {
        loadLocale: loadLocaleSync,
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
        loadLocaleSync(initialLocale);
    });
})(typeof window !== 'undefined' ? window : this);
