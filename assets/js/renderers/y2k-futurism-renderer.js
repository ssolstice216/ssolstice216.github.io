/* SSOLSTICE Y2K FUTURISM RENDERER (STYLE 07) */
(function(root) {
    function mount(container, context) {
        if (!container) return;
        const apps = context.apps || [];
        let html = `<div class="y2k-rack" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(240px, 1fr)); gap: 12px; background:#121620; padding:12px; border-radius:6px; border:1px solid #2dd4bf;">`;
        apps.forEach((app, idx) => {
            html += `
            <div style="background: #181d2a; border: 1px solid #2dd4bf; padding: 12px; font-family: Consolas, monospace; border-radius:4px;">
                <div style="font-size: 9px; color: #00f0ff; margin-bottom: 4px;">MOD_0${idx+1} // [SYS_OK]</div>
                <div style="display: flex; gap: 10px; align-items: center; margin-bottom: 6px;">
                    <img src="${app.icon}" alt="${app.name}" style="width: 36px; height: 36px; border-radius: 4px; border: 1px solid #00f0ff;"/>
                    <div>
                        <div style="font-weight: bold; font-size: 11px; color: #00f0ff;"><a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" style="color:#00f0ff;">${app.name}</a></div>
                        <span class="tag-badge ${app.tagClass}">${app.pricing}</span>
                    </div>
                </div>
                <p style="font-size: 10px; color: #94a3b8; margin-bottom: 10px;">${app.description}</p>
                <a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" class="btn-dl" style="display: block; text-align: center; background:rgba(0,240,255,0.1); color:#00f0ff; border-color:#00f0ff;">EXECUTE GOOGLE PLAY ↗</a>
            </div>`;
        });
        html += `</div>`;
        container.innerHTML = html;
    }

    function update(container, context) { mount(container, context); }
    function unmount(container) { if (container) container.innerHTML = ''; }

    const Y2KFuturismRenderer = { mount, update, unmount };
    if (typeof module !== 'undefined' && module.exports) module.exports = Y2KFuturismRenderer;
    else root.Y2KFuturismRenderer = Y2KFuturismRenderer;
})(typeof window !== 'undefined' ? window : this);
