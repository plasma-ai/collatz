#!/usr/bin/env python3
"""Bounded probe of L592's frozen ``H0_M`` evidence helper.

This is not the structurally disjoint verifier leg; it is a direct
reproducibility attack on the author's helper.  The directory supplied on the
command line must contain the frozen ``main.py``.  The probe asks whether the
defining inequality still holds one step beyond the helper's explicit cap and
exits nonzero when a silent cap artifact is found.
"""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--author-dir", required=True, type=Path)
    parser.add_argument("--q-power", type=int, default=200)
    parser.add_argument("--cap", type=int, default=400)
    args = parser.parse_args()
    if args.q_power < 1 or args.cap < 1:
        raise ValueError("--q-power and --cap must be positive")

    source = args.author_dir / "main.py"
    if not source.is_file():
        raise FileNotFoundError(source)
    spec = importlib.util.spec_from_file_location("l592_frozen_author", source)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {source}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    cm = module.C_M_lower()
    q = 10**args.q_power * cm
    reported = module.H0_M(q, cm, cap=args.cap)
    next_h = args.cap + 1
    next_k = module.K_M(module.T_floor(next_h, q), cm)
    still_holds = next_h <= next_k
    print(f"cap={args.cap} reported_H0={reported}")
    print(
        f"H={next_h} K_M(T({next_h},Q))={next_k} "
        f"inequality_still_holds={still_holds}"
    )
    if reported == args.cap and still_holds:
        print("RESULT RED cap artifact returned as maximum")
        return 1
    print("RESULT GREEN no cap artifact")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
