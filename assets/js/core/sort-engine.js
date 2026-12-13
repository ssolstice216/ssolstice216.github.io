/* SSOLSTICE SORT ENGINE MODULE */
(function(root) {
    function sortDataset(dataset, sortMode) {
        const copy = dataset.slice();
        switch (sortMode) {
            case 'name-asc':
                return copy.sort((a, b) => a.name.localeCompare(b.name));
            case 'name-desc':
                return copy.sort((a, b) => b.name.localeCompare(a.name));
            case 'category':
                return copy.sort((a, b) => a.category.localeCompare(b.category));
            case 'default':
            default:
                return copy;
        }
    }

    const SortEngine = {
        sortDataset
    };

    if (typeof module !== 'undefined' && module.exports) {
        module.exports = SortEngine;
    } else {
        root.SortEngine = SortEngine;
    }
})(typeof window !== 'undefined' ? window : this);
