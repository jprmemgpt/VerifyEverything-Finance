#!/usr/bin/env python3
"""CI validator for VerifyEverything-Finance datasets.

Enforces strict schema integrity, non-empty fields, finite positive numbers,
ISO-8601 dates, enum constraints, source-tier domain validation, and global ID uniqueness.
"""

import csv
import math
import sys
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

PRIMARY_DOMAINS = {
    "sec.gov",
    "federalreserve.gov",
    "csrc.nist.gov",
    "fdic.gov",
    "doj.nh.gov",
    "justice.gov",
    "ec.europa.eu",
    "bea.gov",
    "fitchratings.com",
    "spglobal.com",
    "imf.org",
    "ecb.europa.eu",
    "boj.or.jp",
    "curia.europa.eu",
    "banking.senate.gov",
    "eba.europa.eu",
    "investors.axecompute.com",
    "apollo.com",
    "investor.oracle.com",
    "s205.q4cdn.com",
    "assets.claude.com",
    "openai.com",
    "cisa.gov",
    "dfs.ny.gov",
    "nj.gov",
    "nist.gov",
    "microsoft.com",
    "fb.com",
    "house.gov",
    "ntt.com",
    "ftc.gov",
    "anthropic.com",
    "alignment.anthropic.com",
    "metr.org",
    "autoriteitpersoonsgegevens.nl",
    "virginia.gov",
    "federalregister.gov",
    "longtermresilience.org",
    "transluce.org",
    "riag.ri.gov",
    "allstateinvestors.com",
}

TIER1_WIRE_DOMAINS = {
    "reuters.com",
    "bloomberg.com",
    "ft.com",
}

STAGING_SECONDARY_DOMAINS = {
    "investing.com",
    "beinsure.com",
}

SOURCE_TIERS = {
    "primary_filing",
    "regulator_report",
    "rating_agency",
    "tier1_wire",
    "secondary_press",
}

SCHEMAS = {
    "off_balance_sheet_commitments.csv": {
        "id_col": "record_id",
        "columns": [
            "record_id", "entity", "ticker_or_cik", "commitment_type",
            "amount_usd_billions", "as_of_date", "maturity_window",
            "counterparty_or_project", "accounting_treatment", "filing_type",
            "source_tier", "primary_source_url", "verification_status", "notes",
        ],
        "floats": ["amount_usd_billions"],
        "dates": ["as_of_date"],
        "enums": {
            "commitment_type": {
                "uncommenced_lease", "take_or_pay", "residual_value_guarantee",
                "supply_obligation", "excess_capacity_backstop",
                "combined_commitments_and_guarantees", "rpo_backlog", "refundable_prepayment",
            },
            "accounting_treatment": {"on_balance_sheet", "off_balance_sheet_footnote"},
            "filing_type": {"10-K", "10-Q", "8-K", "S-1/A", "Fed_FSR", "Earnings_Release"},
            "source_tier": SOURCE_TIERS,
            "verification_status": {"verified_primary", "verified_regulator"},
        },
    },
    "circular_financing_flows.csv": {
        "id_col": "flow_id",
        "columns": [
            "flow_id", "capital_provider", "recipient_entity", "instrument_type",
            "amount_usd_billions", "announced_date", "contract_status",
            "reciprocal_obligation", "filing_or_source_type", "source_tier",
            "primary_source_url", "notes",
        ],
        "floats": ["amount_usd_billions"],
        "dates": ["announced_date"],
        "enums": {
            "instrument_type": {
                "equity_investment", "lease_guarantee", "vendor_credit",
                "prepayment", "cloud_capacity_buyback",
            },
            "contract_status": {"signed_binding", "letter_of_intent", "closed"},
            "source_tier": SOURCE_TIERS,
        },
    },
    "credit_market_stress.csv": {
        "id_col": "event_id",
        "columns": [
            "event_id", "borrower_or_index", "sector_tier", "metric_type",
            "metric_value", "measurement_window", "event_date",
            "lenders_or_underwriters", "source_tier", "primary_source_url", "notes",
        ],
        "floats": ["metric_value"],
        "dates": ["event_date"],
        "enums": {
            "sector_tier": {"hyperscaler", "neocloud", "data_center_spv", "leveraged_loan"},
            "metric_type": {
                "bond_yield_pct", "spread_widening_bps",
                "underwriting_pullback_usd_b", "rating_outlook_change",
                "interest_to_operating_income_ratio",
            },
            "source_tier": SOURCE_TIERS,
        },
    },
    "gpu_backed_and_private_credit.csv": {
        "id_col": "facility_id",
        "columns": [
            "facility_id", "borrower", "lender_or_asset_manager",
            "downstream_capital_source", "collateral_type",
            "facility_size_usd_billions", "issue_date", "risk_flag",
            "source_tier", "primary_source_url", "notes",
        ],
        "floats": ["facility_size_usd_billions"],
        "dates": ["issue_date"],
        "enums": {
            "downstream_capital_source": {
                "insurers", "pension_funds", "sovereign_wealth",
                "commercial_banks", "mixed_private_credit",
            },
            "collateral_type": {"gpu_hardware", "data_center_real_estate", "contracted_arr"},
            "risk_flag": {
                "depreciation_mismatch", "maturity_wall",
                "cross_liability", "opaque_valuation",
            },
            "source_tier": SOURCE_TIERS,
        },
    },
    "regulatory_warnings_and_rules.csv": {
        "id_col": "warning_id",
        "columns": [
            "warning_id", "regulator_or_agency", "jurisdiction",
            "report_or_rule_name", "publication_date", "key_figure_or_threshold",
            "risk_category", "source_tier", "primary_source_url", "summary",
        ],
        "floats": [],
        "dates": ["publication_date"],
        "enums": {
            "jurisdiction": {"US", "EU", "UK", "Global"},
            "risk_category": {
                "systemic_debt", "third_party_vendor_risk",
                "circular_financing", "capital_requirements",
                "operational_liability",
            },
            "source_tier": SOURCE_TIERS,
        },
    },
}


