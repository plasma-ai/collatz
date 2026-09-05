#!/usr/bin/env python3
"""Exact/decimal check of the one AMV parameter instance cited in LITERATURE.md."""

from __future__ import annotations

import argparse
import json
from decimal import Decimal, getcontext
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    getcontext().prec = 80

    # For AMV Theorem 5.1 with s=m=1 and delta=1/2:
    # K=31/24 and the rho equation is 24 rho^2 - 112 rho - 217 = 0.
    rho = (Decimal(112) + Decimal(33376).sqrt()) / Decimal(48)
    K = Decimal(31) / Decimal(24)
    A = rho * rho / 2 + rho + K
    B = rho * rho / 2 + Decimal(3) * rho / 2
    endpoint = B / A
    target = Decimal(3).ln() / Decimal(2).ln()
    result = {
        "parameters": {"s": 1, "m": 1, "delta": "1/2", "K": "31/24"},
        "rho_equation": "24*rho^2 - 112*rho - 217 = 0",
        "positive_rho": str(rho),
        "B_over_A": str(endpoint),
        "abs_lambda_for_q_2pow2a_over_3pow2a_at_v2": str(target),
        "window_condition_fails_for_this_parameter_instance": endpoint < target,
        "scope": "This checks delta=1/2 only; it is not an optimization over delta.",
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    return 0 if result["window_condition_fails_for_this_parameter_instance"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
