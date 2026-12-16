/* FILMKIT CENTRALIZED 18-LOCALE REGISTRY */

(function(root) {
    const LOCALES = [
        { code: 'en-US', tag: 'en-US', name: 'English (US)', nativeName: 'English (US)', dir: 'ltr', default: true },
        { code: 'vi-VN', tag: 'vi-VN', name: 'Vietnamese', nativeName: 'Tiếng Việt', dir: 'ltr' },
        { code: 'ja-JP', tag: 'ja-JP', name: 'Japanese', nativeName: '日本語', dir: 'ltr' },
        { code: 'ko-KR', tag: 'ko-KR', name: 'Korean', nativeName: '한국어', dir: 'ltr' },
        { code: 'zh-CN', tag: 'zh-Hans-CN', name: 'Chinese (Simplified)', nativeName: '简体中文', dir: 'ltr' },
        { code: 'zh-TW', tag: 'zh-Hant-TW', name: 'Chinese (Traditional)', nativeName: '繁體中文', dir: 'ltr' },
        { code: 'fr-FR', tag: 'fr-FR', name: 'French', nativeName: 'Français', dir: 'ltr' },
        { code: 'de-DE', tag: 'de-DE', name: 'German', nativeName: 'Deutsch', dir: 'ltr' },
        { code: 'es-419', tag: 'es-419', name: 'Spanish', nativeName: 'Español', dir: 'ltr' },
        { code: 'pt-BR', tag: 'pt-BR', name: 'Portuguese (Brazil)', nativeName: 'Português (Brasil)', dir: 'ltr' },
        { code: 'it-IT', tag: 'it-IT', name: 'Italian', nativeName: 'Italiano', dir: 'ltr' },
        { code: 'ru-RU', tag: 'ru-RU', name: 'Russian', nativeName: 'Русский', dir: 'ltr' },
        { code: 'th-TH', tag: 'th-TH', name: 'Thai', nativeName: 'ไทย', dir: 'ltr' },
        { code: 'id-ID', tag: 'id-ID', name: 'Indonesian', nativeName: 'Bahasa Indonesia', dir: 'ltr' },
        { code: 'tr-TR', tag: 'tr-TR', name: 'Turkish', nativeName: 'Türkçe', dir: 'ltr' },
        { code: 'nl-NL', tag: 'nl-NL', name: 'Dutch', nativeName: 'Nederlands', dir: 'ltr' },
        { code: 'pl-PL', tag: 'pl-PL', name: 'Polish', nativeName: 'Polski', dir: 'ltr' },
        { code: 'ar-SA', tag: 'ar-SA', name: 'Arabic', nativeName: 'العربية', dir: 'rtl' }
    ];

    const ALIASES = {
        'en': 'en-US',
        'vi': 'vi-VN',
        'ja': 'ja-JP',
        'ko': 'ko-KR',
        'zh': 'zh-CN',
        'es': 'es-419',
        'pt': 'pt-BR',
        'it': 'it-IT',
        'ru': 'ru-RU',
        'th': 'th-TH',
        'id': 'id-ID',
        'tr': 'tr-TR',
        'nl': 'nl-NL',
        'pl': 'pl-PL',
        'ar': 'ar-SA'
    };

    function normalizeLocale(code) {
        if (!code) return LOCALES[0].code;
        const normalized = ALIASES[code.toLowerCase()] || ALIASES[code] || code;
        const match = LOCALES.find(l => l.code.toLowerCase() === normalized.toLowerCase() || l.tag.toLowerCase() === normalized.toLowerCase());
        return match ? match.code : LOCALES[0].code;
    }

    function getLocaleInfo(code) {
        const canonical = normalizeLocale(code);
        return LOCALES.find(l => l.code === canonical) || LOCALES[0];
    }

    const LocaleRegistry = {
        LOCALES,
        ALIASES,
        normalizeLocale,
        getLocaleInfo
    };

    if (typeof module !== 'undefined' && module.exports) {
        module.exports = LocaleRegistry;
    } else {
        root.LocaleRegistry = LocaleRegistry;
    }
})(typeof window !== 'undefined' ? window : this);
