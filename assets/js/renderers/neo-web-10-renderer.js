/* SSOLSTICE NEO-WEB 1.0 RENDERER (STYLE 01) */
(function(root) {
    function mount(container, context) {
        if (!container) return;
        const apps = context.apps || [];
        let html = `
        <div class="web10-doc" style="font-family: 'Times New Roman', serif; line-height: 1.6; padding: 12px; background: #fff; color: #000;">
            <p style="font-style: italic; color: #555; margin-bottom: 12px;">Minimal Hypertext Software Directory Index:</p>
            <ul style="padding-left: 20px;">`;
        apps.forEach(app => {
            html += `
            <li style="margin-bottom: 12px;">
                <strong><a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" style="color:#0000cc; text-decoration:underline;">${app.name}</a></strong> —
                <span>${app.description}</span>
                [<span style="font-weight: bold; font-size: 10px;">${app.pricing}</span>]
                <a href="${app.googlePlayUrl}" target="_blank" rel="noopener noreferrer" style="font-weight: bold; color:#0000cc;">[Google Play ↗]</a>
            </li>`;
        });
        html += `</ul></div>`;
        container.innerHTML = html;
    }

    function update(container, context) { mount(container, context); }
    function unmount(container) { if (container) container.innerHTML = ''; }

    const NeoWeb10Renderer = { mount, update, unmount };
    if (typeof module !== 'undefined' && module.exports) module.exports = NeoWeb10Renderer;
    else root.NeoWeb10Renderer = NeoWeb10Renderer;
})(typeof window !== 'undefined' ? window : this);
