/* SSOLSTICE FRUTIGER METRO FULL-PAGE RENDERER (STYLE 06) */
(function(root) {
    function mount(container, context) {
        if (!container) return;
        const apps = context.apps || [];
        let html = `
    <div style="max-width:1280px; margin:0 auto; background-color:#FFFFFF; border:2px solid #34318A; box-shadow:0 10px 30px rgba(52,49,138,0.15); font-family:'Trebuchet MS', sans-serif;">
        <!-- GRAPHIC MASTHEAD -->
        <header style="padding:16px 28px; background:#FFFFFF; border-bottom:3px solid #34318A; display:flex; justify-content:space-between; align-items:center;">
            <div>
                <h1 style="font-size:28px; font-weight:bold; letter-spacing:-1px; color:#34318A; text-transform:uppercase; margin:0;">S²olstice <span style="color:#EC2185;">Creative</span> <span style="color:#00B8E4;">Studio</span></h1>
                <div style="font-size:11px; color:#A4D900; font-weight:bold; letter-spacing:1px; margin-top:2px; background:#34318A; display:inline-block; padding:2px 8px;">INDEPENDENT CREATIVE SOFTWARE</div>
            </div>
            <div style="display:flex; align-items:center; gap:16px;">
                <a href="#explore" style="color:#00B8E4;">Explore</a>
                <a href="about.html" style="color:#00B8E4;">About Studio</a>
                <a href="help.html" style="color:#00B8E4;">Support</a>
                <div style="display:flex; gap:4px;">
                    <input type="text" id="portal-search" style="padding:5px 10px; border:2px solid #34318A; width:200px;" placeholder="Search application..." value="${context.store ? context.store.getState().query : ''}" onkeyup="filterDirectory()"/>
                </div>
            </div>
        </header>

        <!-- NAV BAR -->
        <nav style="background:#34318A; padding:0 20px; display:flex; gap:6px; overflow-x:auto;">
            <a href="#" class="metro-nav-tab active" onclick="setCategory('all', this); return false;" style="color:#FFFFFF; background:#EC2185; padding:10px 18px; font-weight:bold; text-decoration:none;">ALL PRODUCTS (${apps.length})</a>
            <a href="#" class="metro-nav-tab" onclick="setCategory('camera', this); return false;" style="color:#FFFFFF; padding:10px 18px; font-weight:bold; text-decoration:none;">CAMERA &amp; PHOTOGRAPHY</a>
            <a href="#" class="metro-nav-tab" onclick="setCategory('film', this); return false;" style="color:#FFFFFF; padding:10px 18px; font-weight:bold; text-decoration:none;">FILM &amp; RETRO</a>
            <a href="#" class="metro-nav-tab" onclick="setCategory('utility', this); return false;" style="color:#FFFFFF; padding:10px 18px; font-weight:bold; text-decoration:none;">UTILITIES</a>
        </nav>

        <!-- VECTOR ARTWORK HERO BANNER -->
        <section style="background:linear-gradient(135deg, #34318A 0%, #00B8E4 50%, #EC2185 100%); color:#FFFFFF; padding:36px; display:flex; justify-content:space-between; align-items:center; min-height:340px;">
            <div style="max-width:600px;">
                <h2 style="font-size:42px; font-weight:900; letter-spacing:-1.5px; line-height:1.05; margin-bottom:12px; text-transform:uppercase; margin:0;">CREATE.<br/>CAPTURE.<br/>EXPERIMENT.</h2>
                <p style="font-size:14px; color:#F5F5EF; margin-top:8px; margin-bottom:24px;">Independent mobile tools crafted for a creative world. Explore professional camera optics &amp; analog film simulations.</p>
                <a href="#explore" style="background:#A4D900; color:#1a1a24; padding:10px 22px; font-weight:bold; text-decoration:none; box-shadow:4px 4px 0 #34318A; display:inline-block;">EXPLORE CREATIVE CATALOGUE ↓</a>
            </div>

            <!-- ORIGINAL SVG VECTOR ARTWORK -->
            <div>
                <svg width="280" height="220" viewBox="0 0 300 240" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <circle cx="150" cy="120" r="100" stroke="#A4D900" stroke-width="4" stroke-dasharray="10 6" opacity="0.8"/>
                    <circle cx="150" cy="120" r="70" stroke="#FFFFFF" stroke-width="2"/>
                    <circle cx="150" cy="120" r="40" fill="#EC2185" opacity="0.9"/>
                    <circle cx="150" cy="120" r="15" fill="#FF841B"/>
                    <path d="M10 200 C 100 120, 200 220, 290 140" stroke="#00B8E4" stroke-width="6" fill="none"/>
                </svg>
            </div>
        </section>

        <!-- MAIN PRODUCT STRIPS -->
        <main style="padding:28px;" id="explore">
            <div style="font-size:11px; font-weight:bold; color:#34318A; margin-bottom:16px; display:flex; justify-content:space-between;">
                <span>CREATIVE APPLICATION CATALOGUE</span>
                <span>Showing ${apps.length} of 21 applications</span>
            </div>

            <div class="metro-grid" style="display:flex; flex-direction:column; gap:10px;">`;
        apps.forEach(app => {
            html += `
                <div style="background:#FFFFFF; border:2px solid #34318A; padding:12px 16px; display:flex; align-items:center; justify-content:space-between; gap:16px;">
                    <div style="display:flex; align-items:center; gap:14px; flex:1;">
                        <img src="${app.icon}" alt="${app.name}" style="width:44px; height:44px; border-radius:6px; border:1px solid #34318A; object-fit:cover;"/>
                        <div>
                            <div style="font-size:13px; font-weight:bold; color:#34318A;"><a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" style="color:#34318A;">${app.name}</a> <span class="tag-badge ${app.tagClass}">${app.pricing}</span></div>
                            <div style="font-size:11px; color:#555555; margin-top:2px;">${app.description}</div>
                        </div>
                    </div>
                    <a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" class="btn-dl" style="background:#EC2185; color:#fff; border:none; border-radius:20px; padding:6px 16px;">GOOGLE PLAY ↗</a>
                </div>`;
        });
        html += `
            </div>
        </main>

        <!-- MULTICOLOR BAR -->
        <div style="height:6px; background:linear-gradient(to right, #00B8E4 0%, #A4D900 25%, #EC2185 50%, #FF841B 75%, #34318A 100%);"></div>

        <!-- FOOTER -->
        <footer style="background-color:#34318A; color:#FFFFFF; padding:24px; text-align:center; font-size:11px;">
            <p>© 2026 S²OLSTICE STUDIO. ALL RIGHTS RESERVED.© 2026 S²olstice Studio. All Rights Reserved.</p>
            <nav style="margin:12px 0;">
                <a href="about.html" style="color:#A4D900;">About Studio</a> |
                <a href="help.html" style="color:#A4D900;">Help Center</a> |
                <a href="terms.html" style="color:#A4D900;">Terms of Service</a> |
                <a href="privacy.html" style="color:#A4D900;">Privacy Policy</a>
            </nav>
            <div class="skin-switcher-bar" style="margin-top:10px;">
                <span style="color:#FFFFFF;">Website Style:</span>
                <select id="global-skin-select" class="skin-select" onchange="changeWebsiteStyle(this.value)">
                    <option value="classic-portal">Classic Software Portal (Default)</option>
                    <option value="web-15">Web 1.5 Internet Portal</option>
                    <option value="frutiger-metro" selected>Frutiger Metro Vector</option>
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

    const FrutigerMetroRenderer = { mount, update, unmount };
    if (typeof module !== 'undefined' && module.exports) module.exports = FrutigerMetroRenderer;
    else root.FrutigerMetroRenderer = FrutigerMetroRenderer;
})(typeof window !== 'undefined' ? window : this);
