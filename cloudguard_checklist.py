"""Evaluate a cloud-security checklist without cloud API access."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


VALID = {"pass", "fail", "unknown"}


def evaluate(checklist: dict) -> dict:
    controls = checklist.get("controls", [])
    total_weight = sum(float(item.get("weight", 1)) for item in controls) or 1
    covered_weight = sum(float(item.get("weight", 1)) for item in controls if str(item.get("status", "unknown")).lower() == "pass")
    gaps = []
    for item in controls:
        status = str(item.get("status", "unknown")).lower()
        if status not in VALID:
            status = "unknown"
        if status != "pass":
            gaps.append({
                "id": item.get("id", "unknown"),
                "title": item.get("title", "untitled"),
                "status": status,
                "owner": item.get("owner", ""),
                "recommendation": item.get("recommendation", "Collect evidence and define a remediation owner."),
            })
    return {
        "name": checklist.get("name", "Cloud security review"),
        "controls": len(controls),
        "coverage_percent": round(covered_weight / total_weight * 100, 1),
        "passes": sum(str(item.get("status", "")).lower() == "pass" for item in controls),
        "fails": sum(str(item.get("status", "")).lower() == "fail" for item in controls),
        "unknown": sum(str(item.get("status", "")).lower() not in {"pass", "fail"} for item in controls),
        "gaps": gaps,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    print(json.dumps(evaluate(json.loads(args.path.read_text(encoding="utf-8"))), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
