#!/usr/bin/env python3
"""Exact finite sanity probe for the proposed RUNG-FINITENESS lemma."""

from __future__ import annotations

import argparse
import itertools
import json
import math
import random
from collections import defaultdict
from fractions import Fraction
from pathlib import Path


SPINE = (
    (3, 2),
    (5, 3),
    (8, 5),
    (19, 12),
    (27, 17),
    (46, 29),
    (65, 41),
    (84, 53),
    (149, 94),
)


def error(rung: tuple[int, int]) -> int:
    a, k = rung
    return (1 << a) - 3**k


def sign(x: int) -> int:
    return 1 if x > 0 else -1


def candidate_monomials(d_mod: int, w: int) -> list[tuple[int, int, int]]:
    """All b,i>=0 with D/2^w <= 3^b 2^i <= 2^w D."""
    upper = (1 << w) * d_mod
    result: list[tuple[int, int, int]] = []
    b = 0
    p3 = 1
    while p3 <= upper:
        i = 0
        value = p3
        while value <= upper:
            if value * (1 << w) >= d_mod:
                result.append((b, i, value))
            i += 1
            value <<= 1
        b += 1
        p3 *= 3
    return result


def proper_zero_subsums(terms: tuple[int, ...]) -> list[int]:
    masks = []
    full = (1 << len(terms)) - 1
    for mask in range(1, full):
        if sum(terms[j] for j in range(len(terms)) if mask & (1 << j)) == 0:
            masks.append(mask)
    return masks


def same_bit_random_modulus(
    rng: random.Random, d_mod: int, d_prev: int
) -> int:
    bits = d_mod.bit_length()
    lo = 1 << (bits - 1)
    hi = 1 << bits
    for _ in range(10000):
        candidate = rng.randrange(lo, hi) | 1
        if (
            candidate != d_mod
            and math.gcd(candidate, 6 * d_prev) == 1
        ):
            return candidate
    raise RuntimeError(f"failed to sample matched modulus for D={d_mod}")


def enumerate_residue_events(
    d_mod: int,
    d_prev: int,
    monomials: list[tuple[int, int, int]],
    c_bound: int,
) -> list[tuple[int, int, int, int, int]]:
    """Return (y,s,b,i,M) without assigning an S-unit term decomposition."""
    inv_prev = pow(d_prev, -1, d_mod)
    events = []
    for s in (1, -1):
        for b, i, monomial in monomials:
            residue = s * monomial * inv_prev % d_mod
            first = residue if residue else d_mod
            for y in range(first, c_bound + 1, d_mod):
                events.append((y, s, b, i, monomial))
    return events


