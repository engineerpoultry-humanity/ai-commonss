
"""
AI Commons — Report Integrity Verification
Version: 0.1

Uses SHA-256 to detect changes to saved reports.
This is not a digital signature or proof of authorship.
"""

import copy
import hashlib
import json


def calculate_hash(report):
    """Calculate a SHA-256 hash of report data."""

    if not isinstance(report, dict):
        raise ValueError("Report must be a dictionary")

    data = copy.deepcopy(report)

    # Exclude the hash itself from the calculation.
    data.pop("integrity_hash", None)

    canonical_json = json.dumps(
        data,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    )

    return hashlib.sha256(
        canonical_json.encode("utf-8")
    ).hexdigest()


def add_integrity_hash(report):
    """Return a copy of the report containing its integrity hash."""

    if not isinstance(report, dict):
        raise ValueError("Report must be a dictionary")

    protected_report = copy.deepcopy(report)

    protected_report.pop("integrity_hash", None)

    protected_report["integrity_hash"] = calculate_hash(
        protected_report
    )

    return protected_report


def verify_integrity(report):
    """Return True if the report matches its stored hash."""

    if not isinstance(report, dict):
        return False

    stored_hash = report.get("integrity_hash")

    if not isinstance(stored_hash, str):
        return False

    if len(stored_hash) != 64:
        return False

    expected_hash = calculate_hash(report)

    return stored_hash == expected_hash
