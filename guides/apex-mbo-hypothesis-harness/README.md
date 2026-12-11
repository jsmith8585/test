# Apex CME MBO Hypothesis Validation Harness (Open-Source Reference)

An open-source Python reference implementation demonstrating the empirical quantitative research principles behind **[Apex Market Pros V2](https://apexmarketpros.com/architecture/)**:

- **Append-Only Raw Data Primitives:** Immutable event log ingestion for CME Market-By-Order (MBO) queue updates and trade prints.
- **Falsifiable Hypotheses (H1–H6):** Statistical out-of-sample gating (`p < 0.01`, minimum event count thresholds) before any microstructure signal receives live decision-support weight.
- **Zero Weight for Unvalidated Signals:** Unproven features default strictly to `0.0` weight in composite scoring.

## Quickstart
```bash
python3 mbo_validator.py
```

## Production Terminal & Live Audit
- **Live Browser WebGL Order Flow:** [https://apexmarketpros.com](https://apexmarketpros.com)
- **Live Hypothesis Accuracy Ledger (72.4% to date):** [https://apexmarketpros.com/audit/](https://apexmarketpros.com/audit/)
