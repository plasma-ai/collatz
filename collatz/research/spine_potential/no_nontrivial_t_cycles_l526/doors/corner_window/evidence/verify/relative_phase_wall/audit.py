#!/usr/bin/env python3
"""Disjoint verifier legs for subject 2, the relative-phase wall.

The author engines use direct congruence/covolume arguments, site-first orbit
enumeration with a signed-state compression, and floating Fourier models beside
their symbolic proof.  These legs instead use:

* determinantal-divisor Smith invariants at composite moduli, including both
  containment and equal-covolume legs of the dual-lattice equality;
* definition-level exhaustive closure tests for the hit-set identity;
* a fourth exact logarithm decomposition and an exact entropy floor for W6;
* integer autocorrelation tables (no complex arithmetic) for Parseval; and
* a state-first feasibility census plus a residue-valued left-to-right
  automaton for the (7,5) exemplar at the quoted prime.

Normal execution is a refutation attempt: every leg passing means the attempted
refutations failed.  ``--control`` plants one named bad input.  A detected
mutation prints ``status=control-detected`` and exits zero; an undetected one
exits nonzero.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path


PIN = "fcd08fb40b8834aa267eda51b37269f495dc6fba"
A = 325919355854421968365
K = 205632218873398596256
PAGE_PRIME = 44835377399
CONTROLS = (
    "dual_generator_perturbed",
    "hitset_sign_reversed",
    "window_exponent_inflated",
    "parseval_normalization_dropped",
    "exemplar_wrong_factor",
)


def determinant(matrix: list[list[int]]) -> int:
    """Exact determinant by the Leibniz formula (dimensions here are <= 3)."""
    n = len(matrix)
    total = 0
    for permutation in itertools.permutations(range(n)):
        inversions = sum(
            permutation[i] > permutation[j]
            for i in range(n)
            for j in range(i + 1, n)
        )
        term = 1
        for row, column in enumerate(permutation):
            term *= matrix[row][column]
        total += (-1 if inversions % 2 else 1) * term
    return total


def smith_invariants(matrix: list[list[int]]) -> list[int]:
    """Smith invariants from gcds of minors, independently of row reduction."""
    n = len(matrix)
    determinantal_divisors = [1]
    for size in range(1, n + 1):
        divisor = 0
        for rows in itertools.combinations(range(n), size):
            for columns in itertools.combinations(range(n), size):
                minor = [[matrix[i][j] for j in columns] for i in rows]
                divisor = math.gcd(divisor, abs(determinant(minor)))
        determinantal_divisors.append(divisor)
    return [
        determinantal_divisors[i] // determinantal_divisors[i - 1]
        for i in range(1, n + 1)
    ]


def lattice_leg(control: str | None) -> dict:
    cases = (
        (9, (2, 4, 5)),
        (15, (2, 7, 11)),
        (25, (2, 3, 7)),
        (35, (6, 11, 13)),
        (49, (2, 3, 5)),
        (77, (2, 3, 5)),
    )
    rows = []
    passed = True
    for modulus, coefficients in cases:
        dimension = len(coefficients)
        pivot_inverse = pow(coefficients[0], -1, modulus)
        # Columns are Delta*e_0 and e_j-a_0^{-1}a_j e_0.  They lie in
        # ker(a dot - mod Delta), and their determinant is Delta.
        basis = [[0] * dimension for _ in range(dimension)]
        basis[0][0] = modulus
        for column in range(1, dimension):
            basis[0][column] = (-pivot_inverse * coefficients[column]) % modulus
            basis[column][column] = 1
        contained = all(
            sum(coefficients[row] * basis[row][column] for row in range(dimension))
            % modulus
            == 0
            for column in range(dimension)
        )
        det = abs(determinant(basis))
        smith = smith_invariants(basis)

        dual_numerator = list(coefficients)
        if control == "dual_generator_perturbed":
            dual_numerator[0] += 1
        dual_contained = all(
            sum(dual_numerator[row] * basis[row][column] for row in range(dimension))
            % modulus
            == 0
            for column in range(dimension)
        )
        dual_order = len(
            {
                tuple((multiple * value) % modulus for value in dual_numerator)
                for multiple in range(modulus)
            }
        )
        local = (
            all(math.gcd(value, modulus) == 1 for value in coefficients)
            and contained
            and det == modulus
            and smith == [1, 1, modulus]
            and dual_contained
            and dual_order == modulus
        )
        passed &= local
        rows.append(
            {
                "N": modulus,
                "a": list(coefficients),
                "basis_rows": basis,
                "determinant": det,
                "smith_invariants": smith,
                "kernel_containment": contained,
                "dual_numerator": dual_numerator,
                "dual_containment": dual_contained,
                "dual_quotient_order": dual_order,
                "pass": local,
            }
        )
    return {
        "name": "dual lattice: containment plus equal covolume",
        "pass": passed,
        "detail": {
            "logic": (
                "the unit pivot makes phi surjective, so ker(phi) has index N; "
                "the displayed contained basis has determinant N and hence is "
                "the whole kernel.  Z^d+Z*a/N pairs integrally with that basis "
                "and has quotient order N; containment and equal covolume give "
                "Lambda*=Z^d+Z*a/N"
            ),
            "composite_cases": rows,
        },
    }


def carry_set(a: int, k: int) -> list[int]:
    return [
        sum(3 ** (k - 1 - j) * 2**q for j, q in enumerate(positions))
        for positions in itertools.combinations(range(a), k)
    ]


def closure_weights(partition: list[tuple[int, int]]) -> list[int]:
    out = []
    for i in range(len(partition)):
        exponent2 = sum(partition[j][0] for j in range(i))
        exponent3 = sum(partition[j][1] for j in range(i + 1, len(partition)))
        out.append(2**exponent2 * 3**exponent3)
    return out


def hitset_leg(control: str | None) -> dict:
    total_a, total_k = 11, 4
    modulus = 2**total_a - 3**total_k
    partition = [(4, 1), (4, 2), (3, 1)]
    carries = [carry_set(a, k) for a, k in partition]
    weights = closure_weights(partition)
    pivot_inverse = pow(weights[-1], -1, modulus)
    coefficients = [(-pivot_inverse * weight) % modulus for weight in weights[:-1]]
    source = list(itertools.product(*carries[:-1]))

    true_hitset = {
        (sum(a_i * x_i for a_i, x_i in zip(coefficients, point, strict=True)) - c)
        % modulus
        for point in source
        for c in carries[-1]
    }
    if control == "hitset_sign_reversed":
        asserted_hitset = {
            (sum(a_i * x_i for a_i, x_i in zip(coefficients, point, strict=True)) + c)
            % modulus
            for point in source
            for c in carries[-1]
        }
    else:
        asserted_hitset = true_hitset

    # This scans the original closure congruence, not the pivot formula.
    brute_hitset = set()
    for phase in range(modulus):
        if any(
            (
                sum(weights[i] * point[i] for i in range(len(point)))
                + weights[-1] * (c + phase)
            )
            % modulus
            == 0
            for point in source
            for c in carries[-1]
        ):
            brute_hitset.add(phase)

    product_bound = math.prod(len(axis) for axis in carries)
    avoid = sorted(set(range(modulus)) - brute_hitset)
    # On integer point sets, distance zero is exactly intersection.  Off the
    # hit set every coordinate difference is integral, hence any finite
    # l-infinity distance is at least one.
    passed = (
        asserted_hitset == brute_hitset
        and 0 < len(brute_hitset) <= product_bound < modulus
        and bool(avoid)
    )
    return {
        "name": "hit phases equal phi(P)-C_m",
        "pass": passed,
        "detail": {
            "cell": [total_a, total_k],
            "partition": [list(pair) for pair in partition],
            "N": modulus,
            "weights": weights,
            "pivot_coefficients": coefficients,
            "source_size": len(source),
            "target_size": len(carries[-1]),
            "product_bound": product_bound,
            "hit_phases": len(brute_hitset),
            "avoiding_phases": len(avoid),
            "first_hit": min(brute_hitset),
            "first_avoid": avoid[0],
            "asserted_equals_direct_closure_scan": asserted_hitset == brute_hitset,
        },
    }


def atanh_interval(x: Fraction, terms: int = 100) -> tuple[Fraction, Fraction]:
    assert 0 < x < 1
    square = x * x
    power = x
    partial = Fraction(0)
    for index in range(terms):
        partial += power / (2 * index + 1)
        power *= square
    tail = power / ((2 * terms + 1) * (1 - square))
    return partial, partial + tail


def log_interval(x: Fraction) -> tuple[Fraction, Fraction]:
    """Exact rational enclosure for ln(x), using its own atanh argument."""
    if x == 1:
        return Fraction(0), Fraction(0)
    if x < 1:
        lo, hi = log_interval(1 / x)
        return -hi, -lo
    lo, hi = atanh_interval((x - 1) / (x + 1))
    return 2 * lo, 2 * hi


def corner_leg(control: str | None) -> dict:
    # Fourth decomposition, not used by any frozen engine:
    #   2=(5/3)(6/5), 3=(5/3)(5/4)(6/5)^2.
    a4 = atanh_interval(Fraction(1, 4))
    a9 = atanh_interval(Fraction(1, 9))
    a11 = atanh_interval(Fraction(1, 11))
    identities = (
        Fraction(5, 3) * Fraction(6, 5) == 2
        and Fraction(5, 3) * Fraction(5, 4) * Fraction(6, 5) ** 2 == 3
    )
    ln2 = (2 * a4[0] + 2 * a11[0], 2 * a4[1] + 2 * a11[1])
    ln3 = (
        2 * a4[0] + 2 * a9[0] + 4 * a11[0],
        2 * a4[1] + 2 * a9[1] + 4 * a11[1],
    )
    log_gap_lo = A * ln2[0] - K * ln3[1]
    epsilon = Fraction(1, 2**74) + Fraction(1, 2**100)
    strengthened = log_gap_lo > epsilon / (1 - epsilon)

    small_powers = 3**12 > 2**19 and 5**16 > 2**37
    scarcity_margin = 35 * K - 20 * A - 3552
    density_pivot = Fraction(1577, 2500)
    log_p = log_interval(density_pivot)
    log_q = log_interval(1 - density_pivot)
    entropy_hi = -(
        density_pivot * log_p[0] + (1 - density_pivot) * log_q[0]
    ) / ln2[0]
    density_bits = A * (1 - entropy_hi) - 74

    quotient_a, remainder_a = divmod(A, 92)
    quotient_k, remainder_k = divmod(K, 92)
    balanced_margin = 200 * (A - 74) - (
        200 * ((A + 1) // 2) + 117 * ((K + 1) // 2)
    )

    a1, k1 = (2 * A) // 3, (2 * K) // 3
    a2, k2 = A - a1, K - k1
    log3_minus_one_hi = Fraction(117, 200)
    window_exponent = a2 + log3_minus_one_hi * k2
    if control == "window_exponent_inflated":
        window_exponent += 10**20
    no_wrap_1 = a1 + log3_minus_one_hi * k1 < A - 74
    no_wrap_2 = a2 + log3_minus_one_hi * k2 < A - 74

    # binom(n,k) >= 2^(n H(k/n))/(n+1), with the entropy written as
    # k*ln(n/k)+(n-k)*ln(n/(n-k)).  Since n+1<2^68, subtracting 68 is safe.
    ratio_one = log_interval(Fraction(a1, k1))
    ratio_two = log_interval(Fraction(a1, a1 - k1))
    log2_binomial_lower = (
        k1 * ratio_one[0] + (a1 - k1) * ratio_two[0]
    ) / ln2[1] - 68
    hit_margin = log2_binomial_lower - window_exponent
    window_room = window_exponent < A - 100
    avoiding_certificate = strengthened and scarcity_margin > 0 and window_room

    passed = (
        identities
        and log_gap_lo > 0
        and strengthened
        and small_powers
        and scarcity_margin == 678740543480511498108
        and K * density_pivot.denominator > density_pivot.numerator * A
        and entropy_hi < 1
        and density_bits > 16 * 10**18
        and (quotient_a, remainder_a, quotient_k, remainder_k)
        == (3542601694069804003, 89, 2235132813841289089, 68)
        and 3**200 < 2**317
        and balanced_margin == 20562450781348378940624
        and 1 <= k1 <= a1 - 2
        and 1 <= k2 <= a2 - 2
        and no_wrap_1
        and no_wrap_2
        and a1 + 1 < 2**68
        and hit_margin > 56 * 10**18
        and window_room
        and avoiding_certificate
    )
    return {
        "name": "corner scarcity and W6 exact window arithmetic",
        "pass": passed,
        "detail": {
            "log_decomposition_identities": identities,
            "corner_log_gap_lower": str(log_gap_lo),
            "strengthened_Delta_certificate": strengthened,
            "small_power_certificates": small_powers,
            "scarcity_margin": scarcity_margin,
            "density_pivot": str(density_pivot),
            "density_bits_lower_float_for_display": float(density_bits),
            "canonical_quotients_remainders": [
                quotient_a,
                remainder_a,
                quotient_k,
                remainder_k,
            ],
            "balanced_scaled_margin": balanced_margin,
            "W6_split": [[a1, k1], [a2, k2]],
            "both_blocks_no_wrap": no_wrap_1 and no_wrap_2,
            "log2_binomial_lower_float_for_display": float(log2_binomial_lower),
            "window_exponent_upper_float_for_display": float(window_exponent),
            "hit_over_window_margin_bits_float_for_display": float(hit_margin),
            "window_below_A_minus_100": window_room,
            "nonwrapping_avoid_certificate": avoiding_certificate,
        },
    }


def difference_table(subset: tuple[int, ...], modulus: int) -> tuple[int, ...]:
    counts = [0] * modulus
    for left in subset:
        for right in subset:
            counts[(left - right) % modulus] += 1
    return tuple(counts)


def fourier_leg(control: str | None) -> dict:
    models = 0
    passed = True
    for modulus in (5, 7):
        for mask in range(1, (1 << modulus) - 1):
            subset = tuple(i for i in range(modulus) if mask & (1 << i))
            size = len(subset)
            autocorrelation = difference_table(subset, modulus)
            normalization = modulus - int(control == "parseval_normalization_dropped")
            parseval = normalization * autocorrelation[0]
            exact_parseval = parseval == modulus * size
            off_energy = modulus * size - size * size
            l1_lower_from_max = Fraction(off_energy, size)
            triangle_floor = Fraction(size, modulus) + l1_lower_from_max / modulus
            translations_preserve = all(
                difference_table(
                    tuple(sorted((value + shift) % modulus for value in subset)),
                    modulus,
                )
                == autocorrelation
                for shift in range(modulus)
            )
            passed &= (
                exact_parseval
                and off_energy >= 0
                and l1_lower_from_max == modulus - size
                and triangle_floor == 1
                and translations_preserve
            )
            models += 1
    return {
        "name": "Theorem 6 Parseval/max chain",
        "pass": passed,
        "detail": {
            "route": "exact difference-multiset autocorrelation; no complex floats",
            "models": models,
            "moduli": [5, 7],
            "identity": (
                "sum |f|^2=N|S|, off-zero energy=N|S|-|S|^2, "
                "and |f|^2<=|S||f| give sum_off |f|>=N-|S|"
            ),
            "triangle_floor": "|S|/N+(N-|S|)/N=1",
        },
    }


CF = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1]


def convergents() -> list[tuple[int, int]]:
    out = []
    p_minus_two, p_minus_one = 0, 1
    q_minus_two, q_minus_one = 1, 0
    for partial in CF:
        p = partial * p_minus_one + p_minus_two
        q = partial * q_minus_one + q_minus_two
        out.append((p, q))
        p_minus_two, p_minus_one = p_minus_one, p
        q_minus_two, q_minus_one = q_minus_one, q
    return out


def standard_word(level: int) -> tuple[int, ...]:
    older, current = (1,), (2,)
    if level == 0:
        return older
    if level == 1:
        return current
    for index in range(2, level + 1):
        older, current = current, current * CF[index] + older
    return current


def is_prime_64(number: int) -> bool:
    """Deterministic Miller-Rabin for unsigned 64-bit integers."""
    if number < 2:
        return False
    for prime in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if number % prime == 0:
            return number == prime
    d, s = number - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for base in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if base % number == 0:
            continue
        value = pow(base, d, number)
        if value in (1, number - 1):
            continue
        for _ in range(s - 1):
            value = value * value % number
            if value == number - 1:
                break
        else:
            return False
    return True


def exemplar_leg(control: str | None) -> dict:
    conv = convergents()
    p, q = conv[7]
    p_next, q_next = conv[8]
    p_r, q_r = conv[5]
    word = standard_word(7)
    conductor = abs(2**p_r - 3**q_r)
    modulus = 9378571 if control == "exemplar_wrong_factor" else PAGE_PRIME
    endpoint = (pow(2, p, modulus) - pow(3, q, modulus)) % modulus
    endpoint_inverse = pow(endpoint, -1, modulus)
    inverse_two = pow(2, -1, modulus)

    heights = [0]
    for letter in word:
        heights.append(heights[-1] + letter)
    base = sum(
        pow(3, q - 1 - site, modulus) * pow(2, heights[site], modulus)
        for site in range(q)
    ) % modulus

    # State-first route: enumerate all signed-state multisets, then ask whether
    # their site inventories admit three nonadjacent representatives.
    state_sites: dict[tuple[int, int], list[int]] = defaultdict(list)
    z_values = set()
    site_options: list[list[int]] = [[] for _ in range(q)]
    for site in range(1, q):
        z = q_r * heights[site] - p_r * site
        z_values.add(z)
        term = pow(3, q - 1 - site, modulus) * pow(2, heights[site], modulus)
        if word[site - 1] >= 2:
            state_sites[(z, -1)].append(site)
            site_options[site].append((-term * inverse_two) % modulus)
        if word[site] >= 2:
            state_sites[(z, 1)].append(site)
            site_options[site].append(term)

    def realizable(states: tuple[tuple[int, int], ...]) -> bool:
        for sites in itertools.product(*(state_sites[state] for state in states)):
            ordered = sorted(sites)
            if ordered[1] - ordered[0] >= 2 and ordered[2] - ordered[1] >= 2:
                return True
        return False

    signed_states = sorted(state_sites)
    realized_state_triples = sum(
        realizable(states)
        for states in itertools.combinations_with_replacement(signed_states, 3)
    )

    # Residue-valued automaton: scan sites left-to-right, retaining only the
    # selected count, adjacency bit, residue, and multiplicity.  This never
    # constructs the author's signed-z triple table.
    dynamic: dict[tuple[int, bool], Counter[int]] = {
        (0, False): Counter({0: 1})
    }
    for site in range(1, q):
        next_dynamic: dict[tuple[int, bool], Counter[int]] = {}
        for (chosen, previous_selected), counts in dynamic.items():
            skip = next_dynamic.setdefault((chosen, False), Counter())
            skip.update(counts)
            if not previous_selected and chosen < 3:
                take = next_dynamic.setdefault((chosen + 1, True), Counter())
                for delta in site_options[site]:
                    for residue, multiplicity in counts.items():
                        take[(residue + delta) % modulus] += multiplicity
        dynamic = next_dynamic
    perturbations: Counter[int] = Counter()
    perturbations.update(dynamic.get((3, False), Counter()))
    perturbations.update(dynamic.get((3, True), Counter()))
    pins = Counter(
        {
            ((base + perturbation) % modulus) * endpoint_inverse % modulus: multiplicity
            for perturbation, multiplicity in perturbations.items()
        }
    )
    window = q * q_next
    distinct_window_hits = sum(1 for value in pins if 1 <= value <= window)
    configuration_window_hits = sum(
        multiplicity for value, multiplicity in pins.items() if 1 <= value <= window
    )
    avoid_lower = PAGE_PRIME - 31939 * 203490
    passed = (
        (p, q, p_next, q_next, p_r, q_r) == (485, 306, 1054, 665, 65, 41)
        and len(word) == q
        and sum(word) == p
        and conductor == PAGE_PRIME * 9378571
        and is_prime_64(PAGE_PRIME)
        and modulus == PAGE_PRIME
        and math.gcd(endpoint, modulus) == 1
        and len(z_values) == 46
        and len(signed_states) == 57
        and realized_state_triples == 32444
        and sum(perturbations.values()) == 7295302
        and len(pins) == 31939
        and distinct_window_hits == 0
        and configuration_window_hits == 0
        and window == 203490
        and avoid_lower == 38336110289
        and Fraction(avoid_lower, PAGE_PRIME) > Fraction(855, 1000)
    )
    return {
        "name": "(7,5) exemplar figures at the tracked prime",
        "pass": passed,
        "detail": {
            "route": (
                "state-multiset-first site-feasibility census plus a separate "
                "residue-valued adjacency automaton"
            ),
            "level": [7, 5],
            "word_length_and_weight": [len(word), sum(word)],
            "conductor_factorization": [PAGE_PRIME, 9378571],
            "page_prime_is_prime": is_prime_64(PAGE_PRIME),
            "modulus_used": modulus,
            "state_interval_size": len(z_values),
            "allowed_signed_states": len(signed_states),
            "realized_signed_state_triples": realized_state_triples,
            "letter_valid_site_configurations": sum(perturbations.values()),
            "distinct_source_residues": len(pins),
            "window": window,
            "distinct_window_hits": distinct_window_hits,
            "configuration_window_hits": configuration_window_hits,
            "minimum_positive_residue": min((value for value in pins if value), default=None),
            "avoiding_phase_lower_bound": avoid_lower,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("output_dir", nargs="?", type=Path, default=Path("output"))
    parser.add_argument("--control", choices=CONTROLS)
    args = parser.parse_args()

    legs = [
        lattice_leg(args.control),
        hitset_leg(args.control),
        corner_leg(args.control),
        fourier_leg(args.control),
        exemplar_leg(args.control),
    ]
    failed = [leg["name"] for leg in legs if not leg["pass"]]
    targets = {
        "dual_generator_perturbed": "dual lattice: containment plus equal covolume",
        "hitset_sign_reversed": "hit phases equal phi(P)-C_m",
        "window_exponent_inflated": "corner scarcity and W6 exact window arithmetic",
        "parseval_normalization_dropped": "Theorem 6 Parseval/max chain",
        "exemplar_wrong_factor": "(7,5) exemplar figures at the tracked prime",
    }
    if args.control is None:
        status = "pass" if not failed else "fail"
        exit_code = 0 if not failed else 1
    else:
        target = targets[args.control]
        other_failures = [name for name in failed if name != target]
        detected = target in failed and not other_failures
        status = "control-detected" if detected else "control-missed"
        exit_code = 0 if detected else 1

    report = {
        "schema": 1,
        "frozen_pin": PIN,
        "control": args.control,
        "legs": legs,
        "failures": failed,
        "status": status,
    }
    args.output_dir.mkdir(parents=True, exist_ok=True)
    report_path = args.output_dir / "report.json"
    report_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    for leg in legs:
        print(f"leg={leg['name']} pass={str(leg['pass']).lower()}")
        print(json.dumps(leg["detail"], sort_keys=True))
    print(f"checks={len(legs)} failures={len(failed)}")
    print(f"report={report_path}")
    if args.control:
        print(f"control={args.control}")
    print(f"status={status}")
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
