/* SSOLSTICE Y2K FUTURISM FULL-PAGE RENDERER (STYLE 07) */
(function(root) {
    function mount(container, context) {
        if (!container) return;
        const apps = context.apps || [];
        let html = `
    <!-- INTEGRATED METALLIC INTERFACE SHELL -->
    <div class="y2k-shell" style="max-width:1200px; margin:0 auto; background:linear-gradient(180deg, #C8D0DA 0%, #78899D 50%, #56677a 100%); border:2px solid #9bb0c9; border-radius:12px; padding:8px; box-shadow:0 12px 40px rgba(0,0,0,0.6); font-family:'Trebuchet MS', sans-serif;">
        <div style="background-color:#0d1525; border:2px solid #3c495e; border-radius:8px; padding:16px;">
            <!-- HEADER -->
            <header style="background:linear-gradient(180deg, #18253a 0%, #0d1525 100%); border:1px solid #283750; border-radius:6px; padding:14px 20px; display:flex; justify-content:space-between; align-items:center; margin-bottom:12px;">
                <div>
                    <h1 style="font-size:24px; font-weight:bold; color:#FFFFFF; text-transform:uppercase; margin:0;">S²olstice <span style="color:#C8F3FF;">Studio</span></h1>
                    <div style="font-size:10px; color:#C6F64B; font-family:Consolas, monospace; letter-spacing:1px; margin-top:2px;">INDEPENDENT DIGITAL SYSTEMS // YEAR 2000 TERMINAL</div>
                </div>
                <div style="display:flex; gap:12px; font-size:10px; font-family:Consolas, monospace;">
                    <a href="https://play.google.com/store/apps/dev?id=4762229976399806756" target="_blank" rel="noopener noreferrer" style="color:#C8F3FF;">Dev Profile ↗</a>
                    <a href="about.html" style="color:#C8F3FF;">About</a>
                    <a href="help.html" style="color:#C8F3FF;">Support</a>
                </div>
            </header>

            <!-- TRANSLUCENT CAPSULE NAV -->
            <nav style="background:linear-gradient(180deg, #182844 0%, #0c1628 100%); border:1px solid #2464E8; border-radius:20px; padding:4px 8px; display:flex; gap:6px; overflow-x:auto; margin-bottom:16px;">
                <a href="#" class="y2k-capsule-btn active" onclick="setCategory('all', this); return false;" style="background:linear-gradient(180deg, #C6F64B 0%, #8ebd1a 100%); color:#0d1525; padding:6px 14px; font-size:10px; font-weight:bold; font-family:Consolas, monospace; text-decoration:none; border-radius:14px;">ALL MODULES (${apps.length})</a>
                <a href="#" class="y2k-capsule-btn" onclick="setCategory('camera', this); return false;" style="background:rgba(36,100,232,0.6); color:#C8F3FF; padding:6px 14px; font-size:10px; font-weight:bold; font-family:Consolas, monospace; text-decoration:none; border-radius:14px;">CAMERA OPTICS</a>
                <a href="#" class="y2k-capsule-btn" onclick="setCategory('film', this); return false;" style="background:rgba(36,100,232,0.6); color:#C8F3FF; padding:6px 14px; font-size:10px; font-weight:bold; font-family:Consolas, monospace; text-decoration:none; border-radius:14px;">FILM RETRO</a>
                <a href="#" class="y2k-capsule-btn" onclick="setCategory('utility', this); return false;" style="background:rgba(36,100,232,0.6); color:#C8F3FF; padding:6px 14px; font-size:10px; font-weight:bold; font-family:Consolas, monospace; text-decoration:none; border-radius:14px;">VAULT SECURITY</a>
            </nav>

            <!-- FEATURE BANNER -->
            <section style="background:linear-gradient(135deg, #182844 0%, #0d182b 60%, #15396b 100%); border:2px solid #2464E8; border-radius:8px; padding:28px; display:flex; justify-content:space-between; align-items:center; margin-bottom:16px;">
                <div style="max-width:580px;">
                    <h2 style="font-size:36px; font-weight:900; color:#FFFFFF; letter-spacing:2px; margin-bottom:8px; margin:0;">FUTURE IS NOW.</h2>
                    <p style="font-size:12px; color:#C8F3FF; margin-top:8px; margin-bottom:20px;">Explore the next dimension of creative tools, RAW camera optics, and vintage digital simulators designed for Android devices.</p>
                    <a href="#modules" style="background:linear-gradient(180deg, #2464E8 0%, #1541a0 100%); color:#FFFFFF; border:1px solid #C8F3FF; font-size:11px; font-weight:bold; font-family:Consolas, monospace; padding:8px 18px; border-radius:16px; text-decoration:none; display:inline-block;">ACCESS SOFTWARE MODULES ↓</a>
                </div>

                <!-- ORBITAL SVG -->
                <div>
                    <svg width="240" height="180" viewBox="0 0 240 200" fill="none" xmlns="http://www.w3.org/2000/svg">
                        <ellipse cx="120" cy="100" rx="90" ry="35" stroke="#2464E8" stroke-width="3" transform="rotate(-15 120 100)"/>
                        <ellipse cx="120" cy="100" rx="80" ry="25" stroke="#C8F3FF" stroke-width="1.5" opacity="0.8" transform="rotate(25 120 100)"/>
                        <circle cx="120" cy="100" r="45" fill="url(#sphereGrad)" stroke="#C8F3FF" stroke-width="2"/>
                        <circle cx="140" cy="85" r="12" fill="#C6F64B" opacity="0.9"/>
                        <defs>
                            <radialGradient id="sphereGrad" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(100 80) scale(60)">
                                <stop offset="0" stop-color="#C8F3FF"/>
                                <stop offset="0.6" stop-color="#2464E8"/>
                                <stop offset="1" stop-color="#0d1525"/>
                            </radialGradient>
                        </defs>
                    </svg>
                </div>
            </section>

            <!-- SEARCH CONTROL STRIP -->
            <div style="background:#18253a; border:1px solid #283750; border-radius:6px; padding:10px 16px; display:flex; justify-content:space-between; align-items:center; margin-bottom:16px;" id="modules">
                <div style="display:flex; gap:6px; align-items:center;">
                    <span style="font-family:Consolas, monospace; font-size:10px; color:#C6F64B;">SEARCH_MODULE:</span>
                    <input type="text" id="portal-search" style="font-family:Consolas, monospace; font-size:11px; padding:5px 10px; border:1px solid #2464E8; background:#0d1525; color:#C8F3FF; border-radius:12px; width:240px;" placeholder="Type application key..." value="${context.store ? context.store.getState().query : ''}" onkeyup="filterDirectory()"/>
                </div>
                <div style="font-family:Consolas, monospace; font-size:10px; color:#C6F64B;">
                    [MATCHES: ${apps.length} / TOTAL: 21]
                </div>
            </div>

            <!-- TWO-COLUMN RACK MODULES -->
            <main style="display:grid; grid-template-columns:repeat(auto-fill, minmax(260px, 1fr)); gap:12px; margin-bottom:20px;">`;
        apps.forEach((app, idx) => {
            html += `
                <div style="background:#121c2d; border:1px solid #283a54; border-radius:6px; padding:12px; font-family:Consolas, monospace;">
                    <div style="font-size:9px; color:#00f0ff; margin-bottom:4px;">MOD_0${idx+1} // [SYS_OK]</div>
                    <div style="display:flex; gap:10px; align-items:center; margin-bottom:6px;">
                        <img src="${app.icon}" alt="${app.name}" style="width:36px; height:36px; border-radius:4px; border:1px solid #00f0ff;"/>
                        <div>
                            <div style="font-weight:bold; font-size:11px; color:#00f0ff;"><a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" style="color:#00f0ff;">${app.name}</a></div>
                            <span class="tag-badge ${app.tagClass}">${app.pricing}</span>
                        </div>
                    </div>
                    <p style="font-size:10px; color:#94a3b8; margin-bottom:10px;">${app.description}</p>
                    <a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" class="btn-dl" style="display:block; text-align:center; background:rgba(0,240,255,0.1); color:#00f0ff; border-color:#00f0ff; border-radius:10px;">EXECUTE GOOGLE PLAY ↗</a>
                </div>`;
        });
        html += `
            </main>

            <!-- FOOTER -->
            <footer style="background:#0d1525; border-top:2px solid #2464E8; padding:16px; text-align:center; font-size:10px; color:#94a3b8; border-radius:0 0 6px 6px;">
                <p>© 2026 S²OLSTICE STUDIO. ALL RIGHTS RESERVED.© 2026 S²olstice Studio. All Rights Reserved.</p>
                <nav style="margin:8px 0;">
                    <a href="about.html" style="color:#C8F3FF;">About Studio</a> |
                    <a href="help.html" style="color:#C8F3FF;">Help Center</a> |
                    <a href="terms.html" style="color:#C8F3FF;">Terms of Service</a> |
                    <a href="privacy.html" style="color:#C8F3FF;">Privacy Policy</a>
                </nav>
                <div class="skin-switcher-bar" style="margin-top:10px;">
                    <span style="color:#C8F3FF;">Website Style:</span>
                    <select id="global-skin-select" class="skin-select" onchange="changeWebsiteStyle(this.value)">
                        <option value="classic-portal">Classic Software Portal (Default)</option>
                        <option value="web-15">Web 1.5 Internet Portal</option>
                        <option value="frutiger-metro">Frutiger Metro Vector</option>
                        <option value="frutiger-corporate">Frutiger Corporate Ecosystem</option>
                        <option value="y2k-futurism" selected>Y2K Futurism Digital Terminal</option>
                        <option value="neo-geocities">Neo-GeoCities Personal Log</option>
                        <option value="neo-web-10">Neo-Web 1.0 Minimal Document</option>
                        <option value="japanese-tech">Japanese Tech Retro Catalogue</option>
                        <option value="digital-industrial">Digital Industrial Workspace</option>
                    </select>
                    <button class="btn-dl" onclick="resetWebsiteStyle()">Reset Style</button>
                </div>
            </footer>
        </div>
    </div>`;
        container.innerHTML = html;
    }

    function update(container, context) { mount(container, context); }
    function unmount(container) { if (container) container.innerHTML = ''; }

    const Y2KFuturismRenderer = { mount, update, unmount };
    if (typeof module !== 'undefined' && module.exports) module.exports = Y2KFuturismRenderer;
    else root.Y2KFuturismRenderer = Y2KFuturismRenderer;
})(typeof window !== 'undefined' ? window : this);
