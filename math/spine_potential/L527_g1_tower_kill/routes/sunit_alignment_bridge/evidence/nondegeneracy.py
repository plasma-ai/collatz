#!/usr/bin/env python3
"""Exact evidence for the alignment form's degeneracy classification.

Proposed second leg of the sunit_alignment_bridge evidence tree.  It rebuilds
both tower words from their definitions and checks, with exact integer
arithmetic and no floating point:

* THEOREM ND's hypothesis (for every run r < R with even gap g_r,
  1 + v3(g_r) < d_r) at every recorded block of w* and w**, so the theorem's
  conclusion -- no nonempty vanishing subsum of the normalized alignment form,
  for EVERY fixed coefficient m >= 1 -- applies at every block, including the
  block-6 global form that the exhaustive sign-split MITM declines;
* CLASSIFICATION C (a vanishing subsum must contain the seed monomial, so the
  degenerate coefficients of a word are exactly
  {-sum(T)/3^{A_0} : T a nonempty subset of the run monomials with sum(T) < 0
  and 3^{A_0} | sum(T)}) against direct 2^n enumeration on every word of
  length <= 11 ending in a one, for every m <= 199;
* the classification run to exhaustion -- all m at once -- on w* blocks 1--3
  and w** blocks 1--4, finding no degenerate coefficient;
* the lifting-the-exponent step v3(2^g - 1) used in THEOREM ND's proof;
* FACT PI: U_{t+l}(m) = 3^l U_t(m) entrywise inside a one-run, with the
  concrete w* block-4 instance in which 217 distinct times of one anchor run
  meet a fixed demand v2 >= (2/5) H and all share one projective class;
* two controls that must fire: the raw (un-normalized) form's endpoint pair is
  found by the enumerator, and a planted zero-sum subset is detected by both
  the enumerator and the classification.

Every statement checked here is tier 0, author-recorded, route-local.  Nothing
here proves G1, L527, or any part of the Collatz conjecture: it discharges the
non-degeneracy clause of the route's G2 obligation for this family and refutes
the injectivity clause as literally stated.

Usage:
  python3 nondegeneracy.py [--output PATH]

The default report is output/nondegeneracy.json beside this script.  The output
is a convenience snapshot only; the executable checks are the evidence.
Expected runtime on the authoring machine is about 12 seconds (allow a minute
on a slower verifier).
"""

from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction
from pathlib import Path

L1_EXP = 5
BLOCKS_WSTAR = 9
BLOCKS_WSTARSTAR = 6
CROSS_VALIDATION_LENGTH = 11
CROSS_VALIDATION_COEFFICIENTS = 200
DEMAND_ETA = Fraction(2, 5)


def v2(n: int) -> int:
    """2-adic valuation of a nonzero integer."""
    if n == 0:
        raise ValueError("v2(0) is not used")
    n = abs(n)
    return (n & -n).bit_length() - 1


def v3(n: int) -> int:
    """3-adic valuation of a nonzero integer."""
    if n == 0:
        raise ValueError("v3(0) is not used")
    n = abs(n)
    exponent = 0
    while n % 3 == 0:
        n //= 3
        exponent += 1
    return exponent


def build_window(L: int, kappa: int) -> list[int]:
    """The filed kappa-window W(L,kappa): 0 1^{D_r} 0 ... 1^{D_1} 0."""
    assert kappa >= 8 and 3 * L > kappa
    u = 3 * L
    depths: list[int] = []
    while u > kappa:
        D = (u - 3) // 5
        assert D >= 1
        depths.append(D)
        u -= 2 * D + 2
    pattern = [0]
    for D in reversed(depths):
        pattern.extend([1] * D)
        pattern.append(0)
    return pattern


