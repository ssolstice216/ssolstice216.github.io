/* SSOLSTICE CENTRALIZED CATEGORY SERVICE */
(function(root) {
    const CATEGORY_DEFINITIONS = [
        { id: 'all', name: 'All Software', virtual: true },
        { id: 'camera', name: 'Camera & Photography', virtual: false },
        { id: 'film', name: 'Film & Retro', virtual: false },
        { id: 'field', name: 'Field & Survey', virtual: false },
        { id: 'reading', name: 'Reading & Media', virtual: false },
        { id: 'utility', name: 'Utilities & Security', virtual: false }
    ];

    function getCategories() {
        return CATEGORY_DEFINITIONS.slice();
    }

    function getCategoryById(id) {
        return CATEGORY_DEFINITIONS.find(cat => cat.id === id) || null;
    }

    function getCategoryCounts(dataset) {
        const counts = { all: dataset.length, camera: 0, film: 0, field: 0, reading: 0, utility: 0 };
        dataset.forEach(app => {
            if (counts[app.category] !== undefined) {
                counts[app.category]++;
            }
        });
        return counts;
    }

    const CategoryService = {
        getCategories,
        getCategoryById,
        getCategoryCounts,
        CATEGORY_DEFINITIONS
    };

    if (typeof module !== 'undefined' && module.exports) {
        module.exports = CategoryService;
    } else {
        root.CategoryService = CategoryService;
    }
})(typeof window !== 'undefined' ? window : this);
