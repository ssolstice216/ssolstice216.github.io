/* SSOLSTICE CENTRALIZED STATE STORE (NATIVE JS) */
(function(root) {
    let state = {
        activeStyle: 'classic-portal',
        query: '',
        categoryId: 'all',
        sortBy: 'default',
        selectedAppId: 'wtfc-camera'
    };

    const listeners = new Set();

    function getState() {
        return Object.assign({}, state);
    }

    function notify() {
        listeners.forEach(fn => {
            try { fn(getState()); } catch (e) { console.error('Store listener error:', e); }
        });
    }

    function subscribe(listener) {
        if (typeof listener === 'function') {
            listeners.add(listener);
        }
        return function unsubscribe() {
            listeners.delete(listener);
        };
    }

    function setState(newState) {
        state = Object.assign({}, state, newState);
        notify();
    }

    function setQuery(query) {
        if (typeof query === 'string' && query !== state.query) {
            setState({ query: query.trim() });
        }
    }

    function setCategory(categoryId) {
        if (typeof categoryId === 'string' && categoryId !== state.categoryId) {
            setState({ categoryId: categoryId });
        }
    }

    function setSort(sortBy) {
        if (typeof sortBy === 'string' && sortBy !== state.sortBy) {
            setState({ sortBy: sortBy });
        }
    }

    function selectApplication(appId) {
        if (appId !== state.selectedAppId) {
            setState({ selectedAppId: appId });
        }
    }

    function setActiveStyle(styleId) {
        if (styleId !== state.activeStyle) {
            if (root.PreferenceService) {
                root.PreferenceService.saveStyleId(styleId);
            }
            setState({ activeStyle: styleId });
        }
    }

    function clearFilters() {
        setState({ query: '', categoryId: 'all', sortBy: 'default' });
    }

    function resetState() {
        const defaultStyle = root.PreferenceService ? root.PreferenceService.resetStyleId() : 'classic-portal';
        setState({
            activeStyle: defaultStyle,
            query: '',
            categoryId: 'all',
            sortBy: 'default',
            selectedAppId: 'wtfc-camera'
        });
    }

    const AppStore = {
        getState,
        subscribe,
        setQuery,
        setCategory,
        setSort,
        selectApplication,
        setActiveStyle,
        clearFilters,
        resetState
    };

    if (typeof module !== 'undefined' && module.exports) {
        module.exports = AppStore;
    } else {
        root.AppStore = AppStore;
    }
})(typeof window !== 'undefined' ? window : this);
