#!/usr/bin/env python3
"""Bounded exact audit of Fragment A's 4/5/6-term bookkeeping."""

from __future__ import annotations

import argparse
import itertools
import json
import time
from dataclasses import asdict, dataclass
from pathlib import Path


def canonical_zero_subsets(terms: tuple[int, ...]) -> tuple[int, ...]:
    """Canonical masks for proper vanishing subsums (complements deduped)."""
    full = (1 << len(terms)) - 1
    out = []
    for mask in range(1, full):
        comp = full ^ mask
        if mask > comp:
            continue
        if sum(t for i, t in enumerate(terms) if mask & (1 << i)) == 0:
            out.append(mask)
    return tuple(out)


@dataclass(frozen=True)
class FourWitness:
    A: int
    K: int
    sign: str
    D: int
    b: int
    j: int
    k: int
    m: int
    terms: tuple[int, ...]
    zero_masks: tuple[int, ...]


def four_term(max_exp: int, max_j: int) -> dict:
    events = degenerate = plus_pure = twin_degenerate = 0
    bad: list[dict] = []
    examples: list[dict] = []
    retained_for_six: list[FourWitness] = []

    for A in range(1, max_exp + 1):
        for K in range(1, max_exp + 1):
            two, three = 2**A, 3**K
            if two == three:
                continue
            plus = two > three
            D = abs(two - three)
            if D <= 1:
                continue
            for b in range(1, D):
                for j in range(max_j + 1):
                    y = b * 2**j
                    m = y % D
                    if m == 0:
                        continue
                    k = (y - m) // D
                    if k < 1:
                        continue
                    if plus:
                        terms = (y, -k * two, k * three, -m)
                    else:
                        terms = (y, -k * three, k * two, -m)
                    assert sum(terms) == 0
                    masks = canonical_zero_subsets(terms)
                    events += 1
                    if masks:
                        degenerate += 1
                        witness = FourWitness(
                            A,
                            K,
                            "plus" if plus else "twin",
                            D,
                            b,
                            j,
                            k,
                            m,
                            terms,
                            masks,
                        )
                        if len(examples) < 10:
                            examples.append(asdict(witness))
                        if plus and masks == (0b0011,):
                            plus_pure += 1
                        elif not plus:
                            twin_degenerate += 1
                            if len(bad) < 10:
                                bad.append(asdict(witness))
                        else:
                            if len(bad) < 10:
                                bad.append(asdict(witness))
                    if len(retained_for_six) < 200:
                        retained_for_six.append(
                            FourWitness(
                                A,
                                K,
                                "plus" if plus else "twin",
                                D,
                                b,
                                j,
                                k,
                                m,
                                terms,
                                masks,
                            )
                        )

    claim_holds = not bad and twin_degenerate == 0 and plus_pure == degenerate
    return {
        "bounds": {"A_K_max": max_exp, "j_max": max_j, "all_b_in_0_D": True},
        "events": events,
        "degenerate_events": degenerate,
        "plus_pure_plant_events": plus_pure,
        "twin_degenerate_events": twin_degenerate,
        "claim_holds_in_range": claim_holds,
        "examples": examples,
        "bad_witnesses": bad,
        "_retained": retained_for_six,
    }


def planted_witnesses(limit: int) -> dict[int, tuple[int, int, int, int]]:
    """value -> (orientation, v, a, b), exhaustive enough for value<=limit."""
    out: dict[int, tuple[int, int, int, int]] = {}
    # If 3^v |2^a-3^b| <= limit, v is bounded by log_3 limit unless the
    # difference vanishes (impossible); a,b beyond these caps have both
    # monomials > limit, but close pairs are included generously.
    for v in range(0, 9):
        for a in range(0, 20):
            for b in range(0, 14):
                diff = 2**a - 3**b
                value = 3**v * abs(diff)
                if 0 < value <= limit and value not in out:
                    out[value] = (1 if diff > 0 else -1, v, a, b)
    return out


