/* SSOLSTICE LOCALSTORAGE PREFERENCE SERVICE */
(function(root) {
    const STORAGE_KEY = 'ssolstice.website.skin';
    const ALT_STORAGE_KEY = 'ssolstice.website.layout';
    const DEFAULT_STYLE_ID = 'classic-portal';

    function getSavedStyleId() {
        try {
            const saved = localStorage.getItem(STORAGE_KEY) || localStorage.getItem(ALT_STORAGE_KEY);
            if (saved && root.StyleRegistry && root.StyleRegistry.isValidStyleId(saved)) {
                return saved;
            }
        } catch (e) {}
        return DEFAULT_STYLE_ID;
    }

    function saveStyleId(styleId) {
        if (!root.StyleRegistry || !root.StyleRegistry.isValidStyleId(styleId)) {
            styleId = DEFAULT_STYLE_ID;
        }
        try {
            localStorage.setItem(STORAGE_KEY, styleId);
            localStorage.setItem(ALT_STORAGE_KEY, styleId);
        } catch (e) {}
        return styleId;
    }

    function resetStyleId() {
        return saveStyleId(DEFAULT_STYLE_ID);
    }

    const PreferenceService = {
        getSavedStyleId,
        saveStyleId,
        resetStyleId,
        STORAGE_KEY
    };

    if (typeof module !== 'undefined' && module.exports) {
        module.exports = PreferenceService;
    } else {
        root.PreferenceService = PreferenceService;
    }
})(typeof window !== 'undefined' ? window : this);
