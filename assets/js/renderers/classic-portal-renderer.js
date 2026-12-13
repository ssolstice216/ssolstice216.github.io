/* SSOLSTICE CLASSIC PORTAL RENDERER (STYLE 00) */
(function(root) {
    function mount(container, context) {
        if (!container) return;
        const apps = context.apps || [];
        let html = `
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
            <tr data-category="${app.category}">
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
        html += `</tbody></table>`;
        container.innerHTML = html;
    }

    function update(container, context) {
        mount(container, context);
    }

    function unmount(container) {
        if (container) container.innerHTML = '';
    }

    const ClassicPortalRenderer = { mount, update, unmount };
    if (typeof module !== 'undefined' && module.exports) module.exports = ClassicPortalRenderer;
    else root.ClassicPortalRenderer = ClassicPortalRenderer;
})(typeof window !== 'undefined' ? window : this);
