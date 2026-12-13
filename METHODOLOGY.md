# Methodology & Verification Standards

`VerifyEverything-Finance` enforces three hard rules to prevent analytical drift and headline inflation:

## 1. Primary Filings Over Press Rumors
Every row requires a `source_tier` (`primary_filing`, `regulator_report`, `rating_agency`, `tier1_wire`, or `secondary_press`) validated by `scripts/verify_financial.py` against a strict domain allowlist. Unverified deal rumors and unsigned "talks" are excluded. Rows tagged `secondary_press` trigger a CI staging warning and must be replaced with primary filings or tier-1 wire links before public release.

## 2. Signed Contracts Separated From Letters of Intent
In `circular_financing_flows.csv`, every arrangement must be explicitly tagged as `signed_binding`, `letter_of_intent`, or `closed`. Non-binding announcements are never commingled with binding contractual obligations.

## 3. Non-Additive Footnote Disclosures & Cross-References
* **Footnote Overlaps:** Corporate footnote disclosures (e.g., Nvidia Note 10 `OBS-001`) often contain overlapping obligations across commitments, cloud agreements, and guarantees. These are tagged `combined_commitments_and_guarantees` and must not be summed naively.
* **Cross-Table References:** Transactions that span multiple risk categories (e.g., the $40B Apollo–SpaceX GPU lease appearing in both `CIR-002` and `GPC-001`) are explicitly cross-referenced in `notes` and must not be double-counted in aggregate totals.
