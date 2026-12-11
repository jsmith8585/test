# Claude Code Prompt: Deploy Apex Market Pros V2 Master SEO, GEO & Organic Growth Package

Copy and paste the entire prompt below into your local **Claude Code** terminal inside the root of your `apexmarketpros.com` repository:

---

```text
You are executing a complete SEO, Generative Engine Optimization (GEO), compliance, and organic growth deployment for Apex Market Pros V2 (apexmarketpros.com).

Operate in a new Git branch (`git checkout -b feat/seo-geo-v2-rollout`) and inspect the existing project framework (Next.js / Vite / React / static public folder) before writing files.

### Phase 1: Root Crawler, GEO & Edge Redirect Configuration
1. Ensure `public/robots.txt` allows all standard search crawlers plus `GPTBot`, `Google-Extended`, `PerplexityBot`, and `ClaudeBot`, and declares `Sitemap: https://apexmarketpros.com/sitemap.xml`.
2. Ensure `public/llms.txt` is served at `/llms.txt` with plain `text/plain; charset=utf-8` headers summarizing Apex Market Pros V2's empirical quantitative architecture (`H1–H6` falsifiable hypotheses, 0% weight for unvalidated signals, append-only raw data primitives, and strict isolation from production).
3. Update `public/sitemap.xml` with all 18 canonical routes (`/`, `/architecture/`, `/audit/`, `/challenge/`, `/compare/`, `/compare/apex-vs-bookmap/`, `/compare/apex-vs-sierra-chart/`, `/markets/es-futures/`, `/markets/nq-futures/`, `/learn/cme-mbo-order-flow/`, `/learn/footprint-imbalance/`, `/research/weekly-liquidity-report/`, `/tools/futures-tick-calculator/`, `/tools/market-hours/`, `/widgets/liquidity-gauge/`, `/risk-disclosure/`, `/terms/`, `/privacy/`).
4. Merge the 301 `www` -> apex domain redirects, `X-Frame-Options: ALLOWALL` on `/widgets/*`, and static caching headers from `vercel.json` into the project's hosting config without breaking existing API routes.
5. Copy `public/og-preview.png`, `public/og-challenge.png`, `public/og-weekly-report.png`, and `public/logo.png` into the public root so all Open Graph and Twitter social cards resolve with HTTP 200.

### Phase 2: Homepage `<head>` Metadata, JSON-LD Graph & Semantic Architecture Section
1. Update the root/homepage `<head>` metadata to use:
   - Title: `Apex Market Pros | Institutional Order Flow & Empirical Quantitative Trading`
   - Description: `Candlesticks are late. Apex Market Pros V2 delivers institutional CME Market-By-Order (MBO) depth, real-time order flow, and empirical quantitative analytics built on falsifiable hypotheses (H1–H6) and zero weight for unvalidated signals.`
   - Canonical: `https://apexmarketpros.com/`
2. Inject the `@graph` JSON-LD structured data (`Organization`, `WebSite`, `SoftwareApplication`, `Review`, and `FAQPage`) into the homepage `<head>` ensuring valid JSON syntax and zero duplicate schemas.
3. Add the semantic "Empirical Quantitative Architecture—Built Like a Quant Lab, Not a Marketing Funnel" 4-card section and the interactive "Candlestick vs. Real-Time CME Order Flow" before/after slider directly below the homepage hero section (`72.4% accurate to date`), matching our white, black, royal blue (`#1E6FFF`), and electric orange (`#FF6B00`) brand palette.

### Phase 3: Programmatic Routes, Interactive Tools & YMYL Compliance Pages
Ensure all routes render full server-side or static HTML on initial load (no blank client-side loading shells for crawlers) and share the unified global navigation header and 4-column SEO footer with CFTC Rule 4.41 & CME market data disclosures:
- `/architecture/` — V2 Quantitative Blueprint (`H1–H6`, zero-weight gating, append-only primitives, production isolation)
- `/audit/` — Live Signal Accuracy Audit & Hypothesis Ledger (`72.4%` cumulative accuracy)
- `/challenge/` — Prop-Firm Order Flow Challenge Sandbox & Verified Scorecard generator
- `/compare/`, `/compare/apex-vs-bookmap/`, `/compare/apex-vs-sierra-chart/`
- `/markets/es-futures/`, `/markets/nq-futures/`
- `/learn/cme-mbo-order-flow/`, `/learn/footprint-imbalance/`
- `/research/weekly-liquidity-report/`
- `/tools/futures-tick-calculator/`, `/tools/market-hours/`
- `/widgets/liquidity-gauge/` (ensure iframe embedding works cross-origin)
- `/risk-disclosure/`, `/terms/`, `/privacy/`

### Phase 4: Verification & Build Check
1. Run the production build (`npm run build` or framework equivalent) and verify zero TypeScript, JSX, or broken internal link errors.
2. Verify that every `<a href="...">` across the global header, 4-column footer, and landing pages resolves cleanly with zero 404s.
3. Commit all changes cleanly to `feat/seo-geo-v2-rollout` and print a summary of modified/added routes.
```
