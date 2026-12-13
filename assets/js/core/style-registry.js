/* SSOLSTICE STYLE REGISTRY MODULE (9 STABLE STYLE IDS & ALIASES) */
(function(root) {
    const ALIASES = {
        'neo-web-1': 'neo-web-10',
        'geocities': 'neo-geocities',
        'y2k': 'y2k-futurism',
        'japanese-tech-retro': 'japanese-tech'
    };

    const STYLES = [
        {
            id: 'classic-portal',
            name: 'Classic Software Portal (Default)',
            description: 'Windows XP era beige directory table with left category sidebar.',
            default: true
        },
        {
            id: 'web-15',
            name: 'Web 1.5 Internet Portal',
            description: 'Transitional 2002–2006 3-column discovery portal with compact list entries.',
            default: false
        },
        {
            id: 'frutiger-metro',
            name: 'Frutiger Metro',
            description: '2005–2010 vector hero banner & asymmetric bento grid mosaic cards.',
            default: false
        },
        {
            id: 'frutiger-corporate',
            name: 'Frutiger Corporate',
            description: '2003–2010 corporate technology ecosystem with promo hero & product family rows.',
            default: false
        },
        {
            id: 'y2k-futurism',
            name: 'Y2K Futurism',
            description: '1997–2004 metallic silver digital terminal shell with capsule buttons.',
            default: false
        },
        {
            id: 'neo-geocities',
            name: 'Neo-GeoCities',
            description: '1996–2003 handcrafted personal homepage with space starfield & 88x31 badges.',
            default: false
        },
        {
            id: 'neo-web-10',
            name: 'Neo-Web 1.0',
            description: 'Minimal academic document index with Times New Roman serif & inline blue text links.',
            default: false
        },
        {
            id: 'japanese-tech',
            name: 'Japanese Tech Retro',
            description: '1998–2008 Sony/Canon camera equipment catalogue with 104px display areas & red section numbers.',
            default: false
        },
        {
            id: 'digital-industrial',
            name: 'Digital Industrial',
            description: 'Pro optics equipment workspace with dark graphite background & amber telemetry.',
            default: false
        }
    ];

    function normalizeStyleId(id) {
        if (!id) return STYLES[0].id;
        const canonical = ALIASES[id] || id;
        return STYLES.some(s => s.id === canonical) ? canonical : STYLES[0].id;
    }

    function getRegisteredStyles() {
        return STYLES.slice();
    }

    function getStyleById(id) {
        const canonical = normalizeStyleId(id);
        return STYLES.find(s => s.id === canonical) || STYLES[0];
    }

    function isValidStyleId(id) {
        const canonical = ALIASES[id] || id;
        return STYLES.some(s => s.id === canonical);
    }

    const StyleRegistry = {
        getRegisteredStyles,
        getStyleById,
        isValidStyleId,
        normalizeStyleId,
        STYLES,
        ALIASES
    };

    if (typeof module !== 'undefined' && module.exports) {
        module.exports = StyleRegistry;
    } else {
        root.StyleRegistry = StyleRegistry;
    }
})(typeof window !== 'undefined' ? window : this);
