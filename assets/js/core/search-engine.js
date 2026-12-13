/* SSOLSTICE SEARCH ENGINE MODULE */
(function(root) {
    function searchApplications(dataset, query) {
        if (!query || typeof query !== 'string') {
            return dataset.slice();
        }
        const q = query.toLowerCase().trim();
        if (q === '') {
            return dataset.slice();
        }

        return dataset.filter(app => {
            const matchName = app.name.toLowerCase().includes(q);
            const matchDesc = app.description.toLowerCase().includes(q);
            const matchPackage = app.packageId.toLowerCase().includes(q);
            const matchCategory = app.category.toLowerCase().includes(q);
            return matchName || matchDesc || matchPackage || matchCategory;
        });
    }

    const SearchEngine = {
        searchApplications
    };

    if (typeof module !== 'undefined' && module.exports) {
        module.exports = SearchEngine;
    } else {
        root.SearchEngine = SearchEngine;
    }
})(typeof window !== 'undefined' ? window : this);
