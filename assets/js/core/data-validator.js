/* SSOLSTICE CORE DATA VALIDATOR MODULE */
(function(root) {
    const VALID_CATEGORIES = ['camera', 'film', 'field', 'reading', 'utility'];

    function validateApplication(app) {
        const errors = [];
        if (!app.id || typeof app.id !== 'string') {
            errors.push('Missing or invalid application ID');
        }
        if (!app.name || typeof app.name !== 'string') {
            errors.push('Missing or invalid application name');
        }
        if (!app.category || !VALID_CATEGORIES.includes(app.category)) {
            errors.push(`Invalid category reference: ${app.category}`);
        }
        if (!app.googlePlayUrl || !app.googlePlayUrl.startsWith('https://play.google.com/store/')) {
            errors.push(`Invalid Google Play URL format: ${app.googlePlayUrl}`);
        }
        return {
            valid: errors.length === 0,
            errors: errors
        };
    }

    function validateDataset(dataset) {
        if (!Array.isArray(dataset) || dataset.length === 0) {
            return { valid: false, errors: ['Dataset must be a non-empty array'] };
        }
        const ids = new Set();
        const errors = [];

        dataset.forEach((app, idx) => {
            const result = validateApplication(app);
            if (!result.valid) {
                errors.push(`App #${idx + 1} (${app.name || 'Unnamed'}): ${result.errors.join(', ')}`);
            }
            if (ids.has(app.id)) {
                errors.push(`Duplicate application ID detected: ${app.id}`);
            }
            ids.add(app.id);
        });

        return {
            valid: errors.length === 0,
            totalApps: dataset.length,
            uniqueIds: ids.size,
            errors: errors
        };
    }

    const DataValidator = {
        validateApplication,
        validateDataset,
        VALID_CATEGORIES
    };

    if (typeof module !== 'undefined' && module.exports) {
        module.exports = DataValidator;
    } else {
        root.DataValidator = DataValidator;
    }
})(typeof window !== 'undefined' ? window : this);
