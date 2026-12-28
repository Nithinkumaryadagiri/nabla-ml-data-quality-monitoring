# ML Data Quality Monitoring

Synthetic-data learning project built in December 2026 to practise skills for a specific internship application. No real company or customer data.

## What it does
Monitoring ml training and inference data quality for missingness, drift and label balance.

## Approach
- Deterministic standard library Python with explicit validation, transparent rules and auditable outputs.
- Edge cases are flagged rather than silently dropped, so a reviewer can see why a record or decision changed.
- Demo data is invented and small enough to verify by hand.

## Architecture
```mermaid
flowchart LR
 A[Synthetic input records] --> B[Validation and normalisation]
 B --> C[Core rules and scoring]
 C --> D[Decision ready summary]
 B --> E[Flags and audit trail]
 C --> F[Monitoring metrics]
```

## Run
`python3 main.py` and `python3 -m unittest -v` or `make test`.

## Metrics and monitoring
Output completeness, flagged rate, decision counts and repeatability. In a real deployment: freshness, error rate, latency, drift in input mix and alert thresholds reviewed weekly.
