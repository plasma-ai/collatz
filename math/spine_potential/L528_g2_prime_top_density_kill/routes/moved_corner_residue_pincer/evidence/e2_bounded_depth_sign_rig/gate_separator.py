#!/usr/bin/env python3
"""Exact gate countermodel and bounded-depth separator calibration.

The output directory is caller-selectable and defaults beside this driver.
No third-party dependencies are used.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from itertools import product
from pathlib import Path

A = (2, 1)
B = (3, 1)
C = (4, 2)
EXPECTED_PROJECTED_H18 = 5232865939422905485557157476364108269441619407
EXPECTED_PROJECTED_CODE_H18 = "001010010100111111"
EXPECTED_INDUCED_H18 = 240581296654689464261141698613899986860422322383
EXPECTED_INDUCED_CODE_H18 = "100010100001000110"


def fail(name: str, detail: str) -> None:
    raise AssertionError(f"{name}: {detail}")


def v2(x: int) -> int:
    if x == 0:
        return 10**9
    return (x & -x).bit_length() - 1


def rep3(c: int, n_exp: int, q: int) -> int:
    r = (c * pow(pow(2, n_exp, q), -1, q)) % q
    return r or q


def cylinder_min(q: int, c: int, n_exp: int) -> int:
    modulus = 1 << n_exp
    r = (-c * pow(q, -1, modulus)) % modulus
    return r or modulus


def many_log_witness(c: int, q: int, modulus: int) -> int | None:
    """Return a positive g with |c/q-g|<M/q, if one exists."""
    # Any witness lies strictly between (c-M)/q and (c+M)/q.
    lo = max(1, (c - modulus) // q - 2)
    hi = (c + modulus) // q + 2
    for g in range(lo, hi + 1):
        if g > 0 and abs(c - g * q) < modulus:
            return g
    return None


def anchor_extend(state: tuple[int, ...], letter: tuple[int, int]) -> tuple[int, ...]:
    """Extend (q,M,c,D,N,n,last_equal,max_equal) by one block."""
    q, modulus, c, depth_sum, step_sum, old_n, equal_run, max_equal = state
    d, g = letter
    c = (3**d) * c + modulus * (3**d - 2**d)
    q *= 3**d
    modulus <<= d + g
    depth_sum += d
    step_sum += d + g
    n = cylinder_min(q, c, step_sum)
    equal_run = equal_run + 1 if n == old_n else 0
    max_equal = max(max_equal, equal_run)
    return q, modulus, c, depth_sum, step_sum, n, equal_run, max_equal


def check_prefix(state: tuple[int, ...], next_depth: int) -> dict[str, object]:
    q, modulus, c, depth_sum, step_sum, n, equal_run, max_equal = state
    if modulus != 1 << step_sum or q != 3**depth_sum:
        fail("clock", f"D={depth_sum}, N={step_sum}")

    # A1 and the affine endpoint.
    r = rep3(c, step_sum, q)
    if r * modulus != q * n + c:
        fail("A1", f"D={depth_sum}, N={step_sum}")
    x_num = q * n + c
    if x_num % modulus:
        fail("endpoint-integrality", f"D={depth_sum}, N={step_sum}")
    x = x_num // modulus
    # The projected prefix cylinder fixes divisibility through N, not the
    # terminal next bit.  Its least member may therefore have an even virtual
    # endpoint; the next nested cylinder supplies endpoint oddness.
    if x <= 0:
        fail("endpoint-positivity", f"x={x}, D={depth_sum}, N={step_sum}")

    # CLOSURE, with P reconstructed from the exact anchor factorization.
    epsilon = Fraction(modulus, q)
    gamma = Fraction(c, q)
    bank = Fraction((x + 1) * modulus, q * (n + 1))
    if (n + 1) * bank != n + gamma + epsilon:
        fail("CLOSURE", f"D={depth_sum}, N={step_sum}")

    # Unified augmented display.
    augmented_exp = step_sum + next_depth
    n_plus = cylinder_min(q, c + modulus, augmented_exp)
    augmented_modulus = 1 << augmented_exp
    numerator = q * n_plus + c + modulus
    if numerator % augmented_modulus:
        fail("U+-integrality", f"D={depth_sum}, N={step_sum}")
    big_g = numerator // augmented_modulus
    if not 1 <= big_g <= q:
        fail("U+-range", f"G={big_g}, q={q}")
    if big_g * augmented_modulus != q * n_plus + c + modulus:
        fail("U+-display", f"D={depth_sum}, N={step_sum}")
    if n > n_plus:
        fail("ladder-squeeze", f"n={n}, n+={n_plus}")

    normalized = Fraction(big_g * modulus, q)
    if normalized * (1 << next_depth) != n_plus + gamma + epsilon:
        fail("U+-normalized", f"D={depth_sum}, N={step_sum}")

    excess_for_n = v2(q * n + c + modulus) - step_sum
    return {
        "n": n,
        "n_plus": n_plus,
        "G": big_g,
        "normalized": normalized,
        "excess_for_n": excess_for_n,
        "next_depth": next_depth,
        "candidate_hits_exact_half_cylinder": (
            n == n_plus and excess_for_n == next_depth
        ),
        "max_equal": max_equal,
    }


def gate_countermodel() -> dict[str, object]:
    # One block (d,g)=(2,1).
    state = anchor_extend((1, 1, 0, 0, 0, 0, 0, 0), A)
    q, modulus, c, depth_sum, step_sum, n, _, _ = state
    gamma = Fraction(c, q)
    epsilon = Fraction(modulus, q)
    r = rep3(c, step_sum, q)
    a1 = r * modulus == q * n + c
    top_boundary = q * n + c == q * modulus
    g = many_log_witness(c, q, modulus)
    many_log = g is not None
    if (q, modulus, c, n, r) != (9, 8, 5, 3, 4):
        fail("gate-pin", f"{q, modulus, c, n, r}")
    if not a1 or top_boundary or not many_log or g != 1:
        fail(
            "gate-verdict",
            f"A1={a1}, boundary={top_boundary}, many={many_log}, g={g}",
        )
    if not abs(gamma - g) < epsilon:
        fail("gate-strict", f"|{gamma}-{g}| !< {epsilon}")

    # Correct cylinder-tied lattice statement: under A1, with
    # g_top=M-n, the gap is an integral multiple of epsilon.
    g_top = modulus - n
    quotient = (Fraction(g_top) - gamma) / epsilon
    if quotient.denominator != 1 or quotient != q - r:
        fail("gate-lattice", f"quotient={quotient}, q-R={q-r}")

    return {
        "word": [[2, 1]],
        "q": q,
        "M": modulus,
        "c": c,
        "Gamma": [gamma.numerator, gamma.denominator],
        "epsilon": [epsilon.numerator, epsilon.denominator],
        "n_min": n,
        "R": r,
        "A1_storage_holds": a1,
        "top_boundary_holds": top_boundary,
        "many_log_witness": g,
        "many_log_distance": [
            abs(gamma - g).numerator,
            abs(gamma - g).denominator,
        ],
        "cylinder_tied_g_top": g_top,
        "tied_gap_over_epsilon": int(quotient),
        "verdict": "inherited same-event identification refuted",
    }


def gate_boundary_census() -> dict[str, object]:
    """Exhaust small words, including the exact equality boundary."""
    letters = list(product(range(1, 4), repeat=2))
    total = 0
    a1_count = 0
    equality_count = 0
    arbitrary_many_log_count = 0
    same_event_mismatches = 0
    minimum_tied_lattice_distance: int | None = None
    for length in range(1, 5):
        for word in product(letters, repeat=length):
            state = (1, 1, 0, 0, 0, 0, 0, 0)
            for letter in word:
                state = anchor_extend(state, letter)
            q, modulus, c, _, step_sum, n, _, _ = state
            r = rep3(c, step_sum, q)
            a1 = r * modulus == q * n + c
            equality = q * n + c == q * modulus
            witness = many_log_witness(c, q, modulus)
            arbitrary_many_log = witness is not None
            tied = modulus - n
            tied_ratio = abs(Fraction(tied) - Fraction(c, q)) / Fraction(
                modulus, q
            )
            if tied_ratio.denominator != 1:
                fail("gate-census-lattice", f"word={word}, ratio={tied_ratio}")
            if a1 and tied_ratio < 1:
                fail("gate-census-boundary", f"word={word}, ratio={tied_ratio}")
            minimum_tied_lattice_distance = (
                int(tied_ratio)
                if minimum_tied_lattice_distance is None
                else min(minimum_tied_lattice_distance, int(tied_ratio))
            )
            total += 1
            a1_count += int(a1)
            equality_count += int(equality)
            arbitrary_many_log_count += int(arbitrary_many_log)
            same_event_mismatches += int(equality != arbitrary_many_log)

    expected = sum(9**length for length in range(1, 5))
    if total != expected or a1_count != total:
        fail("gate-census-count", f"total={total}, A1={a1_count}")
    if equality_count != 0 or minimum_tied_lattice_distance != 1:
        fail(
            "gate-census-boundary-pin",
            f"equality={equality_count}, min tied={minimum_tied_lattice_distance}",
        )
    if same_event_mismatches == 0:
        fail("gate-census-falsifier", "no mismatch found")
    return {
        "alphabet": "all (d,g) with 1<=d,g<=3",
        "maximum_block_length": 4,
        "words": total,
        "A1_storage_holds": a1_count,
        "top_equalities": equality_count,
        "arbitrary_many_log_events": arbitrary_many_log_count,
        "same_event_mismatches": same_event_mismatches,
        "minimum_cylinder_tied_distance_in_epsilon_units": (
            minimum_tied_lattice_distance
        ),
    }


def less_fraction_pair(a: tuple[int, int] | None, b: Fraction) -> bool:
    return a is None or b.numerator * a[1] < a[0] * b.denominator


def true_block(x: int) -> tuple[int, int, int]:
    d = v2(x + 1)
    mantissa = (x + 1) >> d
    before_gap = 3**d * mantissa - 1
    g = v2(before_gap)
    return d, g, before_gap >> g


def separator_normal_form() -> dict[str, object]:
    """Exact induced macro map on C-anchors x=128u+79."""
    observed_zero = []
    observed_one = []
    for u in range(1024):
        x = 128 * u + 79
        first = true_block(x)
        second = true_block(first[2])
        third = true_block(second[2])
        signature = (first[:2], second[:2], third[:2])
        if signature == (C, A, C):
            observed_zero.append(u)
        if signature == (C, B, C):
            observed_one.append(u)
    if observed_zero != [299, 811] or observed_one != [945]:
        fail(
            "separator-normal-domain",
            f"Q0={observed_zero}, Q1={observed_one}",
        )

    for a in range(128):
        u0 = 512 * a + 299
        x0 = 128 * u0 + 79
        after0 = true_block(true_block(x0)[2])[2]
        v0 = (after0 - 79) // 128
        if after0 % 128 != 79 or v0 != 729 * a + 426:
            fail("separator-normal-Q0", f"a={a}, v={v0}")

        u1 = 1024 * a + 945
        x1 = 128 * u1 + 79
        after1 = true_block(true_block(x1)[2])[2]
        v1 = (after1 - 79) // 128
        if after1 % 128 != 79 or v1 != 2187 * a + 2019:
            fail("separator-normal-Q1", f"a={a}, v={v1}")
        if v0 % 27 != 21 or v1 % 27 != 21:
            fail("separator-normal-mod27", f"{v0 % 27}, {v1 % 27}")

    return {
        "C_anchor_coordinate": "x=128*u+79",
        "domain_mod_1024": {
            "Q0_CA": observed_zero,
            "Q1_CB": observed_one,
        },
        "induced_branches": {
            "Q0": "u=512*a+299 -> u'=729*a+426",
            "Q1": "u=1024*a+945 -> u'=2187*a+2019",
        },
        "forced_output_congruence": "u' == 21 (mod 27)",
        "post_first_step_refinement": {
            "Q0": "u=13824*b+4395 -> u'=19683*b+6258",
            "Q1": "u=27648*b+4017 -> u'=59049*b+8580",
        },
        "scope": (
            "Exact conjugacy of separator realization to survival under two "
            "affine branches. It sharpens the obstruction but does not prove "
            "that the positive-integer survivor set is empty."
        ),
    }


def induced_survivor_search(horizon: int) -> dict[str, object]:
    """Exhaust exact C-anchor survivor cylinders in the induced u-map."""
    # A code composition has u_h=(A*u_0+B)/2^N with A odd, hence one
    # starting residue modulo 2^N.
    states: list[tuple[str, int, int, int]] = [("", 1, 0, 0)]
    rows = []
    for h in range(1, horizon + 1):
        children = []
        minimum_u: int | None = None
        minimum_code = ""
        for code, coeff, constant, exponent in states:
            for bit, (a, b, e) in (
                ("0", (729, 141, 9)),
                ("1", (2187, 741, 10)),
            ):
                coeff2 = a * coeff
                constant2 = a * constant + (b << exponent)
                exponent2 = exponent + e
                modulus = 1 << exponent2
                u = (-constant2 * pow(coeff2, -1, modulus)) % modulus
                if minimum_u is None or u < minimum_u:
                    minimum_u = u
                    minimum_code = code + bit
                children.append((code + bit, coeff2, constant2, exponent2))
        assert minimum_u is not None

        # Walk the minimizing witness directly through the two induced maps.
        u = minimum_u
        for bit in minimum_code:
            if bit == "0":
                if u % 512 != 299:
                    fail("induced-witness-Q0-domain", f"h={h}, u={u}")
                u = (729 * u + 141) // 512
            else:
                if u % 1024 != 945:
                    fail("induced-witness-Q1-domain", f"h={h}, u={u}")
                u = (2187 * u + 741) // 1024

        rows.append(
            {
                "macro_horizon": h,
                "codes": len(children),
                "minimum_initial_u": str(minimum_u),
                "minimum_initial_seed_x": str(128 * minimum_u + 79),
                "minimum_seed_bits": (128 * minimum_u + 79).bit_length(),
                "minimum_code": minimum_code,
                "terminal_u_for_minimum_code": str(u),
            }
        )
        states = children
    if len(states) != 1 << horizon:
        fail("induced-enumeration", f"{len(states)} != 2^{horizon}")
    if horizon == 18:
        final = rows[-1]
        if (
            int(final["minimum_initial_seed_x"]) != EXPECTED_INDUCED_H18
            or final["minimum_code"] != EXPECTED_INDUCED_CODE_H18
        ):
            fail("induced-h18-pin", str(final))
    return {
        "horizon": horizon,
        "terminal_codes": len(states),
        "rows": rows,
        "scope": (
            "Exhaustive exact survivor cylinders for the induced C-anchor map. "
            "The final minimum excludes every positive separator realizer "
            "below it, but is not an asymptotic emptiness proof."
        ),
    }


def code_word(code: str) -> list[tuple[int, int]]:
    word = []
    for bit in code:
        word.extend((C, A if bit == "0" else B))
    return word


def check_true_bank(n: int, code: str, expected_state: tuple[int, ...]) -> None:
    """Walk the actual finite parity prefix and independently check CLOSURE."""
    x = n
    bank = Fraction(1)
    for d, g in code_word(code):
        for _ in range(d):
            if x % 2 != 1:
                fail("true-bank-odd", f"code={code}, x={x}")
            x = (3 * x + 1) // 2
        for _ in range(g):
            if x % 2 != 0:
                fail("true-bank-even", f"code={code}, x={x}")
            bank *= Fraction(x + 2, x + 1)
            x //= 2
    q, modulus, c, _, _, _, _, _ = expected_state
    if modulus * x != q * n + c:
        fail("true-bank-MASTER", f"code={code}")
    if (n + 1) * bank != n + Fraction(c + modulus, q):
        fail("true-bank-CLOSURE", f"code={code}")


def separator_search(horizon: int) -> dict[str, object]:
    root = (1, 1, 0, 0, 0, 0, 0, 0)
    states: list[tuple[str, tuple[int, ...]]] = [("", root)]
    rows = []
    total_nodes = 0
    total_letter_prefixes = 0
    mutation_rejections = 0
    true_bank_checks = 0

    for h in range(1, horizon + 1):
        children: list[tuple[str, tuple[int, ...]]] = []
        min_n: int | None = None
        min_n_code = ""
        min_normalized: tuple[int, int] | None = None
        min_normalized_code = ""
        exact_hits = 0
        max_equal = 0

        for code, state in states:
            for bit, second in (("0", A), ("1", B)):
                code2 = code + bit

                after_c = anchor_extend(state, C)
                c_check = check_prefix(after_c, second[0])
                total_letter_prefixes += 1

                final = anchor_extend(after_c, second)
                f_check = check_prefix(final, C[0])
                total_letter_prefixes += 1
                total_nodes += 1

                n = int(f_check["n"])
                normalized = f_check["normalized"]
                assert isinstance(normalized, Fraction)
                exact_hits += int(f_check["candidate_hits_exact_half_cylinder"])
                max_equal = max(max_equal, int(f_check["max_equal"]))

                if min_n is None or n < min_n:
                    min_n, min_n_code = n, code2
                if less_fraction_pair(min_normalized, normalized):
                    min_normalized = (normalized.numerator, normalized.denominator)
                    min_normalized_code = code2

                # Mutation control: omit +M in the augmented congruence, but
                # demand the correct +M display. It must be rejected somewhere.
                q, modulus, c, _, step_sum, _, _, _ = final
                bad_n_plus = cylinder_min(q, c, step_sum + C[0])
                bad_num = q * bad_n_plus + c + modulus
                if bad_num % (1 << (step_sum + C[0])) != 0:
                    mutation_rejections += 1

                if h <= 8:
                    check_true_bank(n, code2, final)
                    true_bank_checks += 1

                children.append((code2, final))

        assert min_n is not None and min_normalized is not None
        rows.append(
            {
                "macro_horizon": h,
                "codes": len(children),
                "minimum_terminal_n": str(min_n),
                "minimum_terminal_n_bits": min_n.bit_length(),
                "minimum_n_code": min_n_code,
                "minimum_G_times_2_minus_rho": [
                    min_normalized[0],
                    min_normalized[1],
                ],
                "minimum_normalized_code": min_normalized_code,
                "terminal_exact_half_cylinder_hits": exact_hits,
                "maximum_consecutive_unchanged_n_min_extensions": max_equal,
            }
        )
        states = children

    if len(states) != 1 << horizon:
        fail("enumeration-completeness", f"{len(states)} != 2^{horizon}")
    if mutation_rejections == 0:
        fail("mutation-control", "omitting +M was never rejected")
    if horizon == 18:
        final = rows[-1]
        if (
            int(final["minimum_terminal_n"]) != EXPECTED_PROJECTED_H18
            or final["minimum_n_code"] != EXPECTED_PROJECTED_CODE_H18
            or final["maximum_consecutive_unchanged_n_min_extensions"] != 4
            or final["terminal_exact_half_cylinder_hits"] != 8347
        ):
            fail("separator-h18-pin", str(final))

    return {
        "family": {"0": ["C", "A"], "1": ["C", "B"]},
        "letters": {"A": list(A), "B": list(B), "C": list(C)},
        "V": 4,
        "horizon": horizon,
        "terminal_codes": len(states),
        "code_tree_nodes_checked": total_nodes,
        "letter_prefixes_checked": total_letter_prefixes,
        "true_orbit_bank_closure_checks": true_bank_checks,
        "mutation_rejections": mutation_rejections,
        "rows": rows,
        "scope": (
            "Exhaustive finite binary code tree only. It excludes a separator "
            "realizer below the final minimum through this horizon, but proves "
            "no asymptotic lower bound and no infinite-word nonrealizability."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--horizon", type=int, default=18)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parent / "output",
    )
    args = parser.parse_args()
    if not 1 <= args.horizon <= 20:
        raise SystemExit("--horizon must lie in [1,20]")

    result = {
        "arithmetic": "exact Python integers and Fraction",
        "gate": gate_countermodel(),
        "gate_boundary_census": gate_boundary_census(),
        "separator_normal_form": separator_normal_form(),
        "induced_survivor_search": induced_survivor_search(args.horizon),
        "separator": separator_search(args.horizon),
    }
    args.output_dir.mkdir(parents=True, exist_ok=True)
    destination = args.output_dir / "results.json"
    destination.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        "PASS gate-refutation and separator calibration: "
        f"{result['separator']['terminal_codes']} terminal codes, "
        f"{result['separator']['letter_prefixes_checked']} letter prefixes; "
        f"output {destination}"
    )


if __name__ == "__main__":
    main()
