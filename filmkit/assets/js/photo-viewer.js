/* SSOLSTICE FILMKIT IMMERSIVE PHOTOGRAPHY VIEWER ENGINE */

(function(root) {
    let viewerState = {
        open: false,
        currentIndex: 0,
        photos: [],
        zoom: 1,
        panX: 0,
        panY: 0,
        triggerElement: null
    };

    let elements = {};
    let isDragging = false;
    let startX = 0, startY = 0;
    let initialPanX = 0, initialPanY = 0;
    let touchStartX = 0, touchStartY = 0;
    let touchStartTime = 0;

    function initViewer() {
        if (document.getElementById('pv-overlay')) return;

        const overlay = document.createElement('div');
        overlay.id = 'pv-overlay';
        overlay.className = 'pv-overlay';
        overlay.setAttribute('role', 'dialog');
        overlay.setAttribute('aria-modal', 'true');
        overlay.setAttribute('aria-label', 'Photography Viewer');

        overlay.innerHTML = `
            <div class="pv-top-bar">
                <div class="pv-counter" id="pv-counter">1 / 12</div>
                <div class="pv-top-actions">
                    <button class="pv-btn" id="pv-btn-zoom-out" aria-label="Zoom Out" title="Zoom Out (−)">−</button>
                    <button class="pv-btn" id="pv-btn-zoom-in" aria-label="Zoom In" title="Zoom In (+)">+</button>
                    <button class="pv-btn" id="pv-btn-close" aria-label="Close Viewer" title="Close (Esc)">✕</button>
                </div>
            </div>
            <button class="pv-nav-btn pv-nav-prev" id="pv-btn-prev" aria-label="Previous Photograph" title="Previous (←)">‹</button>
            <button class="pv-nav-btn pv-nav-next" id="pv-btn-next" aria-label="Next Photograph" title="Next (→)">›</button>
            <div class="pv-stage" id="pv-stage">
                <img id="pv-image" class="pv-image" src="" alt="Photo Viewer"/>
            </div>
        `;

        document.body.appendChild(overlay);

        elements = {
            overlay: overlay,
            counter: document.getElementById('pv-counter'),
            image: document.getElementById('pv-image'),
            stage: document.getElementById('pv-stage'),
            btnClose: document.getElementById('pv-btn-close'),
            btnZoomIn: document.getElementById('pv-btn-zoom-in'),
            btnZoomOut: document.getElementById('pv-btn-zoom-out'),
            btnPrev: document.getElementById('pv-btn-prev'),
            btnNext: document.getElementById('pv-btn-next')
        };

        bindEvents();
    }

    function bindEvents() {
        elements.btnClose.addEventListener('click', closeViewer);
        elements.btnZoomIn.addEventListener('click', zoomIn);
        elements.btnZoomOut.addEventListener('click', zoomOut);
        elements.btnPrev.addEventListener('click', prevPhoto);
        elements.btnNext.addEventListener('click', nextPhoto);

        // Overlay backdrop click to close
        elements.overlay.addEventListener('click', function(e) {
            if (e.target === elements.overlay || e.target === elements.stage) {
                closeViewer();
            }
        });

        // Double click to toggle zoom
        elements.image.addEventListener('dblclick', function(e) {
            e.preventDefault();
            if (viewerState.zoom > 1) {
                resetTransform();
            } else {
                setZoom(2.5);
            }
        });

        // Mouse Wheel Zooming
        elements.stage.addEventListener('wheel', function(e) {
            if (!viewerState.open) return;
            e.preventDefault();
            const delta = e.deltaY < 0 ? 0.25 : -0.25;
            setZoom(viewerState.zoom + delta);
        }, { passive: false });

        // Mouse Drag Panning
        elements.image.addEventListener('mousedown', function(e) {
            if (viewerState.zoom <= 1) return;
            e.preventDefault();
            isDragging = true;
            startX = e.clientX;
            startY = e.clientY;
            initialPanX = viewerState.panX;
            initialPanY = viewerState.panY;
            elements.image.classList.add('pv-panning');
        });

        window.addEventListener('mousemove', function(e) {
            if (!isDragging) return;
            const dx = e.clientX - startX;
            const dy = e.clientY - startY;
            viewerState.panX = initialPanX + dx;
            viewerState.panY = initialPanY + dy;
            updateTransform();
        });

        window.addEventListener('mouseup', function() {
            if (isDragging) {
                isDragging = false;
                elements.image.classList.remove('pv-panning');
            }
        });

        // Keyboard Controls
        window.addEventListener('keydown', function(e) {
            if (!viewerState.open) return;
            if (e.key === 'Escape') closeViewer();
            else if (e.key === 'ArrowLeft') prevPhoto();
            else if (e.key === 'ArrowRight') nextPhoto();
            else if (e.key === '+' || e.key === '=') zoomIn();
            else if (e.key === '-') zoomOut();
        });

        // Mobile Touch Gestures (Swipe & Drag)
        elements.stage.addEventListener('touchstart', function(e) {
            if (!viewerState.open) return;
            if (e.touches.length === 1) {
                touchStartX = e.touches[0].clientX;
                touchStartY = e.touches[0].clientY;
                touchStartTime = Date.now();
                if (viewerState.zoom > 1) {
                    isDragging = true;
                    startX = touchStartX;
                    startY = touchStartY;
                    initialPanX = viewerState.panX;
                    initialPanY = viewerState.panY;
                }
            }
        }, { passive: true });

        elements.stage.addEventListener('touchmove', function(e) {
            if (!viewerState.open || !isDragging || viewerState.zoom <= 1) return;
            if (e.touches.length === 1) {
                const dx = e.touches[0].clientX - startX;
                const dy = e.touches[0].clientY - startY;
                viewerState.panX = initialPanX + dx;
                viewerState.panY = initialPanY + dy;
                updateTransform();
            }
        }, { passive: true });

        elements.stage.addEventListener('touchend', function(e) {
            if (!viewerState.open) return;
            if (isDragging) {
                isDragging = false;
            }
            if (e.changedTouches.length === 1 && viewerState.zoom <= 1) {
                const touchEndX = e.changedTouches[0].clientX;
                const touchEndY = e.changedTouches[0].clientY;
                const dx = touchEndX - touchStartX;
                const dy = touchEndY - touchStartY;
                const dt = Date.now() - touchStartTime;

                // Swipe left/right for next/prev
                if (dt < 400 && Math.abs(dx) > 50 && Math.abs(dy) < 80) {
                    if (dx < 0) nextPhoto();
                    else prevPhoto();
                }
                // Swipe down to dismiss
                else if (dt < 400 && dy > 100 && Math.abs(dx) < 60) {
                    closeViewer();
                }
            }
        }, { passive: true });
    }

    function resetTransform() {
        viewerState.zoom = 1;
        viewerState.panX = 0;
        viewerState.panY = 0;
        updateTransform();
    }

    function setZoom(newZoom) {
        viewerState.zoom = Math.max(1, Math.min(4, newZoom));
        if (viewerState.zoom === 1) {
            viewerState.panX = 0;
            viewerState.panY = 0;
        }
        updateTransform();
    }

    function zoomIn() { setZoom(viewerState.zoom + 0.5); }
    function zoomOut() { setZoom(viewerState.zoom - 0.5); }

    function updateTransform() {
        if (!elements.image) return;
        elements.image.style.transform = `translate3d(${viewerState.panX}px, ${viewerState.panY}px, 0) scale(${viewerState.zoom})`;
        if (viewerState.zoom > 1) {
            elements.image.classList.add('pv-zoomed');
        } else {
            elements.image.classList.remove('pv-zoomed');
        }
    }

    function loadPhoto(index) {
        if (index < 0 || index >= viewerState.photos.length) return;
        viewerState.currentIndex = index;
        const photo = viewerState.photos[index];
        resetTransform();

        elements.image.src = photo.src;
        elements.image.alt = photo.alt || `Photograph ${index + 1}`;
        elements.counter.textContent = `${index + 1} / ${viewerState.photos.length}`;

        // Disable nav arrows at boundaries
        if (index === 0) elements.btnPrev.classList.add('pv-nav-disabled');
        else elements.btnPrev.classList.remove('pv-nav-disabled');

        if (index === viewerState.photos.length - 1) elements.btnNext.classList.add('pv-nav-disabled');
        else elements.btnNext.classList.remove('pv-nav-disabled');

        // Preload adjacent images
        if (index > 0) new Image().src = viewerState.photos[index - 1].src;
        if (index < viewerState.photos.length - 1) new Image().src = viewerState.photos[index + 1].src;
    }

    function prevPhoto() {
        if (viewerState.currentIndex > 0) {
            loadPhoto(viewerState.currentIndex - 1);
        }
    }

    function nextPhoto() {
        if (viewerState.currentIndex < viewerState.photos.length - 1) {
            loadPhoto(viewerState.currentIndex + 1);
        }
    }

    function openViewer(photos, startIndex, triggerElement) {
        initViewer();
        viewerState.photos = photos || [];
        viewerState.triggerElement = triggerElement || null;
        viewerState.open = true;

        document.body.classList.add('pv-open');
        elements.overlay.classList.add('pv-visible');

        loadPhoto(startIndex || 0);
        elements.btnClose.focus();
    }

    function closeViewer() {
        if (!viewerState.open) return;
        viewerState.open = false;
        document.body.classList.remove('pv-open');
        elements.overlay.classList.remove('pv-visible');
        resetTransform();

        if (viewerState.triggerElement && viewerState.triggerElement.focus) {
            viewerState.triggerElement.focus();
        }
    }

    function bindGalleryItems(gallerySelector) {
        const items = document.querySelectorAll(gallerySelector || '.fk-gallery-item img');
        const photoList = [];

        items.forEach((img, idx) => {
            photoList.push({
                src: img.src,
                alt: img.alt || `Photograph ${idx + 1}`
            });

            img.style.cursor = 'pointer';
            img.setAttribute('tabindex', '0');
            img.setAttribute('role', 'button');
            img.setAttribute('aria-label', `View photograph ${idx + 1} in fullscreen`);

            img.addEventListener('click', function(e) {
                e.preventDefault();
                openViewer(photoList, idx, img);
            });

            img.addEventListener('keydown', function(e) {
                if (e.key === 'Enter' || e.key === ' ') {
                    e.preventDefault();
                    openViewer(photoList, idx, img);
                }
            });
        });
    }

    const PhotoViewer = {
        open: openViewer,
        close: closeViewer,
        bindGallery: bindGalleryItems
    };

    if (typeof module !== 'undefined' && module.exports) {
        module.exports = PhotoViewer;
    } else {
        root.PhotoViewer = PhotoViewer;
    }

    document.addEventListener('DOMContentLoaded', function() {
        bindGalleryItems('.fk-gallery-item img');
    });
})(typeof window !== 'undefined' ? window : this);
