import math
from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class MBOEventPrimitive:
    timestamp_ns: int
    symbol: str
    price: float
    bid_depth: int
    ask_depth: int
    aggressor_side: str
    trade_qty: int
    forward_return_ticks: float


def evaluate_hypothesis(
    hypothesis_id: str,
    events: List[MBOEventPrimitive],
    min_samples: int = 30,
    p_threshold: float = 0.01,
) -> dict:
    n = len(events)
    if n < min_samples:
        return {
            "hypothesis": hypothesis_id,
            "samples": n,
            "win_rate": 0.0,
            "z_score": 0.0,
            "validated": False,
            "production_weight": 0.0,
        }

    wins = sum(1 for e in events if e.forward_return_ticks > 0)
    win_rate = wins / n
    se = math.sqrt(0.25 / n)
    z_score = (win_rate - 0.50) / se
    # One-sided normal approximation check for p < 0.01 (z > 2.326)
    validated = z_score >= 2.326 and p_threshold <= 0.01

    return {
        "hypothesis": hypothesis_id,
        "samples": n,
        "win_rate": round(win_rate * 100, 2),
        "z_score": round(z_score, 3),
        "validated": validated,
        "production_weight": 0.35 if validated else 0.0,
    }


if __name__ == "__main__":
    sample_h2 = [
        MBOEventPrimitive(
            timestamp_ns=1733923800000000000 + i * 1_000_000,
            symbol="ES",
            price=5281.00,
            bid_depth=1420,
            ask_depth=310,
            aggressor_side="SELL",
            trade_qty=85,
            forward_return_ticks=6.0 if i % 4 != 0 else -4.0,
        )
        for i in range(40)
    ]
    print("H2 Absorption Gate:", evaluate_hypothesis("H2", sample_h2))
