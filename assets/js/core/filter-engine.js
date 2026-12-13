/* SSOLSTICE FILTER ENGINE MODULE */
(function(root) {
    function filterDataset(dataset, categoryId, searchQuery) {
        let result = dataset.slice();

        if (categoryId && categoryId !== 'all') {
            result = result.filter(app => app.category === categoryId);
        }

        if (searchQuery && typeof searchQuery === 'string') {
            const q = searchQuery.toLowerCase().trim();
            if (q !== '') {
                result = result.filter(app => {
                    return app.name.toLowerCase().includes(q) ||
                           app.description.toLowerCase().includes(q) ||
                           app.packageId.toLowerCase().includes(q);
                });
            }
        }

        return result;
    }

    const FilterEngine = {
        filterDataset
    };

    if (typeof module !== 'undefined' && module.exports) {
        module.exports = FilterEngine;
    } else {
        root.FilterEngine = FilterEngine;
    }
})(typeof window !== 'undefined' ? window : this);
