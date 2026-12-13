/* SSOLSTICE AUTHORITATIVE FILMKIT PRODUCT CONTENT MODEL */
(function(root) {
    const FILMKIT_PRODUCT_MODEL = {
        id: "filmkit",
        name: "FILMKIT",
        fullTitle: "FILMKIT — Modular Analog Film Camera",
        packageId: "com.ssolstice.camera.filmkit",
        category: "film",
        pricing: "FREE / PRO",
        tagClass: "tag-freepro",
        icon: "icon_filroll.webp",
        googlePlayUrl: "https://play.google.com/store/apps/dev?id=4762229976399806756",
        headline: "BUILD YOUR CAMERA. FIND YOUR FILM.",
        subhead: "A photography-first mobile instrument combining modular camera bodies, optical lenses, classic film emulsions, and authentic chemistry.",
        description: "FILMKIT is a modular analog camera experience for Android creators. Combine 12 physical camera bodies, 32 precision optical lenses, 100 chemical film emulsions, 40 optical color filters, and 6 physical imperfection controls.",
        specs: {
            bodies: 12,
            lenses: 32,
            filmStocks: 100,
            filters: 40,
            imperfections: 6
        },
        sections: [
            { id: "intro", title: "Product Introduction" },
            { id: "showcase", title: "Photography Showcase" },
            { id: "system", title: "The Modular Camera System" },
            { id: "screenshots", title: "Interface & Viewfinder" },
            { id: "gallery", title: "Shot on FILMKIT" },
            { id: "download", title: "Product Information & Download" }
        ],
        sampleGallery: [
            { caption: "FILMKIT Rangefinder // Gold 200 Emulation", image: "preview.jpg" },
            { caption: "FILMKIT SLR // Tri-X 400 B&W Mono", image: "preview.jpg" },
            { caption: "FILMKIT Medium Format // Portra 160", image: "preview.jpg" }
        ]
    };

    function getFilmkitData() {
        return Object.assign({}, FILMKIT_PRODUCT_MODEL);
    }

    const FilmkitData = {
        getFilmkitData,
        FILMKIT_PRODUCT_MODEL
    };

    if (typeof module !== 'undefined' && module.exports) {
        module.exports = FilmkitData;
    } else {
        root.FilmkitData = FilmkitData;
    }
})(typeof window !== 'undefined' ? window : this);
