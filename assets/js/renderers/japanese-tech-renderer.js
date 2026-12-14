/* SSOLSTICE JAPANESE TECH RETRO FULL-PAGE RENDERER (STYLE 04) */
(function(root) {
    function mount(container, context) {
        if (!container) return;
        const apps = context.apps || [];
        let html = `
    <!-- TOP RED ACCENT LINE -->
    <div style="height:3px; background-color:#C51F30; width:100%;"></div>

    <div style="max-width:1200px; margin:0 auto; background-color:#FFFFFF; border:1px solid #C8CDD1; font-family:Arial, sans-serif; font-size:11px; color:#25282B;">
        <!-- MASTHEAD -->
        <header style="padding:16px 24px; display:flex; justify-content:space-between; align-items:center; border-bottom:1px solid #E1E4E7;">
            <div>
                <h1 style="font-size:22px; font-weight:bold; color:#25282B; text-transform:uppercase; margin:0;">S²olstice <span style="color:#C51F30;">Studio</span></h1>
                <div style="font-size:10px; color:#666; letter-spacing:1px; margin-top:2px;">INDEPENDENT DIGITAL SOFTWARE // OPTICS &amp; TOOLS</div>
            </div>
            <div style="display:flex; align-items:center; gap:16px;">
                <a href="https://play.google.com/store/apps/dev?id=4762229976399806756" target="_blank" rel="noopener noreferrer">Developer Profile ↗</a>
                <a href="help.html">Support</a>
                <div style="display:flex; gap:4px;">
                    <input type="text" id="portal-search" style="padding:4px 8px; border:1px solid #C8CDD1; width:180px;" placeholder="Search product model..." value="${context.store ? context.store.getState().query : ''}" onkeyup="filterDirectory()"/>
                </div>
            </div>
        </header>

        <!-- PRODUCT NAV -->
        <nav style="background-color:#25282B; padding:0 16px; display:flex; gap:4px; overflow-x:auto;">
            <a href="#" class="jp-nav-item active" onclick="setCategory('all', this); return false;" style="color:#FFFFFF; background:#C51F30; padding:10px 18px; font-weight:bold; text-decoration:none;">ALL PRODUCTS (${apps.length})</a>
            <a href="#" class="jp-nav-item" onclick="setCategory('camera', this); return false;" style="color:#C8CDD1; padding:10px 18px; font-weight:bold; text-decoration:none;">CAMERA &amp; PHOTOGRAPHY</a>
            <a href="#" class="jp-nav-item" onclick="setCategory('film', this); return false;" style="color:#C8CDD1; padding:10px 18px; font-weight:bold; text-decoration:none;">FILM &amp; RETRO</a>
            <a href="#" class="jp-nav-item" onclick="setCategory('utility', this); return false;" style="color:#C8CDD1; padding:10px 18px; font-weight:bold; text-decoration:none;">UTILITIES</a>
        </nav>

        <!-- COLLECTION BANNER -->
        <section style="background:linear-gradient(135deg, #F1F2F3 0%, #E1E4E7 100%); border-bottom:1px solid #C8CDD1; padding:24px; display:flex; justify-content:space-between; align-items:center;">
            <div>
                <div style="font-size:24px; font-weight:bold; color:#25282B;">Tools for image makers.</div>
                <div style="font-size:12px; color:#555555; margin-top:4px;">Professional Android optics, analog film emulation, and creative software catalogue.</div>
            </div>
        </section>

        <!-- MAIN CATALOGUE CONTENT -->
        <main style="padding:24px;">
            <div style="border-left:3px solid #C51F30; padding-left:10px; font-size:16px; font-weight:bold; margin-bottom:12px;">
                01 — PRODUCT CATALOGUE SPECIFICATIONS [${apps.length} PRODUCTS]
            </div>
            <hr style="border:none; border-top:1px solid #C8CDD1; margin-bottom:16px;"/>

            <div class="jp-catalogue" style="display:grid; grid-template-columns:repeat(auto-fill, minmax(260px, 1fr)); gap:16px;">`;
        apps.forEach((app, idx) => {
            html += `
                <div style="border:1px solid #C8CDD1; background-color:#FFFFFF; display:flex; flex-direction:column; justify-content:space-between;">
                    <div style="background-color:#F1F2F3; border-bottom:1px solid #C8CDD1; padding:16px; text-align:center;">
                        <div style="font-size:9px; color:#C51F30; font-weight:bold; margin-bottom:4px;">SPEC NO. 0${idx+1}</div>
                        <img src="${app.icon}" alt="${app.name}" style="width:104px; height:104px; object-fit:cover; border:1px solid #C8CDD1; border-radius:4px; background:#fff; margin:0 auto;"/>
                    </div>
                    <div style="padding:12px; flex:1; display:flex; flex-direction:column;">
                        <div style="font-size:13px; font-weight:bold; color:#25282B; margin-bottom:6px;"><a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" style="color:#25282B;">${app.name}</a></div>
                        <div style="font-size:10px; color:#555555; margin-bottom:12px; flex:1;">${app.description}</div>
                        <div style="border-top:1px dashed #C8CDD1; padding-top:8px; font-size:9px; color:#666666; display:flex; justify-content:space-between; align-items:center;">
                            <span>SYSTEM: ANDROID</span>
                            <span class="tag-badge ${app.tagClass}">${app.pricing}</span>
                        </div>
                    </div>
                    <div style="border-top:1px solid #C8CDD1; padding:8px 12px; background-color:#F1F2F3; text-align:right;">
                        <a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" class="btn-dl" style="background:#fff; color:#25282B; border:1px solid #25282B;">CATALOGUE DIRECT ↗</a>
                    </div>
                </div>`;
        });
        html += `
            </div>
        </main>

        <!-- CATALOGUE FOOTER -->
        <footer style="background-color:#25282B; color:#C8CDD1; padding:16px 24px; text-align:center; font-size:10px;">
            <p>© 2026 S²OLSTICE STUDIO. ALL RIGHTS RESERVED.© 2026 S²olstice Studio. All Rights Reserved.</p>
            <nav style="margin:8px 0;">
                <a href="about.html" style="color:#fff;">About Studio</a> |
                <a href="help.html" style="color:#fff;">Help Center</a> |
                <a href="terms.html" style="color:#fff;">Terms of Service</a> |
                <a href="privacy.html" style="color:#fff;">Privacy Policy</a>
            </nav>
            <div class="skin-switcher-bar" style="margin-top:10px;">
                <span style="color:#C8CDD1;">Website Style:</span>
                <select id="global-skin-select" class="skin-select" onchange="changeWebsiteStyle(this.value)">
                    <option value="classic-portal">Classic Software Portal (Default)</option>
                    <option value="web-15">Web 1.5 Internet Portal</option>
                    <option value="frutiger-metro">Frutiger Metro Vector</option>
                    <option value="frutiger-corporate">Frutiger Corporate Ecosystem</option>
                    <option value="y2k-futurism">Y2K Futurism Digital Terminal</option>
                    <option value="neo-geocities">Neo-GeoCities Personal Log</option>
                    <option value="neo-web-10">Neo-Web 1.0 Minimal Document</option>
                    <option value="japanese-tech" selected>Japanese Tech Retro Catalogue</option>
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

    const JapaneseTechRenderer = { mount, update, unmount };
    if (typeof module !== 'undefined' && module.exports) module.exports = JapaneseTechRenderer;
    else root.JapaneseTechRenderer = JapaneseTechRenderer;
})(typeof window !== 'undefined' ? window : this);
