#!/usr/bin/env python3
"""Planted mutations for the 137.3 upcross/keyhole certificate."""

from __future__ import annotations

import argparse
import json
import math
from collections import Counter
from pathlib import Path


def T(n: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def base(m: int, A: int, D: int) -> int:
    return (-(D * (m - (1 << A)) % (1 << A))) % D


def reads(m: int, A: int, D: int, mutation: str) -> tuple[int, ...]:
    B = base(m, A, D)
    out: list[int] = []
    for h in range(A + 1):
        shift = 7 if mutation == "threshold_half" else 6
        if h >= 6 and B % 2 == 1 and (B << shift) < D:
            if ((m >> (h - 6)) & 127) == 64:
                out.append(h)
        if mutation == "minus_carry":
            B = (B - (B % 2) * D) // 2
        else:
            B = (B + (B % 2) * D) // 2
    return tuple(out)


def keyhole_census(mutation: str) -> tuple[dict[int, int], int]:
    A, D = 19, 7153
    H: set[int] = set()
    x = 1
    while x not in H:
        H.add(x)
        x = 2 * x % D
    hist: Counter[int] = Counter()
    endpoint_mass = 0
    for m in range(1 << A, 3 * (1 << (A - 1))):
        if m % 3 != 2:
            continue
        b = base(m, A, D)
        if b == 0 or math.gcd(b, D) != 1 or not (b in H or (-b) % D in H):
            continue
        rs = reads(m, A, D, mutation)
        hist[len(rs)] += 1
        endpoint_mass += len(rs)
    return dict(sorted(hist.items())), endpoint_mass


class Checks:
    def __init__(self) -> None:
        self.count = 0
        self.failures: list[str] = []
        self.lines: list[str] = []

    def check(self, name: str, condition: bool, shown: object) -> None:
        self.count += 1
        if not condition:
            self.failures.append(name)
        self.lines.append(f"[{'ok' if condition else 'FAIL'}] {name}: {shown}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).with_name("output"))
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    checks = Checks()

    A = 12
    lo, hi = 1 << A, 3 * (1 << (A - 1))
    boundary = hi
    strict_geometry = lo <= boundary < hi
    inclusive_geometry = lo <= boundary <= hi
    checks.check("M1 inclusive-window mutation admits the boundary", not strict_geometry and inclusive_geometry, (strict_geometry, inclusive_geometry))

    direct = {T(n) for n in range(1, lo, 2) if T(n) >= lo}
    correct = {m for m in range(lo, hi) if m % 3 == 2}
    drop_residue = set(range(lo, hi))
    twin_sign = {m for m in range(lo, hi) if m % 3 == 1}
    checks.check("M2 baseline odd-image dictionary", direct == correct, (len(direct), len(correct)))
    checks.check("M3 dropping the +1 residue is detected", direct != drop_residue, len(direct ^ drop_residue))
    checks.check("M4 replacing +1 by -1 residue is detected", direct != twin_sign, len(direct ^ twin_sign))

    baseline_hist, baseline_mass = keyhole_census("none")
    half_hist, half_mass = keyhole_census("threshold_half")
    minus_hist, minus_mass = keyhole_census("minus_carry")
    checks.check("M5 baseline census pin", (baseline_hist, baseline_mass) == ({0: 39412, 1: 2242}, 2242), (baseline_hist, baseline_mass))
    checks.check("M6 half-threshold mutation moves result", (half_hist, half_mass) == ({0: 40063, 1: 1591}, 1591), (half_hist, half_mass))
    checks.check("M7 minus-carry mutation moves result", (minus_hist, minus_mass) == ({0: 38501, 1: 3118, 2: 35}, 3188), (minus_hist, minus_mass))

    verdict = "PASS" if not checks.failures else "FAIL"
    payload = {
        "verdict": verdict,
        "checks": checks.count,
        "failures": checks.failures,
        "mutations": {
            "inclusive_geometry": [strict_geometry, inclusive_geometry],
            "drop_residue_symmetric_difference": len(direct ^ drop_residue),
            "twin_sign_symmetric_difference": len(direct ^ twin_sign),
            "baseline": {"histogram": baseline_hist, "mass": baseline_mass},
            "threshold_half": {"histogram": half_hist, "mass": half_mass},
            "minus_carry": {"histogram": minus_hist, "mass": minus_mass},
        },
    }
    lines = checks.lines + [f"VERDICT: {verdict} ({checks.count} checks, {len(checks.failures)} failures)"]
    (args.output_dir / "mutation_controls.json").write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    (args.output_dir / "mutation_controls.log").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
