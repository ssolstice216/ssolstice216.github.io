/* SSOLSTICE FRUTIGER CORPORATE SEARCH & FILTER ENGINE */

(function() {
    let currentCategory = 'all';
    let searchQuery = '';

    window.filterCorporateCategory = function(cat, element) {
        currentCategory = cat;
        if (element) {
            document.querySelectorAll('.corp-nav-tab').forEach(el => el.classList.remove('active'));
            element.classList.add('active');
        }
        applyCorporateFilters();
    };

    window.searchCorporate = function() {
        const input = document.getElementById('corp-search-input');
        if (input) {
            searchQuery = input.value.toLowerCase().trim();
        }
        applyCorporateFilters();
    };

    function applyCorporateFilters() {
        const sections = document.querySelectorAll('.corp-showcase-section');
        let totalVisible = 0;

        sections.forEach(sec => {
            const secCat = sec.getAttribute('data-sec-category');
            let secVisible = 0;

            const rows = sec.querySelectorAll('.corp-product-row');
            rows.forEach(row => {
                const searchData = row.getAttribute('data-search').toLowerCase();
                const matchesCat = (currentCategory === 'all' || currentCategory === secCat);
                const matchesQuery = (searchQuery === '' || searchData.includes(searchQuery));

                if (matchesCat && matchesQuery) {
                    row.style.display = 'flex';
                    secVisible++;
                    totalVisible++;
                } else {
                    row.style.display = 'none';
                }
            });

            if (secVisible > 0) {
                sec.style.display = 'block';
            } else {
                sec.style.display = 'none';
            }
        });

        const counterElem = document.getElementById('corp-result-counter');
        if (counterElem) {
            counterElem.textContent = `Showing ${totalVisible} of 21 applications`;
        }
    }

    document.addEventListener('DOMContentLoaded', function() {
        applyCorporateFilters();
    });
})();
