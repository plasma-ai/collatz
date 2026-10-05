#!/usr/bin/env python3
"""Candidate-legal word-frame obstruction at the m=92 corner cell.

This is a *refutation probe*, not an enumerative cycle exclusion.  It constructs
an explicit 2^28-word family behind the shallow all-odd prefix of depth 20.
Every word satisfies the word-grade necessary filters named in plan 50.1:

* the corner counts and word-rung 92;
* the proved L575 strip, and also the sharper s1<=43, s2<=141 strip at
  computational-evidence provenance;
* every L575 gap inequality (by an exact power certificate);
* strict min-rotation;
* rational fixed point in (T+2^58, X*); and
* every L619 prefix-budget cap for 2<=k<=122.

The 28 independent one-place shifts attain all residues modulo p=17218217;
exactly 16 assignments attain the demanded residue S == 0 (mod p).
Consequently the filed word-grade predicates do not imply structural omission.
This says nothing by itself about *actual integer-orbit realizability*: full
Delta-divisibility is deliberately not asserted.

Standard library only.  All arithmetic used in decisions is integral.

Usage:
  python candidate_legal_word_probe.py [--output-dir DIR]
  python candidate_legal_word_probe.py --control witness [--output-dir DIR]

The planted controls deliberately corrupt one asserted input.  Each must make
the driver exit nonzero; mutation_audit.py checks that behavior.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import pathlib
import sys
from collections import Counter


K = 205632218873398596256
A = 325919355854421968365
L = A - K
XSTAR = 17233559145553948757361
T0 = 11235001691093021257301
D = XSTAR - T0
P = 17218217
P_MINUS_1_FACTORS = (2, 53, 40609)

# Family parameters.  The first nonunit letter is a_30=5, so its deviation
# level 30 has multiplicity four.  This also stays outside both currently filed
# L574 patterns (Theorem G has t<=26 and a simple first level; Corollary G2 has
# t<=28 and two simple lowest levels).
S1 = 30
FIRST_EXCESS = 4
SELECTED_M = tuple(range(20, 48))

CONTROLS = ("none", "conductor", "gap", "live", "strip", "witness")


def is_prime_u64(n: int) -> bool:
    """Deterministic Miller--Rabin for n < 2^64."""
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for q in small:
        if n % q == 0:
            return n == q
    d = n - 1
    s = 0
    while d % 2 == 0:
        s += 1
        d //= 2
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def sha256(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def nominal_levels() -> tuple[int, ...]:
    """The 91 nonfinal deviation-block positions."""
    levels = [S1]
    for m in range(1, 91):
        levels.append((84 * levels[-1]) // 53 + 70 - m)
    return tuple(levels)


def crossing_formula_mod(
    levels_with_multiplicity: tuple[int, ...], modulus: int
) -> int:
    """S modulo modulus in crossing-level coordinates."""
    p3 = pow(3, K, modulus)
    p2 = pow(2, K, modulus)
    answer = (p3 - p2) % modulus
    for ell, level in enumerate(levels_with_multiplicity, 1):
        g = (
            pow(2, level, modulus) * pow(3, K - level, modulus) - p2
        ) % modulus
        answer = (answer + pow(2, ell - 1, modulus) * g) % modulus
    return answer


def direct_word_carry_mod(letters: tuple[int, ...], modulus: int) -> int:
    """Defining carry sum for a small explicit positive-letter word."""
    total = 0
    prefix = 0
    kk = len(letters)
    for j, letter in enumerate(letters):
        total = (
            total
            + pow(3, kk - 1 - j, modulus) * pow(2, prefix, modulus)
        ) % modulus
        prefix += letter
    return total


def crossing_small_mod(letters: tuple[int, ...], modulus: int) -> int:
    """Small-word crossing formula, independent of the corner constants."""
    kk = len(letters)
    levels = tuple(
        i
        for i, letter in enumerate(letters[:-1], 1)
        for _ in range(letter - 1)
    )
    p3 = pow(3, kk, modulus)
    p2 = pow(2, kk, modulus)
    answer = (p3 - p2) % modulus
    for ell, level in enumerate(levels, 1):
        g = (
            pow(2, level, modulus) * pow(3, kk - level, modulus) - p2
        ) % modulus
        answer = (answer + pow(2, ell - 1, modulus) * g) % modulus
    return answer


def subset_values(weights: tuple[int, ...], modulus: int) -> list[int]:
    """Subset sums, indexed by the subset mask."""
    values = [0]
    for weight in weights:
        values += [(value + weight) % modulus for value in values]
    return values


def rotate_bits(bits: int, shift: int, width: int, mask: int) -> int:
    if shift == 0:
        return bits
    return ((bits << shift) & mask) | (bits >> (width - shift))


def shortcut_prefix(
    levels: tuple[int, ...], length: int
) -> tuple[int, ...]:
    """Shortcut parity prefix of the family word, without materializing K."""
    level_excess = {levels[0]: FIRST_EXCESS}
    level_excess.update({level: 1 for level in levels[1:]})
    bits: list[int] = []
    letter_index = 1
    while len(bits) < length:
        excess = level_excess.get(letter_index, 0)
        bits.append(1)
        bits.extend([0] * excess)
        letter_index += 1
    return tuple(bits[:length])


def prefix_pair(bits: tuple[int, ...]) -> tuple[int, int]:
    f = 0
    b = 0
    for time, odd in enumerate(bits):
        if odd:
            f += 1
            b *= 3
        else:
            b += 1 << time
    return f, b


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=pathlib.Path,
        default=pathlib.Path(__file__).with_name("candidate_word_output"),
    )
    parser.add_argument("--control", choices=CONTROLS, default="none")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    checks: list[dict[str, object]] = []

    def check(name: str, condition: bool, detail: object = "") -> None:
        row = {"name": name, "pass": bool(condition), "detail": str(detail)}
        checks.append(row)
        print(f"{'PASS' if condition else 'FAIL'}  {name}  {detail}")

    # ------------------------------------------------------------------
    # Algebra and conductor.
    # ------------------------------------------------------------------
    p_for_conductor = P + 2 if args.control == "conductor" else P
    check("p is prime", is_prime_u64(P), P)
    check(
        "p-1 factorization",
        8 * 53 * 40609 == P - 1
        and is_prime_u64(53)
        and is_prime_u64(40609),
        f"{P - 1}=2^3*53*40609",
    )
    check(
        "corner conductor divisibility",
        (
            pow(2, A, p_for_conductor) - pow(3, K, p_for_conductor)
        )
        % p_for_conductor
        == 0,
        f"tested modulus {p_for_conductor}",
    )
    delta_mod_p2 = (
        pow(2, A, P * P) - pow(3, K, P * P)
    ) % (P * P)
    check(
        "v_p(Delta)=1",
        (
            pow(2, A, P) - pow(3, K, P)
        )
        % P
        == 0
        and delta_mod_p2 != 0,
        f"Delta mod p^2={delta_mod_p2}",
    )
    z = 2 * pow(3, -1, P) % P
    check(
        "2/3 has order p-1",
        pow(z, P - 1, P) == 1
        and all(
            pow(z, (P - 1) // q, P) != 1
            for q in P_MINUS_1_FACTORS
        ),
        z,
    )
    check(
        "exact rational anchors",
        3**53 > 2**84
        and XSTAR > 2**73
        and T0 + 1 < 2**74
        and XSTAR + 1 < 2 * T0,
    )

    # The crossing formula is checked against the defining carry on a
    # structurally exhaustive small collection, including repeated levels.
    crossing_cases = 0
    crossing_bad = 0
    modulus = 1_000_000_007
    for kk in range(2, 10):
        for position in range(1, kk):
            for high in (2, 3, 5, 8):
                for final in (2, 7):
                    letters = [1] * kk
                    letters[position - 1] = high
                    letters[-1] = final
                    word = tuple(letters)
                    crossing_cases += 1
                    if (
                        direct_word_carry_mod(word, modulus)
                        != crossing_small_mod(word, modulus)
                    ):
                        crossing_bad += 1
    check(
        "crossing formula vs defining carry",
        crossing_bad == 0,
        f"{crossing_cases} repeated-level fixtures",
    )

    # ------------------------------------------------------------------
    # Structural and filter certificates for all 2^28 words.
    # ------------------------------------------------------------------
    levels = nominal_levels()
    selected = set(SELECTED_M)
    nonfinal_excess = FIRST_EXCESS + 90
    final_letter = L - nonfinal_excess + 1

    # Shifting any selected block one place right preserves separation.
    min_isolation = min(
        (
            levels[m]
            + (1 if m + 1 in selected else 0)
            - levels[m - 1]
            - (1 if m in selected else 0)
        )
        for m in range(1, 91)
    )
    check(
        "corner weight, boundary shape, and word-rung 92",
        len(levels) == 91
        and levels[0] > 1
        and final_letter >= 2
        and nonfinal_excess + (final_letter - 1) == L
        and min_isolation >= 2
        and K - levels[-1] >= 2,
        (
            f"a_1=1, a_K={final_letter}, 91 nonfinal blocks, "
            f"minimum separation={min_isolation}"
        ),
    )

    # Proven caps are 72/186.  The 43/141 pair is consumed only at the
    # computational-evidence provenance of the deep all-odd sweep.
    strip_s1_cap = 29 if args.control == "strip" else 43
    check(
        "proved L575 strip",
        levels[0] <= 72 and levels[1] <= 186,
        f"(s1,s2)=({levels[0]},{levels[1]})",
    )
    check(
        "deep-sweep strip (computational-evidence provenance only)",
        levels[0] <= strip_s1_cap and levels[1] <= 141,
        f"caps=({strip_s1_cap},141)",
    )
    check(
        "L574 filed patterns do not cover this family",
        levels[0] > 28 and FIRST_EXCESS > 1,
        "t=30 and the lowest deviation level has multiplicity four",
    )
    check(
        "shallow all-odd bar ancestry",
        levels[0] >= 20,
        "every word extends the all-odd shortcut prefix of depth 20",
    )
    depth20_population = (
        (XSTAR + 1) // 2**20 - (T0 + 1) // 2**20
    )
    check(
        "door-bar class population at depth 20",
        depth20_population > 5_000_000_000_000_000,
        depth20_population,
    )

    # Exact L575 gap certificate.  For a current level s and next level u,
    #
    #   53(u+m) < 84s+53*73,
    #
    # together with 2^84<3^53 and 2^73<X*, implies, after raising to
    # the 53rd power, 2^(u+m) < 3^s X*.  This is stronger than L575's
    # required inequality and never forms an astronomically large integer.
    gap_margins: list[int] = []
    for m in range(1, 91):
        current = levels[m - 1]
        next_max = levels[m] + (1 if m + 1 in selected else 0)
        if args.control == "gap" and m == 1:
            next_max = 200
        gap_margins.append(
            84 * current + 53 * 73 - 53 * (next_max + m)
        )
    gap_margins.append(
        84 * levels[-1] + 53 * 73 - 53 * (K + 91)
    )
    check(
        "every L575 gap inequality",
        min(gap_margins) > 0,
        f"least scaled power margin={min(gap_margins)}",
    )

    # Strict min-rotation: after nonfinal block m the accumulated excess is
    # d=FIRST_EXCESS+m-1.  The exact anchor 3^53>2^84 gives
    # log_2(3)-1>31/53.  Thus 53d<31s implies 2^(s+d)<3^s at the
    # worst proper odd landing; all intervening landings only improve.
    ballot_margins = tuple(
        31 * level - 53 * (FIRST_EXCESS + m - 1)
        for m, level in enumerate(levels, 1)
    )
    check(
        "strict min-rotation before closure",
        min(ballot_margins) > 0,
        f"least 31*s-53*d margin={min(ballot_margins)}",
    )

    # Rational fixed-point band.  In q=2/3 coordinates,
    #
    # x/T = 1 + (2^4-1)q^30
    #         + sum_{m=2}^{91} 2^(4+m-2)q^(s_m+eta_m)
    #         - 2^94 q^K.
    #
    # The first positive term clears 2^58 even after an upper bound of 1
    # on the final negative term.  Every later positive term is <2^-31
    # (the actual least margin below is 34), so a coarse rational upper
    # sandwich stays far below X*.
    lower_excess = 1 if args.control == "live" else FIRST_EXCESS
    first_num = (2**lower_excess - 1) * 2**S1
    first_den = 3**S1
    negative_power = 74 + nonfinal_excess - K // 3
    live_lower = (
        T0 * first_num > (2**58 + 1) * first_den
        and negative_power < 0
    )
    tail_margins = tuple(
        level // 3 - (FIRST_EXCESS + m - 2)
        for m, level in enumerate(levels[1:], 2)
    )
    tail_bound_power = min(tail_margins)
    # Each of the 90 tail terms is strictly below 2^-tail_bound_power.
    upper_den = first_den * 2**tail_bound_power
    upper_num = (
        first_den * 2**tail_bound_power
        + (2**FIRST_EXCESS - 1) * 2**S1 * 2**tail_bound_power
        + 90 * first_den
    )
    live_upper = (T0 + 1) * upper_num < XSTAR * upper_den
    check(
        "rational fixed points lie in (T+2^58,X*)",
        live_lower and live_upper,
        (
            f"negative exponent={negative_power}, "
            f"least tail margin={tail_bound_power}"
        ),
    )

    # L619 prefix budgets, checked directly on the common shortcut prefix.
    bits = shortcut_prefix(levels, 122)
    budget_rows = []
    budget_ok = True
    min_slack: int | None = None
    min_slack_k = -1
    for k in range(2, 123):
        f, b = prefix_pair(bits[:k])
        lhs = b * T0
        rhs = (D + 1) * 3**f
        slack = rhs - lhs
        budget_rows.append(
            {"k": k, "f": f, "b": b, "lhs": lhs, "rhs": rhs, "slack": slack}
        )
        budget_ok &= slack > 0
        if min_slack is None or slack < min_slack:
            min_slack = slack
            min_slack_k = k
    check(
        "all L619 prefix budgets for 2<=k<=122",
        budget_ok,
        f"least integer slack at k={min_slack_k}: {min_slack}",
    )

    # ------------------------------------------------------------------
    # Exact mod-p reach and a demanded-residue witness.
    # ------------------------------------------------------------------
    base_crossing_levels = (levels[0],) * FIRST_EXCESS + levels[1:]
    base_residue = crossing_formula_mod(base_crossing_levels, P)
    p3 = pow(3, K, P)
    p2 = pow(2, K, P)

    def g(level: int) -> int:
        return (
            pow(2, level, P) * pow(3, K - level, P) - p2
        ) % P

    weights = tuple(
        (
            pow(2, FIRST_EXCESS + m - 2, P)
            * (g(levels[m - 1] + 1) - g(levels[m - 1]))
        )
        % P
        for m in SELECTED_M
    )
    check(
        "28 seam-shift differences are nonzero",
        len(weights) == 28 and all(weight != 0 for weight in weights),
    )

    residue_mask = (1 << P) - 1
    reachable = 1
    growth = []
    for step, (m, weight) in enumerate(zip(SELECTED_M, weights), 1):
        reachable |= rotate_bits(reachable, weight, P, residue_mask)
        growth.append(
            {
                "step": step,
                "deviation_index": m,
                "weight_mod_p": weight,
                "reachable_residues": reachable.bit_count(),
            }
        )
    check(
        "candidate-legal family surjects onto Z/p",
        reachable == residue_mask,
        f"{reachable.bit_count()}/{P}",
    )

    left = subset_values(weights[:14], P)
    right = subset_values(weights[14:], P)
    right_counts = Counter(right)
    target = (-base_residue) % P
    zero_hits = sum(
        right_counts[(target - value) % P] for value in left
    )
    right_first: dict[int, int] = {}
    for mask, value in enumerate(right):
        right_first.setdefault(value, mask)
    witness_mask: int | None = None
    for left_mask, value in enumerate(left):
        needed = (target - value) % P
        if needed in right_first:
            witness_mask = left_mask | (right_first[needed] << 14)
            break
    check(
        "demanded residue occurs",
        zero_hits == 16 and witness_mask is not None,
        f"{zero_hits} hits among 2^28 words",
    )

    if witness_mask is None:
        witness_mask = 0
    reconstructed_mask = (
        witness_mask ^ 1 if args.control == "witness" else witness_mask
    )
    shifted_m = tuple(
        SELECTED_M[j]
        for j in range(28)
        if (reconstructed_mask >> j) & 1
    )
    shifted_levels = tuple(
        level + (1 if m in shifted_m else 0)
        for m, level in enumerate(levels, 1)
    )
    shifted_crossing_levels = (
        (shifted_levels[0],) * FIRST_EXCESS + shifted_levels[1:]
    )
    witness_residue = crossing_formula_mod(shifted_crossing_levels, P)
    linear_residue = (
        base_residue
        + sum(
            weights[j]
            for j in range(28)
            if (reconstructed_mask >> j) & 1
        )
    ) % P
    check(
        "published demanded-residue witness",
        witness_residue == 0 and linear_residue == 0,
        f"mask=0x{reconstructed_mask:x}, residue={witness_residue}",
    )

    # The obstruction is deliberately scoped.  p|S is only one conductor
    # digit; v_p(Delta)=1 means it supplies no full-integrality certificate.
    check(
        "scope guard: no full-Delta realizability claim",
        delta_mod_p2 != 0,
        "the artifact labels the witness word-grade, not an integer cycle",
    )

    # ------------------------------------------------------------------
    # Artifacts.
    # ------------------------------------------------------------------
    growth_path = args.output_dir / "residue_growth.csv"
    with growth_path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=tuple(growth[0]))
        writer.writeheader()
        writer.writerows(growth)

    budget_path = args.output_dir / "prefix_budgets.csv"
    with budget_path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=tuple(budget_rows[0]))
        writer.writeheader()
        writer.writerows(budget_rows)

    witness = {
        "standing": "computational evidence supporting a graded obstruction",
        "scope": (
            "word-grade necessary filters only; integer-orbit realizability "
            "and Delta|S are not asserted"
        ),
        "corner": {
            "K": K,
            "A": A,
            "L": L,
            "T0": T0,
            "Xstar": XSTAR,
        },
        "conductor": {
            "p": P,
            "Delta_mod_p2": delta_mod_p2,
            "v_p_Delta": 1,
        },
        "family": {
            "s1": levels[0],
            "s2": levels[1],
            "recurrence": "s1=30; s_(m+1)=floor(84*s_m/53)+70-m",
            "first_excess": FIRST_EXCESS,
            "nonfinal_blocks": 91,
            "nonfinal_excess": nonfinal_excess,
            "last_nonfinal_level": levels[-1],
            "final_letter": final_letter,
            "word_rung": 92,
            "all_odd_ancestor_depth": 20,
            "depth20_window_population": depth20_population,
            "assignments": 1 << 28,
            "distinct_residues": reachable.bit_count(),
            "zero_residue_assignments": zero_hits,
            "base_residue": base_residue,
            "selected_deviation_indices": list(SELECTED_M),
        },
        "zero_witness": {
            "mask_decimal": reconstructed_mask,
            "mask_hex": f"0x{reconstructed_mask:x}",
            "shifted_deviation_indices": list(shifted_m),
            "shifted_positions": [
                {"m": m, "position": shifted_levels[m - 1]}
                for m in shifted_m
            ],
            "S_mod_p": witness_residue,
        },
        "certificates": {
            "least_gap_margin": min(gap_margins),
            "least_ballot_margin": min(ballot_margins),
            "least_tail_margin": tail_bound_power,
            "least_budget_slack": min_slack,
            "least_budget_slack_k": min_slack_k,
        },
        "control": args.control,
    }
    witness_path = args.output_dir / "witness.json"
    witness_path.write_text(json.dumps(witness, indent=2) + "\n")

    passed = sum(bool(row["pass"]) for row in checks)
    result = {
        "outcome_label": "Computational evidence",
        "result": (
            "graded obstruction: the currently certified word-grade filters "
            "admit a shallow candidate-legal family surjecting onto Z/p"
        ),
        "scope": (
            "not a counterexample to structural omission for actual integer "
            "corner-window orbit candidates"
        ),
        "control": args.control,
        "checks_passed": passed,
        "checks_total": len(checks),
        "checks": checks,
    }
    result_path = args.output_dir / "result.json"
    result_path.write_text(json.dumps(result, indent=2) + "\n")

    manifest_path = args.output_dir / "SHA256SUMS"
    manifest_path.write_text(
        "\n".join(
            f"{sha256(path)}  {path.name}"
            for path in (
                result_path,
                witness_path,
                growth_path,
                budget_path,
            )
        )
        + "\n"
    )

    print()
    print(f"{passed}/{len(checks)} checks passed")
    print(
        f"family reach={reachable.bit_count()}/{P}; "
        f"zero hits={zero_hits}; witness=0x{reconstructed_mask:x}"
    )
    print(f"artifacts: {args.output_dir}")
    return 0 if passed == len(checks) else 1


if __name__ == "__main__":
    sys.exit(main())
