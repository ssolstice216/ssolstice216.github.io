/* SSOLSTICE PRODUCTION MULTI-LAYOUT ENGINE (PHASE 09.C PRODUCTION ACTIVATION) */

(function() {
    let currentStyleId = 'classic-portal';

    const RENDERER_MAP = {
        'classic-portal': window.ClassicPortalRenderer,
        'neo-web-10': window.NeoWeb10Renderer,
        'neo-web-1': window.NeoWeb10Renderer,
        'neo-geocities': window.NeoGeoCitiesRenderer,
        'web-15': window.Web15Renderer,
        'japanese-tech': window.JapaneseTechRenderer,
        'japanese-tech-retro': window.JapaneseTechRenderer,
        'frutiger-corporate': window.FrutigerCorporateRenderer,
        'frutiger-metro': window.FrutigerMetroRenderer,
        'y2k-futurism': window.Y2KFuturismRenderer,
        'digital-industrial': window.DigitalIndustrialRenderer
    };

    let activeRenderer = null;

    // Resolve initial saved preference
    if (window.PreferenceService) {
        currentStyleId = window.PreferenceService.getSavedStyleId();
    }
    document.documentElement.setAttribute('data-skin', currentStyleId);

    function getContext() {
        const state = window.AppStore ? window.AppStore.getState() : {};
        const apps = window.Selectors ? window.Selectors.selectVisibleApplications(state) : (window.AppRepository ? window.AppRepository.getAllApplications() : []);
        return {
            styleId: currentStyleId,
            apps: apps,
            totalCount: apps.length,
            store: window.AppStore,
            selectors: window.Selectors
        };
    }

    // MAIN RENDER CONTROLLER
    window.renderLayout = function() {
        const root = document.getElementById('directory-content-root');
        if (!root) return;

        const targetStyle = window.StyleRegistry ? window.StyleRegistry.normalizeStyleId(currentStyleId) : currentStyleId;
        const targetRenderer = RENDERER_MAP[targetStyle] || window.ClassicPortalRenderer;

        if (activeRenderer && activeRenderer !== targetRenderer && activeRenderer.unmount) {
            activeRenderer.unmount(root);
        }

        activeRenderer = targetRenderer;
        if (activeRenderer && activeRenderer.mount) {
            activeRenderer.mount(root, getContext());
        }

        const countElem = document.getElementById('result-count');
        if (countElem && window.Selectors) {
            countElem.textContent = `Showing ${window.Selectors.selectResultCount()} of 21 applications`;
        }
    };

    // Public API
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

        window.renderLayout();
    };

    window.resetWebsiteStyle = function() {
        window.changeWebsiteStyle('classic-portal');
    };

    // Backwards Compatibility Aliases
    window.changeWebsiteSkin = window.changeWebsiteStyle;
    window.changeWebsiteLayout = window.changeWebsiteStyle;
    window.resetWebsiteSkin = window.resetWebsiteStyle;
    window.resetWebsiteLayout = window.resetWebsiteStyle;

    window.filterDirectory = function() {
        const queryElem = document.getElementById('portal-search');
        if (queryElem && window.AppStore) {
            window.AppStore.setQuery(queryElem.value.trim());
        }
        window.renderLayout();
    };

    window.setCategory = function(cat, btnElement) {
        if (btnElement) {
            document.querySelectorAll('.cat-tab-btn').forEach(b => b.classList.remove('active'));
            btnElement.classList.add('active');
        } else {
            const targetBtn = document.getElementById(`count-${cat}`);
            if (targetBtn) {
                document.querySelectorAll('.cat-tab-btn').forEach(b => b.classList.remove('active'));
                targetBtn.classList.add('active');
            }
        }
        if (window.AppStore) {
            window.AppStore.setCategory(cat);
        }
        window.renderLayout();
    };

    window.updateCategoryCounts = function() {
        if (window.Selectors) {
            const counts = window.Selectors.selectCategoryCounts();
            const elemAll = document.getElementById('count-all');
            if (elemAll) elemAll.textContent = `All Software (${counts.all || 21})`;
            const elemCam = document.getElementById('count-camera');
            if (elemCam) elemCam.textContent = `Camera & Photography (${counts.camera || 9})`;
            const elemFilm = document.getElementById('count-film');
            if (elemFilm) elemFilm.textContent = `Film & Retro (${counts.film || 6})`;
            const elemField = document.getElementById('count-field');
            if (elemField) elemField.textContent = `Field & Survey (${counts.field || 1})`;
            const elemRead = document.getElementById('count-reading');
            if (elemRead) elemRead.textContent = `Reading & Media (${counts.reading || 2})`;
            const elemUtil = document.getElementById('count-utility');
            if (elemUtil) elemUtil.textContent = `Utilities & Security (${counts.utility || 3})`;
        }
    };

    document.addEventListener('DOMContentLoaded', function() {
        window.updateCategoryCounts();
        window.renderLayout();

        const selectElem = document.getElementById('global-skin-select');
        if (selectElem) selectElem.value = currentStyleId;
    });
})();
