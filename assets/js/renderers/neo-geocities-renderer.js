/* SSOLSTICE NEO-GEOCITIES FULL-PAGE RENDERER (STYLE 02) */
(function(root) {
    function mount(container, context) {
        if (!container) return;
        const apps = context.apps || [];
        let html = `
        <div class="geocities-container" style="max-width:940px; margin:0 auto; background-color:#241745; border:2px dashed #c084fc; box-shadow:0 0 20px rgba(192,132,252,0.25); padding:20px; font-family:Verdana, sans-serif; color:#f3e8ff;">
            <!-- 1. SMALL WELCOME NOTICE -->
            <div style="text-align:center; font-size:11px; color:#f472b6; font-family:'Courier New', monospace; margin-bottom:8px;">✦ Welcome to the official S²olstice Studio personal software homepage! ✦</div>

            <!-- 2 & 3. CENTERED TITLE & TAGLINE -->
            <header style="text-align:center; margin-bottom:12px;">
                <h1 style="font-family:'Times New Roman', serif; font-size:40px; font-weight:bold; color:#facc15; text-shadow:2px 2px 4px #000; margin:0;">S²olstice Studio</h1>
                <div style="font-size:12px; color:#38bdf8; font-family:'Courier New', monospace; font-weight:bold; letter-spacing:1px; margin-top:4px;">INDEPENDENT MOBILE SOFTWARE DEVELOPER</div>
            </header>

            <!-- 4. NAVIGATION -->
            <nav style="text-align:center; margin:16px 0 12px; font-size:12px;">
                [<a href="#collection" style="color:#38bdf8; font-weight:bold;">Software Collection</a>] |
                [<a href="about.html" style="color:#38bdf8; font-weight:bold;">About Studio</a>] |
                [<a href="help.html" style="color:#38bdf8; font-weight:bold;">Help Center</a>] |
                [<a href="terms.html" style="color:#38bdf8; font-weight:bold;">Terms of Service</a>] |
                [<a href="privacy.html" style="color:#38bdf8; font-weight:bold;">Privacy Policy</a>]
            </nav>

            <!-- 5. RAINBOW SEPARATOR -->
            <div style="height:4px; background:linear-gradient(to right, #ff0000, #ff7f00, #ffff00, #00ff00, #0000ff, #4b0082, #8b00ff); margin:16px 0 20px;"></div>

            <!-- 6. WELCOME BOX -->
            <div style="background-color:#2d1d56; border:1px solid #c084fc; padding:14px 18px; margin-bottom:24px;">
                <h2 style="font-family:'Times New Roman', serif; color:#facc15; font-size:20px; margin-bottom:8px; border-bottom:1px dashed #c084fc; padding-bottom:4px;">Welcome Creators &amp; Android Enthusiasts!</h2>
                <p style="font-size:12px; line-height:1.6;">
                    Hello and welcome to my personal software log! S²olstice Studio is an independent mobile project crafting professional Android camera tools, vintage film emulators, productivity apps, and digital utilities.
                </p>
            </div>

            <!-- 7. COLLECTION GRID -->
            <div id="collection">
                <div style="font-family:'Times New Roman', serif; color:#facc15; font-size:22px; margin:24px 0 12px; border-bottom:2px solid #38bdf8; padding-bottom:4px; display:flex; justify-content:space-between; align-items:baseline;">
                    <span>Personal Software Collections</span>
                    <span style="font-size:12px; color:#f472b6; font-family:'Courier New', monospace;">[${apps.length} Apps]</span>
                </div>

                <div style="display:grid; grid-template-columns:repeat(auto-fill, minmax(260px, 1fr)); gap:14px; margin-bottom:20px;">`;
        apps.forEach(app => {
            html += `
                    <div style="background-color:#2d1d56; border:1px solid #c084fc; padding:12px; display:flex; flex-direction:column; justify-content:space-between;">
                        <div>
                            <div style="display:flex; gap:10px; align-items:center; margin-bottom:8px;">
                                <img src="${app.icon}" alt="${app.name}" style="width:40px; height:40px; border-radius:6px; border:1px solid #c084fc;"/>
                                <div>
                                    <div style="font-weight:bold; font-size:13px; color:#38bdf8;"><a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" style="color:#38bdf8;">${app.name}</a></div>
                                    <span class="tag-badge ${app.tagClass}">${app.pricing}</span>
                                </div>
                            </div>
                            <p style="font-size:11px; color:#d8b4fe; margin-bottom:10px;">${app.description}</p>
                        </div>
                        <a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" class="btn-dl" style="text-align:center;">GET APP ↗</a>
                    </div>`;
        });
        html += `
                </div>
            </div>

            <!-- 8. STUDIO INFO -->
            <div style="background-color:#2d1d56; border:1px solid #38bdf8; padding:16px; margin:28px 0;">
                <h3 style="font-family:'Times New Roman', serif; color:#facc15; font-size:18px; margin-bottom:8px;">Studio Information &amp; Support</h3>
                <p style="font-size:11px; margin-bottom:4px;"><strong>Developer Entity:</strong> S²olstice Studio (ssolstice)</p>
                <p style="font-size:11px; margin-bottom:4px;"><strong>Contact Email:</strong> <a href="mailto:ssolstice216@gmail.com" style="color:#38bdf8;">ssolstice216@gmail.com</a></p>
            </div>

            <!-- 9. 88x31 BADGES -->
            <div style="text-align:center; margin:24px 0;">
                <h4 style="font-family:'Courier New', monospace; font-size:11px; color:#f472b6; margin-bottom:10px;">✦ STUDIO WEB BADGES ✦</h4>
                <div style="display:flex; flex-wrap:wrap; gap:10px; justify-content:center;">
                    <div class="web-badge badge-indie">INDIE STUDIO</div>
                    <div class="web-badge badge-vietnam">MADE IN VN 🇻🇳</div>
                    <div class="web-badge badge-android">ANDROID READY</div>
                    <div class="web-badge badge-handmade">HANDMADE WEB</div>
                </div>
            </div>

            <!-- 10. FOOTER -->
            <footer style="text-align:center; margin-top:24px; padding-top:16px; border-top:2px dashed #c084fc; font-size:11px; color:#d8b4fe;">
                <p>© 2026 S²olstice Studio. All Rights Reserved. Hosted on GitHub Pages.</p>
                <nav style="margin:8px 0;">
                    <a href="about.html" style="color:#38bdf8;">About Studio</a> |
                    <a href="help.html" style="color:#38bdf8;">Help Center</a> |
                    <a href="terms.html" style="color:#38bdf8;">Terms of Service</a> |
                    <a href="privacy.html" style="color:#38bdf8;">Privacy Policy</a>
                </nav>
                <div class="skin-switcher-bar" style="margin-top:12px;">
                    <span>Website Style:</span>
                    <select id="global-skin-select" class="skin-select" onchange="changeWebsiteStyle(this.value)">
                        <option value="classic-portal">Classic Software Portal (Default)</option>
                        <option value="web-15">Web 1.5 Internet Portal</option>
                        <option value="frutiger-metro">Frutiger Metro Vector</option>
                        <option value="frutiger-corporate">Frutiger Corporate Ecosystem</option>
                        <option value="y2k-futurism">Y2K Futurism Digital Terminal</option>
                        <option value="neo-geocities" selected>Neo-GeoCities Personal Log</option>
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

    const NeoGeoCitiesRenderer = { mount, update, unmount };
    if (typeof module !== 'undefined' && module.exports) module.exports = NeoGeoCitiesRenderer;
    else root.NeoGeoCitiesRenderer = NeoGeoCitiesRenderer;
})(typeof window !== 'undefined' ? window : this);