def principal_hit_7153() -> dict[str, object]:
    d_mod = abs(error((19, 12)))
    d_prev = abs(error((8, 5)))
    inv_prev = pow(d_prev, -1, d_mod)
    # Exact order by direct modular iteration (bounded by D).
    powers = {}
    x = 1
    period = None
    for i in range(d_mod + 1):
        if x in powers:
            period = i - powers[x]
            break
        powers[x] = i
        x = 2 * x % d_mod
    assert period is not None
    hits = []
    for b in range(13):
        target = d_prev * pow(3, -b, d_mod) % d_mod
        if target in powers:
            i = powers[target]
            monomial = 3**b * (1 << i)
            in_window = (
                monomial * (1 << 10) >= d_mod
                and monomial <= (1 << 10) * d_mod
            )
            hits.append(
                {
                    "b": b,
                    "i": i,
                    "monomial": monomial,
                    "in_C1000_w10_window": in_window,
                    "residue_check": (
                        pow(3, b, d_mod)
                        * pow(2, i, d_mod)
                        * inv_prev
                    )
                    % d_mod,
                }
            )
    return {
        "D": d_mod,
        "D_previous": d_prev,
        "ord_2": period,
        "b_range": [0, 12],
        "y_equals_1_hits": hits,
        "all_hits_fail_window": bool(hits)
        and all(not bool(row["in_C1000_w10_window"]) for row in hits),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--C", type=int, required=True)
    parser.add_argument("--w", type=int, required=True)
    parser.add_argument("--max-rungs", type=int, required=True)
    parser.add_argument("--max-monomials-per-rung", type=int, required=True)
    parser.add_argument("--max-events", type=int, required=True)
    parser.add_argument("--random-seed", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if (args.C, args.w, args.max_rungs) != (1000, 10, 9):
        parser.error("registered domain is C=1000, w=10, nine rungs")

    rng = random.Random(args.random_seed)
    all_events: list[dict[str, object]] = []
    rung_summaries = []
    random_controls = []
    identity_failures = []
    equation_failures = []
    sign_failures = []
    recurrence: dict[tuple[int, int, int], set[int]] = defaultdict(set)

    # D=1 is the ninth calibration cell.  The eight nontrivial cells begin
    # at (5,3), each with the immediately preceding spine rung.
    calibration = {
        "rung": SPINE[0],
        "D": abs(error(SPINE[0])),
        "status": "calibration only: modulus 1 has no positive unit coset",
    }
    for rung_index in range(1, len(SPINE)):
        previous = SPINE[rung_index - 1]
        current = SPINE[rung_index]
        e_prev = error(previous)
        e_cur = error(current)
        d_prev = abs(e_prev)
        d_mod = abs(e_cur)
        a_step = current[0] - previous[0]
        k_step = current[1] - previous[1]
        eprime = (1 << a_step) - 3**k_step
        step_ok = e_cur == (1 << a_step) * e_prev + 3 ** previous[1] * eprime
        gcd_ok = math.gcd(d_mod, 6) == 1 and math.gcd(d_mod, d_prev) == 1
        if not (step_ok and gcd_ok):
            identity_failures.append(
                {
                    "rung": current,
                    "step_ok": step_ok,
                    "gcd_ok": gcd_ok,
                }
            )

        monomials = candidate_monomials(d_mod, args.w)
        if len(monomials) > args.max_monomials_per_rung:
            raise RuntimeError(
                f"monomial cap hit at {current}: {len(monomials)} > "
                f"{args.max_monomials_per_rung}"
            )
        residue_events = enumerate_residue_events(
            d_mod, d_prev, monomials, args.C
        )
        if len(all_events) + len(residue_events) > args.max_events:
            raise RuntimeError(
                f"event cap hit before {current}: "
                f"{len(all_events) + len(residue_events)} > {args.max_events}"
            )

        nondegenerate_count = 0
        degenerate_count = 0
        coefficient_counts: dict[tuple[int, int, int], int] = defaultdict(int)
        sign_count = {1: 0, -1: 0}
        inv_prev = pow(d_prev, -1, d_mod)
        for y, s, b, i, monomial in residue_events:
            numerator = s * monomial - y * d_prev
            divisible = numerator % d_mod == 0
            t = numerator // d_mod if divisible else 0
            eps_prev = sign(e_prev)
            eps_cur = sign(e_cur)
            terms = (
                y * eps_prev * (1 << previous[0]),
                -y * eps_prev * 3 ** previous[1],
                -s * monomial,
                t * eps_cur * (1 << current[0]),
                -t * eps_cur * 3 ** current[1],
            )
            equation_ok = divisible and sum(terms) == 0
            if not equation_ok:
                equation_failures.append(
                    {
                        "rung": current,
                        "y": y,
                        "s": s,
                        "b": b,
                        "i": i,
                        "t": t,
                        "terms": terms,
                    }
                )
            zero_masks = proper_zero_subsums(terms)
            degenerate = bool(zero_masks)
            if degenerate:
                degenerate_count += 1
            else:
                nondegenerate_count += 1
                recurrence[(y, s, t)].add(rung_index)
            coefficient_counts[(y, s, t)] += 1
            sign_count[s] += 1
            plus_residue = monomial * inv_prev % d_mod
            minus_residue = -monomial * inv_prev % d_mod
            sign_ok = (plus_residue + minus_residue) % d_mod == 0
            if not sign_ok:
                sign_failures.append(
                    {"rung": current, "b": b, "i": i}
                )
            all_events.append(
                {
                    "rung_index": rung_index,
                    "previous": previous,
                    "current": current,
                    "D_previous": d_prev,
                    "D": d_mod,
                    "y": y,
                    "s": s,
                    "b": b,
                    "i": i,
                    "monomial": monomial,
                    "t": t,
                    "terms": terms,
                    "zero_subsum_masks": zero_masks,
                    "degenerate": degenerate,
                    "equation_ok": equation_ok,
                    "sign_mirror_ok": sign_ok,
                }
            )

        random_d = same_bit_random_modulus(rng, d_mod, d_prev)
        random_monomials = candidate_monomials(random_d, args.w)
        random_events = enumerate_residue_events(
            random_d, d_prev, random_monomials, args.C
        )
        expected = Fraction(
            2 * len(random_monomials) * args.C, random_d
        )
        random_controls.append(
            {
                "rung": current,
                "actual_D": d_mod,
                "random_D": random_d,
                "bit_length": d_mod.bit_length(),
                "candidate_monomials": len(random_monomials),
                "event_count": len(random_events),
                "uniform_expected_count": {
                    "numerator": expected.numerator,
                    "denominator": expected.denominator,
                },
            }
        )
        rung_summaries.append(
            {
                "rung_index": rung_index,
                "previous": previous,
                "current": current,
                "D_previous": d_prev,
                "D": d_mod,
                "signed_error": e_cur,
                "step_eprime": eprime,
                "step_identity_ok": step_ok,
                "gcd_checks_ok": gcd_ok,
                "monomial_count": len(monomials),
                "event_count": len(residue_events),
                "nondegenerate_count": nondegenerate_count,
                "degenerate_count": degenerate_count,
                "sign_counts": sign_count,
                "distinct_coefficient_tuples": len(coefficient_counts),
            }
        )

    recurring = [
        {
            "y": key[0],
            "s": key[1],
            "t": key[2],
            "rung_indices": sorted(indices),
            "rung_count": len(indices),
        }
        for key, indices in recurrence.items()
        if len(indices) >= 2
    ]
    recurring.sort(key=lambda row: (-int(row["rung_count"]), row["y"]))
    systematic = [
        row for row in recurring if int(row["rung_count"]) == len(SPINE) - 1
    ]
    principal = principal_hit_7153()
    falsified = bool(
        identity_failures
        or equation_failures
        or sign_failures
        or systematic
    )
    result = {
        "probe": "E3 RUNG-FINITENESS finite sanity",
        "domain": {
            "C": args.C,
            "w": args.w,
            "spine": SPINE,
            "calibration": calibration,
            "nontrivial_rung_count": len(SPINE) - 1,
            "event_count": len(all_events),
            "random_seed": args.random_seed,
        },
        "rung_summaries": rung_summaries,
        "events": all_events,
        "random_conductor_controls": random_controls,
        "recurring_nondegenerate_coefficient_tuples": recurring,
        "systematic_all_rung_tuples": systematic,
        "principal_hit_7153": principal,
        "identity_failures": identity_failures,
        "equation_failures": equation_failures,
        "sign_failures": sign_failures,
        "outcome": "falsified-as-probed" if falsified else "survived-probe",
        "limitations": [
            "Finite survival does not prove the all-rung degeneracy enumeration.",
            "The random-modulus control has no S-unit five-term decomposition.",
            "The D=1 ninth cell is calibration, not a unit-coset event domain.",
        ],
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"nontrivial_rungs={len(SPINE)-1}")
    print(f"events={len(all_events)}")
    print(
        "per_rung="
        + ", ".join(
            f"{tuple(row['current'])}:{row['event_count']}"
            f"(nd={row['nondegenerate_count']},d={row['degenerate_count']})"
            for row in rung_summaries
        )
    )
    print(f"recurring_nondegenerate_tuples={len(recurring)}")
    print(f"systematic_all_rung_tuples={len(systematic)}")
    print(f"principal_hit={principal}")
    print(
        f"failures=identity:{len(identity_failures)},"
        f"equation:{len(equation_failures)},sign:{len(sign_failures)}"
    )
    print(f"outcome={result['outcome']}")
    return 1 if falsified else 0


if __name__ == "__main__":
    raise SystemExit(main())
