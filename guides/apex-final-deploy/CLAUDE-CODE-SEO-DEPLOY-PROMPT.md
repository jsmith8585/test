# Claude Code Master Prompt: Deploy Apex Market Pros V2 Full-Stack SEO, GEO & Growth Suite (21 Routes)

Copy and paste the prompt block below into your local **Claude Code** terminal inside the root of your `apexmarketpros.com` repository (`apex-launch-2`):

---

```text
You are executing the complete SEO, Generative Engine Optimization (GEO), compliance, and organic growth deployment for Apex Market Pros V2 (apexmarketpros.com).

1. Create and switch to a clean Git feature branch: `git checkout -b feat/seo-geo-v2-complete`.
2. Inspect the existing project framework (Next.js / Vite / React / static public directory) and brand design tokens (white background, black text, royal blue `#1E6FFF`, electric orange `#FF6B00`) before writing files.

### Phase 1: Root Crawler, GEO & Edge Redirect Configuration
1. Write `public/robots.txt` allowing standard search crawlers plus `GPTBot`, `Google-Extended`, `PerplexityBot`, and `ClaudeBot`, declaring `Sitemap: https://apexmarketpros.com/sitemap.xml`.
2. Write `public/llms.txt` served at `/llms.txt` (`Content-Type: text/plain; charset=utf-8`) summarizing Apex Market Pros V2's empirical quantitative architecture (`H1–H6` falsifiable hypotheses, 0% weight for unvalidated signals, append-only raw data primitives, strict isolation from production) and linking all core hubs.
3. Write `public/sitemap.xml` containing all 21 canonical production routes:
   - `/`
   - `/architecture/`
   - `/audit/`
   - `/challenge/`
   - `/compare/`
   - `/compare/apex-vs-bookmap/`
   - `/compare/apex-vs-sierra-chart/`
   - `/markets/es-futures/`
   - `/markets/nq-futures/`
   - `/options/0dte-spx-flow/`
   - `/quiz/`
   - `/learn/cme-mbo-order-flow/`
   - `/learn/footprint-imbalance/`
   - `/research/weekly-liquidity-report/`
   - `/tools/futures-tick-calculator/`
   - `/tools/market-hours/`
   - `/widgets/liquidity-gauge/`
   - `/widgets/discord-bot/`
   - `/risk-disclosure/`
   - `/terms/`
   - `/privacy/`
4. Configure 301 `www.apexmarketpros.com` -> `apexmarketpros.com` redirects, cross-origin iframe headers (`X-Frame-Options: ALLOWALL` / `Content-Security-Policy: frame-ancestors *`) on `/widgets/*`, and static asset caching headers in `vercel.json` (or active hosting config) without breaking existing WebSocket/API endpoints.
5. Place `public/og-preview.png`, `public/og-challenge.png`, `public/og-weekly-report.png`, and `public/logo.png` in the public root so every Open Graph and Twitter card resolves with HTTP 200.

### Phase 2: Homepage `<head>` Metadata, JSON-LD Graph & Semantic Architecture
1. Update the root homepage `<head>` metadata:
   - Title: `Apex Market Pros | Institutional Order Flow & Empirical Quantitative Trading`
   - Description: `Candlesticks are late. Apex Market Pros V2 delivers institutional CME Market-By-Order (MBO) depth, real-time order flow, and empirical quantitative analytics built on falsifiable hypotheses (H1–H6) and zero weight for unvalidated signals.`
   - Canonical: `https://apexmarketpros.com/`
2. Inject the `@graph` JSON-LD structured data (`Organization`, `WebSite`, `SoftwareApplication`, `Review`, and `FAQPage`) into the homepage `<head>` with zero duplicate schemas.
3. Render the semantic "Empirical Quantitative Architecture—Built Like a Quant Lab, Not a Marketing Funnel" 4-card section and the interactive "Candlestick vs. Real-Time CME Order Flow" before/after slider directly below the homepage hero section (`72.4% accurate to date`).

### Phase 3: Wire All 21 Routes, Interactive Tools & YMYL Compliance Pages
Ensure every route renders full SSR or static HTML on initial request (no blank client-side loading shells for crawlers) and shares the unified global navigation header and 4-column SEO footer with CFTC Rule 4.41 & CME market data disclosures:
- Core Quantitative & Trust Hubs: `/architecture/`, `/audit/`, `/research/weekly-liquidity-report/`
- Interactive Acquisition Funnels: `/challenge/`, `/quiz/`
- Competitor Comparisons: `/compare/`, `/compare/apex-vs-bookmap/`, `/compare/apex-vs-sierra-chart/`
- Asset & Cross-Market Hubs: `/markets/es-futures/`, `/markets/nq-futures/`, `/options/0dte-spx-flow/`
- Top-of-Funnel Educational Glossary: `/learn/cme-mbo-order-flow/`, `/learn/footprint-imbalance/`
- Free Link-Magnet Utilities & Community Bots: `/tools/futures-tick-calculator/`, `/tools/market-hours/`, `/widgets/liquidity-gauge/`, `/widgets/discord-bot/`
- YMYL Legal & Compliance Routes: `/risk-disclosure/`, `/terms/`, `/privacy/`

### Phase 4: Build & Link Audit Verification
1. Run the production build (`npm run build` or framework equivalent) and verify zero TypeScript, JSX, or asset errors.
2. Run a link integrity check verifying that every `<a href="...">` across the global header, 4-column footer, and all 21 routes resolves cleanly with zero 404s.
3. Commit cleanly to `feat/seo-geo-v2-complete` and output a deployment summary.
```
