#!/usr/bin/env python3
"""Exact bounded probe for the Rozier--Terracol import lead.

No committed output is trusted: this regenerates the complete n <= max_start
enumeration from Definition 1.1 and checks Theorem 4.2 with Fraction arithmetic.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from fractions import Fraction


def v2(n: int) -> int:
    assert n > 0
    return (n & -n).bit_length() - 1


def step(n: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def enumerate_windows(max_start: int, max_steps: int) -> tuple[list[dict], int]:
    rows: list[dict] = []
    max_seen_steps = 0
    for start in range(3, max_start + 1):
        x = start
        odd_terms: list[int] = []
        q = 0
        reached_one = False
        for j in range(1, max_steps + 1):
            if x & 1:
                q += 1
                odd_terms.append(x)
            x = step(x)
            if pow(3, q) < pow(2, j) and x >= start:
                # Definition 1.1.  Before the first 1 this cannot be a mere
                # repetition of the trivial (1,2) cycle.
                C = Fraction(pow(3, q), pow(2, j))
                E = Fraction(x) - C * start
                left = 1 - C
                inv_h = sum((Fraction(1, m) for m in odd_terms), Fraction()) / q
                upper = C * ((1 + inv_h / 3) ** q - 1)
                assert left <= E / start <= upper

                # Mutation control: weaken the carry coefficient 1/3 to 1/4.
                mutated_upper = C * ((1 + inv_h / 4) ** q - 1)
                rows.append(
                    {
                        "start": start,
                        "j": j,
                        "q": q,
                        "end": x,
                        "start_v2_plus1": v2(start + 1),
                        "end_v2_plus1": v2(x + 1),
                        "bracket_mutation_survives": E / start <= mutated_upper,
                    }
                )
            if x == 1:
                reached_one = True
                max_seen_steps = max(max_seen_steps, j)
                break
        if not reached_one:
            raise RuntimeError(
                f"bound hit: start={start} did not reach 1 within {max_steps} steps"
            )
    return rows, max_seen_steps


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-start", type=int, default=4614)
    ap.add_argument("--max-steps", type=int, default=10_000)
    args = ap.parse_args()
    if not (3 <= args.max_start <= 1_000_000):
        raise SystemExit("--max-start must lie in [3, 1000000]")
    if not (1 <= args.max_steps <= 1_000_000):
        raise SystemExit("--max-steps must lie in [1, 1000000]")

    rows, max_seen_steps = enumerate_windows(args.max_start, args.max_steps)
    starts = {r["start"] for r in rows}
    mut_kills = [r for r in rows if not r["bracket_mutation_survives"]]
    by_pair = Counter((r["j"], r["q"]) for r in rows)
    start_v = Counter(r["start_v2_plus1"] for r in rows)
    end_v = Counter(r["end_v2_plus1"] for r in rows)

    # The paper's table is an independent, source-stated checksum.
    expected_pairs = {
        (8, 5): 5,
        (27, 17): 50,
        (46, 29): 231,
        (54, 34): 2,
        (65, 41): 244,
        (73, 46): 56,
        (92, 58): 5,
    }
    assert dict(by_pair) == expected_pairs
    assert len(rows) == 593
    assert len(starts) == 550
    assert mut_kills, "bracket-constant mutation did not fire"

    result = {
        "bounds": {
            "max_start": args.max_start,
            "max_steps_per_start": args.max_steps,
            "largest_steps_to_one_seen": max_seen_steps,
        },
        "paradoxical_window_pairs": len(rows),
        "distinct_starts": len(starts),
        "counts_by_j_q": {
            f"{j},{q}": count for (j, q), count in sorted(by_pair.items())
        },
        "start_v2_plus1_distribution": {
            str(k): v for k, v in sorted(start_v.items())
        },
        "end_v2_plus1_distribution": {
            str(k): v for k, v in sorted(end_v.items())
        },
        "start_shallow_v2_le_3": sum(v for k, v in start_v.items() if k <= 3),
        "end_shallow_v2_le_3": sum(v for k, v in end_v.items() if k <= 3),
        "bracket_checks": len(rows),
        "mutated_bracket_1_over_4_failures": len(mut_kills),
        "first_mutation_witness": mut_kills[0],
        "l326_drop_control": {
            "fired": False,
            "reason": (
                "The tail-minimum implication uses only Theorem 4.2 and h>=n; "
                "L326 is absent from the implication chain.  Moreover L326(ii)'s "
                "displayed upper bound is independent of n and is not uniformly "
                "smaller than q/n."
            ),
            "exact_non_upgrade_witness": (
                "q=1,n=41: L326(ii) RHS > 1581/1000, while q/n=1/41; "
                "1581*41 > 1000."
            ),
        },
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