def build_wstar(blocks: int = BLOCKS_WSTAR) -> tuple[list[int], list[dict]]:
    """The filed cascade tower: block i = W(L_i,kappa_i) then 1^{L_i}."""
    word: list[int] = []
    records: list[dict] = []
    for i in range(1, blocks + 1):
        L = 2 ** (i + L1_EXP - 1)
        n = len(word)
        word.extend(build_window(L, 25 * (i + 1)))
        t = len(word)
        word.extend([1] * L)
        records.append({"block": i, "n": n, "t": t, "N": len(word), "L": L})
    return word, records


def build_wstarstar(blocks: int = BLOCKS_WSTARSTAR, A: int = 64) -> tuple[list[int], list[dict]]:
    """w** = 1^{A-1} 0 followed by 1^{L_i} 0 blocks, L_i = ceil(5 t_i/8)."""
    word = [1] * (A - 1) + [0]
    records: list[dict] = []
    t = A
    for i in range(1, blocks + 1):
        L = (5 * t + 7) // 8
        word.extend([1] * L)
        records.append({"block": i, "t": t, "N": len(word), "L": L})
        word.append(0)
        t = len(word)
    return word, records


def run_records(word: list[int]) -> list[tuple[int, int]]:
    """Maximal one-runs as (start,length)."""
    records: list[tuple[int, int]] = []
    j = 0
    while j < len(word):
        if word[j] == 0:
            j += 1
            continue
        k = j
        while k < len(word) and word[k] == 1:
            k += 1
        records.append((j, k - j))
        j = k
    return records


def afters(runs: list[tuple[int, int]]) -> list[int]:
    """A_0 = #ones, and A_r = #ones after run r; A_R = 0."""
    total = sum(length for _, length in runs)
    out = [total]
    seen = 0
    for _, length in runs:
        seen += length
        out.append(total - seen)
    return out


def normalized_form(word: list[int], coefficient: int) -> tuple[int, list[dict]]:
    """(seed value, run monomials) of the normalized alignment form.

    The word must end in a one, so the last minus monomial is -2^N and cancels
    the displayed target +2^N; both are dropped, which is the page's lossless
    normalization F_{t+L}(m) = 3^L F_t(m) read at monomial level.
    """
    assert word and word[-1] == 1
    runs = run_records(word)
    A = afters(runs)
    terms: list[dict] = []
    for r, (j, d) in enumerate(runs, start=1):
        terms.append({"value": (1 << j) * pow(3, A[r - 1]),
                      "label": f"P{r}:+2^{j}*3^{A[r - 1]}"})
    for r, (j, d) in enumerate(runs[:-1], start=1):
        terms.append({"value": -((1 << (j + d)) * pow(3, A[r])),
                      "label": f"M{r}:-2^{j + d}*3^{A[r]}"})
    return coefficient * pow(3, A[0]), terms


def raw_form(word: list[int], coefficient: int) -> list[dict]:
    """The un-normalized form: seed, every run monomial, and the target."""
    runs = run_records(word)
    A = afters(runs)
    terms = [{"value": coefficient * pow(3, A[0]), "label": "seed"}]
    for r, (j, d) in enumerate(runs, start=1):
        terms.append({"value": (1 << j) * pow(3, A[r - 1]),
                      "label": f"P{r}:+2^{j}*3^{A[r - 1]}"})
        terms.append({"value": -((1 << (j + d)) * pow(3, A[r])),
                      "label": f"M{r}:-2^{j + d}*3^{A[r]}"})
    terms.append({"value": 1 << len(word), "label": f"target:+2^{len(word)}"})
    return terms


def carry(word: list[int]) -> tuple[int, int]:
    """(C_N,O_N) from C <- 3C + 2^j at a one, unchanged at a zero."""
    C = 0
    O = 0
    for j, bit in enumerate(word):
        if bit:
            C = 3 * C + (1 << j)
            O += 1
    return C, O


def zero_subsets(values: list[int]) -> list[int]:
    """Every nonempty zero-sum subset, by direct exact enumeration."""
    hits: list[int] = []
    for mask in range(1, 1 << len(values)):
        total = 0
        rest = mask
        while rest:
            index = (rest & -rest).bit_length() - 1
            total += values[index]
            rest &= rest - 1
        if total == 0:
            hits.append(mask)
    return hits


