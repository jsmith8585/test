/**
 * Apex Market Pros V2 — First-Touch UTM & Funnel Attribution Tracker
 * Drop into root layout so every organic tool, widget, bot, and partner click
 * persists across signup and Stripe checkout metadata.
 */
(function () {
  const STORAGE_KEY = "amp_first_touch_attribution";
  const params = new URLSearchParams(window.location.search);
  const utmSource = params.get("utm_source");
  const utmMedium = params.get("utm_medium");
  const utmCampaign = params.get("utm_campaign");
  const refCode = params.get("ref");

  if ((utmSource || refCode) && !localStorage.getItem(STORAGE_KEY)) {
    const payload = {
      utm_source: utmSource || "direct_referral",
      utm_medium: utmMedium || "organic",
      utm_campaign: utmCampaign || "none",
      ref: refCode || null,
      landing_path: window.location.pathname,
      landed_at: new Date().toISOString(),
    };
    localStorage.setItem(STORAGE_KEY, JSON.stringify(payload));
  }

  // Forward preferred symbol/mode from programmatic market pages to signup links
  const path = window.location.pathname;
  let inferredSymbol = null;
  if (path.includes("/es-futures")) inferredSymbol = "ES";
  else if (path.includes("/nq-futures")) inferredSymbol = "NQ";
  else if (path.includes("/cl-crude-oil")) inferredSymbol = "CL";
  else if (path.includes("/gc-gold")) inferredSymbol = "GC";
  else if (path.includes("/0dte-spx")) inferredSymbol = "SPX";

  if (inferredSymbol) {
    sessionStorage.setItem("amp_preferred_symbol", inferredSymbol);
  }

  window.getApexAttribution = function () {
    try {
      return {
        attribution: JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}"),
        preferred_symbol: sessionStorage.getItem("amp_preferred_symbol") || "ES",
      };
    } catch (_) {
      return { attribution: {}, preferred_symbol: "ES" };
    }
  };
})();
