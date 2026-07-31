#!/usr/bin/env python3
"""Exhaustive small-modulus audit of the orbit-reading equivalence.

For every odd 3 <= D <= --max-d, the sweep checks the phase identity
between doubling-coordinate events and the inverse-doubling recurrence on
every unit coset, every phase, and every event offset.  It also exhausts every
available zero-run closing event and checks a binary prefix-surgery family.
No code is imported from the main driver.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path


def inv_step(x: int, d: int) -> int:
    return (x + (x & 1) * d) // 2


def orbit_two(d: int) -> list[int]:
    out = []
    x = 1
    while x not in out:
        out.append(x)
        x = 2 * x % d
    if x != 1:
        raise AssertionError((d, x))
    return out


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-d", type=int, default=63)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).with_name("output") / "theorem_sweep",
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    failures = []
    phase_cells = 0
    different_coset_cells = 0
    zero_run_cells = 0
    completion_cells = 0
    moduli = 0
    for d in range(3, args.max_d + 1, 2):
        h = orbit_two(d)
        hset = set(h)
        p = len(h)
        units = [x for x in range(1, d) if math.gcd(x, d) == 1]
        unseen = set(units)
        cosets = []
        while unseen:
            a = min(unseen)
            c = {a * z % d for z in h}
            cosets.append((a, c))
            unseen -= c
        moduli += 1

        # Same-coset equivalence, with the exact phase s=tau-t.
        for a, coset in cosets:
            for tau in range(p):
                b = a * pow(2, tau, d) % d
                for t in range(p):
                    y = a * pow(2, t, d) % d
                    s = (tau - t) % p
                    state = b
                    for _ in range(s):
                        state = inv_step(state, d)
                    if state != y:
                        failures.append(("phase", d, a, tau, t, s, state, y))
                    phase_cells += 1

            # A state starting in another coset never reaches this coset.
            other = next((c for _, c in cosets if c != coset), None)
            if other is not None:
                b = min(other)
                state = b
                for _ in range(p):
                    if state in coset:
                        failures.append(("coset_cross", d, a, b, state))
                    state = inv_step(state, d)
                    different_coset_cells += 1

            # Every no-wrap predecessor 2^v*y opens exactly v zeros.
            for y in coset:
                if y % 2 == 0:
                    continue
                v = 1
                while (1 << v) * y < d:
                    state = (1 << v) * y
                    bits = []
                    for _ in range(v):
                        bits.append(state & 1)
                        state = inv_step(state, d)
                    if bits != [0] * v or state != y:
                        failures.append(("zero_run", d, y, v, bits, state))
                    zero_run_cells += 1
                    v += 1

        # The keyhole normalization loses an integer carry but not the exact
        # rational completion.  For M=2^A, Xhat=[D R]_M, and
        # b=[-Xhat]_D, one has Xhat/D=c-b/D with
        # c=(Xhat+b)/D, and both sides reduce to R modulo M.
        for A in range(max(2, d.bit_length()), 11):
            M = 1 << A
            dinv = pow(d, -1, M)
            for R in range(M):
                xhat = d * R % M
                b = (-xhat) % d
                c = (xhat + b) // d
                lifted = xhat * dinv % M
                normalized = (-b * dinv + c) % M
                digits = []
                state = b
                for _ in range(A):
                    digits.append(state & 1)
                    state = inv_step(state, d)
                digit_value = sum(bit << j for j, bit in enumerate(digits))
                if lifted != R or normalized != R or digit_value != (-b * dinv) % M:
                    failures.append(
                        ("completion", d, A, R, xhat, b, c, lifted, normalized, digit_value)
                    )
                completion_cells += 1

    # Prefix surgery: high binary prescriptions cannot alter a low 2^A
    # residue.  Exhaust all low residues through A=10 and three high patterns.
    surgery_cells = 0
    for A in range(2, 11):
        M = 1 << A
        positions = (A + 2, A + 5, A + 9)
        for low in range(M):
            for mask in range(8):
                n = low
                for j, pos in enumerate(positions):
                    if (mask >> j) & 1:
                        n += 1 << pos
                ok = n % M == low and all(
                    ((n >> pos) & 1) == ((mask >> j) & 1)
                    for j, pos in enumerate(positions)
                )
                if not ok:
                    failures.append(("surgery", A, low, mask, n))
                surgery_cells += 1

    report = {
        "status": "PASS" if not failures else "FAIL",
        "max_d": args.max_d,
        "odd_moduli": moduli,
        "phase_cells": phase_cells,
        "different_coset_cells": different_coset_cells,
        "zero_run_cells": zero_run_cells,
        "completion_cells": completion_cells,
        "prefix_surgery_cells": surgery_cells,
        "failures": failures[:20],
        "failure_count": len(failures),
    }
    (args.output_dir / "certificate.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    line = (
        f"THEOREM SWEEP: {report['status']} phase={phase_cells} "
        f"zero_runs={zero_run_cells} completions={completion_cells} "
        f"surgery={surgery_cells}"
    )
    (args.output_dir / "summary.txt").write_text(line + "\n", encoding="utf-8")
    print(line)
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
