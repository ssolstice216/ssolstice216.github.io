/* SSOLSTICE NEO-GEOCITIES RENDERER (STYLE 02) */
(function(root) {
    function mount(container, context) {
        if (!container) return;
        const apps = context.apps || [];
        let html = `
        <div class="geocities-container" style="background:#241745; border:2px dashed #c084fc; padding:16px;">
            <div style="font-size: 13px; font-weight: bold; color: #facc15; margin-bottom: 12px;">✦ PERSONAL SOFTWARE LOG COLLECTION ✦</div>
            <div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 12px;">`;
        apps.forEach(app => {
            html += `
            <div style="background:#2d1d56; border:1px solid #c084fc; padding:12px; display:flex; flex-direction:column; justify-content:space-between;">
                <div>
                    <div style="display:flex; gap:10px; align-items:center; margin-bottom:8px;">
                        <img src="${app.icon}" alt="${app.name}" style="width:38px; height:38px; border-radius:4px; border:1px solid #c084fc;"/>
                        <div>
                            <div style="font-weight:bold; font-size:12px; color:#38bdf8;"><a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" style="color:#38bdf8;">${app.name}</a></div>
                            <span class="tag-badge ${app.tagClass}">${app.pricing}</span>
                        </div>
                    </div>
                    <p style="font-size:10px; color:#d8b4fe; margin-bottom:10px;">${app.description}</p>
                </div>
                <a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" class="btn-dl" style="text-align:center;">GET APP ↗</a>
            </div>`;
        });
        html += `</div></div>`;
        container.innerHTML = html;
    }

    function update(container, context) { mount(container, context); }
    function unmount(container) { if (container) container.innerHTML = ''; }

    const NeoGeoCitiesRenderer = { mount, update, unmount };
    if (typeof module !== 'undefined' && module.exports) module.exports = NeoGeoCitiesRenderer;
    else root.NeoGeoCitiesRenderer = NeoGeoCitiesRenderer;
})(typeof window !== 'undefined' ? window : this);
