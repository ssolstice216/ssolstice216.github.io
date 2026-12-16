/* FILMKIT ADAPTIVE HERO HEADLINE TYPOGRAPHY ENGINE */

(function(root) {
    function fitAdaptiveHeadline() {
        const headline = document.getElementById('fk-hero-headline');
        const span1 = document.getElementById('fk-headline-first');
        const span2 = document.getElementById('fk-headline-second');
        if (!headline || !span1 || !span2) return;

        // On mobile viewports (< 768px), allow natural responsive wrapping
        if (window.innerWidth < 768) {
            headline.style.fontSize = '';
            return;
        }

        const container = headline.parentElement || headline.offsetParent;
        const containerWidth = container ? container.clientWidth : window.innerWidth;
        if (!containerWidth) return;

        const computed = window.getComputedStyle(headline);
        const maxFontSize = 72;
        const minFontSize = 24;
        let targetSize = maxFontSize;

        const testSpan = document.createElement('span');
        testSpan.style.visibility = 'hidden';
        testSpan.style.position = 'absolute';
        testSpan.style.whiteSpace = 'nowrap';
        testSpan.style.fontFamily = computed.fontFamily;
        testSpan.style.fontWeight = computed.fontWeight;
        testSpan.style.letterSpacing = computed.letterSpacing;
        testSpan.style.textTransform = computed.textTransform;
        document.body.appendChild(testSpan);

        const text1 = span1.innerText.trim();
        const text2 = span2.innerText.trim();

        for (let fs = maxFontSize; fs >= minFontSize; fs -= 1) {
            testSpan.style.fontSize = fs + 'px';

            testSpan.innerText = text1;
            const w1 = testSpan.clientWidth;

            testSpan.innerText = text2;
            const w2 = testSpan.clientWidth;

            const maxW = Math.max(w1, w2);
            if (maxW <= containerWidth * 0.98) {
                targetSize = fs;
                break;
            }
        }

        document.body.removeChild(testSpan);
        headline.style.fontSize = targetSize + 'px';
    }

    let resizeTimer = null;
    function handleResize() {
        if (resizeTimer) clearTimeout(resizeTimer);
        resizeTimer = setTimeout(fitAdaptiveHeadline, 50);
    }

    window.addEventListener('resize', handleResize);
    window.addEventListener('filmkitLanguageChanged', fitAdaptiveHeadline);

    if (document.fonts && document.fonts.ready) {
        document.fonts.ready.then(fitAdaptiveHeadline);
    }

    document.addEventListener('DOMContentLoaded', fitAdaptiveHeadline);

    root.fitAdaptiveHeadline = fitAdaptiveHeadline;
})(typeof window !== 'undefined' ? window : this);
