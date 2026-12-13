/* SSOLSTICE NEO-WEB 1.0 FULL-PAGE RENDERER (STYLE 01) */
(function(root) {
    function mount(container, context) {
        if (!container) return;
        const apps = context.apps || [];
        let html = `
        <div style="background:#ffffff; color:#000000; font-family:'Times New Roman', Times, serif; font-size:16px; line-height:1.6; padding:20px; max-width:900px; margin:0 auto;">
            <header>
                <h1 style="font-size:32px; font-weight:normal; margin-bottom:0.5em;">S²olstice Studio</h1>
                <p><strong>Independent software developer.</strong></p>
                <p>Welcome to S²olstice Studio — an independent software studio crafting professional Android camera tools, productivity utilities, and digital tools.</p>
                <nav style="margin-top:10px;">
                    <a href="index.html" style="color:#0000cc; text-decoration:underline;">Software Directory</a> |
                    <a href="about.html" style="color:#0000cc; text-decoration:underline;">About Studio</a> |
                    <a href="help.html" style="color:#0000cc; text-decoration:underline;">Help Center</a> |
                    <a href="terms.html" style="color:#0000cc; text-decoration:underline;">Terms of Service</a> |
                    <a href="privacy.html" style="color:#0000cc; text-decoration:underline;">Privacy Policy</a>
                </nav>
            </header>

            <hr style="border:0; border-top:1px solid #000; margin:20px 0;"/>

            <main>
                <h2 style="font-size:24px; font-weight:normal; margin-bottom:0.5em;">Software Index</h2>
                <ul style="padding-left:30px;">`;
        apps.forEach(app => {
            html += `
                    <li style="margin-bottom:12px;">
                        <strong><a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" style="color:#0000cc; text-decoration:underline;">${app.name}</a></strong> —
                        <span>${app.description}</span>
                        [<span style="font-weight:bold; font-size:10px;">${app.pricing}</span>]
                        <a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" style="font-weight:bold; color:#0000cc;">[Google Play ↗]</a>
                    </li>`;
        });
        html += `
                </ul>
            </main>

            <hr style="border:0; border-top:1px solid #000; margin:20px 0;"/>

            <footer style="font-size:12px; color:#555;">
                <p>© 2026 S²olstice Studio. All Rights Reserved. Hosted on GitHub Pages.</p>
                <nav style="margin-top:6px;">
                    <a href="about.html" style="color:#0000cc;">About Studio</a> |
                    <a href="help.html" style="color:#0000cc;">Help Center</a> |
                    <a href="terms.html" style="color:#0000cc;">Terms of Service</a> |
                    <a href="privacy.html" style="color:#0000cc;">Privacy Policy</a>
                </nav>
                <div class="skin-switcher-bar" style="margin-top:16px; font-family:sans-serif; font-size:11px;">
                    <span>Website Style:</span>
                    <select id="global-skin-select" class="skin-select" onchange="changeWebsiteStyle(this.value)">
                        <option value="classic-portal">Classic Software Portal (Default)</option>
                        <option value="web-15">Web 1.5 Internet Portal</option>
                        <option value="frutiger-metro">Frutiger Metro Vector</option>
                        <option value="frutiger-corporate">Frutiger Corporate Ecosystem</option>
                        <option value="y2k-futurism">Y2K Futurism Digital Terminal</option>
                        <option value="neo-geocities">Neo-GeoCities Personal Log</option>
                        <option value="neo-web-10" selected>Neo-Web 1.0 Minimal Document</option>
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

    const NeoWeb10Renderer = { mount, update, unmount };
    if (typeof module !== 'undefined' && module.exports) module.exports = NeoWeb10Renderer;
    else root.NeoWeb10Renderer = NeoWeb10Renderer;
})(typeof window !== 'undefined' ? window : this);
