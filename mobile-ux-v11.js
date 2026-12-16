/* THT Customer Survey v11 — progressive enhancement only */
(() => {
  "use strict";
  const root = document.documentElement;
  root.classList.add("tht-survey-v11");

  const theme = document.querySelector('meta[name="theme-color"]');
  if (theme) theme.setAttribute("content", "#1b2058");

  // Keep keyboard focus visible and expose the active survey step to assistive technology.
  const syncActiveStep = () => {
    const steps = document.querySelectorAll("#surveyView .step");
    steps.forEach((step) => {
      if (step.classList.contains("active")) step.setAttribute("aria-current", "step");
      else step.removeAttribute("aria-current");
    });
  };

  const survey = document.getElementById("surveyView");
  if (survey && "MutationObserver" in window) {
    const observer = new MutationObserver(syncActiveStep);
    observer.observe(survey, { subtree: true, attributes: true, attributeFilter: ["class"] });
    syncActiveStep();
  }

  // Keep the fixed mobile navigation clear of the final content and system safe-area.
  const updateActionHeight = () => {
    const bar = document.getElementById("mobileActions");
    if (!bar || !window.matchMedia("(max-width: 700px)").matches || bar.classList.contains("hidden")) {
      root.style.removeProperty("--tht-mobile-action-height");
      return;
    }
    root.style.setProperty("--tht-mobile-action-height", `${Math.ceil(bar.getBoundingClientRect().height)}px`);
  };

  const actionBar = document.getElementById("mobileActions");
  if (actionBar) {
    updateActionHeight();
    if ("ResizeObserver" in window) new ResizeObserver(updateActionHeight).observe(actionBar);
    if ("MutationObserver" in window) {
      new MutationObserver(updateActionHeight).observe(actionBar, { attributes: true, attributeFilter: ["class"] });
    }
    window.addEventListener("resize", updateActionHeight, { passive: true });
  }

  // Improve horizontal dashboard navigation on touch devices without changing its contents.
  document.querySelectorAll(".dashboard .dash-tabs").forEach((tabs) => {
    tabs.setAttribute("aria-label", tabs.getAttribute("aria-label") || "Dashboard sections");
  });
})();
