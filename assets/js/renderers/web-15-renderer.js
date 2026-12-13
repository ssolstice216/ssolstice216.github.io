/* SSOLSTICE WEB 1.5 PORTAL FULL-PAGE RENDERER (STYLE 03) */
(function(root) {
    function mount(container, context) {
        if (!container) return;
        const apps = context.apps || [];
        let html = `
    <div class="portal-wrapper" style="max-width:1200px; margin:0 auto; background:#fff; border:1px solid #b0c4de; font-family:Tahoma, sans-serif; font-size:11px; color:#173653;">
        <!-- HEADER & MASTHEAD -->
        <header style="background:linear-gradient(to bottom, #FFFFFF 0%, #E7EBEF 100%); border-bottom:1px solid #b0c4de; padding:12px 18px; display:flex; justify-content:space-between; align-items:center;">
            <div>
                <h1 style="font-size:22px; font-weight:bold; color:#173653; margin:0;">S²olstice <span style="color:#E88719;">Studio</span></h1>
                <div style="font-size:10px; color:#556b2f; margin-top:2px;">INDEPENDENT SOFTWARE PORTAL // HO CHI MINH CITY</div>
            </div>
            <div style="display:flex; gap:6px; align-items:center;">
                <input type="text" id="portal-search" class="search-input" style="padding:4px 8px; border:1px solid #b0c4de; width:220px;" placeholder="Search application..." value="${context.store ? context.store.getState().query : ''}" onkeyup="filterDirectory()"/>
            </div>
        </header>

        <!-- HORIZONTAL TABS -->
        <nav style="background-color:#24578A; border-bottom:2px solid #173653; padding:0 12px; display:flex; gap:4px; overflow-x:auto;">
            <a href="#" class="tab-link active" onclick="setCategory('all', this); return false;" style="background:#fff; color:#173653; padding:6px 14px; font-weight:bold; text-decoration:none; border-top-left-radius:3px; border-top-right-radius:3px;">All Software (${apps.length})</a>
            <a href="#" class="tab-link" onclick="setCategory('camera', this); return false;" style="background:#173653; color:#D5E2EF; padding:6px 14px; font-weight:bold; text-decoration:none;">Camera &amp; Photography</a>
            <a href="#" class="tab-link" onclick="setCategory('film', this); return false;" style="background:#173653; color:#D5E2EF; padding:6px 14px; font-weight:bold; text-decoration:none;">Film &amp; Retro</a>
            <a href="#" class="tab-link" onclick="setCategory('utility', this); return false;" style="background:#173653; color:#D5E2EF; padding:6px 14px; font-weight:bold; text-decoration:none;">Utilities</a>
        </nav>

        <!-- 3-COLUMN PORTAL GRID -->
        <div style="display:grid; grid-template-columns:18% 62% 20%; border-bottom:1px solid #b0c4de;">
            <!-- LEFT COLUMN -->
            <aside style="background-color:#F4F7FA; border-right:1px solid #b0c4de; padding:10px;">
                <div style="background:#fff; border:1px solid #b0c4de; margin-bottom:12px;">
                    <div style="background:linear-gradient(to bottom, #D5E2EF 0%, #B0C4DE 100%); font-weight:bold; padding:5px 8px; font-size:11px; border-bottom:1px solid #b0c4de;">Browse Software</div>
                    <div style="padding:8px;">
                        <ul style="list-style:none; padding:0; margin:0;">
                            <li style="margin-bottom:5px;"><a href="#" onclick="setCategory('camera'); return false;">▸ Camera &amp; Manual</a></li>
                            <li style="margin-bottom:5px;"><a href="#" onclick="setCategory('film'); return false;">▸ Film &amp; Retro</a></li>
                            <li style="margin-bottom:5px;"><a href="#" onclick="setCategory('field'); return false;">▸ Field &amp; Survey</a></li>
                            <li style="margin-bottom:5px;"><a href="#" onclick="setCategory('reading'); return false;">▸ Reading &amp; Media</a></li>
                            <li style="margin-bottom:5px;"><a href="#" onclick="setCategory('utility'); return false;">▸ Vault &amp; Security</a></li>
                        </ul>
                    </div>
                </div>
            </aside>

            <!-- CENTER COLUMN (PRIMARY DISCOVERY AREA) -->
            <main style="padding:12px 16px; background-color:#FFFFFF;">
                <!-- FEATURED MODULE -->
                <div style="background:linear-gradient(to bottom, #F4F7FA 0%, #E7EBEF 100%); border:1px solid #24578A; padding:10px 14px; margin-bottom:16px; display:flex; gap:12px; align-items:center;">
                    <img src="wtfc_icon.svg" alt="WTFC" style="width:48px; height:48px; border-radius:4px; border:1px solid #b0c4de;"/>
                    <div style="flex:1;">
                        <div style="font-size:13px; font-weight:bold; color:#173653;">WTFC: RAW &amp; Manual Camera <span style="background:#E88719; color:#fff; font-size:9px; padding:1px 5px; border-radius:2px;">FEATURED</span></div>
                        <div style="font-size:10px; color:#555555; margin:3px 0 6px;">Free unlimited RAW DNG capture, manual camera controls, video HDR, zebra exposure monitoring &amp; LUT color library. [FREE / PRO]</div>
                        <a href="https://play.google.com/store/apps/details?id=com.s2.camera" target="_blank" rel="noopener noreferrer" class="btn-dl">DOWNLOAD ON GOOGLE PLAY ↗</a>
                    </div>
                </div>

                <div style="font-size:12px; font-weight:bold; color:#173653; border-bottom:2px solid #24578A; padding-bottom:3px; margin-bottom:10px; display:flex; justify-content:space-between;">
                    <span>SOFTWARE DISCOVERY DIRECTORY</span>
                    <span style="font-weight:normal; font-size:10px; color:#555;">Showing ${apps.length} of 21 applications</span>
                </div>

                <!-- COMPACT ENTRY LIST -->
                <div class="web15-list" style="display: flex; flex-direction: column; gap: 8px;">`;
        apps.forEach(app => {
            html += `
                    <div style="background:#ffffff; border:1px solid #e7ebef; border-left:3px solid #24578a; padding:8px 12px; display:flex; align-items:center; justify-content:space-between; gap:12px;">
                        <div style="display:flex; align-items:center; gap:10px;">
                            <img src="${app.icon}" alt="${app.name}" style="width:32px; height:32px; border-radius:4px; border:1px solid #b0c4de;"/>
                            <div>
                                <div style="font-weight:bold; font-size:11px;"><a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" style="color:#24578a;">${app.name}</a> <span class="tag-badge ${app.tagClass}">${app.pricing}</span></div>
                                <div style="color:#555555; font-size:10px;">${app.description}</div>
                            </div>
                        </div>
                        <a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" class="btn-dl">GOOGLE PLAY ↗</a>
                    </div>`;
        });
        html += `
                </div>
            </main>

            <!-- RIGHT COLUMN -->
            <aside style="background-color:#F4F7FA; border-left:1px solid #b0c4de; padding:10px;">
                <div style="background:#fff; border:1px solid #b0c4de; margin-bottom:12px;">
                    <div style="background:linear-gradient(to bottom, #D5E2EF 0%, #B0C4DE 100%); font-weight:bold; padding:5px 8px; font-size:11px; border-bottom:1px solid #b0c4de;">Editor's Picks</div>
                    <div style="padding:8px; font-size:10px;">
                        <strong>WTFC Camera Pro</strong><br/>
                        <span style="color:#555;">RAW DNG &amp; Manual Optics</span>
                    </div>
                </div>
            </aside>
        </div>

        <!-- FOOTER -->
        <footer class="portal-footer" style="background-color:#E7EBEF; border-top:1px solid #b0c4de; padding:12px 18px; text-align:center;">
            <div>© 2026 S²olstice Studio. All Rights Reserved. Hosted on GitHub Pages.</div>
            <nav style="margin-top:4px;">
                <a href="about.html">About Studio</a> |
                <a href="help.html">Help Center</a> |
                <a href="terms.html">Terms of Service</a> |
                <a href="privacy.html">Privacy Policy</a>
            </nav>
            <div class="skin-switcher-bar" style="margin-top:10px;">
                <span>Website Style:</span>
                <select id="global-skin-select" class="skin-select" onchange="changeWebsiteStyle(this.value)">
                    <option value="classic-portal">Classic Software Portal (Default)</option>
                    <option value="web-15" selected>Web 1.5 Internet Portal</option>
                    <option value="frutiger-metro">Frutiger Metro Vector</option>
                    <option value="frutiger-corporate">Frutiger Corporate Ecosystem</option>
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

    const Web15Renderer = { mount, update, unmount };
    if (typeof module !== 'undefined' && module.exports) module.exports = Web15Renderer;
    else root.Web15Renderer = Web15Renderer;
})(typeof window !== 'undefined' ? window : this);
