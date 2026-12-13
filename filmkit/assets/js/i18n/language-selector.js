/* FILMKIT FOOTER LANGUAGE SELECTOR COMPONENT */

(function(root) {
    function initLanguageSelector() {
        const selectElem = document.getElementById('fk-language-select');
        if (!selectElem) return;

        const locales = root.LocaleRegistry ? root.LocaleRegistry.LOCALES : [];
        selectElem.innerHTML = '';

        locales.forEach(l => {
            const opt = document.createElement('option');
            opt.value = l.code;
            opt.textContent = l.nativeName;
            selectElem.appendChild(opt);
        });

        const activeLocale = root.LocalizationService ? root.LocalizationService.getCurrentLocale() : 'en-US';
        selectElem.value = activeLocale;

        selectElem.addEventListener('change', function() {
            if (root.LocalizationService) {
                root.LocalizationService.changeLanguage(this.value);
            }
        });
    }

    window.changeWebsiteLanguage = function(localeCode) {
        if (root.LocalizationService) {
            root.LocalizationService.changeLanguage(localeCode);
        }
    };

    document.addEventListener('DOMContentLoaded', function() {
        initLanguageSelector();
    });
})(typeof window !== 'undefined' ? window : this);
