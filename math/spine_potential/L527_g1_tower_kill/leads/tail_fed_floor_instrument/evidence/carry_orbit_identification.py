#!/usr/bin/env python3
"""Exact checks for (VII⁗): the (VII″) carry is the orbit point.

The output destination is positional and defaults beside this script.  Each
mutation flag reinstates a defeated reading and must exit nonzero.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent


def orbit(seed: int, steps: int) -> list[int]:
    xs = [seed]
    for _ in range(steps):
        x = xs[-1]
        xs.append((3 * x + 1) // 2 if x % 2 else x // 2)
    return xs


def word_series(xs: list[int]) -> tuple[list[int], list[Fraction]]:
    word = [1 if x % 2 else 0 for x in xs[:-1]]
    ones = [i for i, b in enumerate(word) if b]
    partial: list[Fraction] = []
    total = Fraction(0)
    count = 0
    for e in ones:
        count += 1
        total += Fraction(2**e, 3**count)
        partial.append(total)
    return ones, partial


def identification_rows(seed: int, steps: int, flip: bool) -> tuple[int, int, list[int]]:
    """(VII″)'s k_p from its divisibility with m = -nu, against x_{e_{p+1}}."""
    xs = orbit(seed, steps)
    ones, partial = word_series(xs)
    rows = 0
    failures = 0
    ks: list[int] = []
    for p in range(len(ones) - 1):
        e_next = ones[p + 1]
        s_p = partial[p]                     # S^{(p)}, the (p+1)-term partial sum
        n_p = s_p * 3 ** (p + 1)
        assert n_p.denominator == 1
        m = -seed
        num = n_p.numerator - m * 3 ** (p + 1)
        if num % 2**e_next:
            failures += 1
            continue
        k_p = num // 2**e_next
        ks.append(k_p)
        rows += 1
        expected = -xs[e_next] if flip else xs[e_next]
        if k_p != expected:
            failures += 1
        ratio = Fraction(k_p * 2**e_next, 3 ** (p + 1))
        if ratio != seed + s_p:
            failures += 1
    return rows, failures, ks


def enemy_margins(seeds: tuple[int, ...], steps: int) -> tuple[int, int]:
    """k_p/R_{p+1} = n + S^{(p)} >= 1 on every one-index of a positive seed."""
    rows = 0
    below = 0
    for seed in seeds:
        xs = orbit(seed, steps)
        ones, partial = word_series(xs)
        for p in range(len(ones) - 1):
            rows += 1
            if seed + partial[p] < 1:
                below += 1
    return rows, below


def run(page: Path, flip: bool, enemy_zero: bool) -> tuple[dict[str, object], int]:
    text = page.read_text(encoding="utf-8")
    flat = " ".join(text.split())
    face_ok = (
        "**(VII⁗) The carry is the orbit point" in text
        and "k_p = x_{e_{p+1}}" in flat
        and "priced at zero on the discriminated class" in flat
        and "empty on the discriminated class" in flat
    )

    seeds = (1, 3, 7, 27, 703, 26623, -5, -1, -7, -17)
    rows = 0
    failures = 0
    per_seed: dict[str, int] = {}
    for seed in seeds:
        r, f, _ = identification_rows(seed, 64, flip)
        rows += r
        failures += f
        per_seed[str(seed)] = r
    _, _, ks110 = identification_rows(-5, 60, False)
    _, _, ks1inf = identification_rows(-1, 60, False)
    control_110 = set(ks110) == {-7, -5}
    # exact tail: B = 5 for the 110 word, so R_{p+1}T_p = 5 - (110-partial)
    b_exact = Fraction(5)
    xs5 = orbit(-5, 60)
    ones5, partial5 = word_series(xs5)
    tail_ok = all(
        Fraction(3 ** (p + 1), 2 ** ones5[p + 1]) * (b_exact - partial5[p])
        == -ks110[p]
        and -ks110[p] in (5, 7)
        for p in range(12)
    )
    control_1inf = set(ks1inf) == {-1}
    margin_rows, margin_below = enemy_margins((1, 3, 7, 27, 703), 64)
    margins_ok = margin_rows > 0 and margin_below == 0
    bounded_ok = all(
        len(set(identification_rows(s, 80, False)[2])) <= 16
        for s in (-5, -1, -7, -17)
    )

    ok = (
        face_ok
        and failures == 0
        and rows > 100
        and control_110
        and tail_ok
        and control_1inf
        and margins_ok
        and bounded_ok
    )
    result: dict[str, object] = {
        "result": "PASS" if ok else "FAIL",
        "scope": "finite controls for (VII⁗); the identification proof is on the page",
        "page": str(page),
        "face_literals_ok": face_ok,
        "identification_rows": rows,
        "identification_failures": failures,
        "rows_per_seed": per_seed,
        "control_110_kset": sorted(set(ks110)),
        "control_110_tail_exact": tail_ok,
        "control_1inf_kset": sorted(set(ks1inf)),
        "enemy_margin_rows": margin_rows,
        "enemy_margin_below_one": margin_below,
        "bounded_k_on_cycle_seeds": bounded_ok,
    }
    if flip:
        caught = failures > 0
        result["result"] = "EXPECTED_MUTATION_CAUGHT" if caught else "MUTATION_MISSED"
        return result, 1 if caught else 0
    if enemy_zero:
        caught = margin_below == 0    # the enemy criterion is never attainable
        result["result"] = "EXPECTED_MUTATION_CAUGHT" if caught else "MUTATION_MISSED"
        return result, 1 if caught else 0
    return result, 0 if ok else 1


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("output", nargs="?", type=Path,
                        default=HERE / "carry_orbit_identification.json")
    parser.add_argument("--page", type=Path, default=HERE.parent / "_index.md")
    parser.add_argument("--flip-identification", action="store_true",
                        help="mutation: assert k_p = -x_{e_{p+1}}; must exit 1")
    parser.add_argument("--claim-enemy-criterion", action="store_true",
                        help="mutation: assert some enemy index has "
                             "k_p/R_{p+1} < 1; must exit 1")
    args = parser.parse_args()
    result, status = run(args.page, args.flip_identification,
                         args.claim_enemy_criterion)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"CARRY_ORBIT_IDENTIFICATION {result['result']} "
          f"rows={result['identification_rows']} "
          f"failures={result['identification_failures']}")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
