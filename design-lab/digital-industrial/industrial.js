/* SSOLSTICE DIGITAL INDUSTRIAL WORKSPACE FILTER & INSPECTOR ENGINE */

(function() {
    let currentCategory = 'all';
    let searchQuery = '';

    window.filterIndustrialCategory = function(cat, element) {
        currentCategory = cat;
        if (element) {
            document.querySelectorAll('.ind-nav-tab').forEach(el => el.classList.remove('active'));
            element.classList.add('active');
        }
        applyIndustrialFilters();
    };

    window.searchIndustrial = function() {
        const input = document.getElementById('ind-search-input');
        if (input) {
            searchQuery = input.value.toLowerCase().trim();
        }
        applyIndustrialFilters();
    };

    function applyIndustrialFilters() {
        const sections = document.querySelectorAll('.ind-sec-block');
        let totalVisible = 0;

        sections.forEach(sec => {
            const secCat = sec.getAttribute('data-sec-category');
            let secVisible = 0;

            const cards = sec.querySelectorAll('.ind-card');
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

        const counterElem = document.getElementById('ind-result-counter');
        if (counterElem) {
            counterElem.textContent = `STATUS: ${totalVisible} / 21 UNITS ACTIVE`;
        }
    }

    document.addEventListener('DOMContentLoaded', function() {
        applyIndustrialFilters();
    });
})();
