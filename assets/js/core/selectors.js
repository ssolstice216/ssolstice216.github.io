/* SSOLSTICE DERIVED SELECTORS MODULE */
(function(root) {
    function selectAllApplications() {
        return root.AppRepository ? root.AppRepository.getAllApplications() : [];
    }

    function selectVisibleApplications(state) {
        if (!state) {
            state = root.AppStore ? root.AppStore.getState() : {};
        }
        let apps = selectAllApplications();
        if (root.FilterEngine) {
            apps = root.FilterEngine.filterDataset(apps, state.categoryId, state.query);
        }
        if (root.SortEngine) {
            apps = root.SortEngine.sortDataset(apps, state.sortBy);
        }
        return apps;
    }

    function selectSelectedApplication(state) {
        if (!state) {
            state = root.AppStore ? root.AppStore.getState() : {};
        }
        return root.AppRepository ? root.AppRepository.getApplicationById(state.selectedAppId) : null;
    }

    function selectApplicationCount() {
        return root.AppRepository ? root.AppRepository.getApplicationCount() : 0;
    }

    function selectResultCount(state) {
        return selectVisibleApplications(state).length;
    }

    function selectCategoryCounts() {
        const apps = selectAllApplications();
        return root.CategoryService ? root.CategoryService.getCategoryCounts(apps) : { all: apps.length };
    }

    function selectActiveStyle(state) {
        if (!state) {
            state = root.AppStore ? root.AppStore.getState() : {};
        }
        return state.activeStyle || 'classic-portal';
    }

    const Selectors = {
        selectAllApplications,
        selectVisibleApplications,
        selectSelectedApplication,
        selectApplicationCount,
        selectResultCount,
        selectCategoryCounts,
        selectActiveStyle
    };

    if (typeof module !== 'undefined' && module.exports) {
        module.exports = Selectors;
    } else {
        root.Selectors = Selectors;
    }
})(typeof window !== 'undefined' ? window : this);
