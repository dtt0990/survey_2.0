/*
 * THT Customer Survey 2.0 — Mobile UX v11 runtime
 * Safe presentation/accessibility enhancements only.
 * No API calls, analytics, cookies, localStorage or changes to survey data.
 */
(function () {
  'use strict';

  var root = document.documentElement;
  var media = window.matchMedia ? window.matchMedia('(max-width: 700px)') : null;
  var resizeFrame = 0;

  function syncViewport() {
    var viewport = window.visualViewport;
    var height = viewport && viewport.height ? viewport.height : window.innerHeight;
    if (height && Number.isFinite(height)) {
      root.style.setProperty('--v11-viewport-height', Math.round(height) + 'px');
    }
    root.classList.toggle('v11-mobile', !!(media && media.matches));
  }

  function scheduleViewportSync() {
    if (resizeFrame) window.cancelAnimationFrame(resizeFrame);
    resizeFrame = window.requestAnimationFrame(function () {
      resizeFrame = 0;
      syncViewport();
    });
  }

  function addLiveRegion(selector, politeness) {
    var element = document.querySelector(selector);
    if (element && !element.hasAttribute('aria-live')) {
      element.setAttribute('aria-live', politeness || 'polite');
    }
  }

  syncViewport();
  window.addEventListener('resize', scheduleViewportSync, { passive: true });
  window.addEventListener('orientationchange', scheduleViewportSync, { passive: true });

  if (window.visualViewport) {
    window.visualViewport.addEventListener('resize', scheduleViewportSync, { passive: true });
  }

  if (media && typeof media.addEventListener === 'function') {
    media.addEventListener('change', scheduleViewportSync);
  } else if (media && typeof media.addListener === 'function') {
    media.addListener(scheduleViewportSync);
  }

  addLiveRegion('#progressCopy', 'polite');
  addLiveRegion('#statusBox', 'assertive');
  addLiveRegion('#adminLoginStatus', 'polite');
  addLiveRegion('#wfLoginError', 'assertive');
  addLiveRegion('#dashboardLoading', 'polite');
})();