def hypothesis(word: list[int]) -> tuple[bool, list[dict]]:
    """THEOREM ND's hypothesis, run by run, with the failing row if any."""
    runs = run_records(word)
    failures: list[dict] = []
    for r in range(1, len(runs)):
        j, d = runs[r - 1]
        gap = runs[r][0] - (j + d)
        if gap % 2 == 0 and 1 + v3(gap) >= d:
            failures.append({"run": r, "length": d, "gap": gap})
    return not failures, failures


def degenerate_coefficients(word: list[int]) -> list[dict]:
    """CLASSIFICATION C: every m >= 1 with a vanishing subsum, all m at once."""
    _, terms = normalized_form(word, 1)
    values = [term["value"] for term in terms]
    A0 = afters(run_records(word))[0]
    scale = pow(3, A0)
    out: list[dict] = []
    for mask in range(1, 1 << len(values)):
        total = 0
        rest = mask
        while rest:
            index = (rest & -rest).bit_length() - 1
            total += values[index]
            rest &= rest - 1
        if total < 0 and (-total) % scale == 0:
            out.append({"m": (-total) // scale,
                        "subset": [terms[i]["label"] for i in range(len(values))
                                   if mask >> i & 1]})
    return out


def height_bits(values: list[int]) -> int:
    """H(t) = max_i floor(log2 max(2,|u_i|)), the page's H_w(t)."""
    return max(max(2, abs(value)).bit_length() - 1 for value in values)


def check_lifting_the_exponent(bound: int = 200) -> dict:
    failures = [g for g in range(1, bound + 1)
                if v3(2 ** g - 1) != (0 if g % 2 else 1 + v3(g))]
    return {"bound": bound, "failures": failures}


def check_cross_validation() -> dict:
    """CLASSIFICATION C against direct enumeration, small words, small m."""
    disagreements: list[dict] = []
    words = 0
    for length in range(2, CROSS_VALIDATION_LENGTH + 1):
        for bits in itertools.product((0, 1), repeat=length):
            if not bits[-1]:
                continue
            words += 1
            word: list[int] = list(bits)
            classified = {row["m"] for row in degenerate_coefficients(word)}
            for m in range(1, CROSS_VALIDATION_COEFFICIENTS):
                seed, terms = normalized_form(word, m)
                found = bool(zero_subsets([seed] + [t["value"] for t in terms]))
                if found != (m in classified):
                    disagreements.append({"word": "".join(map(str, bits)), "m": m})
    return {"words": words, "coefficients_per_word": CROSS_VALIDATION_COEFFICIENTS - 1,
            "disagreements": disagreements}


def check_tower(word: list[int], records: list[dict], name: str,
                exhaust_blocks: int) -> dict:
    rows: list[dict] = []
    for record in records:
        prefix = word[:record["N"]]
        holds, failures = hypothesis(prefix)
        runs = run_records(prefix)
        gaps = sorted({runs[r][0] - (runs[r - 1][0] + runs[r - 1][1])
                       for r in range(1, len(runs))})
        row = {"block": record["block"], "N": record["N"], "runs": len(runs),
               "gap_set": gaps, "hypothesis_holds": holds,
               "hypothesis_failures": failures,
               "normalized_terms": 2 * len(runs)}
        if record["block"] <= exhaust_blocks:
            row["exhaustive_all_m_degenerate_coefficients"] = \
                len(degenerate_coefficients(prefix))
        rows.append(row)
    return {"word": name, "blocks": rows}


