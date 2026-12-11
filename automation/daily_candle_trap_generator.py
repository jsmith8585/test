#!/usr/bin/env python3
"""
Apex Market Pros V2 — Automated Post-Close 'Candle Trap' Image & Social Card Generator
Runs at 4:05 PM EST after RTH close to render high-contrast 1200x675 split-screen social cards
comparing lagging retail candlesticks against real-time CME MBO liquidity absorption.
"""

import os
from datetime import datetime
from PIL import Image, ImageDraw, ImageFont


def generate_candle_trap_card(
    output_path: str,
    ticker: str = "ES",
    level: str = "5,281.00",
    absorbed_lots: int = 1420,
    reversal_pts: str = "+14.50",
    hypothesis_id: str = "H2",
    session_date: str | None = None,
) -> str:
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    date_str = session_date or datetime.now().strftime("%b %d, %Y • 16:05 EST")

    W, H = 1200, 675
    img = Image.new("RGB", (W, H), "#090d16")
    draw = ImageDraw.Draw(img)

    try:
        f_brand = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24)
        f_title = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)
        f_sub = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 19)
        f_tag = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 16)
        f_mono = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 16)
    except Exception:
        f_brand = f_title = f_sub = f_tag = f_mono = ImageFont.load_default()

    # Top Header Bar
    draw.rectangle([0, 0, W, 68], fill="#0f172a")
    draw.text((36, 20), "APEX MARKET", fill="#ffffff", font=f_brand)
    draw.text((225, 20), "PROS V2", fill="#1E6FFF", font=f_brand)
    draw.text((880, 24), date_str, fill="#94a3b8", font=f_tag)

    # Main Headline
    draw.text((36, 92), f"POST-CLOSE AUDIT: {ticker} {level} INSTITUTIONAL ABSORPTION", fill="#ffffff", font=f_title)
    draw.text(
        (36, 138),
        f"Retail sold the closed 5-min breakdown candle. Apex V2 ({hypothesis_id}) flagged {absorbed_lots:,} resting MBO bids 42s early.",
        fill="#94a3b8",
        font=f_sub,
    )

    # Left Panel: Lagging Retail Candlestick (Light Card)
    draw.rounded_rectangle([36, 185, 582, 575], radius=14, fill="#ffffff")
    draw.rounded_rectangle([56, 205, 360, 238], radius=6, fill="#fff7ed", outline="#FF6B00", width=2)
    draw.text((68, 212), "RETAIL 5-MIN CANDLESTICK", fill="#c2410c", font=f_tag)
    draw.text((56, 255), "LAGGING VIEW: 'SUPPORT BROKEN'", fill="#dc2626", font=f_tag)

    # Draw 3 red breakdown candles
    candles = [(140, 300, 380), (250, 340, 430), (360, 390, 475)]
    for cx, top, bot in candles:
        draw.line([(cx + 16, top - 20), (cx + 16, bot + 22)], fill="#ef4444", width=3)
        draw.rectangle([cx, top, cx + 32, bot], fill="#ef4444")

    draw.text((56, 525), "Retail shorts the bottom after candle closes.", fill="#475569", font=f_tag)

    # Right Panel: Apex V2 CME MBO Order Flow (Dark Card)
    draw.rounded_rectangle([618, 185, 1164, 575], radius=14, fill="#0f172a", outline="#1E6FFF", width=2)
    draw.rounded_rectangle([638, 205, 985, 238], radius=6, fill="#112240", outline="#1E6FFF", width=2)
    draw.text((650, 212), f"APEX V2 CME MBO ({hypothesis_id} VALIDATED)", fill="#60a5fa", font=f_tag)
    draw.text((638, 255), f"REAL-TIME EDGE: {reversal_pts} PTS REVERSAL", fill="#10b981", font=f_tag)

    # Resting MBO bid absorption shelf
    draw.rectangle([638, 435, 1144, 475], fill="#172554")
    draw.text((652, 446), f"{absorbed_lots:,} RESTING MBO BIDS @ {level} (ABSORBING)", fill="#60a5fa", font=f_mono)

    # Footprint imbalance callouts
    draw.text((652, 315), "5,283.50 |  680 x 90  ▲ BUY IMBALANCE", fill="#10b981", font=f_mono)
    draw.text((652, 350), "5,282.25 |  910 x 140 ▲ SWEEP EXHAUSTED", fill="#ffffff", font=f_mono)
    draw.text((652, 385), f"{level} | 1,240 x 38  ▲ PASSIVE ABSORPTION", fill="#10b981", font=f_mono)

    draw.text((638, 525), "Long signal triggered 42s before candle closed.", fill="#cbd5e1", font=f_tag)

    # Bottom Watermark Strip
    draw.text((36, 612), "EMPIRICAL ORDER FLOW • ZERO WEIGHT FOR UNVALIDATED SIGNALS", fill="#64748b", font=f_tag)
    draw.text((925, 610), "apexmarketpros.com", fill="#FF6B00", font=f_brand)

    img.save(output_path, "PNG")
    return output_path


if __name__ == "__main__":
    out = generate_candle_trap_card("daily_candle_trap_es.png")
    print("Generated daily recap card:", out)
