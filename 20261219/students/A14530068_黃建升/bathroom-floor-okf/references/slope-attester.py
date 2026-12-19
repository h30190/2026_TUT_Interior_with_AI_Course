"""OKF v0.3 Deterministic Attester for bathroom drainage height-drop computation.

No LLM involved. Recomputes the sanctioned formula from
`/computations/drainage-height-drop.md` and verifies any agent-produced receipt.
"""

from __future__ import annotations

import argparse
import json
import sys


def compute_bathroom_drainage_margin(
    max_distance_cm: float,
    slope_denominator: float,
    min_base_and_tile_cm: float,
    available_drop_cm: float,
) -> dict[str, object]:
    if max_distance_cm <= 0 or slope_denominator <= 0:
        raise ValueError("max_distance_cm and slope_denominator must be > 0")
    slope_drop_cm = round(max_distance_cm / slope_denominator, 2)
    min_required_cm = round(min_base_and_tile_cm + slope_drop_cm, 2)
    margin_cm = round(available_drop_cm - min_required_cm, 2)
    verdict = "PASS" if margin_cm >= 0 else "INSUFFICIENT_DROP"
    return {
        "inputs": {
            "max_distance_cm": max_distance_cm,
            "slope_denominator": slope_denominator,
            "min_base_and_tile_cm": min_base_and_tile_cm,
            "available_drop_cm": available_drop_cm,
        },
        "slope_drop_cm": slope_drop_cm,
        "min_required_cm": min_required_cm,
        "margin_cm": margin_cm,
        "verdict": verdict,
    }


def attest_receipt(receipt: dict[str, object]) -> tuple[bool, str]:
    inputs = receipt.get("inputs")
    if not isinstance(inputs, dict):
        return False, "Missing inputs object in receipt"
    expected = compute_bathroom_drainage_margin(
        float(inputs["max_distance_cm"]),
        float(inputs["slope_denominator"]),
        float(inputs["min_base_and_tile_cm"]),
        float(inputs["available_drop_cm"]),
    )
    for key in ("slope_drop_cm", "min_required_cm", "margin_cm", "verdict"):
        if receipt.get(key) != expected[key]:
            return False, f"Mismatch on {key}: got {receipt.get(key)}, expected {expected[key]}"
    return True, "ATTESTED_OK"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="OKF v0.3 Bathroom Drainage Margin Computation & Attester"
    )
    parser.add_argument("--distance", type=float, required=True, help="Max drain distance (cm)")
    parser.add_argument("--slope-denom", type=float, required=True, help="Slope denominator (e.g. 50 for 1/50)")
    parser.add_argument("--base", type=float, required=True, help="Min base mortar + tile thickness (cm)")
    parser.add_argument("--drop", type=float, required=True, help="Available structural slab drop (cm)")
    args = parser.parse_args()

    receipt = compute_bathroom_drainage_margin(
        args.distance,
        args.slope_denom,
        args.base,
        args.drop,
    )
    ok, status = attest_receipt(receipt)
    receipt["attestation"] = {"ok": ok, "status": status}
    print(json.dumps(receipt, ensure_ascii=False, indent=2))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
