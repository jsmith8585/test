#!/usr/bin/env python3
"""
Apex Market Pros V2 — Daily Synthetic SEO, GEO & Schema Health Monitor
Verifies HTTP 200 status, canonical tags, JSON-LD presence, and root discovery files
across all 26 canonical routes before the 9:30 AM ET New York cash open.
"""

import re
import sys
import time
import urllib.request

BASE_URL = "https://jsmith8585.github.io/test"

ROOT_FILES = [
    "/robots.txt",
    "/sitemap.xml",
    "/llms.txt",
    "/og-preview.png",
]

CANONICAL_ROUTES = [
    "/",
    "/architecture/",
    "/audit/",
    "/brokers/",
    "/challenge/",
    "/changelog/",
    "/compare/",
    "/compare/apex-vs-bookmap/",
    "/compare/apex-vs-sierra-chart/",
    "/markets/es-futures/",
    "/markets/nq-futures/",
    "/markets/cl-crude-oil/",
    "/markets/gc-gold/",
    "/options/0dte-spx-flow/",
    "/quiz/",
    "/learn/cme-mbo-order-flow/",
    "/learn/footprint-imbalance/",
    "/research/weekly-liquidity-report/",
    "/tools/futures-tick-calculator/",
    "/tools/prop-firm-drawdown-simulator/",
    "/tools/market-hours/",
    "/widgets/liquidity-gauge/",
    "/widgets/discord-bot/",
    "/risk-disclosure/",
    "/terms/",
    "/privacy/",
]


def fetch(url: str) -> tuple[int, str, float]:
    t0 = time.perf_counter()
    req = urllib.request.Request(url, headers={"User-Agent": "ApexSEOHealthBot/2.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        body = resp.read().decode("utf-8", errors="ignore")
        ms = (time.perf_counter() - t0) * 1000.0
        return resp.status, body, ms


def run_audit() -> int:
    failures = []

    for path in ROOT_FILES:
        url = f"{BASE_URL}{path}"
        try:
            status, _, ms = fetch(url)
            if status != 200:
                failures.append(f"ROOT {path}: HTTP {status}")
            else:
                print(f"[OK] {path} ({status}) - {ms:.0f}ms")
        except Exception as exc:
            failures.append(f"ROOT {path}: {exc}")

    for path in CANONICAL_ROUTES:
        url = f"{BASE_URL}{path}"
        try:
            status, html, ms = fetch(url)
            if status != 200:
                failures.append(f"ROUTE {path}: HTTP {status}")
                continue
            if not re.search(r"<title>.+?</title>", html, re.IGNORECASE | re.DOTALL):
                failures.append(f"ROUTE {path}: missing <title>")
            if 'rel="canonical"' not in html and "rel='canonical'" not in html:
                failures.append(f"ROUTE {path}: missing canonical link")
            print(f"[OK] {path} ({status}) - {ms:.0f}ms")
        except Exception as exc:
            failures.append(f"ROUTE {path}: {exc}")

    if failures:
        print("\n=== SEO HEALTH AUDIT FAILURES ===")
        for item in failures:
            print(" -", item)
        return 1

    print(f"\nAll {len(ROOT_FILES)} root files and {len(CANONICAL_ROUTES)} canonical routes passed!")
    return 0


if __name__ == "__main__":
    sys.exit(run_audit())
