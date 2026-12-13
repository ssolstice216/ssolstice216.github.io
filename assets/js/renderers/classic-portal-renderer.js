/* SSOLSTICE CLASSIC PORTAL FULL-PAGE RENDERER (STYLE 00) */
(function(root) {
    function mount(container, context) {
        if (!container) return;
        const apps = context.apps || [];
        let html = `
    <div class="portal-container">
        <!-- STUDIO MASTHEAD HEADER -->
        <header class="portal-header">
            <div>
                <a href="index.html" class="portal-brand">S²olstice <span>Studio</span></a>
                <div class="portal-tagline">INDEPENDENT SOFTWARE DEVELOPER</div>
            </div>
            <div style="font-size: 11px; text-align: right;">
                <a href="https://play.google.com/store/apps/dev?id=4762229976399806756" target="_blank" rel="noopener noreferrer" style="color: #ffcc00; font-weight: bold;">Developer Profile ↗</a>
            </div>
        </header>

        <!-- SEARCH & FILTER BAR -->
        <div class="portal-filter-bar">
            <div class="search-input-group">
                <strong>Filter Directory:</strong>
                <input type="text" id="portal-search" class="search-input" placeholder="Search application name or keyword..." value="${context.store ? context.store.getState().query : ''}" onkeyup="filterDirectory()"/>
            </div>

            <div class="cat-tabs-row">
                <button class="cat-tab-btn ${!context.store || context.store.getState().categoryId==='all'?'active':''}" id="count-all" onclick="setCategory('all', this)">All Software (21)</button>
                <button class="cat-tab-btn ${context.store && context.store.getState().categoryId==='camera'?'active':''}" id="count-camera" onclick="setCategory('camera', this)">Camera &amp; Photography (9)</button>
                <button class="cat-tab-btn ${context.store && context.store.getState().categoryId==='film'?'active':''}" id="count-film" onclick="setCategory('film', this)">Film &amp; Retro (6)</button>
                <button class="cat-tab-btn ${context.store && context.store.getState().categoryId==='field'?'active':''}" id="count-field" onclick="setCategory('field', this)">Field &amp; Survey (1)</button>
                <button class="cat-tab-btn ${context.store && context.store.getState().categoryId==='reading'?'active':''}" id="count-reading" onclick="setCategory('reading', this)">Reading &amp; Media (2)</button>
                <button class="cat-tab-btn ${context.store && context.store.getState().categoryId==='utility'?'active':''}" id="count-utility" onclick="setCategory('utility', this)">Utilities &amp; Security (3)</button>
            </div>
        </div>

        <!-- PORTAL GRID -->
        <div class="portal-grid">
            <aside class="portal-sidebar">
                <div class="sidebar-box">
                    <div class="sidebar-box-head">Software Categories</div>
                    <div class="sidebar-box-body">
                        <ul class="cat-list">
                            <li><a href="#" onclick="setCategory('camera'); return false;">Camera &amp; Manual Controls</a></li>
                            <li><a href="#" onclick="setCategory('film'); return false;">Film &amp; Retro Simulators</a></li>
                            <li><a href="#" onclick="setCategory('field'); return false;">Field &amp; Timeline Survey</a></li>
                            <li><a href="#" onclick="setCategory('reading'); return false;">Reading &amp; Live Media</a></li>
                            <li><a href="#" onclick="setCategory('utility'); return false;">Vault &amp; Security Tools</a></li>
                        </ul>
                    </div>
                </div>

                <div class="sidebar-box">
                    <div class="sidebar-box-head">Featured Highlight</div>
                    <div class="sidebar-box-body" style="text-align: center;">
                        <a href="https://play.google.com/store/apps/details?id=com.s2.camera" target="_blank" rel="noopener noreferrer">
                            <img src="wtfc_icon.svg" alt="WTFC" style="width: 44px; height: 44px; margin: 0 auto 6px; border-radius: 8px; border: 1px solid #ccc;"/>
                        </a>
                        <div style="font-weight: bold; font-size: 12px;">
                            <a href="https://play.google.com/store/apps/details?id=com.s2.camera" target="_blank" rel="noopener noreferrer">WTFC: RAW &amp; Manual Camera</a>
                        </div>
                        <p style="font-size: 10px; color: #555; margin: 4px 0;">RAW DNG, Manual Exposure &amp; Cinema Video</p>
                        <a href="https://play.google.com/store/apps/details?id=com.s2.camera" target="_blank" rel="noopener noreferrer" class="btn-dl">GOOGLE PLAY ↗</a>
                    </div>
                </div>

                <div class="sidebar-box">
                    <div class="sidebar-box-head">Studio Information</div>
                    <div class="sidebar-box-body" style="font-size: 10px; color: #444;">
                        <strong>Developer:</strong> S²olstice Studio<br/>
                        <strong>Portfolio:</strong> 21 Android Applications<br/>
                        <strong>Platform:</strong> Google Play Store
                    </div>
                </div>

                <div class="sidebar-box">
                    <div class="sidebar-box-head">Contact &amp; Support</div>
                    <div class="sidebar-box-body" style="font-size: 10px; color: #444;">
                        <strong>Email:</strong> <a href="mailto:ssolstice216@gmail.com">ssolstice216@gmail.com</a><br/>
                        <strong>Help Center:</strong> <a href="help.html">Support Portal</a><br/>
                        <strong>Privacy:</strong> <a href="privacy.html">Privacy Statement</a>
                    </div>
                </div>

                <div class="sidebar-box">
                    <div class="sidebar-box-head">Studio Badges</div>
                    <div class="sidebar-box-body">
                        <div class="web-badge-container">
                            <div class="web-badge badge-indie">INDIE STUDIO</div>
                            <div class="web-badge badge-vietnam">MADE IN VN 🇻🇳</div>
                            <div class="web-badge badge-android">ANDROID READY</div>
                            <div class="web-badge badge-handmade">HANDMADE WEB</div>
                        </div>
                    </div>
                </div>
            </aside>

            <main class="portal-main">
                <div class="notice-banner">
                    Welcome to <strong>S²olstice Studio</strong> — an independent software studio crafting professional Android camera tools, productivity utilities, and digital tools.
                </div>

                <div class="section-title-bar">
                    <span>SOFTWARE DIRECTORY</span>
                    <span id="result-count" style="font-weight: normal; font-size: 11px; color: #555;">Showing ${apps.length} of 21 applications</span>
                </div>

                <table class="directory-table" id="directory-table">
                    <thead>
                        <tr>
                            <th class="col-name">Software Name</th>
                            <th class="col-desc">Description</th>
                            <th class="col-pricing">Pricing</th>
                            <th class="col-action">Action</th>
                        </tr>
                    </thead>
                    <tbody>`;
        apps.forEach(app => {
            html += `
            <tr data-category="${app.category}" onclick="onRowClick(event, '${app.googlePlayUrl}')">
                <td>
                    <div class="app-identity">
                        <a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer"><img src="${app.icon}" alt="${app.name}"/></a>
                        <div class="app-name"><a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer">${app.name}</a></div>
                    </div>
                </td>
                <td>${app.description}</td>
                <td class="col-pricing"><span class="tag-badge ${app.tagClass}">${app.pricing}</span></td>
                <td class="col-action"><a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" class="btn-dl">GOOGLE PLAY ↗</a></td>
            </tr>`;
        });
        html += `</tbody></table>
            </main>
        </div>

        <!-- PORTAL FOOTER WITH STYLE SELECTOR -->
        <footer class="portal-footer">
            <div>© 2026 S²olstice Studio. All Rights Reserved. Hosted on GitHub Pages.</div>
            <nav>
                <a href="about.html">About Studio</a> |
                <a href="help.html">Help Center</a> |
                <a href="terms.html">Terms of Service</a> |
                <a href="privacy.html">Privacy Policy</a>
            </nav>
            <div class="skin-switcher-bar">
                <span>Website Style:</span>
                <select id="global-skin-select" class="skin-select" onchange="changeWebsiteStyle(this.value)">
                    <option value="classic-portal">Classic Software Portal (Default)</option>
                    <option value="web-15">Web 1.5 Internet Portal</option>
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

    const ClassicPortalRenderer = { mount, update, unmount };
    if (typeof module !== 'undefined' && module.exports) module.exports = ClassicPortalRenderer;
    else root.ClassicPortalRenderer = ClassicPortalRenderer;
})(typeof window !== 'undefined' ? window : this);
