"""Bounded offline summaries using the public CLI verifier; no vendored verifier."""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import sys
from dataclasses import asdict
from pathlib import Path

MAX_BYTES = 4 * 1024 * 1024
SCOPE = "supplied-record integrity and order; not origin or complete history"


def fixture() -> dict:
    """Create synthetic public-format records, not control-plane evidence."""
    records = []
    previous = None
    for index, decision in enumerate(("approved", "rejected"), 1):
        payload = {
            "approval_id": f"demo-approval-{index}",
            "request_id": f"demo-request-{index}",
            "decision": decision,
            "approver_id": "demo-human",
            "mfa_verified": True,
            "risk_score": 60,
            "tool_name": "demo_action",
            "requested_at": "2026-10-07T10:00:00+00:00",
            "decided_at": "2026-10-07T10:01:00+00:00",
            "previous_hash": previous,
        }
        # Fixture construction only. Validation belongs to the public CLI.
        digest = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
        records.append({
            "approval_id": payload["approval_id"],
            "hashed_payload": payload,
            "record_hash": digest,
            "previous_hash": previous,
        })
        previous = digest
    return {
        "format": "identark.approval-chain.evidence/v1",
        "algorithm": "sha256",
        "canonicalization": "python-json-sort-keys-v1",
        "records": records,
        "chain_head": previous,
    }


def summary(result) -> dict:
    data = asdict(result)
    # Reasons are library-generated, but never print arbitrary upstream text.
    return {
        "valid": data["valid"],
        "records_checked": data["records_checked"],
        "failure_position": data["failure_position"],
        "scope": SCOPE,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("demo", help="Check intact, altered, and reordered synthetic records")
    verify = commands.add_parser("verify", help="Check one selected non-secret export offline")
    verify.add_argument("path", type=Path)
    args = parser.parse_args(argv)
    try:
        from identark_cli.core.audit_evidence import (
            AuditEvidenceError,
            verify_evidence_bundle,
        )
    except ImportError:
        print(json.dumps({"error": "compatible_cli_required", "verified": False}))
        return 2

    try:
        if args.command == "demo":
            intact = fixture()
            altered = copy.deepcopy(intact)
            altered["records"][0]["hashed_payload"]["decision"] = "rejected"
            reordered = copy.deepcopy(intact)
            reordered["records"].reverse()
            results = {
                name: summary(verify_evidence_bundle(bundle))
                for name, bundle in (
                    ("intact", intact), ("altered", altered), ("reordered", reordered)
                )
            }
            passed = (
                results["intact"]["valid"]
                and not results["altered"]["valid"]
                and not results["reordered"]["valid"]
            )
            print(json.dumps({"synthetic": True, "passed": passed, "checks": results}))
            return 0 if passed else 1

        with args.path.open("rb") as handle:
            raw = handle.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            print(json.dumps({"error": "evidence_too_large", "verified": False}))
            return 1
        bundle = json.loads(raw)
        result = verify_evidence_bundle(bundle)
        print(json.dumps(summary(result)))
        return 0 if result.valid else 1
    except (OSError, ValueError, TypeError, KeyError, RecursionError, AuditEvidenceError):
        print(json.dumps({"error": "evidence_unverifiable", "verified": False}))
        return 1


if __name__ == "__main__":
    sys.exit(main())