def check_projective_collapse(word: list[int], records: list[dict]) -> dict:
    """FACT PI, plus the concrete demand-satisfying instance at block 4."""
    entrywise: list[dict] = []
    for record in records[:4]:
        for shift in (1, 2, 7):
            a = record["t"] + 1
            b = a + shift
            if b > record["N"]:
                continue
            for m in (1, 5, 839678):
                seed_a, terms_a = normalized_form(word[:a], m)
                seed_b, terms_b = normalized_form(word[:b], m)
                scaled = (len(terms_a) == len(terms_b)
                          and seed_b == pow(3, shift) * seed_a
                          and all(y["value"] == pow(3, shift) * x["value"]
                                  for x, y in zip(terms_a, terms_b)))
                entrywise.append({"block": record["block"], "shift": shift,
                                  "m": m, "scaled": scaled})

    record = records[3]
    prefix = word[:record["N"]]
    C, O = carry(prefix)
    modulus = 1 << record["N"]
    realizer = (-C * pow(pow(3, O, modulus), -1, modulus)) % modulus
    walk: list[dict] = []
    for shift in range(record["L"]):
        t = record["t"] + 1 + shift
        Ct, Ot = carry(word[:t])
        value = realizer * pow(3, Ot) + Ct + (1 << t)
        seed, terms = normalized_form(word[:t], realizer)
        H = height_bits([seed] + [term["value"] for term in terms])
        walk.append({"t": t, "v2": v2(value), "height_bits": H,
                     "meets_demand": Fraction(v2(value), H) >= DEMAND_ETA})
    admissible = [row["t"] for row in walk if row["meets_demand"]]
    pair_scaled = None
    if len(admissible) >= 2:
        t1, t2 = admissible[0], admissible[1]
        seed1, terms1 = normalized_form(word[:t1], realizer)
        seed2, terms2 = normalized_form(word[:t2], realizer)
        pair_scaled = (seed2 == pow(3, t2 - t1) * seed1
                       and all(y["value"] == pow(3, t2 - t1) * x["value"]
                               for x, y in zip(terms1, terms2)))
    return {
        "entrywise_scaling": entrywise,
        "block": record["block"],
        "anchor_run_length": record["L"],
        "valuation_frozen": len({row["v2"] for row in walk}) == 1,
        "valuation": walk[0]["v2"],
        "height_bits_first_last": [walk[0]["height_bits"], walk[-1]["height_bits"]],
        "demand_eta": str(DEMAND_ETA),
        "admissible_times_in_one_run": len(admissible),
        "first_two_admissible": admissible[:2],
        "first_two_projectively_equal": pair_scaled,
        "tuple_lengths_over_blocks": None,
    }


