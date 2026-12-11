# Apex Market Pros V2: Final Messaging Polish & Launch Readiness Guide

This guide unifies your conversion messaging, CTA hierarchy, and pre-flight verification checks across all **22 canonical routes** so every visitor experiences a consistent, institutional-grade narrative from first click to free account creation.

---

## 1. Unified Brand Narrative & Conversion Hierarchy
Every page across `apexmarketpros.com` reinforces a single, unmistakable conversion arc:

1. **The Hook (Problem):** *"Retail traders have been lied to. Candlesticks are late."* — A candlestick is drawn after the trades inside it have already finished.
2. **The Mechanism (Proof):** **Apex Market Pros V2** ingests real-time **CME Market-By-Order (MBO)** Level-3 depth into append-only raw data primitives and evaluates market structure through **falsifiable hypotheses (H1–H6)**—assigning **0% weight to unvalidated signals** in strict isolation from production.
3. **The Low-Friction Action (CTA):** *"Start for Free — Continue with Google or Email (No Credit Card)"* — Zero desktop downloads, zero Windows VPS fees, and instant browser-native WebGL access.

---

## 2. High-Converting Micro-Copy Swaps (Before vs. After)
Use these exact copy replacements across buttons, banners, and onboarding modals to maximize sign-up conversion:

| Element | Generic Copy (Avoid) | High-Converting Apex V2 Copy (Use) |
| :--- | :--- | :--- |
| **Primary Hero CTA** | `Sign Up Now` | `Start for Free — Open Live MBO Terminal` |
| **Sub-CTA Friction Reducer** | `Free trial available` | `Continue with Google or email · No credit card · Zero install` |
| **Social Proof Badge** | `Trusted by traders` | `72.4% empirical accuracy to date · Audited H1–H6 ledger` |
| **Calculator / Tool CTA** | `Create an account` | `Test this exact size in the 10-Day MBO Sandbox →` |
| **Comparison Page CTA** | `Try Apex today` | `Switch from desktop bloat to 120 FPS WebGL order flow →` |

---

## 3. Pre-Launch 10-Point Verification Gate
Run through this quick audit right after executing `CLAUDE-CODE-SEO-DEPLOY-PROMPT.md`:

- [ ] **Canonical & Redirect Hygiene:** `http://` and `https://www.apexmarketpros.com` both 301-redirect cleanly to `https://apexmarketpros.com/`.
- [ ] **Root Discovery Files:** `/robots.txt`, `/sitemap.xml` (22 routes), `/llms.txt`, and `/<indexnow-key>.txt` all return HTTP `200`.
- [ ] **Social Preview Cards:** `/og-preview.png`, `/og-challenge.png`, `/og-weekly-report.png`, and `/logo.png` render properly in Open Graph validators.
- [ ] **Structured Schema Validation:** Google Rich Results Test confirms valid `Organization`, `WebSite`, `SoftwareApplication`, `Review`, `Dataset`, and `FAQPage` JSON-LD blocks.
- [ ] **Interactive Tools Functional:** Tick calculator, prop-firm drawdown simulator, CME session clock, 60-second diagnostic quiz, 10-day challenge sandbox, and before/after slider all run without console errors.
- [ ] **Iframe Embeds Permissive:** `/widgets/liquidity-gauge/` loads cleanly inside third-party `<iframe>` embeds without `X-Frame-Options` blocks.
- [ ] **YMYL Compliance Visible:** Global footer displays CFTC Rule 4.41 and CME market data disclaimers and links to `/risk-disclosure/`, `/terms/`, and `/privacy/`.
- [ ] **Zero Orphan Routes:** Every one of the 22 routes is reachable within 1–2 clicks from the sticky header or 4-column SEO footer.
- [ ] **Search Console & Bing Submitted:** `sitemap.xml` submitted in Google Search Console and IndexNow ping executed via `indexnow_pinger.py`.
- [ ] **Automation Ready:** `daily_candle_trap_generator.py` (4:05 PM EST post-close cards) and `liquidity_webhook_bot.py` (`H1–H3` Discord/X alerts) tested in dry-run mode.