def five_term(max_exp: int, max_m: int, max_c: int, max_i: int) -> dict:
    conductors = []
    for A in range(1, max_exp + 1):
        for K in range(1, max_exp + 1):
            raw = 2**A - 3**K
            if abs(raw) > 1:
                conductors.append((A, K, 1 if raw > 0 else -1, abs(raw)))

    plants = planted_witnesses(max_m)
    events = degenerate = unplanted_degenerate = 0
    witnesses = []
    unplanted = []
    retained = []
    expansion_failures = 0

    for A0, K0, d0, D0 in conductors:
        for A1, K1, d1, D1 in conductors:
            for m in range(1, min(D1 - 1, max_m) + 1):
                for c in range(max_c + 1):
                    for i in range(max_i + 1):
                        mon = 3**c * 2**i
                        for sigma in (-1, 1):
                            num = m * D0 - sigma * mon
                            if num <= 0 or num % D1:
                                continue
                            s = num // D1
                            terms = (
                                m * d0 * 2**A0,
                                -m * d0 * 3**K0,
                                -s * d1 * 2**A1,
                                s * d1 * 3**K1,
                                -sigma * mon,
                            )
                            events += 1
                            if sum(terms) != 0:
                                expansion_failures += 1
                                continue
                            masks = canonical_zero_subsets(terms)
                            row = {
                                "A0": A0,
                                "K0": K0,
                                "delta0": d0,
                                "D0": D0,
                                "A1": A1,
                                "K1": K1,
                                "delta1": d1,
                                "D1": D1,
                                "m": m,
                                "c": c,
                                "i": i,
                                "sigma": sigma,
                                "s": s,
                                "terms": terms,
                                "zero_masks": masks,
                                "m_planted_witness": plants.get(m),
                            }
                            if len(retained) < 200:
                                retained.append(row)
                            if masks:
                                degenerate += 1
                                if len(witnesses) < 12:
                                    witnesses.append(row)
                                if m not in plants:
                                    unplanted_degenerate += 1
                                    if len(unplanted) < 12:
                                        unplanted.append(row)

    return {
        "bounds": {
            "A0_K0_A1_K1_max": max_exp,
            "m_max": max_m,
            "c_max": max_c,
            "i_max": max_i,
            "both_sigma": True,
        },
        "events": events,
        "expansion_failures": expansion_failures,
        "degenerate_events": degenerate,
        "unplanted_target_degenerate_events": unplanted_degenerate,
        "crude_classification_holds_in_range": (
            expansion_failures == 0 and unplanted_degenerate == 0
        ),
        "degenerate_examples": witnesses,
        "killing_examples_if_any": unplanted,
        "_retained": retained,
        "_plants": plants,
    }


def expanded_harness(four_rows: list[FourWitness], plants: dict[int, tuple]) -> dict:
    """Five/six-term recombination on 4-term events with planted b,m."""
    five_checks = six_checks = 0
    five_zero_subsets = six_zero_subsets = 0
    examples = []
    for row in four_rows:
        if row.b not in plants or row.m not in plants:
            continue
        bsgn, bv, ba, bb = plants[row.b]
        msgn, mv, ma, mb = plants[row.m]
        # Split b*2^j in the signed two-prime representation: 4 -> 5 terms.
        b_terms = (
            bsgn * 3**bv * 2 ** (ba + row.j),
            -bsgn * 3 ** (bv + bb) * 2**row.j,
        )
        five = b_terms + row.terms[1:]
        assert sum(five) == 0 and sum(b_terms) == row.terms[0]
        five_checks += 1
        five_masks = canonical_zero_subsets(five)
        five_zero_subsets += len(five_masks)

        # Also split -m: 5 -> 6 terms.
        minus_m_terms = (
            -msgn * 3**mv * 2**ma,
            msgn * 3 ** (mv + mb),
        )
        six = b_terms + row.terms[1:3] + minus_m_terms
        # row.terms has four entries: y, conductor term 1, conductor term 2, -m.
        assert sum(six) == 0 and sum(minus_m_terms) == row.terms[3]
        six_checks += 1
        six_masks = canonical_zero_subsets(six)
        six_zero_subsets += len(six_masks)
        if len(examples) < 8:
            examples.append(
                {
                    "source": asdict(row),
                    "b_plant": plants[row.b],
                    "m_plant": plants[row.m],
                    "five_terms": five,
                    "five_zero_masks": five_masks,
                    "six_terms": six,
                    "six_zero_masks": six_masks,
                }
            )
    return {
        "five_term_recombination_checks": five_checks,
        "six_term_recombination_checks": six_checks,
        "five_zero_subsets_seen": five_zero_subsets,
        "six_zero_subsets_seen": six_zero_subsets,
        "examples": examples,
    }


