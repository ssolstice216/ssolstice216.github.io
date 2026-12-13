/* SSOLSTICE WEB 1.5 PORTAL INTERACTIVE SEARCH & FILTERING SCRIPT */

(function() {
    let currentCategory = 'all';
    let searchQuery = '';

    window.filterPortalCategory = function(cat, element) {
        currentCategory = cat;
        if (element) {
            document.querySelectorAll('.tab-link').forEach(t => t.classList.remove('active'));
            element.classList.add('active');
        }
        applyPortalFilters();
    };

    window.searchPortal = function() {
        const input = document.getElementById('web15-search-input');
        if (input) {
            searchQuery = input.value.toLowerCase().trim();
        }
        applyPortalFilters();
    };

    function applyPortalFilters() {
        const rows = document.querySelectorAll('.entry-row');
        const sections = document.querySelectorAll('.category-section');
        let totalVisible = 0;

        sections.forEach(sec => {
            const secCat = sec.getAttribute('data-sec-category');
            let secVisible = 0;

            const secRows = sec.querySelectorAll('.entry-row');
            secRows.forEach(row => {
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

        const counterElem = document.getElementById('portal-result-counter');
        if (counterElem) {
            counterElem.textContent = `Showing ${totalVisible} of 21 applications`;
        }
    }

    document.addEventListener('DOMContentLoaded', function() {
        applyPortalFilters();
    });
})();
