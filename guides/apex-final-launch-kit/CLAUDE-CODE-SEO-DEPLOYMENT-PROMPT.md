# Claude Code Master Deployment Prompt — Apex Market Pros V2 SEO & Growth Suite

Copy and paste the entire prompt below directly into Claude Code inside your `apexmarketpros.com` repository root.

---

```text
You are an expert Staff Frontend & Technical SEO Architect working on the Apex Market Pros V2 codebase (https://apexmarketpros.com).

I have placed the new SEO, GEO, structured data, legal compliance, interactive tool, and programmatic landing page assets in my local folder. Audit the existing codebase routing framework (Next.js App Router, Pages Router, Vite/React, or static public hosting) and wire in all components cleanly with zero broken links or hydration errors.

Execute the following 7 tasks systematically:

### Task 1: Root Crawler, GEO & Social Preview Assets
1. Place `robots.txt`, `llms.txt`, `sitemap.xml`, `_redirects`, `og-preview.png`, and `og-challenge.png` in the public root so they resolve directly at:
   - `https://apexmarketpros.com/robots.txt`
   - `https://apexmarketpros.com/llms.txt`
   - `https://apexmarketpros.com/sitemap.xml`
   - `https://apexmarketpros.com/og-preview.png`
   - `https://apexmarketpros.com/og-challenge.png`
2. If deploying on Vercel, merge `vercel.json` redirect (`www` -> apex `301` permanent redirect) and cache/security headers into the root `vercel.json` without overwriting existing API rewrites.

### Task 2: Homepage `<head>` Metadata, JSON-LD Graph & Semantic Architecture Block
1. Update the root/homepage `<head>` metadata to match `index-seo-snippets.html` (`title`, `description`, `keywords`, canonical `https://apexmarketpros.com/`, Open Graph tags pointing to `/og-preview.png`, and Twitter/X summary_large_image tags).
2. Inject the complete `@graph` JSON-LD structured data (`Organization`, `WebSite`, `SoftwareApplication`, `Review`, and `FAQPage`) into the homepage `<head>`.
3. Insert the semantic `#quantitative-architecture` section ("Empirical Quantitative Architecture—Built Like a Quant Lab, Not a Marketing Funnel" covering H1–H6, zero weight for unvalidated signals, append-only raw data primitives, and strict production isolation) immediately below the hero fold (`72.4% accurate to date`).
4. Embed the interactive draggable "Candlesticks vs. Real-Time CME Order Flow" before/after slider (`candle-vs-orderflow-slider.html`) on the homepage below the architecture pillars.

### Task 3: Unified Navigation Header & 4-Column YMYL Compliance Footer
1. Update the shared layout header and footer across all marketing and tool pages using `components/global-header-footer.html` so every subpage receives internal link equity and displays the CFTC/CME Risk Disclosure footer.

### Task 4: Wire All Programmatic SEO & Research Routes (SSR / Pre-rendered HTML)
Ensure all routes render crawlable HTML on initial load (no blank client-side shells) and match the exact brand palette (white background, `#090d16` dark contrast blocks, `#1E6FFF` royal blue, `#FF6B00` electric orange):
- `/architecture/` -> V2 Quantitative Blueprint & H1–H6 gating matrix
- `/audit/` -> Live Signal Accuracy Audit & Hypothesis Ledger (72.4% accuracy) with interactive filter tabs
- `/challenge/` -> Interactive 10-Day Prop-Firm Order Flow Sandbox & Verified Scorecard generator
- `/compare/` -> Master comparison table vs. Bookmap, Sierra Chart, and TradingView
- `/compare/apex-vs-bookmap/` -> Dedicated Bookmap comparison page
- `/compare/apex-vs-sierra-chart/` -> Dedicated Sierra Chart comparison page
- `/markets/es-futures/` -> E-mini S&P 500 (ES) live order-flow landing page
- `/markets/nq-futures/` -> E-mini Nasdaq-100 (NQ) live order-flow landing page
- `/research/weekly-liquidity-report/` -> Weekly "Retail Trap" empirical research brief
- `/learn/cme-mbo-order-flow/` -> Educational glossary: What is CME MBO Data?
- `/learn/footprint-imbalance/` -> Educational glossary: How to Read Institutional Footprint Charts

### Task 5: Wire Free Link-Magnet Utilities & Embeddable Widget
1. Deploy `/tools/futures-tick-calculator/` (interactive ES/NQ/MES/MNQ/CL/GC tick & prop-firm trailing drawdown calculator).
2. Deploy `/tools/market-hours/` (live `America/New_York` CME Globex session countdown & empirical MBO sweep density table).
3. Deploy `/widgets/liquidity-gauge/` (interactive ES/NQ resting order-book skew preview + copyable `<iframe>` embed snippet; ensure `X-Frame-Options` allows iframe embedding on `/widgets/*`).

### Task 6: Legal & YMYL Compliance Routes
1. Deploy `/risk-disclosure/`, `/terms/`, and `/privacy/` and verify all footer links resolve with HTTP 200.

### Task 7: Verification & Build Check
1. Run the production build (`npm run build` or framework equivalent) and verify zero TypeScript, ESLint, or broken internal link errors.
2. Confirm every route in `sitemap.xml` returns HTTP 200 with valid `<title>`, `<meta name="description">`, `<link rel="canonical">`, and JSON-LD structured data in the initial HTML response.
```
