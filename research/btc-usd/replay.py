"""Evaluate a fixed BTC-USD rule on seven complete UTC days of Coinbase candles."""
import json
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

STEP = 300
DAY = 86400
SOURCE = "https://api.exchange.coinbase.com/products/BTC-USD/candles"


def iso(stamp):
    return datetime.fromtimestamp(stamp, timezone.utc).isoformat()


def direction(bar):
    return (bar[4] > bar[3]) - (bar[4] < bar[3])


def main():
    end = int(time.time()) // DAY * DAY
    start = end - 7 * DAY
    output = Path("btc-replay") / str(end)
    output.mkdir(parents=True, exist_ok=False)
    bars = {}
    with (output / "responses.jsonl").open("x") as raw:
        for day in range(start, end, DAY):
            query = urlencode({"start": iso(day), "end": iso(day + DAY), "granularity": STEP})
            request = Request(SOURCE + "?" + query, headers={"User-Agent": "Apex-Research/1"})
            with urlopen(request, timeout=25) as response:
                rows = json.load(response)
            if not isinstance(rows, list) or not rows:
                raise ValueError("Empty exchange response for " + iso(day))
            raw.write(json.dumps({"retrieved": iso(time.time()), "start": iso(day), "rows": rows}) + "\n")
            for row in rows:
                if day <= row[0] < day + DAY and row[0] % STEP == 0:
                    bars[row[0]] = row
            time.sleep(0.3)
    hits = up = total = 0
    daily = {}
    for stamp in sorted(bars):
        if stamp + STEP not in bars or stamp + STEP * 2 not in bars:
            continue
        forecast = direction(bars[stamp])
        if forecast == 0:
            continue
        target = stamp + STEP * 2
        outcome = direction(bars[target])
        total += 1
        hits += forecast == outcome
        up += outcome > 0
        date = iso(target)[:10]
        counts = daily.setdefault(date, {"n": 0, "correct": 0, "always_up": 0})
        counts["n"] += 1
        counts["correct"] += forecast == outcome
        counts["always_up"] += outcome > 0
    if total == 0:
        raise ValueError("No eligible consecutive candles")
    report = {"source": SOURCE, "symbol": "BTC-USD", "from": iso(start), "until_exclusive": iso(end),
              "observed_candles": len(bars), "expected_candles": (end - start) // STEP,
              "scored": total, "correct": hits, "always_up_correct": up, "daily": daily}
    text = json.dumps(report, indent=2)
    (output / "report.json").write_text(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
