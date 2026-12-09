#!/usr/bin/env python3
"""Exact finite checks for the FLOOR-consumption dossier.

This is evidence, not a proof of any asymptotic orbit statement.  It uses only
Python integers and Fraction.  The optional positional output directory
defaults beside this script, as required by the attack evidence contract.
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


def v2(n: int) -> int:
    """Return the 2-adic valuation of a positive integer n."""
    if n <= 0:
        raise AssertionError(f'v2 expects a positive integer, got {n}')
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def shortcut(x: int) -> int:
    """Return one shortcut Collatz step on integer x."""
    return (3 * x + 1) // 2 if x & 1 else x // 2


def build_word(blocks: int, reverse_after_crossing: bool = False) -> dict[str, Any]:
    """Build the Part-B word and check its exact power-comparison band."""
    if blocks <= 100:
        raise AssertionError(f'expected blocks > 100, got {blocks}')
    depths: list[int] = []
    # 2^rho = 3^D / 2^(D+E).
    D = E = 0
    pow3 = 1
    pow2 = 1
    band_checks = 0
    first_band_failure = None
    max_bit_length = 1
    sampled_rows = []

    for j in range(blocks):
        if j < 74:
            d = 2
        else:
            below = pow3 < pow2 * (j + 2) ** 2
            if reverse_after_crossing:
                d = 1 if below else 2
            else:
                d = 2 if below else 1
        depths.append(d)
        D += d
        E = j + 1
        pow3 *= 3**d
        pow2 *= 2 ** (d + 1)
        k = j + 1
        max_bit_length = max(max_bit_length, pow3.bit_length(), pow2.bit_length())

        if k >= 74:
            target_square = (k + 2) ** 2
            # tau_k - 1 < rho_k < tau_k + 1.
            lower = 2 * pow3 > pow2 * target_square
            upper = pow3 < 2 * pow2 * target_square
            band_checks += 1
            if not (lower and upper) and first_band_failure is None:
                first_band_failure = k
        if k in {1, 73, 74, 75, 100, 1000, blocks}:
            sampled_rows.append(
                {
                    'index': k,
                    'D': D,
                    'E': E,
                    'gain_blocks': sum(1 for q in depths if q == 2),
                    'loss_blocks': sum(1 for q in depths if q == 1),
                    'below_target': pow3 < pow2 * (k + 2) ** 2,
                }
            )

    score_drops = [
        5 * depths[j] + 2 - 3 * depths[j + 1] for j in range(len(depths) - 1)
    ]
    depth_one_margins = [7 - 3 * depths[j + 1] for j in range(len(depths) - 1)]
    q_values = [3 * depths[j + 1] - 2 for j in range(len(depths) - 1)]

    return {
        'blocks': blocks,
        'band_checks': band_checks,
        'first_band_failure': first_band_failure,
        'band_pass': first_band_failure is None,
        'score_drop_min': min(score_drops),
        'score_drop_pass': min(score_drops) >= 1,
        'depth_one_pd_margin_min': min(depth_one_margins),
        'q_values': sorted(set(q_values)),
        'h2_pass': (
            set(q_values) <= {1, 4}
            and min(score_drops) >= 1
            and min(depth_one_margins) >= 1
        ),
        'max_integer_bits': max_bit_length,
        'samples': sampled_rows,
    }


def check_certificates() -> dict[str, Any]:
    """Verify the six exact integer crossing and step-size certificates."""
    checks = {
        'pre_crossing_73': 9**73 < 8**73 * 75**2,
        'crossing_74': 9**74 > 8**74 * 76**2,
        'delta74_lt_alpha': 8 * 77**2 < 9 * 76**2,
        'beta_plus_delta74_lt_one': 2 * 77**2 < 3 * 76**2,
        'alpha_lt_one': 9 < 16,
        'beta_positive': 4 > 3,
    }
    return {'checks': checks, 'pass': all(checks.values())}


def anchor_hop_battery() -> dict[str, Any]:
    """Finite honest-orbit checks for A2/A3's exact algebraic skeleton."""
    seeds = [3, 7, 9, 27, 63, 703, 26623, 2**20 - 1, 2**31 - 3]
    hop_count = 0
    run_count = 0
    dropped_bank_mutation_failures = 0
    wrong_sign_mutation_failures = 0
    max_cap_ratio = Fraction(0)

    for seed in seeds:
        x0 = seed
        if not (x0 & 1):
            raise AssertionError(f'expected odd seed, got {x0}')
        x = x0
        D = E = 0
        bank = Fraction(1)
        sum_u = Fraction(0)

        for _ in range(48):
            d = v2(x + 1)
            m = (x + 1) // 2**d
            A = 3**d * m
            g = v2(A - 1)
            x_next = (A - 1) // 2**g
            d_next = v2(x_next + 1)
            m_next = (x_next + 1) // 2**d_next
            u = Fraction(2**g - 1, A)

            if m_next * 2 ** (d_next + g) != A + (2**g - 1):
                raise AssertionError(f'anchor hop identity failed at x={x}')
            if u < Fraction(1, 2 * x_next + 1):
                raise AssertionError(f'lower u bound failed at x={x}')
            if not (u < Fraction(1, x_next)):
                raise AssertionError(f'upper u bound failed at x={x}')
            if not (u <= Fraction(2**g, A) <= 2 * u):
                raise AssertionError(f'2^g/A sandwich failed at x={x}')

            # One odd run, including its anchor and excluding its even exit.
            y = x
            run_mass = Fraction(0)
            for _s in range(d):
                if not (y & 1):
                    raise AssertionError(f'expected odd state inside run at x={x}')
                run_mass += Fraction(1, y)
                y = shortcut(y)
            if y != A - 1 or y % 2 != 0:
                raise AssertionError(f'odd run exit mismatch at x={x}')
            if not (Fraction(1, x) <= run_mass < Fraction(3, x)):
                raise AssertionError(f'run_mass bound failed at x={x}')
            run_count += 1

            D += d
            E += g
            bank *= 1 + u
            sum_u += u

            factorized = Fraction((x0 + 1) * 3**D, 2 ** (D + E)) * bank
            if factorized != x_next + 1:
                raise AssertionError(f'factorized identity failed at seed={x0}')
            ledger_term = Fraction(2 ** (D + E), 3**D)
            if ledger_term != Fraction(x0 + 1, x_next + 1) * bank:
                raise AssertionError(f'ledger_term identity failed at seed={x0}')
            if bank < 1 + sum_u:
                raise AssertionError(f'bank >= 1 + sum_u failed at seed={x0}')

            cap_ratio = u * (x_next + 1)
            max_cap_ratio = max(max_cap_ratio, cap_ratio)

            # Required red controls: omit the bank, or flip its sign.
            if Fraction((x0 + 1) * 3**D, 2 ** (D + E)) != x_next + 1:
                dropped_bank_mutation_failures += 1
            wrong_bank = bank / (1 + u) * (1 - u)
            if Fraction((x0 + 1) * 3**D, 2 ** (D + E)) * wrong_bank != x_next + 1:
                wrong_sign_mutation_failures += 1

            hop_count += 1
            x = x_next

    return {
        'seeds': seeds,
        'hops': hop_count,
        'odd_runs': run_count,
        'max_u_times_arrival_plus_one': {
            'numerator': max_cap_ratio.numerator,
            'denominator': max_cap_ratio.denominator,
        },
        'dropped_bank_mutation_failures': dropped_bank_mutation_failures,
        'wrong_sign_mutation_failures': wrong_sign_mutation_failures,
        'pass': (
            hop_count > 0
            and dropped_bank_mutation_failures == hop_count
            and wrong_sign_mutation_failures == hop_count
        ),
    }


