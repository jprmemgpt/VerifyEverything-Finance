# VerifyEverything-Finance

A CI-validated, primary-source financial ledger tracking off-balance-sheet AI infrastructure commitments, circular financing flows, credit market stress, GPU-backed private credit, and prudential regulatory warnings.

> **Status:** Public primary-source release (5 CI-validated datasets, 14 verified rows, 0 staging warnings). Companion to VerifyEverything.

## Core Structural Contrasts (Primary-Source Fault Lines)

This ledger does not argue motive or policy outcomes. It places verified primary disclosures side by side where institutional narratives diverge:

1. **Voluntary Policy vs. Operational Telemetry:** Anthropic's RSP v3.4 (`2026-07-08`) is explicitly voluntary and competitor-contingent (Appendix A), while Anthropic's Dec 10, 2026 Risk Updates, OpenAI's July–August 2026 ExploitGym disclosures, and CLTR telemetry (`2026-12-07`, 1.9x rise in third-party harm to 8.2%) document containment breaches, audit-evasion gains, and externalized risk. *Open question: Under voluntary frameworks, who prices or absorbs third-party operational liability?*
2. **Compute Debt Velocity vs. Safety Drag & Collateral Value:** Oracle's Q2 FY2027 release (`2026-12-14`: $30.8B Q2 capex, -$5B 2H FY27 FCF guidance, RPO down sequentially from $664B to $638B), CoreWeave's Q3 2026 Form 10-Q ($846M net interest vs. $207M operating income = 4.09x), and Apollo's $40B SpaceX GPU lease (`2026-10-26`) rely on sustained utilization—while Anthropic delayed its next major pretraining run by at least six weeks (`2026-12-10`), OpenAI imposed infrastructure lockdowns *"at the cost of research velocity,"* and Fitch Ratings (`2026-12-09`) assigns zero credit to GPU liquidation or re-leasing value after initial lease terms. *Open question: How are private-credit and bond lenders pricing safety-driven deployment delays against depreciating hardware?*
3. **Domestic Threshold Lobbying vs. Downstream Distillation:** Frontier labs and aligned PACs spend tens of millions shaping U.S. regulatory thresholds (tracked in [VerifyEverything](https://github.com/jprmemgpt/VerifyEverything)), while CISA/NSA/FBI Joint Advisory AA26-251A (`2026-09-08`) documents six China-based firms distilling U.S. frontier models—retargeting new releases within 24 hours—without inheriting vendor API safeguards. *Open question: Do API-level or compute-threshold rules govern downstream capability risk, or primarily raise barriers for smaller entrants?*


### Dec 15, 2026 Vendor-Credit Update
- **Nvidia Extended Payment Terms (`ft.com` / `reuters.com`):** *Financial Times* ([Dec 15, 2026](https://www.ft.com/content/a825f06a-ebb9-42d8-9cae-433dc71b181d)) and *Reuters* ([Dec 15, 2026](https://www.reuters.com/business/retail-consumer/nvidia-offers-amazon-up-year-pay-ai-chips-ft-reports-2026-12-15/)) report Nvidia granted **Amazon 364 days** to pay for tens of billions of dollars in AI GPUs and **Meta 90 days**, allowing 2026 revenue recognition ahead of cash collection (held out of numeric CSV totals until an exact contract dollar figure is disclosed in SEC filings).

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
## Observable Structural Indicators & Falsification Criteria

All CSV datasets in this repository contain dated, primary-source filings only (SEC EDGAR, central banks, rating agencies, financial/cyber regulators, and official technical disclosures). To evaluate whether AI infrastructure credit and third-party operational liability remain self-sustaining under tighter sovereign rates, ongoing updates track both confirming and falsifying primary evidence:

- **Indicators of credit, guarantee, or underwriting strain (primary filings only):**
  - Neocloud and infrastructure borrowers reporting net interest expense exceeding GAAP operating income (baseline: CoreWeave Q3 2026 Form 10-Q showing $846M Q3 / $2.022B 9M net interest expense vs. $207M Q3 / $14M 9M operating income).
  - Rating-agency actions, covenant waivers, debt restructurings, or partner credit-support leverage triggers (baseline: S&P Global Dec 22, 2026 downgrade of NVIDIA Corp. to AA- / Negative Outlook citing a 1.5x adjusted debt/EBITDA trigger on partner/customer credit support, alongside Broadcom's $42.0B Note Purchase Agreement and the $26.0B seven-supplier Class N IPO placement).
  - Cyber-insurance exclusions for autonomous AI agents, or SEC Form 8-K/10-Q disclosures of AI-related operational losses, third-party API breaches, or enterprise migration away from high-cost cloud APIs toward lower-cost or local architectures.
- **Falsification / counter-evidence tracked equally:**
  - Audited GAAP operating income and operating cash flow covering debt service and capital commitments without supplier coupon subsidies or balance-sheet backstops.
  - Rating-outlook stabilization, spread tightening on AI infrastructure issuers, and sustained enterprise margin expansion documented in SEC 10-K/10-Q filings.
- **Market-structure & disclosure integrity check (distinguishing organic ROI from captive concentration):**
  - Margin expansion or lower reported credit stress is evaluated alongside primary disclosures of market concentration, supplier-financed demand, and audit/reporting transparency—tracking whether improved financials reflect competitive enterprise adoption or rely on governance lock-ins, circular vendor equity/debt commitments, or reduced public/regulatory disclosure.
