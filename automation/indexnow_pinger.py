#!/usr/bin/env python3
"""
Apex Market Pros V2 — Instant IndexNow Search Engine Pinger
Pushes updated canonical URLs (e.g., Sunday Weekly Retail Trap Report, Live Audit Ledger,
or newly published market hubs) directly to Bing, ChatGPT Search, Yandex, and Seznam.
"""

import json
import os
import urllib.request
from typing import List

HOST = "apexmarketpros.com"
DEFAULT_KEY = "578cf1868f0044c39ce2714628d69afe"

ALL_CANONICAL_URLS = [
    "https://apexmarketpros.com/",
    "https://apexmarketpros.com/architecture/",
    "https://apexmarketpros.com/audit/",
    "https://apexmarketpros.com/challenge/",
    "https://apexmarketpros.com/compare/",
    "https://apexmarketpros.com/compare/apex-vs-bookmap/",
    "https://apexmarketpros.com/compare/apex-vs-sierra-chart/",
    "https://apexmarketpros.com/markets/es-futures/",
    "https://apexmarketpros.com/markets/nq-futures/",
    "https://apexmarketpros.com/options/0dte-spx-flow/",
    "https://apexmarketpros.com/quiz/",
    "https://apexmarketpros.com/learn/cme-mbo-order-flow/",
    "https://apexmarketpros.com/learn/footprint-imbalance/",
    "https://apexmarketpros.com/research/weekly-liquidity-report/",
    "https://apexmarketpros.com/tools/futures-tick-calculator/",
    "https://apexmarketpros.com/tools/prop-firm-drawdown-simulator/",
    "https://apexmarketpros.com/tools/market-hours/",
    "https://apexmarketpros.com/widgets/liquidity-gauge/",
    "https://apexmarketpros.com/widgets/discord-bot/",
    "https://apexmarketpros.com/risk-disclosure/",
    "https://apexmarketpros.com/terms/",
    "https://apexmarketpros.com/privacy/",
]


def submit_indexnow(urls: List[str], api_key: str = DEFAULT_KEY) -> dict:
    endpoint = "https://api.indexnow.org/indexnow"
    payload = {
        "host": HOST,
        "key": api_key,
        "keyLocation": f"https://{HOST}/{api_key}.txt",
        "urlList": urls,
    }
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        endpoint,
        data=data,
        headers={
            "Content-Type": "application/json; charset=utf-8",
            "User-Agent": "ApexMarketPros-IndexNowPinger/2.0",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        return {"status": resp.status, "submitted_count": len(urls)}


if __name__ == "__main__":
    key = os.getenv("INDEXNOW_KEY", DEFAULT_KEY).strip()
    print(f"Submitting {len(ALL_CANONICAL_URLS)} Apex Market Pros URLs to IndexNow...")
    result = submit_indexnow(ALL_CANONICAL_URLS, api_key=key)
    print("IndexNow Response:", result)
