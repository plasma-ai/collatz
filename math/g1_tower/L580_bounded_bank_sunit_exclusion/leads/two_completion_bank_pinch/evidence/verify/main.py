#!/usr/bin/env python3
"""Independent orbit cross-check of the W=1 3-power-ratio cutoff.

The cutoff driver works entirely from THEOREM U's closed form.  This script
never uses that form: it iterates the shortcut map T on real seeds, reads the
anchor sequence off the orbit, and reports every adjacent anchor pair whose
mantissas are both within the bank bound with 3-power ratio.  Two
independent facts are checked:

  1. the closed form agrees with the simulated hop on every anchor pair;
  2. no simulated 3-power-ratio hop with both mantissas <= 15 occurs other
     than the six the cutoff driver proved to be the complete list.

Integer arithmetic only.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def ratio_is_3power(m: int, mp: int) -> bool:
    a, b = m, mp
    while b % 3 == 0 and b > a:
        b //= 3
    while a % 3 == 0 and a > b:
        a //= 3
    return a == b


def T(x: int) -> int:
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def anchors_of(seed: int, cap: int) -> list[int]:
    """Anchor VALUES along the orbit: maximal-odd-run starts."""
    out: list[int] = []
    x = seed
    prev_even = True
    for _ in range(cap):
        if x % 2 == 1 and prev_even:
            out.append(x)
        prev_even = x % 2 == 0
        if x == 1 and len(out) > 1:
            break
        x = T(x)
    return out


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parent / "output",
    )
    parser.add_argument("--max-seed", type=int, default=200_000)
    parser.add_argument("--bank", type=int, default=15)
    parser.add_argument("--step-cap", type=int, default=4000)
    args = parser.parse_args()
    out_dir = args.output_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    same_bank: dict[tuple[int, int, int, int], int] = {}
    pairs = 0
    formula_mismatches = 0
    for seed in range(1, args.max_seed + 1, 2):
        anc = anchors_of(seed, args.step_cap)
        for a, b in zip(anc, anc[1:]):
            d, m = v2(a + 1), (a + 1) >> v2(a + 1)
            dp, mp = v2(b + 1), (b + 1) >> v2(b + 1)
            g = v2(pow(3, d) * m - 1)
            # closed form must reproduce the simulated successor exactly
            if mp * (1 << (dp + g)) != pow(3, d) * m + (1 << g) - 1:
                formula_mismatches += 1
            pairs += 1
            if m <= args.bank and mp <= args.bank and ratio_is_3power(m, mp):
                key = (m, mp, d, dp)
                same_bank[key] = same_bank.get(key, 0) + 1

    expected = {
        (1, 1, 1, 1),
        (1, 1, 2, 1),
        (1, 3, 4, 1),
        (3, 1, 1, 1),
        (3, 3, 3, 1),
        (9, 3, 2, 1),
    }
    found = set(same_bank)
    payload = {
        "max_seed": args.max_seed,
        "bank": args.bank,
        "anchor_pairs_walked": pairs,
        "closed_form_mismatches": formula_mismatches,
        "same_bank_hops_found": sorted(
            (
                {
                    "m": k[0],
                    "m_prime": k[1],
                    "d": k[2],
                    "d_prime": k[3],
                    "occurrences": v,
                }
                for k, v in same_bank.items()
            ),
            key=lambda r: (r["m"], r["m_prime"], r["d"]),
        ),
        "expected_complete_set": sorted(
            (
                {"m": k[0], "m_prime": k[1], "d": k[2], "d_prime": k[3]}
                for k in expected
            ),
            key=lambda r: (r["m"], r["m_prime"], r["d"]),
        ),
        "matches_proved_complete_set": found == expected,
    }
    (out_dir / "results.json").write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n"
    )
    print(f"anchor pairs walked: {pairs}")
    print(f"closed-form mismatches: {formula_mismatches}")
    print(f"3-power-ratio hops (banks <= {args.bank}) found: {sorted(found)}")
    print(f"proved complete set:                    {sorted(expected)}")
    if formula_mismatches:
        raise SystemExit("THEOREM U closed form disagreed with simulation")
    if found != expected:
        raise SystemExit("simulation found a hop outside the proved set")
    print(f"W1_ORBIT_CROSSCHECK_PASS pairs={pairs}")
    print(f"wrote {out_dir / 'results.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
