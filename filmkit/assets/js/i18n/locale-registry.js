/* FILMKIT CENTRALIZED 18-LOCALE REGISTRY */

(function(root) {
    const LOCALES = [
        { code: 'en-US', tag: 'en-US', name: 'English (US)', nativeName: 'English (US)', dir: 'ltr', default: true },
        { code: 'vi', tag: 'vi-VN', name: 'Vietnamese', nativeName: 'Tiếng Việt', dir: 'ltr' },
        { code: 'ja', tag: 'ja-JP', name: 'Japanese', nativeName: '日本語', dir: 'ltr' },
        { code: 'ko', tag: 'ko-KR', name: 'Korean', nativeName: '한국어', dir: 'ltr' },
        { code: 'zh-CN', tag: 'zh-Hans-CN', name: 'Chinese (Simplified)', nativeName: '简体中文', dir: 'ltr' },
        { code: 'zh-TW', tag: 'zh-Hant-TW', name: 'Chinese (Traditional)', nativeName: '繁體中文', dir: 'ltr' },
        { code: 'fr', tag: 'fr-FR', name: 'French', nativeName: 'Français', dir: 'ltr' },
        { code: 'de', tag: 'de-DE', name: 'German', nativeName: 'Deutsch', dir: 'ltr' },
        { code: 'es', tag: 'es-ES', name: 'Spanish', nativeName: 'Español', dir: 'ltr' },
        { code: 'pt-BR', tag: 'pt-BR', name: 'Portuguese (Brazil)', nativeName: 'Português (Brasil)', dir: 'ltr' },
        { code: 'it', tag: 'it-IT', name: 'Italian', nativeName: 'Italiano', dir: 'ltr' },
        { code: 'ru', tag: 'ru-RU', name: 'Russian', nativeName: 'Русский', dir: 'ltr' },
        { code: 'th', tag: 'th-TH', name: 'Thai', nativeName: 'ไทย', dir: 'ltr' },
        { code: 'id', tag: 'id-ID', name: 'Indonesian', nativeName: 'Bahasa Indonesia', dir: 'ltr' },
        { code: 'tr', tag: 'tr-TR', name: 'Turkish', nativeName: 'Türkçe', dir: 'ltr' },
        { code: 'nl', tag: 'nl-NL', name: 'Dutch', nativeName: 'Nederlands', dir: 'ltr' },
        { code: 'pl', tag: 'pl-PL', name: 'Polish', nativeName: 'Polski', dir: 'ltr' },
        { code: 'ar', tag: 'ar-SA', name: 'Arabic', nativeName: 'العربية', dir: 'rtl' }
    ];

    const ALIASES = {
        'en': 'en-US',
        'zh': 'zh-CN',
        'pt': 'pt-BR',
        'vi-VN': 'vi',
        'ja-JP': 'ja',
        'ko-KR': 'ko'
    };

    function normalizeLocale(code) {
        if (!code) return LOCALES[0].code;
        const normalized = ALIASES[code.toLowerCase()] || ALIASES[code] || code;
        const match = LOCALES.find(l => l.code.toLowerCase() === normalized.toLowerCase());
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
