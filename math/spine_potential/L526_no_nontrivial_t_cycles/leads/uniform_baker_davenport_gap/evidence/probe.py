#!/usr/bin/env python3
"""Finite diagnostic for a source-uniform Baker--Davenport reduction.

The arithmetic phase family used here is the complete carry-residue family
{S(w) mod |2^A-3^K|} at each requested toy cell.  This is a deliberately
crude but exact instantiation of the survey's unspecified L(x')/Delta family.
Decimal arithmetic is used only for gamma=log(3)/log(2); every rational phase
distance is computed exactly as an integer ratio.
"""

from __future__ import annotations

import argparse
import decimal
import itertools
import json
import math


def carry(qs: tuple[int, ...], k: int) -> int:
    return sum(3 ** (k - i - 1) * 2**q for i, q in enumerate(qs))


def nearest_num(a: int, n: int) -> int:
    """Return min(a mod n, -a mod n), the numerator of ||a/n||."""
    r = a % n
    return min(r, n - r)


def convergents(x: decimal.Decimal, count: int) -> list[tuple[int, int]]:
    p0, p1 = 0, 1
    q0, q1 = 1, 0
    out: list[tuple[int, int]] = []
    y = x
    for _ in range(count):
        a = int(y)
        p0, p1 = p1, a * p1 + p0
        q0, q1 = q1, a * q1 + q0
        out.append((p1, q1))
        frac = y - a
        if not frac:
            break
        y = 1 / frac
    return out


def analyze(k: int, a: int, max_convergents: int) -> dict[str, object]:
    signed_delta = 2**a - 3**k
    n = abs(signed_delta)
    phases = sorted(
        {
            carry(qs, k) % n
            for qs in itertools.combinations(range(a), k)
        }
    )
    ctx = decimal.getcontext()
    gamma = ctx.ln(decimal.Decimal(3)) / ctx.ln(decimal.Decimal(2))
    cfs = [(p, q) for p, q in convergents(gamma, max_convergents) if q > 6 * a]
    if not cfs:
        raise AssertionError("convergent cap too small")

    rows = []
    per_phase_best: dict[int, tuple[decimal.Decimal, int] | None] = {
        r: None for r in phases
    }
    for p, q in cfs:
        gamma_dist = abs(decimal.Decimal(q) * gamma - decimal.Decimal(p))
        eps_values = []
        for r in phases:
            phase_dist = decimal.Decimal(nearest_num(r * q, n)) / decimal.Decimal(n)
            eps = phase_dist - decimal.Decimal(a) * gamma_dist
            eps_values.append(eps)
            old = per_phase_best[r]
            if eps > 0 and (old is None or eps > old[0]):
                per_phase_best[r] = (eps, q)
        minimum = min(eps_values)
        rows.append(
            {
                "q": q,
                "min_epsilon": str(minimum),
                "positive_for_all_phases": minimum > 0,
                "phases_nonpositive": sum(e <= 0 for e in eps_values),
            }
        )

    positive = [v for v in per_phase_best.values() if v is not None]
    constants = [
        math.ceil(math.log2(float(decimal.Decimal(q) / eps)))
        for eps, q in positive
    ]
    return {
        "cell": {"K": k, "A": a, "signed_delta": signed_delta},
        "words": math.comb(a, k),
        "distinct_phases": len(phases),
        "zero_phase_present": 0 in phases,
        "M": a,
        "convergents_tested": len(cfs),
        "epsilon_evaluations": len(phases) * len(cfs),
        "common_positive_convergents": sum(r["positive_for_all_phases"] for r in rows),
        "phases_with_some_positive_instance": len(positive),
        "phases_without_any_positive_instance": len(phases) - len(positive),
        "per_instance_proxy_constant_max": max(constants) if constants else None,
        "best_common_row": max(rows, key=lambda row: decimal.Decimal(row["min_epsilon"])),
        "first_rows": rows[:8],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-A", required=True, type=int)
    parser.add_argument("--max-convergents", required=True, type=int)
    args = parser.parse_args()
    assert 11 <= args.max_A <= 21
    assert 20 <= args.max_convergents <= 100
    decimal.getcontext().prec = 120
    cells = [(3, 7), (4, 9), (4, 11), (7, 11)]
    results = [
        analyze(k, a, args.max_convergents)
        for k, a in cells
        if a <= args.max_A
    ]
    print(json.dumps(results, indent=2))
    # Controls: the twin has a genuine zero phase, and no B--D epsilon can
    # be positive there; the two K=4 cells have different full moduli.
    twin = next(r for r in results if r["cell"]["signed_delta"] < 0)
    assert twin["zero_phase_present"]
    assert twin["common_positive_convergents"] == 0
    assert {r["cell"]["signed_delta"] for r in results if r["cell"]["K"] == 4} == {431, 1967}
    print("PROBE_OK")


if __name__ == "__main__":
    main()
