# VerifyEverything-Finance (Private Staging)

A CI-validated, primary-source financial ledger tracking off-balance-sheet AI infrastructure commitments, circular financing flows, credit market stress, GPU-backed private credit, and prudential regulatory warnings.

> **Status:** Private staging repository. Rows tagged `secondary_press` are flagged by CI and must be upgraded to primary filings or tier-1 wire URLs prior to public release.

## Datasets (`data/`)
1. `off_balance_sheet_commitments.csv` — Uncommenced leases, take-or-pay contracts, and guarantees from SEC footnotes and Fed reports.
2. `circular_financing_flows.csv` — Closed-loop capital arrangements (prepayments, lease guarantees, vendor credit).
3. `credit_market_stress.csv` — Distressed yields, spread widening, and underwriting pullbacks.
4. `gpu_backed_and_private_credit.csv` — Hardware-collateralized debt and private credit contagion channels.
5. `regulatory_warnings_and_rules.csv` — Official prudential warnings from central banks, regulators, and rating agencies.

## Verification
Run the zero-dependency Python 3.12 validator locally:
```bash
python3 scripts/verify_financial.py
```

## License
Licensed under [CC-BY-4.0](LICENSE).
