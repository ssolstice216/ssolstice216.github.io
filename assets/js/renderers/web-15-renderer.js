/* SSOLSTICE WEB 1.5 PORTAL RENDERER (STYLE 03) */
(function(root) {
    function mount(container, context) {
        if (!container) return;
        const apps = context.apps || [];
        let html = `<div class="web15-list" style="display: flex; flex-direction: column; gap: 8px;">`;
        apps.forEach(app => {
            html += `
            <div style="background: #ffffff; border: 1px solid #b0c4de; border-left: 3px solid #24578a; padding: 8px 12px; border-radius: 4px; display: flex; align-items: center; justify-content: space-between; gap: 12px;">
                <div style="display: flex; align-items: center; gap: 10px;">
                    <img src="${app.icon}" alt="${app.name}" style="width: 32px; height: 32px; border-radius: 4px; border: 1px solid #b0c4de;"/>
                    <div>
                        <div style="font-weight: bold; font-size: 11px;"><a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" style="color:#24578a;">${app.name}</a> <span class="tag-badge ${app.tagClass}" style="font-size: 8px;">${app.pricing}</span></div>
                        <div style="color: #555555; font-size: 10px;">${app.description}</div>
                    </div>
                </div>
                <a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" class="btn-dl">GOOGLE PLAY ↗</a>
            </div>`;
        });
        html += `</div>`;
        container.innerHTML = html;
    }

    function update(container, context) { mount(container, context); }
    function unmount(container) { if (container) container.innerHTML = ''; }

    const Web15Renderer = { mount, update, unmount };
    if (typeof module !== 'undefined' && module.exports) module.exports = Web15Renderer;
    else root.Web15Renderer = Web15Renderer;
})(typeof window !== 'undefined' ? window : this);
