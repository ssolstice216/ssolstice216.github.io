/* FILMKIT MINIMAL EDITORIAL LANGUAGE SELECTOR COMPONENT */

(function(root) {
    const globeSvg = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align: middle; margin-right: 5px;"><circle cx="12" cy="12" r="10"></circle><line x1="2" y1="12" x2="22" y2="12"></line><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"></path></svg>';
    const chevronSvg = '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align: middle; margin-left: 4px; opacity: 0.7;"><polyline points="6 9 12 15 18 9"></polyline></svg>';

    function initLanguageSelector() {
        const container = document.getElementById('fk-language-container');
        const selectElem = document.getElementById('fk-language-select');

        const locales = root.LocaleRegistry ? root.LocaleRegistry.LOCALES : [];
        const activeLocaleCode = root.LocalizationService ? root.LocalizationService.getCurrentLocale() : 'en-US';
        const activeLocale = locales.find(l => l.code === activeLocaleCode) || locales[0] || { code: 'en-US', nativeName: 'English (US)' };

        // Handle custom dropdown container if present
        if (container) {
            container.innerHTML = '';
            container.className = 'fk-lang-dropdown-wrapper';

            const btn = document.createElement('button');
            btn.type = 'button';
            btn.className = 'fk-lang-trigger-btn';
            btn.setAttribute('aria-expanded', 'false');
            btn.setAttribute('aria-label', 'Select Language');
            btn.innerHTML = `${globeSvg}<span>${activeLocale.nativeName}</span>${chevronSvg}`;

            const menu = document.createElement('div');
            menu.className = 'fk-lang-menu';

            locales.forEach(l => {
                const isSelected = l.code === activeLocale.code;
                const item = document.createElement('button');
                item.type = 'button';
                item.className = `fk-lang-menu-item${isSelected ? ' selected' : ''}`;
                item.innerHTML = `<span>${l.nativeName}</span>${isSelected ? '<span class="fk-lang-check">✓</span>' : ''}`;

                item.addEventListener('click', function(e) {
                    e.stopPropagation();
                    menu.classList.remove('open');
                    btn.setAttribute('aria-expanded', 'false');
                    if (root.LocalizationService) {
                        root.LocalizationService.changeLanguage(l.code);
                    }
                });

                menu.appendChild(item);
            });

            btn.addEventListener('click', function(e) {
                e.stopPropagation();
                const isOpen = menu.classList.contains('open');
                closeAllLangMenus();
                if (!isOpen) {
                    menu.classList.add('open');
                    btn.setAttribute('aria-expanded', 'true');
                }
            });

            container.appendChild(btn);
            container.appendChild(menu);
        }

        // Keep native fallback select element synced if present
        if (selectElem) {
            selectElem.innerHTML = '';
            locales.forEach(l => {
                const opt = document.createElement('option');
                opt.value = l.code;
                opt.textContent = l.nativeName;
                selectElem.appendChild(opt);
            });
            selectElem.value = activeLocale.code;
            selectElem.onchange = function() {
                if (root.LocalizationService) {
                    root.LocalizationService.changeLanguage(this.value);
                }
            };
        }
    }

    function syncLanguageSelector(localeCode) {
        const locales = root.LocaleRegistry ? root.LocaleRegistry.LOCALES : [];
        const activeLocaleCode = localeCode || (root.LocalizationService ? root.LocalizationService.getCurrentLocale() : null) || (root.LocalePreferences ? root.LocalePreferences.getSavedLocale() : 'en-US');
        const activeLocale = locales.find(l => l.code === activeLocaleCode || l.slug === activeLocaleCode) || locales[0] || { code: 'en-US', nativeName: 'English (US)' };

        const btn = document.querySelector('.fk-lang-trigger-btn span');
        if (btn) {
            btn.textContent = activeLocale.nativeName;
        }

        document.querySelectorAll('.fk-lang-menu-item').forEach((item, idx) => {
            const loc = locales[idx];
            if (loc) {
                const isSelected = loc.code === activeLocale.code;
                if (isSelected) {
                    item.classList.add('selected');
                    if (!item.querySelector('.fk-lang-check')) {
                        item.insertAdjacentHTML('beforeend', '<span class="fk-lang-check">✓</span>');
                    }
                } else {
                    item.classList.remove('selected');
                    const check = item.querySelector('.fk-lang-check');
                    if (check) check.remove();
                }
            }
        });

        const selectElem = document.getElementById('fk-language-select');
        if (selectElem) {
            selectElem.value = activeLocale.code;
        }
    }

    function closeAllLangMenus() {
        document.querySelectorAll('.fk-lang-menu.open').forEach(m => {
            m.classList.remove('open');
            const btn = m.previousElementSibling;
            if (btn) btn.setAttribute('aria-expanded', 'false');
        });
    }

    document.addEventListener('click', closeAllLangMenus);
    document.addEventListener('keydown', function(e) {
        if (e.key === 'Escape') closeAllLangMenus();
    });

    window.addEventListener('filmkitLanguageChanged', function(e) {
        const loc = e.detail ? e.detail.locale : null;
        syncLanguageSelector(loc);
    });

    window.changeWebsiteLanguage = function(localeCode) {
        if (root.LocalizationService) {
            root.LocalizationService.changeLanguage(localeCode);
        }
    };

    document.addEventListener('DOMContentLoaded', function() {
        initLanguageSelector();
        syncLanguageSelector();
    });
})(typeof window !== 'undefined' ? window : this);
