#!/usr/bin/env python3
"""
Apex Market Pros V2 — Community Liquidity Webhook Broadcaster (Discord & X/Twitter)
Broadcasts validated H1–H3 CME MBO order-flow alerts (0% weight for unvalidated signals)
to partner Discord servers and X/Twitter feeds with attribution links back to apexmarketpros.com.
"""

import hashlib
import hmac
import json
import os
import time
import urllib.parse
import urllib.request
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import List, Optional


VALIDATED_PRODUCTION_HYPOTHESES = {"H1", "H2", "H3"}


@dataclass(frozen=True)
class ValidatedLiquidityEvent:
    event_id: str
    symbol: str
    price_level: str
    hypothesis_id: str
    hypothesis_name: str
    direction: str          # "BULLISH ABSORPTION" | "BEARISH EXHAUSTION"
    mbo_context: str
    lead_time_sec: int
    win_rate_pct: float
    chart_url: str


def is_production_gated(event: ValidatedLiquidityEvent) -> bool:
    """Enforce strict zero-weight gate: unvalidated hypotheses (H4–H6) never broadcast."""
    return event.hypothesis_id in VALIDATED_PRODUCTION_HYPOTHESES


def build_discord_payload(event: ValidatedLiquidityEvent) -> dict:
    is_bull = "BULLISH" in event.direction.upper()
    embed_color = 0x1E6FFF if is_bull else 0xFF6B00

    return {
        "username": "Apex Market Pros V2 • MBO Alert",
        "avatar_url": "https://apexmarketpros.com/logo.png",
        "embeds": [
            {
                "title": f"{event.symbol} @ {event.price_level} — {event.direction}",
                "url": event.chart_url,
                "description": (
                    f"**Empirical Signal ({event.hypothesis_id} — {event.hypothesis_name})**\n"
                    f"{event.mbo_context}"
                ),
                "color": embed_color,
                "fields": [
                    {
                        "name": "Lead Time vs. 5m Candle",
                        "value": f"`{event.lead_time_sec}s before close`",
                        "inline": True,
                    },
                    {
                        "name": "Out-of-Sample Accuracy",
                        "value": f"`{event.win_rate_pct:.1f}%` ([Audit Ledger](https://apexmarketpros.com/audit/))",
                        "inline": True,
                    },
                    {
                        "name": "Inspect Live Footprint & MBO",
                        "value": f"[Open Browser SuperDOM &rarr;]({event.chart_url})",
                        "inline": False,
                    },
                ],
                "footer": {
                    "text": "Apex Market Pros V2 • Zero Weight for Unvalidated Signals • apexmarketpros.com",
                    "icon_url": "https://apexmarketpros.com/logo.png",
                },
                "timestamp": datetime.now(timezone.utc).isoformat(),
            }
        ],
    }


def build_x_post_text(event: ValidatedLiquidityEvent) -> str:
    return (
        f"🚨 {event.symbol} {event.price_level} | {event.direction} ({event.hypothesis_id} Validated)\n\n"
        f"{event.mbo_context}\n\n"
        f"• Detected {event.lead_time_sec}s before the 5m candle closed\n"
        f"• Empirical accuracy: {event.win_rate_pct:.1f}% (0% weight for unvalidated signals)\n\n"
        f"Inspect live CME MBO depth: {event.chart_url}"
    )


def send_discord_webhook(webhook_url: str, event: ValidatedLiquidityEvent) -> int:
    if not is_production_gated(event):
        raise ValueError(f"Blocked unvalidated hypothesis {event.hypothesis_id} (0% production weight).")

    payload = json.dumps(build_discord_payload(event)).encode("utf-8")
    req = urllib.request.Request(
        webhook_url,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "User-Agent": "ApexMarketPros-WebhookBot/2.0",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=10) as resp:
        return resp.status


def broadcast_to_discord_fanout(webhook_urls: List[str], event: ValidatedLiquidityEvent) -> dict:
    if not is_production_gated(event):
        return {"sent": 0, "blocked_reason": f"Unvalidated hypothesis {event.hypothesis_id}"}

    sent = 0
    errors = []
    for url in webhook_urls:
        try:
            code = send_discord_webhook(url, event)
            if 200 <= code < 300:
                sent += 1
        except Exception as exc:
            errors.append({"url_suffix": url[-12:], "error": str(exc)})
    return {"sent": sent, "errors": errors}


def post_to_x_v2(
    text: str,
    consumer_key: str,
    consumer_secret: str,
    access_token: str,
    access_token_secret: str,
) -> dict:
    """Zero-dependency OAuth 1.0a POST to X/Twitter v2 /2/tweets endpoint."""
    url = "https://api.twitter.com/2/tweets"
    oauth_params = {
        "oauth_consumer_key": consumer_key,
        "oauth_nonce": hashlib.sha256(os.urandom(16)).hexdigest()[:32],
        "oauth_signature_method": "HMAC-SHA1",
        "oauth_timestamp": str(int(time.time())),
        "oauth_token": access_token,
        "oauth_version": "1.0",
    }
    param_str = "&".join(
        f"{urllib.parse.quote(k, safe='')}={urllib.parse.quote(v, safe='')}"
        for k, v in sorted(oauth_params.items())
    )
    base_str = f"POST&{urllib.parse.quote(url, safe='')}&{urllib.parse.quote(param_str, safe='')}"
    signing_key = f"{urllib.parse.quote(consumer_secret, safe='')}&{urllib.parse.quote(access_token_secret, safe='')}"
    digest = hmac.new(signing_key.encode("utf-8"), base_str.encode("utf-8"), hashlib.sha1).digest()
    import base64

    oauth_params["oauth_signature"] = base64.b64encode(digest).decode("utf-8")
    auth_header = "OAuth " + ", ".join(
        f'{k}="{urllib.parse.quote(v, safe="")}"' for k, v in sorted(oauth_params.items())
    )

    body = json.dumps({"text": text}).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=body,
        headers={
            "Authorization": auth_header,
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=10) as resp:
        return json.loads(resp.read().decode("utf-8"))


if __name__ == "__main__":
    sample_event = ValidatedLiquidityEvent(
        event_id="evt_es_20261211_143218",
        symbol="ES",
        price_level="5,281.00",
        hypothesis_id="H2",
        hypothesis_name="Passive Resting Bid Absorption",
        direction="BULLISH ABSORPTION",
        mbo_context="1,420 resting CME MBO bids absorbed 1,240 aggressive market sell contracts without price tick-down.",
        lead_time_sec=42,
        win_rate_pct=72.8,
        chart_url="https://apexmarketpros.com/markets/es-futures/?utm_source=discord_bot&utm_medium=webhook",
    )

    print("=== DRY RUN: DISCORD EMBED JSON ===")
    print(json.dumps(build_discord_payload(sample_event), indent=2))
    print("\n=== DRY RUN: X / TWITTER POST ===")
    print(build_x_post_text(sample_event))

    webhooks_env = os.getenv("APEX_DISCORD_WEBHOOKS", "").strip()
    if webhooks_env:
        urls = [u.strip() for u in webhooks_env.split(",") if u.strip()]
        print("\nBroadcasting to Discord webhooks:", broadcast_to_discord_fanout(urls, sample_event))
