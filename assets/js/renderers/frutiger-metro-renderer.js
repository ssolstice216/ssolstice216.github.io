/* SSOLSTICE FRUTIGER METRO RENDERER (STYLE 06) */
(function(root) {
    function mount(container, context) {
        if (!container) return;
        const apps = context.apps || [];
        let html = `<div class="metro-grid" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 14px;">`;
        apps.forEach(app => {
            html += `
            <div style="background: #ffffff; border: 2px solid #86efac; border-radius: 12px; padding: 14px; display: flex; flex-direction: column; justify-content: space-between; box-shadow: 0 4px 12px rgba(2,132,199,0.08);">
                <div>
                    <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 8px;">
                        <img src="${app.icon}" alt="${app.name}" style="width: 40px; height: 40px; border-radius: 10px;"/>
                        <div>
                            <div style="font-weight: bold; font-size: 13px; color: #0284c7;"><a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" style="color:#0284c7;">${app.name}</a></div>
                            <span class="tag-badge ${app.tagClass}">${app.pricing}</span>
                        </div>
                    </div>
                    <p style="font-size: 11px; color: #334155; margin-bottom: 12px;">${app.description}</p>
                </div>
                <a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" class="btn-dl" style="text-align: center; border-radius: 20px;">GOOGLE PLAY ↗</a>
            </div>`;
        });
        html += `</div>`;
        container.innerHTML = html;
    }

    function update(container, context) { mount(container, context); }
    function unmount(container) { if (container) container.innerHTML = ''; }

    const FrutigerMetroRenderer = { mount, update, unmount };
    if (typeof module !== 'undefined' && module.exports) module.exports = FrutigerMetroRenderer;
    else root.FrutigerMetroRenderer = FrutigerMetroRenderer;
})(typeof window !== 'undefined' ? window : this);
