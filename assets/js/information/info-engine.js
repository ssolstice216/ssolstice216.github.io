/* SSOLSTICE INFORMATION PAGES MULTI-STYLE ENGINE */

(function() {
    let currentStyleId = 'classic-portal';

    // 1. Resolve initial saved preference
    if (window.PreferenceService) {
        currentStyleId = window.PreferenceService.getSavedStyleId();
    }

    // Normalize and apply immediately to root html element
    if (window.StyleRegistry) {
        currentStyleId = window.StyleRegistry.normalizeStyleId(currentStyleId);
    }
    document.documentElement.setAttribute('data-skin', currentStyleId);

    // 2. Public API for Information Pages Style Switcher
    window.changeWebsiteStyle = function(styleId) {
        const normalized = window.StyleRegistry ? window.StyleRegistry.normalizeStyleId(styleId) : styleId;
        currentStyleId = normalized;
        document.documentElement.setAttribute('data-skin', normalized);

        if (window.PreferenceService) {
            window.PreferenceService.saveStyleId(normalized);
        }
        if (window.AppStore) {
            window.AppStore.setActiveStyle(normalized);
        }

        const selectElem = document.getElementById('global-skin-select');
        if (selectElem) selectElem.value = normalized;
    };

    window.resetWebsiteStyle = function() {
        window.changeWebsiteStyle('classic-portal');
    };

    // Backwards compatibility aliases
    window.changeWebsiteSkin = window.changeWebsiteStyle;
    window.changeWebsiteLayout = window.changeWebsiteStyle;
    window.resetWebsiteSkin = window.resetWebsiteStyle;
    window.resetWebsiteLayout = window.resetWebsiteStyle;

    // 3. Synchronize select dropdown on DOM ready
    document.addEventListener('DOMContentLoaded', function() {
        const selectElem = document.getElementById('global-skin-select');
        if (selectElem) {
            selectElem.value = currentStyleId;
        }
    });
})();
