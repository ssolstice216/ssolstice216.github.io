/* SSOLSTICE Y2K FUTURISM TERMINAL SEARCH & FILTER ENGINE */

(function() {
    let currentCategory = 'all';
    let searchQuery = '';

    window.filterY2KCategory = function(cat, element) {
        currentCategory = cat;
        if (element) {
            document.querySelectorAll('.y2k-capsule-btn').forEach(el => el.classList.remove('active'));
            element.classList.add('active');
        }
        applyY2KFilters();
    };

    window.searchY2K = function() {
        const input = document.getElementById('y2k-search-input');
        if (input) {
            searchQuery = input.value.toLowerCase().trim();
        }
        applyY2KFilters();
    };

    function applyY2KFilters() {
        const modules = document.querySelectorAll('.y2k-cat-module');
        let totalVisible = 0;

        modules.forEach(mod => {
            const secCat = mod.getAttribute('data-sec-category');
            let secVisible = 0;

            const entries = mod.querySelectorAll('.y2k-app-entry');
            entries.forEach(entry => {
                const searchData = entry.getAttribute('data-search').toLowerCase();
                const matchesCat = (currentCategory === 'all' || currentCategory === secCat);
                const matchesQuery = (searchQuery === '' || searchData.includes(searchQuery));

                if (matchesCat && matchesQuery) {
                    entry.style.display = 'flex';
                    secVisible++;
                    totalVisible++;
                } else {
                    entry.style.display = 'none';
                }
            });

            if (secVisible > 0) {
                mod.style.display = 'block';
            } else {
                mod.style.display = 'none';
            }
        });

        const counterElem = document.getElementById('y2k-result-counter');
        if (counterElem) {
            counterElem.textContent = `[MATCHES: ${totalVisible} / TOTAL: 21]`;
        }
    }

    document.addEventListener('DOMContentLoaded', function() {
        applyY2KFilters();
    });
})();
