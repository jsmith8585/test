# Apex Market Pros V2 — Discord & X Liquidity Webhook Broadcaster

Zero-dependency Python broadcaster (`urllib` + standard library only) that enforces Apex V2's strict zero-weight gate (`H1–H3` validated signals only) and fans out rich embeds to partner Discord servers and X/Twitter feeds.

## Files Included
- `liquidity_webhook_bot.py` — Production broadcaster with Discord embed formatting, multi-server fan-out, and X/Twitter v2 OAuth 1.0a posting.
- `.env.example` — Environment variable template for Discord webhook URLs and X API keys.
- `discord-bot-landing.html` — Public partner onboarding page (`/widgets/discord-bot/`) where Discord server owners paste their webhook URL to subscribe to free H1–H3 alerts.

## Quick Test (Dry Run)
```bash
python3 liquidity_webhook_bot.py
```
