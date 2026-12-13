/* SSOLSTICE JAPANESE TECH RETRO CATALOGUE FILTER & SEARCH ENGINE */

(function() {
    let currentCategory = 'all';
    let searchQuery = '';

    window.filterCatalogueNav = function(cat, element) {
        currentCategory = cat;
        if (element) {
            document.querySelectorAll('.jp-nav-item').forEach(el => el.classList.remove('active'));
            element.classList.add('active');
        }
        applyCatalogueFilters();
    };

    window.searchCatalogue = function() {
        const input = document.getElementById('jp-search-input');
        if (input) {
            searchQuery = input.value.toLowerCase().trim();
        }
        applyCatalogueFilters();
    };

    function applyCatalogueFilters() {
        const sections = document.querySelectorAll('.jp-category-block');
        let totalVisible = 0;

        sections.forEach(sec => {
            const secCat = sec.getAttribute('data-sec-category');
            let secVisible = 0;

            const cards = sec.querySelectorAll('.jp-product-card');
            cards.forEach(card => {
                const searchData = card.getAttribute('data-search').toLowerCase();
                const matchesCat = (currentCategory === 'all' || currentCategory === secCat);
                const matchesQuery = (searchQuery === '' || searchData.includes(searchQuery));

                if (matchesCat && matchesQuery) {
                    card.style.display = 'flex';
                    secVisible++;
                    totalVisible++;
                } else {
                    card.style.display = 'none';
                }
            });

            if (secVisible > 0) {
                sec.style.display = 'block';
            } else {
                sec.style.display = 'none';
            }
        });

        const breadcrumbCatElem = document.getElementById('jp-breadcrumb-cat');
        if (breadcrumbCatElem) {
            breadcrumbCatElem.textContent = currentCategory.toUpperCase();
        }
    }

    document.addEventListener('DOMContentLoaded', function() {
        applyCatalogueFilters();
    });
})();