def check_controls(word: list[int], records: list[dict]) -> dict:
    """Two controls that must fire, or the enumerator proves nothing."""
    prefix = word[:records[2]["N"]]
    raw = raw_form(prefix, 1)
    raw_hits = zero_subsets([term["value"] for term in raw])
    raw_labels = [sorted(raw[i]["label"] for i in range(len(raw)) if mask >> i & 1)
                  for mask in raw_hits]

    seed, terms = normalized_form(prefix, 1)
    planted = [seed] + [term["value"] for term in terms]
    planted = planted + [-planted[0]]
    planted_hits = zero_subsets(planted)
    return {
        "raw_form_endpoint_pair_found": len(raw_hits) == 1,
        "raw_form_zero_subsets": raw_labels,
        "planted_opposite_detected": len(planted_hits) >= 1,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path,
        default=Path(__file__).resolve().parent / "output" / "nondegeneracy.json",
        help="JSON report path (default: evidence/output/nondegeneracy.json)",
    )
    args = parser.parse_args()

    wstar, srecords = build_wstar()
    wstarstar, ssrecords = build_wstarstar()

    lte = check_lifting_the_exponent()
    cross = check_cross_validation()
    tower_star = check_tower(wstar, srecords, "w*", exhaust_blocks=3)
    tower_star2 = check_tower(wstarstar, ssrecords, "w**", exhaust_blocks=4)
    collapse = check_projective_collapse(wstar, srecords)
    collapse["tuple_lengths_over_blocks"] = [
        row["normalized_terms"] for row in tower_star["blocks"][:6]
    ]
    controls = check_controls(wstar, srecords)

    checks = {
        "lifting_the_exponent_v3_two_power_minus_one": not lte["failures"],
        "classification_matches_direct_enumeration": not cross["disagreements"],
        "wstar_gaps_all_odd_hypothesis_holds_every_block": all(
            row["gap_set"] == [1] and row["hypothesis_holds"]
            for row in tower_star["blocks"]),
        "wstarstar_gaps_all_odd_hypothesis_holds_every_block": all(
            row["gap_set"] == [1] and row["hypothesis_holds"]
            for row in tower_star2["blocks"]),
        "wstar_exhaustive_all_m_no_degeneracy": all(
            row.get("exhaustive_all_m_degenerate_coefficients", 0) == 0
            for row in tower_star["blocks"]),
        "wstarstar_exhaustive_all_m_no_degeneracy": all(
            row.get("exhaustive_all_m_degenerate_coefficients", 0) == 0
            for row in tower_star2["blocks"]),
        "projective_collapse_entrywise": all(
            row["scaled"] for row in collapse["entrywise_scaling"]),
        "projective_collapse_valuation_frozen": collapse["valuation_frozen"],
        "projective_collapse_two_admissible_times_share_a_class":
            collapse["admissible_times_in_one_run"] >= 2
            and collapse["first_two_projectively_equal"] is True,
        "tuple_length_strictly_grows_over_blocks":
            collapse["tuple_lengths_over_blocks"]
            == sorted(set(collapse["tuple_lengths_over_blocks"])),
        "control_raw_endpoint_pair_fires": controls["raw_form_endpoint_pair_found"],
        "control_planted_opposite_fires": controls["planted_opposite_detected"],
    }
    failures = [name for name, ok in checks.items() if not ok]

    report = {
        "driver": "sunit_alignment_bridge/evidence/nondegeneracy.py",
        "arithmetic": "exact Python integers and Fractions; no floating-point verdict",
        "scope": {
            "theorem_nd": "hypothesis checked per block; conclusion is all m >= 1",
            "exhaustive_all_m": "w* blocks 1-3 and w** blocks 1-4",
            "cross_validation": f"all words of length <= {CROSS_VALIDATION_LENGTH} "
                                f"ending in a one, m < {CROSS_VALIDATION_COEFFICIENTS}",
            "not_proved_here": "G1, L527, and every part of the Collatz conjecture",
        },
        "lifting_the_exponent": lte,
        "cross_validation": cross,
        "wstar": tower_star,
        "wstarstar": tower_star2,
        "projective_collapse": collapse,
        "controls": controls,
        "checks": checks,
        "failures": failures,
        "n_checks": len(checks),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=1, sort_keys=True) + "\n")

    status = "PASS" if not failures else "FAIL"
    print(f"{status} sunit_alignment_bridge/nondegeneracy CHECKS={len(checks)} "
          f"FAILURES={len(failures)}")
    print(f"THEOREM ND hypothesis holds at all {len(tower_star['blocks'])} w* "
          f"blocks and all {len(tower_star2['blocks'])} w** blocks (gap sets "
          f"{{1}}), so no normalized alignment form of either word has a "
          f"vanishing subsum for any m >= 1")
    print(f"classification vs direct enumeration: {cross['words']} words x "
          f"{cross['coefficients_per_word']} coefficients, "
          f"{len(cross['disagreements'])} disagreements; exhaustive all-m runs "
          f"found no degenerate coefficient")
    print(f"FACT PI: at w* block {collapse['block']} the valuation is frozen at "
          f"{collapse['valuation']} across the {collapse['anchor_run_length']}-step "
          f"anchor run while the height runs "
          f"{collapse['height_bits_first_last'][0]} -> "
          f"{collapse['height_bits_first_last'][1]}; "
          f"{collapse['admissible_times_in_one_run']} times meet v2 >= "
          f"{collapse['demand_eta']} H and times "
          f"{collapse['first_two_admissible']} share one projective class")
    print(f"report={args.output}")
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
