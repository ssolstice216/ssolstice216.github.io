/* SSOLSTICE WEBSITE SKIN SWITCHER ENGINE & PERSISTENCE */
(function() {
    const SKIN_KEY = 'ssolstice.website.skin';
    const VALID_SKINS = [
        'classic-portal',
        'web-15',
        'frutiger-metro',
        'frutiger-corporate',
        'y2k-futurism',
        'neo-geocities',
        'neo-web-10',
        'japanese-tech-retro',
        'digital-industrial'
    ];

    // Apply saved skin immediately to avoid flash of default skin
    const savedSkin = localStorage.getItem(SKIN_KEY);
    if (savedSkin && VALID_SKINS.includes(savedSkin)) {
        document.documentElement.setAttribute('data-skin', savedSkin);
    } else {
        document.documentElement.setAttribute('data-skin', 'classic-portal');
    }

    // Expose global functions for Footer Select & Reset button
    window.changeWebsiteSkin = function(skinId) {
        if (!VALID_SKINS.includes(skinId)) {
            skinId = 'classic-portal';
        }
        document.documentElement.setAttribute('data-skin', skinId);
        try {
            localStorage.setItem(SKIN_KEY, skinId);
        } catch (e) {}

        const selectElem = document.getElementById('global-skin-select');
        if (selectElem) {
            selectElem.value = skinId;
        }
    };

    window.resetWebsiteSkin = function() {
        window.changeWebsiteSkin('classic-portal');
    };

    // Synchronize select control on load
    document.addEventListener('DOMContentLoaded', function() {
        const currentSkin = document.documentElement.getAttribute('data-skin') || 'classic-portal';
        const selectElem = document.getElementById('global-skin-select');
        if (selectElem) {
            selectElem.value = currentSkin;
        }
    });
})();
