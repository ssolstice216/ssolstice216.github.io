/* SSOLSTICE AUTHORITATIVE APPLICATION REPOSITORY */
(function(root) {
    const RAW_APP_DATASET = [
        {
            id: "wtfc-camera",
            name: "WTFC: RAW & Manual Camera",
            packageId: "com.s2.camera",
            category: "camera",
            pricing: "FREE / PRO",
            tagClass: "tag-freepro",
            icon: "wtfc_icon.svg",
            googlePlayUrl: "https://play.google.com/store/apps/details?id=com.s2.camera",
            description: "Free unlimited RAW DNG capture, manual camera controls, video HDR, zebra exposure monitoring & LUT color library."
        },
        {
            id: "filroll-camera",
            name: "FILROLL: Vintage Film Camera",
            packageId: "com.ssolstice.camera",
            category: "film",
            pricing: "FREE",
            tagClass: "tag-free",
            icon: "icon_filroll.webp",
            googlePlayUrl: "https://play.google.com/store/apps/details?id=com.ssolstice.camera",
            description: "Vintage film simulation camera featuring classic 35mm film stocks, grain profiles, and light leaks."
        },
        {
            id: "manual-2",
            name: "Manual 2 - Pro Manual Camera",
            packageId: "com.ssolstice.camera.manual",
            category: "camera",
            pricing: "FREE / PRO",
            tagClass: "tag-freepro",
            icon: "icon_manual.webp",
            googlePlayUrl: "https://play.google.com/store/apps/details?id=com.ssolstice.camera.manual",
            description: "Pure manual exposure control camera for Android photography enthusiasts and professionals."
        },
        {
            id: "dualview-camera",
            name: "Dual Camera & PiP - DualView",
            packageId: "com.ssolstice.dualcamera",
            category: "camera",
            pricing: "FREE",
            tagClass: "tag-free",
            icon: "logo_dualview.webp",
            googlePlayUrl: "https://play.google.com/store/apps/details?id=com.ssolstice.dualcamera",
            description: "Dual camera picture-in-picture recording for simultaneous front and rear camera video capture."
        },
        {
            id: "pixelpocket",
            name: "PixelPocket: Pixel Camera",
            packageId: "com.s2.pixelpocket",
            category: "film",
            pricing: "FREE",
            tagClass: "tag-free",
            icon: "https://play-lh.googleusercontent.com/pcsb/AEecphZpb1jsnUQWWo66vWP_IFroWSorvJAUGXNcYCVX3TsFcW6-LO7u5CSZHCniAkOxCZ0kUcDQQAkhKNhhkCcV4DwQmlenGg=w480-h960-rw",
            googlePlayUrl: "https://play.google.com/store/apps/details?id=com.s2.pixelpocket",
            description: "2-bit pixel camera with retro dithering patterns and 8-bit digital artwork simulation."
        },
        {
            id: "instant-now",
            name: "Instant.now: Instant Camera",
            packageId: "com.s2.instant.camera",
            category: "film",
            pricing: "FREE",
            tagClass: "tag-free",
            icon: "https://play-lh.googleusercontent.com/LMtMsKwEKr9iBM3VcQV3z9u32646WOKs1owc0IBrcNEckVLWybFpX0Hg2VEviJ2FV1gB4LVxWEFwZvj1Z3GYWb8=w480-h960-rw",
            googlePlayUrl: "https://play.google.com/store/apps/details?id=com.s2.instant.camera",
            description: "Instant camera emulator featuring chemical photo development simulation and retro acoustics."
        },
        {
            id: "auraraw-camera",
            name: "AuraRAW – Pro Manual Camera",
            packageId: "com.s2olstice.auraraw.camera",
            category: "camera",
            pricing: "FREE / PRO",
            tagClass: "tag-freepro",
            icon: "icon_auraraw.webp",
            googlePlayUrl: "https://play.google.com/store/apps/details?id=com.s2olstice.auraraw.camera",
            description: "Pro RAW camera & exposure monitor with focus peaking, zebra striping, and hardware controls."
        },
        {
            id: "oldsoul-camera",
            name: "OldSoul – Film Camera",
            packageId: "com.ssolstice.camera.oldsoul",
            category: "film",
            pricing: "FREE",
            tagClass: "tag-free",
            icon: "icon_oldsoul.webp",
            googlePlayUrl: "https://play.google.com/store/apps/details?id=com.ssolstice.camera.oldsoul",
            description: "Analog film camera with vintage lens flare, light leaks, and retro color tones."
        },
        {
            id: "filmory-editor",
            name: "Filmory – Pro Film Camera",
            packageId: "com.ssolstice.vintage.camera.editor",
            category: "film",
            pricing: "FREE",
            tagClass: "tag-free",
            icon: "logo_filmory.webp",
            googlePlayUrl: "https://play.google.com/store/apps/details?id=com.ssolstice.vintage.camera.editor",
            description: "Vintage camera photo editor with classic film emulation filters."
        },
        {
            id: "inkdot",
            name: "INKDOT: Halftone & Risograph",
            packageId: "com.s2.inkdot",
            category: "film",
            pricing: "FREE",
            tagClass: "tag-free",
            icon: "https://play-lh.googleusercontent.com/pcsb/AEecphY_T9WV6NFwZe4Uu3N1hhI79EJqi1zzIoLvznE7ieda7M-awUAZN-dDM78qB1bjjTyZbykhg9VIuWEY4NjaoK9SrkWYlfDw=w480-h960-rw",
            googlePlayUrl: "https://play.google.com/store/apps/details?id=com.s2.inkdot",
            description: "Halftone photography & CMYK risograph print effect camera emulator."
        },
        {
            id: "photino-camera",
            name: "Photino - Vintage Film Camera",
            packageId: "com.s2.camegram",
            category: "camera",
            pricing: "FREE",
            tagClass: "tag-free",
            icon: "https://play-lh.googleusercontent.com/ughQ4XrBwBd1vawIxzGjh7XIMGISmkwKZlJ-5NVNmgPVXdhRYe1mSuKSiFVoV3tFcc2Oh7qDXt1YfLxIu2IU=w480-h960-rw",
            googlePlayUrl: "https://play.google.com/store/apps/details?id=com.s2.camegram",
            description: "Creative camera filter app for artistic photo effects and retro film color presets."
        },
        {
            id: "darkmagic-camera",
            name: "Darkmagic Camera: Pro Manual",
            packageId: "com.ssolstice.darkmagic.camera",
            category: "camera",
            pricing: "FREE",
            tagClass: "tag-free",
            icon: "https://play-lh.googleusercontent.com/O2VoL8LTn96fQYp2Axtyvgafsg3d3Tw11EQZ7n8L_PCjBve05swCRKsz-zEOXbJlC9_hDI4X8ODD5lsN9MSqXNg=w480-h960-rw",
            googlePlayUrl: "https://play.google.com/store/apps/details?id=com.ssolstice.darkmagic.camera",
            description: "Darkroom photography & creative mood camera for stylized Android shooting."
        },
        {
            id: "framia-camera",
            name: "Framia: Camera Composition",
            packageId: "com.ssolstice.photography",
            category: "camera",
            pricing: "FREE",
            tagClass: "tag-free",
            icon: "https://play-lh.googleusercontent.com/lrddUAf3yumk9jn92U0v6Ia6ZSAqADGt3pVn46QfyRtEKHTORKu7l68B29Bif1uwmzXm7VASJI5HtGlaZpuSeA=w480-h960-rw",
            googlePlayUrl: "https://play.google.com/store/apps/details?id=com.ssolstice.photography",
            description: "Photo framing, aspect ratio composition, and exhibition matting utility."
        },
        {
            id: "aurapro-camera",
            name: "AuraPro – Manual Camera",
            packageId: "com.s2olstice.aurapro",
            category: "camera",
            pricing: "₫258,000",
            tagClass: "tag-paid",
            icon: "icon_auraraw.webp",
            googlePlayUrl: "https://play.google.com/store/apps/details?id=com.s2olstice.aurapro",
            description: "Professional manual camera offering uncompressed exposure monitoring, histogram, and fine controls."
        },
        {
            id: "laphoto-editor",
            name: "LAPhoto - Photo Editor",
            packageId: "com.ssolstice.photoeditor",
            category: "camera",
            pricing: "FREE",
            tagClass: "tag-free",
            icon: "icon_la_photo.webp",
            googlePlayUrl: "https://play.google.com/store/apps/details?id=com.ssolstice.photoeditor",
            description: "Versatile mobile photo editor for quick cropping, color adjustments, and exports."
        },
        {
            id: "paperbook-reader",
            name: "Paperbook: PDF & EPUB Reader",
            packageId: "com.s2.reader",
            category: "reading",
            pricing: "FREE",
            tagClass: "tag-free",
            icon: "https://play-lh.googleusercontent.com/pcsb/AEecphaJfpYp8FTKy8NxJ9UsioDPN_FcuWEaeJUmSn00rJKI-vygNweAJoCOf9mA7SALQa-P_1uMUoG7EzvSMSNBpV_bQQYc4A=w480-h960-rw",
            googlePlayUrl: "https://play.google.com/store/apps/details?id=com.s2.reader",
            description: "Minimalist PDF & EPUB document reader for clean, distraction-free reading."
        },
        {
            id: "everlog-time",
            name: "EverLog – Event Timeline Log",
            packageId: "com.ssolstice.time",
            category: "field",
            pricing: "FREE",
            tagClass: "tag-free",
            icon: "logo_everlog.webp",
            googlePlayUrl: "https://play.google.com/store/apps/details?id=com.ssolstice.time",
            description: "Event timeline tracker and personal milestone logging utility."
        },
        {
            id: "iptv-player",
            name: "IPTV+ Player – Live TV",
            packageId: "com.ssolstice.iptv",
            category: "reading",
            pricing: "FREE",
            tagClass: "tag-free",
            icon: "logo_iptv.webp",
            googlePlayUrl: "https://play.google.com/store/apps/details?id=com.ssolstice.iptv",
            description: "Streamlined live TV and playlist player for Android media playback."
        },
        {
            id: "private-vault",
            name: "Private Vault – Hide Photos",
            packageId: "com.ssolstice.vault",
            category: "utility",
            pricing: "FREE",
            tagClass: "tag-free",
            icon: "logo_private_vault.webp",
            googlePlayUrl: "https://play.google.com/store/apps/details?id=com.ssolstice.vault",
            description: "Secure encrypted photo & document vault with PIN/Biometric lock."
        },
        {
            id: "10mb-browser",
            name: "10MB Browser – Fast & Clean",
            packageId: "com.ssolstice.browser",
            category: "utility",
            pricing: "FREE",
            tagClass: "tag-free",
            icon: "browser.webp",
            googlePlayUrl: "https://play.google.com/store/apps/details?id=com.ssolstice.browser",
            description: "Lightweight ultra-fast Android web browser designed for low RAM devices."
        },
        {
            id: "fake-gps",
            name: "Fake GPS Location",
            packageId: "com.ssolstice.fakegps",
            category: "utility",
            pricing: "FREE",
            tagClass: "tag-free",
            icon: "gps.webp",
            googlePlayUrl: "https://play.google.com/store/apps/dev?id=4762229976399806756",
            description: "Location testing and GPS coordinate simulation tool for developers."
        }
    ];

    function getAllApplications() {
        return RAW_APP_DATASET.slice();
    }

    function getApplicationById(id) {
        return RAW_APP_DATASET.find(app => app.id === id || app.packageId === id) || null;
    }

    function getApplicationsByCategory(categoryId) {
        if (!categoryId || categoryId === 'all') {
            return getAllApplications();
        }
        return RAW_APP_DATASET.filter(app => app.category === categoryId);
    }

    function getApplicationCount() {
        return RAW_APP_DATASET.length;
    }

    const AppRepository = {
        getAllApplications,
        getApplicationById,
        getApplicationsByCategory,
        getApplicationCount,
        RAW_APP_DATASET
    };

    if (typeof module !== 'undefined' && module.exports) {
        module.exports = AppRepository;
    } else {
        root.AppRepository = AppRepository;
    }
})(typeof window !== 'undefined' ? window : this);