def mutations() -> dict:
    # Removing b<D admits the twin split 9-9 + 4-4 = 0.
    terms = (9, -9, 4, -4)
    masks = canonical_zero_subsets(terms)
    unbounded_rep_detected = masks == (0b0011,)

    # Off-family canceling pair planted into an otherwise nondegenerate sum.
    synthetic = (35, -35, 2, 3, -5)
    synthetic_masks = canonical_zero_subsets(synthetic)
    off_family_detected = bool(synthetic_masks)
    assert sum(synthetic) == 0
    assert unbounded_rep_detected and off_family_detected
    return {
        "drop_representative_bound": {
            "parameters": {"A": 2, "K": 2, "b": 9, "j": 0, "k": 1, "m": 4},
            "terms": terms,
            "zero_masks": masks,
            "detected": unbounded_rep_detected,
        },
        "off_family_pair": {
            "terms": synthetic,
            "zero_masks": synthetic_masks,
            "detected": off_family_detected,
        },
    }


def scrub(result: dict) -> dict:
    return {k: v for k, v in result.items() if not k.startswith("_")}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--four-exp-max", type=int, default=8)
    parser.add_argument("--four-j-max", type=int, default=12)
    parser.add_argument("--five-exp-max", type=int, default=6)
    parser.add_argument("--m-max", type=int, default=12)
    parser.add_argument("--c-max", type=int, default=4)
    parser.add_argument("--i-max", type=int, default=8)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    started = time.monotonic()

    four = four_term(args.four_exp_max, args.four_j_max)
    five = five_term(
        args.five_exp_max, args.m_max, args.c_max, args.i_max
    )
    expanded = expanded_harness(four["_retained"], five["_plants"])
    muts = mutations()

    integrity = {
        "four_term_enumeration_nonempty": four["events"] > 0,
        "five_term_enumeration_nonempty": five["events"] > 0,
        "all_five_expansions_exact": five["expansion_failures"] == 0,
        "five_and_six_recombination_nonempty": (
            expanded["five_term_recombination_checks"] > 0
            and expanded["six_term_recombination_checks"] > 0
        ),
        "mutations_detected": all(v["detected"] for v in muts.values()),
    }
    harness_passed = all(integrity.values())
    payload = {
        "probe": "ess_fragment_a_bookkeeping",
        "arithmetic": "exact Python integers; exhaustive within explicit boxes",
        "four_term": scrub(four),
        "recursive_five_term": scrub(five),
        "expanded_five_six_harness": expanded,
        "mutations": muts,
        "integrity_assertions": integrity,
        "harness_passed": harness_passed,
        "advertised_crude_classification_survived": (
            four["claim_holds_in_range"]
            and five["crude_classification_holds_in_range"]
        ),
        "elapsed_seconds": time.monotonic() - started,
    }
    args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(json.dumps(payload, indent=2, sort_keys=True))
    # Exit 0 means the diagnostic itself completed and its controls fired,
    # whether or not the advertised classification survived.
    raise SystemExit(0 if harness_passed else 1)


if __name__ == "__main__":
    main()
