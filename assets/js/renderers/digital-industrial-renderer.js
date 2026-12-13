/* SSOLSTICE DIGITAL INDUSTRIAL RENDERER (STYLE 08) */
(function(root) {
    function mount(container, context) {
        if (!container) return;
        const apps = context.apps || [];
        let html = `<div class="industrial-workspace" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); gap: 10px; font-family: Consolas, monospace; background:#111317; padding:12px; border-radius:4px; border:1px solid #3b4252;">`;
        apps.forEach(app => {
            html += `
            <div style="background: #1a1d24; border: 1px solid #3b4252; border-left: 3px solid #f5c518; padding: 10px; display: flex; flex-direction: column; justify-content: space-between;">
                <div>
                    <div style="display: flex; gap: 10px; align-items: center; margin-bottom: 6px;">
                        <img src="${app.icon}" alt="${app.name}" style="width: 36px; height: 36px; border-radius: 4px; border: 1px solid #3b4252;"/>
                        <div>
                            <div style="font-weight: bold; font-size: 11px; color: #f5c518;"><a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" style="color:#f5c518;">${app.name}</a></div>
                            <span class="tag-badge ${app.tagClass}">${app.pricing}</span>
                        </div>
                    </div>
                    <p style="font-size: 10px; color: #8892b0; margin-bottom: 8px;">${app.description}</p>
                </div>
                <a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" class="btn-dl" style="text-align: center; background:#252a36; color:#f5c518; border-color:#3b4252;">GOOGLE PLAY ↗</a>
            </div>`;
        });
        html += `</div>`;
        container.innerHTML = html;
    }

    function update(container, context) { mount(container, context); }
    function unmount(container) { if (container) container.innerHTML = ''; }

    const DigitalIndustrialRenderer = { mount, update, unmount };
    if (typeof module !== 'undefined' && module.exports) module.exports = DigitalIndustrialRenderer;
    else root.DigitalIndustrialRenderer = DigitalIndustrialRenderer;
})(typeof window !== 'undefined' ? window : this);
