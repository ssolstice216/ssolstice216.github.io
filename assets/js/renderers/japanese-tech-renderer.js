/* SSOLSTICE JAPANESE TECH RETRO RENDERER (STYLE 04) */
(function(root) {
    function mount(container, context) {
        if (!container) return;
        const apps = context.apps || [];
        let html = `<div class="jp-catalogue" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); gap: 12px;">`;
        apps.forEach((app, idx) => {
            html += `
            <div style="background: #ffffff; border: 1px solid #cccccc; padding: 12px; display: flex; flex-direction: column; justify-content: space-between;">
                <div>
                    <div style="font-size: 9px; color: #cc0000; font-weight: bold; margin-bottom: 4px;">SPEC NO. 0${idx+1}</div>
                    <div style="display: flex; gap: 8px; margin-bottom: 8px; align-items: center;">
                        <img src="${app.icon}" alt="${app.name}" style="width: 36px; height: 36px; border: 1px solid #ccc; border-radius:2px;"/>
                        <div>
                            <div style="font-weight: bold; font-size: 11px; color: #003399;"><a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" style="color:#003399;">${app.name}</a></div>
                            <span class="tag-badge ${app.tagClass}">${app.pricing}</span>
                        </div>
                    </div>
                    <p style="font-size: 10px; color: #666666; margin-bottom: 10px;">${app.description}</p>
                </div>
                <a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" class="btn-dl" style="text-align: center;">CATALOGUE DIRECT ↗</a>
            </div>`;
        });
        html += `</div>`;
        container.innerHTML = html;
    }

    function update(container, context) { mount(container, context); }
    function unmount(container) { if (container) container.innerHTML = ''; }

    const JapaneseTechRenderer = { mount, update, unmount };
    if (typeof module !== 'undefined' && module.exports) module.exports = JapaneseTechRenderer;
    else root.JapaneseTechRenderer = JapaneseTechRenderer;
})(typeof window !== 'undefined' ? window : this);
