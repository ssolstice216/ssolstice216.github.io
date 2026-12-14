/* SSOLSTICE FRUTIGER CORPORATE FULL-PAGE RENDERER (STYLE 05) */
(function(root) {
    function mount(container, context) {
        if (!container) return;
        const apps = context.apps || [];
        let html = `
    <div class="corp-wrapper" style="max-width:1200px; margin:0 auto; background-color:#FFFFFF; border:1px solid #c2cbd3; box-shadow:0 6px 20px rgba(7,85,157,0.12); font-family:'Segoe UI', sans-serif;">
        <!-- MASTHEAD -->
        <header style="padding:16px 24px; display:flex; justify-content:space-between; align-items:center; background:#fff;">
            <div>
                <h1 style="font-size:24px; font-weight:bold; color:#07559D; margin:0;">S²olstice <span style="color:#80BA35;">Studio</span></h1>
                <div style="font-size:10px; color:#5d6f80; margin-top:2px;">CREATIVE SOFTWARE &amp; MOBILE OPTICS ECOSYSTEM // HO CHI MINH CITY</div>
            </div>
            <div style="display:flex; align-items:center; gap:16px;">
                <a href="https://play.google.com/store/apps/dev?id=4762229976399806756" target="_blank" rel="noopener noreferrer">Developer Profile ↗</a>
                <a href="about.html">About Studio</a>
                <a href="help.html">Support</a>
                <div style="display:flex; gap:4px;">
                    <input type="text" id="portal-search" style="padding:4px 10px; border:1px solid #c2cbd3; border-radius:3px; width:200px;" placeholder="Search product portfolio..." value="${context.store ? context.store.getState().query : ''}" onkeyup="filterDirectory()"/>
                </div>
            </div>
        </header>

        <!-- GLOSSY NAV BAR -->
        <nav style="background:linear-gradient(to bottom, #0866bd 0%, #07559D 50%, #05427b 100%); border-bottom:2px solid #042d54; padding:0 16px; display:flex; gap:4px; overflow-x:auto;">
            <a href="#" class="corp-nav-tab active" onclick="setCategory('all', this); return false;" style="color:#DDF4FC; padding:10px 16px; font-weight:bold; text-decoration:none;">ALL PRODUCTS (${apps.length})</a>
            <a href="#" class="corp-nav-tab" onclick="setCategory('camera', this); return false;" style="color:#DDF4FC; padding:10px 16px; font-weight:bold; text-decoration:none;">CAMERA &amp; PHOTOGRAPHY</a>
            <a href="#" class="corp-nav-tab" onclick="setCategory('film', this); return false;" style="color:#DDF4FC; padding:10px 16px; font-weight:bold; text-decoration:none;">FILM &amp; RETRO</a>
            <a href="#" class="corp-nav-tab" onclick="setCategory('utility', this); return false;" style="color:#DDF4FC; padding:10px 16px; font-weight:bold; text-decoration:none;">UTILITIES</a>
        </nav>

        <!-- PROMOTIONAL HERO BANNER -->
        <section style="background:linear-gradient(135deg, #07559D 0%, #48B5E8 70%, #80BA35 100%); color:#FFFFFF; padding:32px; display:flex; justify-content:space-between; align-items:center;">
            <div>
                <h2 style="font-size:32px; font-weight:bold; margin-bottom:12px; margin:0;">Creativity. Without boundaries.</h2>
                <p style="font-size:13px; color:#DDF4FC; margin-top:8px; margin-bottom:20px;">Discover a world of professional photography, vintage film emulation, and creative mobile software crafted for Android creators.</p>
                <a href="#showcases" style="background:linear-gradient(to bottom, #95d440 0%, #80BA35 100%); color:#fff; padding:8px 18px; border-radius:4px; font-weight:bold; text-decoration:none; border:1px solid #629124;">EXPLORE PRODUCT FAMILIES ↓</a>
            </div>
        </section>

        <!-- MAIN PRODUCT SHOWCASES -->
        <main style="padding:24px;" id="showcases">
            <div style="font-size:11px; color:#5d6f80; margin-bottom:16px; display:flex; justify-content:space-between;">
                <strong>CORPORATE PRODUCT SHOWCASES</strong>
                <span>Showing ${apps.length} of 21 applications</span>
            </div>

            <div class="corporate-showcase" style="display:flex; flex-direction:column; gap:10px;">`;
        apps.forEach(app => {
            html += `
                <div style="background:#ffffff; border:1px solid #c2cbd3; border-left:4px solid #07559D; border-radius:3px; padding:12px 16px; display:flex; align-items:center; justify-content:space-between; gap:16px;">
                    <div style="display:flex; align-items:center; gap:14px; flex:1;">
                        <img src="${app.icon}" alt="${app.name}" style="width:56px; height:56px; border-radius:6px; border:1px solid #c2cbd3; object-fit:cover;"/>
                        <div>
                            <div style="font-size:13px; font-weight:bold; color:#07559D;"><a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" style="color:#07559D;">${app.name}</a> <span class="tag-badge ${app.tagClass}">${app.pricing}</span></div>
                            <div style="font-size:11px; color:#4a5568; margin-top:3px;">${app.description}</div>
                        </div>
                    </div>
                    <a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" class="btn-dl">DOWNLOAD ON GOOGLE PLAY ↗</a>
                </div>`;
        });
        html += `
            </div>
        </main>

        <!-- CORPORATE FOOTER -->
        <footer style="background-color:#173653; color:#DDF4FC; padding:20px 24px; text-align:center; font-size:10px; border-top:3px solid #07559D;">
            <p>© 2026 S²OLSTICE STUDIO. ALL RIGHTS RESERVED.© 2026 S²olstice Studio. All Rights Reserved.</p>
            <nav style="margin:10px 0;">
                <a href="about.html" style="color:#fff;">About Studio</a> |
                <a href="help.html" style="color:#fff;">Help Center</a> |
                <a href="terms.html" style="color:#fff;">Terms of Service</a> |
                <a href="privacy.html" style="color:#fff;">Privacy Policy</a>
            </nav>
            <div class="skin-switcher-bar" style="margin-top:10px;">
                <span style="color:#DDF4FC;">Website Style:</span>
                <select id="global-skin-select" class="skin-select" onchange="changeWebsiteStyle(this.value)">
                    <option value="classic-portal">Classic Software Portal (Default)</option>
                    <option value="web-15">Web 1.5 Internet Portal</option>
                    <option value="frutiger-metro">Frutiger Metro Vector</option>
                    <option value="frutiger-corporate" selected>Frutiger Corporate Ecosystem</option>
                    <option value="y2k-futurism">Y2K Futurism Digital Terminal</option>
                    <option value="neo-geocities">Neo-GeoCities Personal Log</option>
                    <option value="neo-web-10">Neo-Web 1.0 Minimal Document</option>
                    <option value="japanese-tech">Japanese Tech Retro Catalogue</option>
                    <option value="digital-industrial">Digital Industrial Workspace</option>
                </select>
                <button class="btn-dl" onclick="resetWebsiteStyle()">Reset Style</button>
            </div>
        </footer>
    </div>`;
        container.innerHTML = html;
    }

    function update(container, context) { mount(container, context); }
    function unmount(container) { if (container) container.innerHTML = ''; }

    const FrutigerCorporateRenderer = { mount, update, unmount };
    if (typeof module !== 'undefined' && module.exports) module.exports = FrutigerCorporateRenderer;
    else root.FrutigerCorporateRenderer = FrutigerCorporateRenderer;
})(typeof window !== 'undefined' ? window : this);
