#!/usr/bin/env python3
"""Exact machine leg for the anchor-coordinate composition.

The driver independently re-derives the separator and logarithmic-band
prefixes used as live exemplars.  It checks the exact augmented-minimum shift
dictionary, the normalized (U+) display, the logarithmic-ledger boundary, and
the code-word (rather than code-set cardinality) complexity dictionary.

Arithmetic in every theorem-bearing check is integer/Fraction arithmetic.
The output destination is caller-selectable and defaults beside this file.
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
SEPARATOR_HORIZON = 8
BAND_BLOCKS = 180


def fail(name: str, detail: object) -> None:
    raise AssertionError(f"{name}: {detail}")


def frac_pair(x: Fraction) -> list[int]:
    return [x.numerator, x.denominator]


def cylinder_min(q: int, carry: int, exponent: int) -> int:
    """Least positive n with q*n+carry == 0 mod 2^exponent."""
    modulus = 1 << exponent
    residue = (-carry * pow(q, -1, modulus)) % modulus
    return residue or modulus


def initial_state() -> tuple[int, int, int, int, int, int]:
    # (q=3^D, M=2^N, carry, D, N, plain cylinder minimum)
    return (1, 1, 0, 0, 0, 1)


def extend(
    state: tuple[int, int, int, int, int, int],
    letter: tuple[int, int],
) -> tuple[int, int, int, int, int, int]:
    q, modulus, carry, depth_sum, clock, _ = state
    depth, gap = letter
    carry = (3**depth) * carry + modulus * (3**depth - 2**depth)
    q *= 3**depth
    clock += depth + gap
    modulus <<= depth + gap
    depth_sum += depth
    n_min = cylinder_min(q, carry, clock)
    return q, modulus, carry, depth_sum, clock, n_min


def check_dictionary(
    state: tuple[int, int, int, int, int, int],
    next_depth: int,
) -> dict[str, object]:
    """Check DICT at one prefix and return a compact exact row."""
    q, modulus, carry, depth_sum, clock, n_min = state
    if q != 3**depth_sum or modulus != 1 << clock:
        fail("clock", (q, modulus, depth_sum, clock))
    endpoint_num = q * n_min + carry
    if endpoint_num % modulus:
        fail("plain-cylinder", (q, carry, clock, n_min))
    endpoint = endpoint_num // modulus

    aug_exp = clock + next_depth
    aug_modulus = modulus << next_depth
    n_plus = cylinder_min(q, carry + modulus, aug_exp)
    if n_plus < n_min or (n_plus - n_min) % modulus:
        fail("same-plain-cylinder", (n_min, n_plus, modulus))
    shift = (n_plus - n_min) // modulus
    if not 0 <= shift < (1 << next_depth):
        fail("shift-range", (shift, next_depth))

    shift_formula = (
        -(endpoint + 1) * pow(q, -1, 1 << next_depth)
    ) % (1 << next_depth)
    if shift != shift_formula:
        fail("shift-formula", (shift, shift_formula, endpoint, q))
    if (n_plus == n_min) != (endpoint % (1 << next_depth) == (1 << next_depth) - 1):
        fail("coincidence-criterion", (n_min, n_plus, endpoint, next_depth))

    numerator = q * n_plus + carry + modulus
    if numerator % aug_modulus:
        fail("augmented-integrality", (n_plus, numerator, aug_modulus))
    big_g = numerator // aug_modulus
    if not 1 <= big_g <= q:
        fail("G-range", (big_g, q))

    gamma = Fraction(carry, q)
    epsilon = Fraction(modulus, q)
    phi = Fraction(n_min) + gamma
    z = Fraction(big_g * modulus, q)
    rhs = Fraction(n_plus) + gamma + epsilon
    shifted_rhs = phi + shift * modulus + epsilon
    if (1 << next_depth) * z != rhs or rhs != shifted_rhs:
        fail("U+-dictionary", ((1 << next_depth) * z, rhs, shifted_rhs))
    if not phi + epsilon <= (1 << next_depth) * z:
        fail("lower-comparison", (phi, epsilon, z))
    if not (1 << next_depth) * z <= phi + ((1 << next_depth) - 1) * modulus + epsilon:
        fail("upper-comparison", (phi, epsilon, z))

    # Three mutation teeth.  These deliberately encode the seams most likely
    # to be silently erased: +M, the sign of the shift congruence, and 2^d.
    no_plus_m = cylinder_min(q, carry, aug_exp)
    no_plus_m_rejected = (
        q * no_plus_m + carry + modulus
    ) % aug_modulus != 0
    wrong_sign_shift = ((endpoint + 1) * pow(q, -1, 1 << next_depth)) % (
        1 << next_depth
    )
    wrong_sign_rejected = wrong_sign_shift != shift
    wrong_scale_rejected = (1 << (next_depth - 1)) * z != rhs

    return {
        "D": depth_sum,
        "N": clock,
        "q": q,
        "M": modulus,
        "next_depth": next_depth,
        "n_min": n_min,
        "n_min_plus": n_plus,
        "shift_t": shift,
        "endpoint_of_plain_min": endpoint,
        "G": big_g,
        "Phi": frac_pair(phi),
        "Z": frac_pair(z),
        "coincides": n_plus == n_min,
        "mutations": {
            "omit_plus_M_rejected": no_plus_m_rejected,
            "wrong_shift_sign_rejected": wrong_sign_rejected,
            "halve_depth_scale_rejected": wrong_scale_rejected,
        },
    }


def separator_checks() -> dict[str, object]:
    checks = 0
    coincidence = 0
    nonzero_shift = 0
    mutation_counts = {
        "omit_plus_M_rejected": 0,
        "wrong_shift_sign_rejected": 0,
        "halve_depth_scale_rejected": 0,
    }
    sample_rows: list[dict[str, object]] = []
    h2_checks = 0

    # Re-derive every terminal code through the stated finite horizon.  Each
    # code is interpreted as Q_0=CA or Q_1=CB; terminal macros are followed by
    # C, as they are in every infinite separator member.
    for horizon in range(1, SEPARATOR_HORIZON + 1):
        for bits in product((0, 1), repeat=horizon):
            letters: list[tuple[int, int]] = []
            for bit in bits:
                letters.extend((C, A if bit == 0 else B))
            state = initial_state()
            for index, letter in enumerate(letters):
                state = extend(state, letter)
                next_letter = letters[index + 1] if index + 1 < len(letters) else C
                # H2_2 at this boundary: 3*d_next <= 2*g_current+10.
                if 3 * next_letter[0] > 2 * letter[1] + 10:
                    fail("separator-H2_2", (bits, index, letter, next_letter))
                h2_checks += 1
                row = check_dictionary(state, next_letter[0])
                checks += 1
                coincidence += int(row["coincides"])
                nonzero_shift += int(not row["coincides"])
                for key, rejected in row["mutations"].items():
                    mutation_counts[key] += int(rejected)
                if len(sample_rows) < 8 and (
                    row["coincides"] or row["shift_t"] in (1, (1 << next_letter[0]) - 1)
                ):
                    sample_rows.append(row)

    if checks != sum(2 * h * (1 << h) for h in range(1, SEPARATOR_HORIZON + 1)):
        fail("separator-count", checks)
    if coincidence == 0 or nonzero_shift == 0:
        fail("separator-shift-diversity", (coincidence, nonzero_shift))
    if mutation_counts["omit_plus_M_rejected"] == 0:
        fail("mutation-omit-plus-M", mutation_counts)
    if mutation_counts["wrong_shift_sign_rejected"] == 0:
        fail("mutation-shift-sign", mutation_counts)
    if mutation_counts["halve_depth_scale_rejected"] != checks:
        fail("mutation-depth-scale", mutation_counts)

    return {
        "family": "Q0=CA, Q1=CB",
        "horizon": SEPARATOR_HORIZON,
        "terminal_codes": sum(1 << h for h in range(1, SEPARATOR_HORIZON + 1)),
        "prefix_checks_with_repetition_across_terminal_codes": checks,
        "H2_2_checks": h2_checks,
        "coincidence_count": coincidence,
        "nonzero_shift_count": nonzero_shift,
        "mutation_rejections": mutation_counts,
        "exact_macro_drift_multipliers": {
            "CA": [729, 512],
            "CB": [2187, 1024],
        },
        "sample_rows": sample_rows,
    }


def below_log_band_target(extra_twos: int, j: int) -> bool:
    """rho_j < 2 log2(j+2), exactly, before block j."""
    depth_sum = j + extra_twos
    return 3**depth_sum < 2 ** (depth_sum + j) * (j + 2) ** 2


def band_checks() -> dict[str, object]:
    depths: list[int] = []
    extra_twos = 0
    for j in range(BAND_BLOCKS):
        depth = 2 if below_log_band_target(extra_twos, j) else 1
        depths.append(depth)
        extra_twos += depth - 1
    first_one = depths.index(1)
    if first_one != 74:
        fail("band-first-crossing", first_one)
    if not (9**73 < 8**73 * 75**2 and 9**74 > 8**74 * 76**2):
        fail("band-crossing-certificates", None)

    state = initial_state()
    checks = 0
    coincidence = 0
    mutation_rejections = 0
    samples: list[dict[str, object]] = []
    for j, depth in enumerate(depths[:-1]):
        state = extend(state, (depth, 1))
        row = check_dictionary(state, depths[j + 1])
        checks += 1
        coincidence += int(row["coincides"])
        mutation_rejections += sum(bool(x) for x in row["mutations"].values())
        if j in (0, 1, 72, 73, 74, 100, 178):
            samples.append(row)
    if mutation_rejections == 0:
        fail("band-mutations", mutation_rejections)

    parity = bytes(bit for depth in depths for bit in ([1] * depth + [0]))
    pcounts = {
        str(k): len({parity[i : i + k] for i in range(len(parity) - k + 1)})
        for k in (8, 16, 24, 32)
    }
    return {
        "family": "c=2 logarithmic greedy band, g=1",
        "blocks": BAND_BLOCKS,
        "first_depth_one": first_one,
        "dictionary_checks": checks,
        "coincidence_count": coincidence,
        "factor_complexity_finite_prefix": pcounts,
        "sample_rows": samples,
    }


def cyclic_factors(word: tuple[int, ...], length: int) -> set[tuple[int, ...]]:
    size = len(word)
    return {
        tuple(word[(start + offset) % size] for offset in range(length))
        for start in range(size)
    }


def code_complexity_dictionary() -> dict[str, object]:
    checks = 0
    mutant_rejections = 0
    for size in range(1, 9):
        for code in product((0, 1), repeat=size):
            block_word = tuple(
                token
                for bit in code
                for token in (2, bit)  # 2 denotes C; 0/1 denote A/B.
            )
            for m in range(1, min(4, size) + 1):
                pu_m = len(cyclic_factors(code, m))
                pu_next = len(cyclic_factors(code, m + 1))
                p_even = len(cyclic_factors(block_word, 2 * m))
                p_odd = len(cyclic_factors(block_word, 2 * m + 1))
                if p_even != 2 * pu_m:
                    fail("code-complexity-even", (code, m, p_even, pu_m))
                if p_odd != pu_m + pu_next:
                    fail("code-complexity-odd", (code, m, p_odd, pu_m, pu_next))
                checks += 2
                mutant_rejections += int(p_odd != 2 * pu_m)
    if mutant_rejections == 0:
        fail("complexity-mutation", mutant_rejections)

    def parity_word(code: list[int]) -> bytes:
        out: list[int] = []
        for bit in code:
            for depth, gap in (C, A if bit == 0 else B):
                out.extend([1] * depth)
                out.extend([0] * gap)
        return bytes(out)

    controls = {
        "periodic_zero": [0] * 512,
        "thue_morse": [index.bit_count() & 1 for index in range(512)],
        # Finite maximum-complexity calibration only: concatenation of all
        # eight-bit words, each read in lexicographic order.
        "finite_all_8_bit_words": [
            (value >> shift) & 1
            for value in range(256)
            for shift in range(7, -1, -1)
        ],
    }
    finite_rows: dict[str, object] = {}
    for label, code in controls.items():
        word = parity_word(code)
        finite_rows[label] = {
            "code_bits": len(code),
            "parity_bits": len(word),
            "p": {
                str(k): len({word[i : i + k] for i in range(len(word) - k + 1)})
                for k in (8, 16, 24, 32)
            },
        }

    return {
        "exact_cyclic_dictionary": {
            "p_W(2m)": "2 p_u(m)",
            "p_W(2m+1)": "p_u(m)+p_u(m+1)",
            "checks": checks,
            "wrong_odd_formula_rejections": mutant_rejections,
        },
        "individual_word_finite_calibrations": finite_rows,
        "scope": (
            "The exact formula concerns each code word u.  The finite rows "
            "are calibrations, not asymptotic claims and not counts of the code set."
        ),
    }


def ledger_intersection() -> dict[str, object]:
    # For rho_j = c log2(j+2)+O(1), 2^-rho is within fixed positive
    # constants of (j+2)^-c, hence the p-series boundary is exactly c=1.
    probes = [Fraction(1, 2), Fraction(1), Fraction(1001, 1000), Fraction(2)]
    classification = {
        f"{c.numerator}/{c.denominator}": "convergent" if c > 1 else "divergent"
        for c in probes
    }
    if classification["1/1"] != "divergent" or classification["1001/1000"] != "convergent":
        fail("p-series-boundary", classification)

    # Exact finite witnesses for both sides of the integral-test boundary.
    harmonic_blocks_checked = 0
    for power in range(1, 13):
        start = 1 << power
        block = sum((Fraction(1, n) for n in range(start, 2 * start)), Fraction())
        if block < Fraction(1, 2):
            fail("harmonic-dyadic-block", (power, block))
        harmonic_blocks_checked += 1
    square_term_checks = 0
    for n in range(2, 4097):
        # 1/n^2 <= 1/(n(n-1)) = 1/(n-1)-1/n, so every tail telescopes.
        if Fraction(1, n * n) > Fraction(1, n * (n - 1)):
            fail("square-series-telescope", n)
        square_term_checks += 1

    # Mutation tooth: replacing c>1 by c>=1 would accept the harmonic boundary.
    mutation_boundary_rejected = not (Fraction(1) > 1)
    if not mutation_boundary_rejected:
        fail("ledger-boundary-mutation", None)
    return {
        "two_sided_log_profile": "rho_j = c log2(j+2)+O(1)",
        "exact_ledger_range": "c>1",
        "generic_upper_bound_note": (
            "rho_j <= c log2(j+2)+K plus ledger convergence forces c>1, "
            "but c>1 and the upper bound alone do not imply convergence"
        ),
        "rational_boundary_probes": classification,
        "harmonic_dyadic_blocks_checked": harmonic_blocks_checked,
        "harmonic_block_certificate": "sum_{n=2^m}^{2^(m+1)-1} 1/n >= 1/2",
        "square_telescope_terms_checked": square_term_checks,
        "square_tail_certificate": "sum_{n>N} 1/n^2 <= 1/N",
        "mutation_c_ge_1_rejected": mutation_boundary_rejected,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("anchor_rate_composition.json"),
    )
    args = parser.parse_args()

    result = {
        "arithmetic": "exact Python int/Fraction; no third-party packages",
        "dictionary": {
            "identity": (
                "n_min_plus=n_min+t*2^N, "
                "t=-(x_min+1)*(3^D)^(-1) mod 2^d, 0<=t<2^d; "
                "2^d Z=Phi+t*2^N+2^(-rho)"
            ),
            "separator": separator_checks(),
            "band": band_checks(),
        },
        "hypothesis_intersection": ledger_intersection(),
        "separator_complexity": code_complexity_dictionary(),
        "overall": "PASS",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        "PASS anchor-rate composition: "
        f"separator checks={result['dictionary']['separator']['prefix_checks_with_repetition_across_terminal_codes']}, "
        f"band checks={result['dictionary']['band']['dictionary_checks']}, "
        f"complexity checks={result['separator_complexity']['exact_cyclic_dictionary']['checks']}; "
        f"output={args.output}"
    )


if __name__ == "__main__":
    main()
