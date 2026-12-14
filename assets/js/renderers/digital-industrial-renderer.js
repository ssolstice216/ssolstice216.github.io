/* SSOLSTICE DIGITAL INDUSTRIAL FULL-PAGE RENDERER (STYLE 08) */
(function(root) {
    function mount(container, context) {
        if (!container) return;
        const apps = context.apps || [];
        let html = `
    <div style="max-width:1200px; margin:0 auto; background-color:#1A1D24; border:1px solid #3B4252; border-radius:4px; font-family:Consolas, monospace; color:#E5E9F0; font-size:11px;">
        <!-- HEADER & TOOLBAR -->
        <header style="background-color:#222630; border-bottom:1px solid #3B4252; padding:12px 20px; display:flex; justify-content:space-between; align-items:center;">
            <div>
                <h1 style="font-size:20px; font-weight:bold; color:#E5E9F0; letter-spacing:1px; text-transform:uppercase; margin:0;">S²olstice <span style="color:#F5C518;">Studio</span></h1>
                <div style="font-size:9px; color:#8892B0; letter-spacing:1px; margin-top:2px;">DIGITAL INDUSTRIAL OPTICS &amp; SOFTWARE WORKSPACE</div>
            </div>
            <div style="display:flex; gap:6px;">
                <input type="text" id="portal-search" style="font-family:Consolas, monospace; font-size:10px; padding:4px 8px; border:1px solid #3B4252; background:#111317; color:#F5C518; border-radius:2px; width:220px;" placeholder="Search optics model..." value="${context.store ? context.store.getState().query : ''}" onkeyup="filterDirectory()"/>
            </div>
        </header>

        <!-- TOOLBAR NAV -->
        <nav style="background-color:#252A36; border-bottom:2px solid #3B4252; padding:0 16px; display:flex; gap:4px; overflow-x:auto;">
            <a href="#" class="ind-nav-tab active" onclick="setCategory('all', this); return false;" style="color:#F5C518; padding:8px 14px; font-size:10px; font-weight:bold; text-decoration:none; border-top:2px solid #F5C518;">ALL PRODUCTS (${apps.length})</a>
            <a href="#" class="ind-nav-tab" onclick="setCategory('camera', this); return false;" style="color:#8892B0; padding:8px 14px; font-size:10px; font-weight:bold; text-decoration:none;">CAMERA &amp; PHOTOGRAPHY</a>
            <a href="#" class="ind-nav-tab" onclick="setCategory('film', this); return false;" style="color:#8892B0; padding:8px 14px; font-size:10px; font-weight:bold; text-decoration:none;">FILM &amp; RETRO</a>
            <a href="#" class="ind-nav-tab" onclick="setCategory('utility', this); return false;" style="color:#8892B0; padding:8px 14px; font-size:10px; font-weight:bold; text-decoration:none;">UTILITIES</a>
        </nav>

        <!-- WORKSPACE GRID -->
        <div style="display:grid; grid-template-columns:200px 1fr 240px; min-height:480px;">
            <aside style="background-color:#222630; border-right:1px solid #3B4252; padding:12px;">
                <div style="border:1px solid #3B4252; background-color:#1A1D24; margin-bottom:12px;">
                    <div style="background-color:#252A36; color:#F5C518; font-weight:bold; font-size:10px; padding:5px 8px; border-bottom:1px solid #3B4252;">SYS_CATEGORIES</div>
                    <div style="padding:8px; font-size:10px;">
                        <ul style="list-style:none; padding:0; margin:0;">
                            <li style="margin-bottom:6px;"><a href="#" onclick="setCategory('camera'); return false;" style="color:#F5C518;">▸ Camera &amp; Manual Controls</a></li>
                            <li style="margin-bottom:6px;"><a href="#" onclick="setCategory('film'); return false;" style="color:#F5C518;">▸ Film &amp; Retro Simulators</a></li>
                            <li style="margin-bottom:6px;"><a href="#" onclick="setCategory('field'); return false;" style="color:#F5C518;">▸ Field &amp; Timeline Survey</a></li>
                            <li style="margin-bottom:6px;"><a href="#" onclick="setCategory('reading'); return false;" style="color:#F5C518;">▸ Reading &amp; Live Media</a></li>
                            <li style="margin-bottom:6px;"><a href="#" onclick="setCategory('utility'); return false;" style="color:#F5C518;">▸ Vault &amp; Security Tools</a></li>
                        </ul>
                    </div>
                </div>
            </aside>

            <main style="padding:16px; background-color:#1A1D24;">
                <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:12px; font-size:10px; color:#8892B0;">
                    <strong>SOFTWARE WORKSPACE BROWSER</strong>
                    <span>STATUS: ${apps.length} / 21 UNITS ACTIVE</span>
                </div>

                <div class="industrial-workspace" style="display:grid; grid-template-columns:repeat(auto-fill, minmax(240px, 1fr)); gap:10px;">`;
        apps.forEach(app => {
            html += `
                    <div style="background-color:#20242F; border:1px solid #3B4252; border-left:3px solid #F5C518; padding:10px; display:flex; flex-direction:column; justify-content:space-between;">
                        <div>
                            <div style="display:flex; gap:10px; align-items:center; margin-bottom:6px;">
                                <img src="${app.icon}" alt="${app.name}" style="width:36px; height:36px; border-radius:4px; border:1px solid #3B4252;"/>
                                <div>
                                    <div style="font-weight:bold; font-size:11px; color:#E5E9F0;"><a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" style="color:#E5E9F0;">${app.name}</a></div>
                                    <span class="tag-badge ${app.tagClass}">${app.pricing}</span>
                                </div>
                            </div>
                            <p style="font-size:10px; color:#8892B0; margin-bottom:8px;">${app.description}</p>
                        </div>
                        <a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" class="btn-dl" style="text-align:center; background:#252a36; color:#f5c518; border-color:#3b4252;">GOOGLE PLAY ↗</a>
                    </div>`;
        });
        html += `
                </div>
            </main>

            <aside style="background-color:#222630; border-left:1px solid #3B4252; padding:12px;">
                <div style="border:1px solid #3B4252; background-color:#1A1D24; margin-bottom:12px;">
                    <div style="background-color:#252A36; color:#F5C518; font-weight:bold; font-size:10px; padding:5px 8px; border-bottom:1px solid #3B4252;">OPTICS_INSPECTOR</div>
                    <div style="padding:8px; font-size:10px; color:#8892B0;">
                        <strong style="color:#F5C518;">WTFC CAMERA PRO</strong>
                        <p style="margin-top:4px;">Featured pro optics unit offering RAW DNG histogram and video exposure monitoring.</p>
                        <a href="https://play.google.com/store/apps/details?id=com.s2.camera" target="_blank" rel="noopener noreferrer" class="btn-dl" style="margin-top:8px; display:block; text-align:center; background:#252a36; color:#f5c518;">LAUNCH GOOGLE PLAY ↗</a>
                    </div>
                </div>
            </aside>
        </div>

        <!-- STATUS BAR & FOOTER -->
        <footer style="background-color:#111317; border-top:1px solid #3B4252; padding:14px; text-align:center; font-size:10px; color:#8892B0;">
            <p>© 2026 S²OLSTICE STUDIO. ALL RIGHTS RESERVED.© 2026 S²olstice Studio. All Rights Reserved.</p>
            <nav style="margin:6px 0;">
                <a href="about.html" style="color:#F5C518;">About Studio</a> |
                <a href="help.html" style="color:#F5C518;">Help Center</a> |
                <a href="terms.html" style="color:#F5C518;">Terms of Service</a> |
                <a href="privacy.html" style="color:#F5C518;">Privacy Policy</a>
            </nav>
            <div class="skin-switcher-bar" style="margin-top:10px;">
                <span style="color:#F5C518;">Website Style:</span>
                <select id="global-skin-select" class="skin-select" onchange="changeWebsiteStyle(this.value)">
                    <option value="classic-portal">Classic Software Portal (Default)</option>
                    <option value="web-15">Web 1.5 Internet Portal</option>
                    <option value="frutiger-metro">Frutiger Metro Vector</option>
                    <option value="frutiger-corporate">Frutiger Corporate Ecosystem</option>
                    <option value="y2k-futurism">Y2K Futurism Digital Terminal</option>
                    <option value="neo-geocities">Neo-GeoCities Personal Log</option>
                    <option value="neo-web-10">Neo-Web 1.0 Minimal Document</option>
                    <option value="japanese-tech">Japanese Tech Retro Catalogue</option>
                    <option value="digital-industrial" selected>Digital Industrial Workspace</option>
                </select>
                <button class="btn-dl" onclick="resetWebsiteStyle()">Reset Style</button>
            </div>
        </footer>
    </div>`;
        container.innerHTML = html;
    }

    function update(container, context) { mount(container, context); }
    function unmount(container) { if (container) container.innerHTML = ''; }

    const DigitalIndustrialRenderer = { mount, update, unmount };
    if (typeof module !== 'undefined' && module.exports) module.exports = DigitalIndustrialRenderer;
    else root.DigitalIndustrialRenderer = DigitalIndustrialRenderer;
})(typeof window !== 'undefined' ? window : this);
