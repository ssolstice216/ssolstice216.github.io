/* SSOLSTICE FRUTIGER CORPORATE RENDERER (STYLE 05) */
(function(root) {
    function mount(container, context) {
        if (!container) return;
        const apps = context.apps || [];
        let html = `<div class="corporate-showcase" style="display: flex; flex-direction: column; gap: 10px;">`;
        apps.forEach(app => {
            html += `
            <div style="background: #ffffff; border: 1px solid #9ca3af; border-left: 4px solid #0f4c81; border-radius: 2px; padding: 12px; display: flex; align-items: center; justify-content: space-between; gap: 12px;">
                <div style="display: flex; align-items: center; gap: 12px;">
                    <img src="${app.icon}" alt="${app.name}" style="width: 44px; height: 44px; border-radius: 4px; border: 1px solid #9ca3af;"/>
                    <div>
                        <div style="font-weight: bold; font-size: 12px; color: #0f4c81;"><a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" style="color:#0f4c81;">${app.name}</a> <span class="tag-badge ${app.tagClass}">${app.pricing}</span></div>
                        <div style="font-size: 11px; color: #4b5563; margin-top: 2px;">${app.description}</div>
                    </div>
                </div>
                <a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" class="btn-dl">DOWNLOAD ON GOOGLE PLAY ↗</a>
            </div>`;
        });
        html += `</div>`;
        container.innerHTML = html;
    }

    function update(container, context) { mount(container, context); }
    function unmount(container) { if (container) container.innerHTML = ''; }

    const FrutigerCorporateRenderer = { mount, update, unmount };
    if (typeof module !== 'undefined' && module.exports) module.exports = FrutigerCorporateRenderer;
    else root.FrutigerCorporateRenderer = FrutigerCorporateRenderer;
})(typeof window !== 'undefined' ? window : this);
