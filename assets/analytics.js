/* Estadísticas de uso de la guía; sin seguimiento de eventos ni parámetros URL. */
(() => {
    'use strict';
    if (location.origin !== 'https://dcsibon.github.io') return;

    const paths = new Map([
        ['/kotlin-guia/', '/kotlin-guia/'],
        ['/kotlin-guia/index.html', '/kotlin-guia/'],
        ['/kotlin-guia/intellij-idea.html', '/kotlin-guia/intellij-idea.html'],
        ['/kotlin-guia/prompt-tutor-kotlin.html', '/kotlin-guia/prompt-tutor-kotlin.html']
    ]);
    const path = paths.get(location.pathname);
    if (!path) return;

    // Respeta las preferencias de privacidad expresadas por el navegador.
    if (navigator.globalPrivacyControl === true || navigator.doNotTrack === '1') return;

    window.goatcounter = {
        path: () => path,
        referrer: '',
        no_events: true
    };
    const script = document.createElement('script');
    script.src = 'https://gc.zgo.at/count.js';
    script.async = true;
    script.referrerPolicy = 'no-referrer';
    script.setAttribute('data-goatcounter', 'https://dcsibon.goatcounter.com/count');
    document.head.appendChild(script);
})();
