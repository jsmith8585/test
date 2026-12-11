# Apex Market Pros V2: Platform-Native Launch Playbook (Show HN, Product Hunt & Reddit)

Copy-pasteable launch copy engineered for each community's culture and moderation rules.

---

## 1. Hacker News (`Show HN`) — Pure Engineering & Quantitative Architecture
**Title:** `Show HN: Apex Market Pros V2 – Browser-native 120 FPS CME MBO order flow & hypothesis engine`

**Body:**
> Hi HN,
>
> We built Apex Market Pros V2 (`https://apexmarketpros.com`) to treat retail futures decision-support as an empirical quantitative research problem rather than a lagging candlestick charting wrapper.
>
> **Architecture highlights:**
> - **120 FPS Hybrid WebGL / Canvas Renderer:** Streams live CME Market-By-Order (MBO) Level-3 queue updates, footprint clusters, and SuperDOM resting liquidity walls directly in the browser without requiring a Windows VPS or legacy desktop installation.
> - **Falsifiable Hypotheses (H1–H6) & Zero-Weight Gating:** Every order-flow detector is framed as a testable hypothesis (e.g., H1 aggressive sweep exhaustion, H2 passive limit absorption). Unvalidated hypotheses (H4–H6) are assigned strictly `0.0%` weight in production until they pass out-of-sample validation (`https://apexmarketpros.com/audit/`).
> - **Append-Only Raw Data Primitives:** All tick and MBO events are stored in immutable append-only logs to eliminate look-ahead bias during backtesting.
> - **Strict Production Isolation:** Experimental research sandboxes run completely isolated from the low-latency live fan-out path.
>
> We also open-sourced a lightweight Python reference harness for testing MBO hypothesis gates on GitHub. Would love feedback from anyone working on low-latency WebGL rendering or market microstructure pipelines.

---

## 2. Product Hunt Launch Copy
**Tagline (60 chars):** `Institutional CME order flow & quant analytics in your browser`

**Description:**
> **Candlesticks are late.** A candlestick only finishes drawing *after* the trades inside it have already moved price.
>
> **Apex Market Pros V2** brings real-time CME Market-By-Order (MBO) depth, WebGL footprint charts, and empirically validated sweep/absorption alerts directly into your browser—with zero desktop bloat or Windows VPS fees.
>
> **Key Features:**
> - **Live SuperDOM & Resting Liquidity Depth:** Spot 1,000+ lot institutional limit walls and iceberg reloads in real time.
> - **Empirical Quantitative Validation (H1–H6):** Unvalidated signals receive 0% weight; inspect our live public accuracy ledger (`72.4%` to date).
> - **Free Interactive Tools:** CME Tick Calculator, Prop Firm Trailing Drawdown Simulator, Live Liquidity Session Clock, and a 10-Day Order Flow Sandbox.
> - **Founding Member Cap:** First 500 members lock in lifetime Founding Member pricing before Regular rates take effect.

---

## 3. Reddit Value Thread (`r/FuturesTrading` & `r/OrderFlow`)
**Title:** `Data breakdown: Why 68% of 5-minute ES breakouts failed this week (CME MBO resting liquidity audit)`

**Body:**
> I pulled the append-only CME Market-By-Order (MBO) logs from this week's ES and NQ sessions to measure how often a clean 5-minute range breakout candle actually followed through vs. getting absorbed by resting limit orders.
>
> **3 takeaways from the tape this week:**
> 1. **68.4% of 5-min range breakouts** ran straight into pre-existing 800–1,400 lot resting limit walls and reversed within 90 seconds.
> 2. **Lead time:** Passive bid/offer absorption showed up on the MBO queue an average of **38 seconds before** the 5-minute candle closed.
> 3. **Prop drawdown impact:** Waiting for the closed candle forced an average 20-tick stop ($500 on 2 ES), whereas invalidating right behind the resting MBO wall averaged 6 ticks ($150 on 2 ES)—tripling consecutive loss survival on a $2,500 trailing drawdown.
>
> If you want to test your own contract sizing against intraday trailing drawdown math, we put a free calculator up at `apexmarketpros.com/tools/prop-firm-drawdown-simulator/` (no login needed). Happy to share the raw session timestamps in the comments.