def odd_clock_battery() -> dict[str, Any]:
    """Check L325's finite renormalization identities independently."""
    seeds = [1, 3, 5, 7, 27, 97, 871]
    prefixes = 0
    factor_mutation_failures = 0

    for x0 in seeds:
        x = x0
        if not (x & 1):
            raise AssertionError(f'expected odd seed, got {x}')
        e = 0
        p_odd = Fraction(1)
        sum_inv_ratio = Fraction(0)

        for p in range(1, 65):
            v = v2(3 * x + 1)
            x_next = (3 * x + 1) // 2**v
            ratio_before = Fraction(3 ** (p - 1), 2**e)
            sum_inv_ratio += 1 / ratio_before
            p_odd *= 1 + Fraction(1, 3 * x)
            e += v
            ratio = Fraction(3**p, 2**e)
            y = Fraction(x_next, 1) / ratio

            if Fraction(x_next, 1) != x0 * ratio * p_odd:
                raise AssertionError(
                    f'odd-clock product identity failed at x0={x0}, p={p}'
                )
            if y != x0 + sum_inv_ratio / 3:
                raise AssertionError(
                    f'odd-clock telescope identity failed at x0={x0}, p={p}'
                )

            wrong_product = p_odd / (1 + Fraction(1, 3 * x))
            if Fraction(x_next, 1) != x0 * ratio * wrong_product:
                factor_mutation_failures += 1
            prefixes += 1
            x = x_next

    return {
        'seeds': seeds,
        'prefixes': prefixes,
        'factor_mutation_failures': factor_mutation_failures,
        'pass': factor_mutation_failures == prefixes and prefixes > 0,
    }


def coordinate_collision_model(terms: int = 256) -> dict[str, Any]:
    """A non-orbit algebraic model separating the two meanings of 'bank'."""
    # g=1, d=1, odd unbounded m_j=2^(j+1)+1.  Then
    # sum 1/(3m_j) < sum 1/(3*2^(j+1)) = 1/3.
    mass = Fraction(0)
    previous_m = 0
    for j in range(terms):
        m = 2 ** (j + 1) + 1
        if not (m & 1 and m > previous_m):
            raise AssertionError(f'expected strictly increasing odd m, got {m}')
        mass += Fraction(1, 3 * m)
        previous_m = m
    bounded_model = mass < Fraction(1, 3)

    # Red control: falsely identify "unbounded m" with "divergent factor
    # mass".  The displayed finite majorant convicts it.
    mutation_convicted = bounded_model and previous_m > 2**terms
    return {
        'terms': terms,
        'last_m_bits': previous_m.bit_length(),
        'partial_mass': {
            'numerator_bits': mass.numerator.bit_length(),
            'denominator_bits': mass.denominator.bit_length(),
            'strictly_below_one_third': bounded_model,
        },
        'infinite_majorant': {'numerator': 1, 'denominator': 3},
        'mutation_convicted': mutation_convicted,
        'pass': bounded_model and mutation_convicted,
        'scope': 'algebraic compatibility model, not a THEOREM-U orbit',
    }


