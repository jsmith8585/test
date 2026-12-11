# Post-Deployment Search Engine, AI Indexing & Off-Page Launch Runbook (apexmarketpros.com)

Execute this checklist immediately after merging `feat/seo-geo-v2-complete` to production so Google, Bing, ChatGPT, Perplexity, and Claude index all **22 canonical routes** within 24–72 hours.

---

## Step 1: Pre-Submission Live Endpoint Verification (5 Minutes)
Verify each root endpoint returns **HTTP 200** in a private browser tab or via `curl -I`:
1. `https://apexmarketpros.com/robots.txt` -> Must serve `text/plain` and allow `GPTBot`, `Google-Extended`, `PerplexityBot`, and `ClaudeBot`.
2. `https://apexmarketpros.com/llms.txt` -> Must serve `text/plain` with your V2 architectural summary and route index.
3. `https://apexmarketpros.com/sitemap.xml` -> Must serve `application/xml` listing all **22 canonical URLs** with zero `<loc>` typos.
4. `https://www.apexmarketpros.com/` -> Must return a **301 Permanent Redirect** to `https://apexmarketpros.com/`.
5. `https://apexmarketpros.com/og-preview.png` -> Must resolve with HTTP 200 (`1200x630` PNG).

---

## Step 2: Google Search Console (GSC) Submission & Priority Indexing
1. Open **Google Search Console** (`https://search.google.com/search-console`) and select the **Domain property** (`apexmarketpros.com`).
2. Navigate to **Indexing -> Sitemaps**, enter `sitemap.xml`, and click **Submit**. Confirm status changes to **Success** with `22 discovered URLs`.
3. Use the **URL Inspection** bar at the top of GSC and click **Request Indexing** on your top 8 priority revenue & authority pages:
   - `https://apexmarketpros.com/`
   - `https://apexmarketpros.com/architecture/`
   - `https://apexmarketpros.com/audit/`
   - `https://apexmarketpros.com/compare/`
   - `https://apexmarketpros.com/markets/es-futures/`
   - `https://apexmarketpros.com/options/0dte-spx-flow/`
   - `https://apexmarketpros.com/tools/prop-firm-drawdown-simulator/`
   - `https://apexmarketpros.com/challenge/`
4. Open **Google Rich Results Test** (`https://search.google.com/test/rich-results`) and test `https://apexmarketpros.com/` to confirm `SoftwareApplication`, `Organization`, `Review`, and `FAQPage` pass with zero errors.

---

## Step 3: Bing Webmaster Tools & IndexNow Instant Push
Bing powers **Microsoft Copilot**, **ChatGPT Search**, and **DuckDuckGo**.
1. Open **Bing Webmaster Tools** (`https://www.bing.com/webmasters`) -> **Import from Google Search Console** (1-click verification).
2. Submit `https://apexmarketpros.com/sitemap.xml` under **Sitemaps**.
3. Enable **IndexNow** and submit your 22 URLs so Bing and ChatGPT Search crawl your new pages within hours rather than weeks.

---

## Step 4: Social Card & Open Graph Cache Refresh
Force social crawlers to fetch your new `og-preview.png`, `og-challenge.png`, and `og-weekly-report.png` images:
- **X / Twitter Card Validator:** Share a test draft or inspect `https://apexmarketpros.com/` and `https://apexmarketpros.com/challenge/`.
- **LinkedIn Post Inspector:** (`https://www.linkedin.com/post-inspector/`) — Inspect `https://apexmarketpros.com/architecture/` to cache the V2 quantitative review snippet.
- **OpenGraph.xyz:** (`https://www.opengraph.xyz/`) — Verify Discord and Slack embed rendering for `/`, `/quiz/`, and `/tools/prop-firm-drawdown-simulator/`.

---

## Step 5: Week-1 Off-Page Authority & Backlink Seeding
1. **GitHub Public Release:** Push `apex-mbo-hypothesis-harness` (`mbo_validator.py` + `README.md`) to a public GitHub repository with homepage URL set to `https://apexmarketpros.com`.
2. **Fintech Directory Listings:** Create verified product profiles linking back to `https://apexmarketpros.com` on:
   - **AlternativeTo** (list as an alternative to *Bookmap*, *Sierra Chart*, and *TradingView*)
   - **Product Hunt** (schedule launch with your `og-preview.png` and V2 quantitative architecture pitch)
   - **G2** & **Capterra** (Financial Analytics / Trading Software categories)
3. **Weekly Sunday Cadence:** Update `/research/weekly-liquidity-report/` every Sunday at 6:00 PM EST ahead of the CME Globex open and run `daily_candle_trap_generator.py` at 4:05 PM EST on weekdays.