def domain_matches(host: str, domain_set: set[str]) -> bool:
    return any(host == d or host.endswith("." + d) for d in domain_set)


def check_url_for_tier(url: str, tier: str) -> tuple[bool, str]:
    parsed = urlparse(url.strip())
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        return False, "invalid URL syntax"
    host = parsed.netloc.lower()
    if host.startswith("www."):
        host = host[4:]

    if tier in {"primary_filing", "regulator_report", "rating_agency"}:
        if domain_matches(host, PRIMARY_DOMAINS):
            return True, ""
        return False, f"tier '{tier}' requires a primary institutional domain (got '{host}')"
    if tier == "tier1_wire":
        if domain_matches(host, TIER1_WIRE_DOMAINS | PRIMARY_DOMAINS):
            return True, ""
        return False, f"tier 'tier1_wire' requires a tier-1 wire or primary domain (got '{host}')"
    if tier == "secondary_press":
        if domain_matches(host, STAGING_SECONDARY_DOMAINS | TIER1_WIRE_DOMAINS | PRIMARY_DOMAINS):
            return True, ""
        return False, f"unapproved domain '{host}'"
    return False, f"unknown source_tier '{tier}'"


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []
    seen_ids: set[str] = set()
    total_rows = 0

    for filename, spec in SCHEMAS.items():
        path = DATA_DIR / filename
        if not path.exists():
            errors.append(f"Missing required dataset: {filename}")
            continue

        with path.open("r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames != spec["columns"]:
                errors.append(
                    f"{filename}: header mismatch.\n"
                    f"  Expected: {spec['columns']}\n"
                    f"  Found:    {reader.fieldnames}"
                )
                continue

            for idx, row in enumerate(reader, start=2):
                total_rows += 1
                if None in row or any(v is None for v in row.values()):
                    errors.append(f"{filename}:{idx}: malformed CSV row (check unescaped commas or missing columns)")
                    continue

                for col in spec["columns"]:
                    if not row[col].strip():
                        errors.append(f"{filename}:{idx}: empty required field '{col}'")

                row_id = row[spec["id_col"]].strip()
                if row_id:
                    if row_id in seen_ids:
                        errors.append(f"{filename}:{idx}: duplicate ID '{row_id}'")
                    else:
                        seen_ids.add(row_id)

                for col in spec["floats"]:
                    raw = row[col].strip()
                    try:
                        val = float(raw)
                        if not math.isfinite(val) or val <= 0:
                            errors.append(f"{filename}:{idx}: '{col}' must be a finite positive number ({raw!r})")
                    except ValueError:
                        errors.append(f"{filename}:{idx}: '{col}' is not a valid float ({raw!r})")

                for col in spec["dates"]:
                    raw = row[col].strip()
                    try:
                        datetime.strptime(raw, "%Y-%m-%d")
                    except ValueError:
                        errors.append(f"{filename}:{idx}: '{col}' must be YYYY-MM-DD ({raw!r})")

                for col, allowed in spec["enums"].items():
                    val = row[col].strip()
                    if val not in allowed:
                        errors.append(f"{filename}:{idx}: invalid {col} {val!r} (allowed: {sorted(allowed)})")

                tier = row["source_tier"].strip()
                url = row["primary_source_url"].strip()
                ok, reason = check_url_for_tier(url, tier)
                if not ok:
                    errors.append(f"{filename}:{idx}: URL check failed ({reason}): {url!r}")
                elif tier == "secondary_press":
                    warnings.append(f"{filename}:{idx} ({row_id}): staging secondary_press source — swap for primary/wire URL before public release")

    if errors:
        print("VERIFICATION FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1

    print(f"ALL CHECKS PASSED: {len(SCHEMAS)} datasets, {total_rows} verified rows.")
    if warnings:
        print(f"STAGING WARNINGS ({len(warnings)}):")
        for w in warnings:
            print(f"  ! {w}")
    return 0


if __name__ == "__main__":
    sys.exit(main())