def repair_greedy_depths(n: int) -> list[int]:
    """Return the first n+1 greedy depths for the Part-B repair control."""
    depths: list[int] = []
    dsum = 0
    for j in range(n + 1):
        depth = 2 if j < 74 else (2 if 3**dsum < 2 ** (dsum + j) * (j + 2) ** 2 else 1)
        depths.append(depth)
        dsum += depth
    return depths


def main() -> int:
    """Run all FLOOR-consumption batteries, controls, and write summary JSON."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        'output_dir',
        nargs='?',
        type=Path,
        default=Path(__file__).with_name('output'),
    )
    parser.add_argument('--blocks', type=int, default=10_000)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    certificates = check_certificates()
    word = build_word(args.blocks)
    reversed_word = build_word(args.blocks, reverse_after_crossing=True)
    mutation_convicted = (
        not reversed_word['band_pass']
        and reversed_word['first_band_failure'] is not None
    )
    anchors = anchor_hop_battery()
    odd_clock = odd_clock_battery()
    collision = coordinate_collision_model()
    repair_depths = repair_greedy_depths(80)

    def repair_seed(n: int) -> int:
        p = q = 1
        c = 0
        for j in range(n):
            c = 3 ** repair_depths[j] * c + q
            p *= 3 ** repair_depths[j]
            q <<= 1 + repair_depths[j + 1]
        return ((q - c) * pow(p, -1, 2 * q)) % (2 * q)

    r75, r76 = repair_seed(75), repair_seed(76)
    contracting_fixed = Fraction(3, 5)
    repair_controls = {
        'floor_stall_N75_N76': r75 == r76,
        'floor_stall_value': str(r75),
        'contracting_nonintegral_fixed_point': str(contracting_fixed),
        'contracting_control_fires': (
            8 * contracting_fixed == 3 * contracting_fixed + 3
            and contracting_fixed.denominator != 1
        ),
    }

    overall = all(
        [
            certificates['pass'],
            word['band_pass'],
            word['h2_pass'],
            mutation_convicted,
            anchors['pass'],
            odd_clock['pass'],
            collision['pass'],
            repair_controls['floor_stall_N75_N76'],
            repair_controls['contracting_control_fires'],
        ]
    )
    result = {
        'arithmetic_model': 'Python int and fractions.Fraction only',
        'scope': (
            'finite exact replay; does not prove FLOOR, divergence, '
            'infinite convergence, or orbit realization'
        ),
        'certificates': certificates,
        'part_b_word': word,
        'reverse_greedy_mutation': {
            'first_band_failure': reversed_word['first_band_failure'],
            'convicted': mutation_convicted,
        },
        'anchor_factorization': anchors,
        'odd_clock': odd_clock,
        'bank_coordinate_collision': collision,
        'repair_controls': repair_controls,
        'overall_pass': overall,
    }
    (args.output_dir / 'summary.json').write_text(
        json.dumps(result, indent=2, sort_keys=True) + '\n'
    )

    print(f'certificates: {"PASS" if certificates["pass"] else "FAIL"}')
    print(
        'Part-B exact replay: '
        f'{word["band_checks"]} band checks, '
        f'min score drop {word["score_drop_min"]}, '
        f'min depth-one pd margin {word["depth_one_pd_margin_min"]}, '
        f'Q={word["q_values"]}'
    )
    print(
        f'reverse-greedy mutation: CONVICTED at j={reversed_word["first_band_failure"]}'
        if mutation_convicted
        else 'reverse-greedy mutation: NOT CONVICTED'
    )
    print(
        f'anchor factorization: {anchors["hops"]} hops; '
        f'red controls {anchors["dropped_bank_mutation_failures"]}/'
        f'{anchors["wrong_sign_mutation_failures"]}'
    )
    print(
        f'odd-clock identities: {odd_clock["prefixes"]} prefixes; '
        f'red controls {odd_clock["factor_mutation_failures"]}'
    )
    print(
        'bank-coordinate separation: '
        f'{collision["terms"]} terms, unbounded m, mass < 1/3'
    )
    print(
        f'repair controls: floor stall r_75==r_76 '
        f'{repair_controls["floor_stall_N75_N76"]}; contracting fixed point '
        f'{repair_controls["contracting_nonintegral_fixed_point"]}'
    )
    print(f'wrote {args.output_dir / "summary.json"}')
    print('OVERALL PASS' if overall else 'OVERALL FAIL')
    return 0 if overall else 1


if __name__ == '__main__':
    sys.exit(main())
