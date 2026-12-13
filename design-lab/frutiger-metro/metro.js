/* SSOLSTICE FRUTIGER METRO SEARCH & FILTER ENGINE */

(function() {
    let currentCategory = 'all';
    let searchQuery = '';

    window.filterMetroCategory = function(cat, element) {
        currentCategory = cat;
        if (element) {
            document.querySelectorAll('.metro-nav-tab').forEach(el => el.classList.remove('active'));
            element.classList.add('active');
        }
        applyMetroFilters();
    };

    window.searchMetro = function() {
        const input = document.getElementById('metro-search-input');
        if (input) {
            searchQuery = input.value.toLowerCase().trim();
        }
        applyMetroFilters();
    };

    function applyMetroFilters() {
        const blocks = document.querySelectorAll('.metro-collection-block');
        let totalVisible = 0;

        blocks.forEach(block => {
            const secCat = block.getAttribute('data-sec-category');
            let secVisible = 0;

            const strips = block.querySelectorAll('.metro-product-strip');
            strips.forEach(strip => {
                const searchData = strip.getAttribute('data-search').toLowerCase();
                const matchesCat = (currentCategory === 'all' || currentCategory === secCat);
                const matchesQuery = (searchQuery === '' || searchData.includes(searchQuery));

                if (matchesCat && matchesQuery) {
                    strip.style.display = 'flex';
                    secVisible++;
                    totalVisible++;
                } else {
                    strip.style.display = 'none';
                }
            });

            if (secVisible > 0) {
                block.style.display = 'block';
            } else {
                block.style.display = 'none';
            }
        });

        const counterElem = document.getElementById('metro-result-counter');
        if (counterElem) {
            counterElem.textContent = `Showing ${totalVisible} of 21 applications`;
        }
    }

    document.addEventListener('DOMContentLoaded', function() {
        applyMetroFilters();
    });
})();
