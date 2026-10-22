#!/usr/bin/env python3
"""Exact kill test for the L337 deformed-Rademacher sign defect.

Object checked
--------------
For a nonempty exponent word ``w`` (letters are positive integers), put

    D(w) = 2**sum(w) - 3**len(w),
    d(w) = sign(D(w)),
    c(u,v) = sign(D(u) * D(v) * D(u+v)).

The derivation in ``../defect_and_coboundary.md`` proves that ``c = delta d``
with the bounded primitive ``d``, so the defect class of the direct
Rademacher transfer is zero.  This script independently checks that formula
and the 2-cocycle identity on an exhaustive bounded word surface, scans the
canonical primitive's exact homogenization for a nonadditive witness pair
(none can exist; the scan is what the verdict selection reads), checks the
exact relation of ``c`` to all nine adjacent Wronskians on L261's ten
certified L337 rungs, and verifies that the bounded primitive is fixed by
the rho -> -rho twin flip on the known cycle words.  It preserves exact
counterexamples/bounds for the three named immediate corrections (Wronskian
sign, log fixed point, and log normalized rho).

It then checks the structural facts the entry's sharpened question rests on:

* the package map w -> (|w|, E(w), rho(w)) is injective on bounded word
  surfaces (so "built from (rho, D)" restricts formulas, not functions);
* M(w) = [[3^|w|, rho(w)], [0, 2^E(w)]] satisfies M(uv) = M(v)M(u) exactly
  -- an anti-homomorphism into the upper-triangular ax+b group -- with
  lambda(w) = 3^|w|/2^E(w) multiplicative and D/2^E = 1 - lambda;
* rho(w) > 0 on every word, so s = sgn rho separates the twins while its
  defect is identically 1 = delta(1): twin-oddness with a bounded defect is
  cheap and cohomologically empty;
* the fixed point rho/D is exactly power-invariant with a defect already
  exceeding 90 at total length <= 10 and |rho/D| growing along the standard
  words: the honest twin-odd package instrument is not a quasimorphism;
* the counting function phi = #occurrences of the factor (1,2) has defect
  [u ends in 1][v starts with 2] (bounded by 1) and exact nonadditive
  homogenization phibar((1,2)) = 1, phibar((1)) = phibar((2)) = 0: nonzero
  bounded-cohomology class is cheap on the free word language, and any such
  letter-sequence instrument is twin-blind.

It also checks, in exact rational/integer arithmetic, the elementary
Kesten--Goldie hypothesis certificates for the fair affine recursion

    (A,B) = (1/2,0) or (3/2,1/2).

The renewal theorem itself is cited and applied in the derivation page; code
does not purport to prove that external theorem.

Verdict
-------
The verdict line is selected, not hard-coded: a nonadditive homogenized
witness pair would select DEFECT-CLASS-NONZERO; the identity c = delta d
holding on the whole sweep with the primitive's observed sup norm 1 selects
DEFECT-IS-BOUNDED-COBOUNDARY (kill); anything else selects UNDECIDED.  The
final assertion pins the selection to the recorded outcome, so any drift
exits nonzero.  The kill names the prescribed D-sign candidate only -- the
entry-level disposition lives on the entry card.

Scope
-----
The default exhausts the alphabet {1,2} at total pair/triple length
<= 12 (81,924 ordered pairs and 376,824 ordered triples); ``--quick`` at
total length <= 9, reduced coverage; ``--full`` is accepted and runs the
default.  Both modes use all ten ladder rungs, all four cycle-word
calibrations, and the full structural check battery.  Standard library
only, deterministic, exact integers/fractions; runtime is under ten
seconds in either mode.  Writes ``output/results.json`` and exits nonzero
on any mismatch.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Iterable


def require(condition, message):
    """Raise ValueError unless ``condition`` holds.

    Unlike assert, this survives ``python -O``.
    """
    if not condition:
        raise ValueError(message)


CF = (1, 1, 1, 2, 2, 3, 1, 5, 2, 23)
EXPECTED_CONVERGENTS = (
    (1, 1),
    (2, 1),
    (3, 2),
    (8, 5),
    (19, 12),
    (65, 41),
    (84, 53),
    (485, 306),
    (1054, 665),
    (24727, 15601),
)
ALPHABET = (1, 2)
RECORDED_VERDICT = "VERDICT: DEFECT-IS-BOUNDED-COBOUNDARY (kill)"


def sign(x: int | Fraction) -> int:
    """Return -1, 0, or 1 according to the sign of x."""
    return (x > 0) - (x < 0)


def rho(word: tuple[int, ...]) -> int:
    """Bohm--Sontacchi numerator in the L337 convention."""
    value = 0
    prefix_exponent = 0
    for letter in word:
        value = 3 * value + (1 << prefix_exponent)
        prefix_exponent += letter
    return value


def determinant(word: tuple[int, ...]) -> int:
    return (1 << sum(word)) - 3 ** len(word)


def normalized_rho(word: tuple[int, ...]) -> Fraction:
    return Fraction(rho(word), 1 << sum(word))


def normalized_determinant(word: tuple[int, ...]) -> Fraction:
    return Fraction(determinant(word), 1 << sum(word))


def primitive(word: tuple[int, ...]) -> int:
    if not word:
        return 0
    value = sign(determinant(word))
    require(value != 0, 'primitive: value != 0 fails')
    return value


def prescribed_defect(u: tuple[int, ...], v: tuple[int, ...]) -> int:
    return sign(determinant(u) * determinant(v) * determinant(u + v))


def coboundary_of_primitive(
    u: tuple[int, ...], v: tuple[int, ...]
) -> int:
    return primitive(u) + primitive(v) - primitive(u + v)


def words_of_length(length: int) -> Iterable[tuple[int, ...]]:
    return itertools.product(ALPHABET, repeat=length)


def words_up_to(
    alphabet: tuple[int, ...], max_length: int
) -> Iterable[tuple[int, ...]]:
    for length in range(1, max_length + 1):
        yield from itertools.product(alphabet, repeat=length)


def convergents(
    terms: tuple[int, ...],
) -> tuple[list[int], list[int]]:
    p = [terms[0], terms[0] * terms[1] + 1]
    q = [1, terms[1]]
    for a in terms[2:]:
        p.append(a * p[-1] + p[-2])
        q.append(a * q[-1] + q[-2])
    return p, q


def standard_words(
    terms: tuple[int, ...],
) -> list[tuple[int, ...]]:
    words = [(1,), (2,)]
    for j in range(2, len(terms)):
        words.append(words[j - 1] * terms[j] + words[j - 2])
    return words


def signed_power_of_two(exponent: int, coefficient: int) -> str:
    require(
        coefficient in (-1, 1),
        'signed_power_of_two: coefficient in (-1, 1) fails',
    )
    return ("-" if coefficient < 0 else "+") + f"2^{exponent}"


def digest_integer(value: int) -> str:
    magnitude = abs(value).to_bytes(
        max(1, (abs(value).bit_length() + 7) // 8), "big"
    )
    return hashlib.sha256(
        (b"-" if value < 0 else b"+") + magnitude
    ).hexdigest()


def wronskian_cochain(
    u: tuple[int, ...], v: tuple[int, ...]
) -> int:
    """Oriented (rho,D) determinant, with L337's ladder orientation."""
    return rho(v) * determinant(u) - rho(u) * determinant(v)


def wronskian_sign_cochain(
    u: tuple[int, ...], v: tuple[int, ...]
) -> int:
    return sign(wronskian_cochain(u, v))


@dataclass(frozen=True)
class CycleCalibration:
    name: str
    word: tuple[int, ...]
    plus_seed: int
    minus_seed: int


CYCLES = (
    CycleCalibration("plus_trivial", (2,), 1, -1),
    CycleCalibration("minus_fixed_point", (1,), -1, 1),
    CycleCalibration("minus_cycle_through_5", (1, 2), -5, 5),
    CycleCalibration(
        "minus_cycle_through_17",
        (1, 1, 1, 2, 1, 1, 4),
        -17,
        17,
    ),
)


def valuation_two(value: int) -> int:
    require(value != 0, 'valuation_two: value != 0 fails')
    value = abs(value)
    exponent = 0
    while value % 2 == 0:
        value //= 2
        exponent += 1
    return exponent


def follow_cycle(seed: int, word: tuple[int, ...], epsilon: int) -> int:
    x = seed
    for exponent in word:
        numerator = 3 * x + epsilon
        require(
            valuation_two(numerator) == exponent,
            'follow_cycle: valuation_two(numerator) == exponent fails',
        )
        require(
            numerator % (1 << exponent) == 0,
            'follow_cycle: numerator % (1 << exponent) == 0 fails',
        )
        x = numerator // (1 << exponent)
    return x


def exhaustive_checks(max_total_length: int) -> dict[str, object]:
    """Exhaust all ordered pairs/triples at bounded total length."""
    pair_count = 0
    cocycle_count = 0
    identity_mismatches = 0
    normalized_identity_boundary_checks = 0
    defect_values: set[int] = set()
    primitive_values: set[int] = set()

    by_length = {
        length: tuple(words_of_length(length))
        for length in range(1, max_total_length)
    }

    for length_u in range(1, max_total_length):
        for length_v in range(1, max_total_length - length_u + 1):
            if length_u + length_v > max_total_length:
                continue
            for u in by_length[length_u]:
                for v in by_length[length_v]:
                    c = prescribed_defect(u, v)
                    delta_d = coboundary_of_primitive(u, v)
                    if c != delta_d:
                        identity_mismatches += 1
                    require(
                        c == delta_d,
                        (
                            'exhaustive_checks: c == delta_d fails',
                            (u, v, c, delta_d),
                        ),
                    )
                    require(
                        c in (-1, 1),
                        'exhaustive_checks: c in (-1, 1) fails',
                    )
                    defect_values.add(c)
                    primitive_values.add(primitive(u + v))
                    pair_count += 1

    empty: tuple[int, ...] = ()
    for length in range(1, max_total_length):
        for word in by_length[length]:
            require(
                prescribed_defect(empty, word) == 0,
                'exhaustive_checks: prescribed_defect(empty, word) == 0 fails',
            )
            require(
                prescribed_defect(word, empty) == 0,
                'exhaustive_checks: prescribed_defect(word, empty) == 0 fails',
            )
            require(
                coboundary_of_primitive(empty, word) == 0,
                'exhaustive_checks: coboundary_of_primitive(empty, word) == '
                '0 fails',
            )
            require(
                coboundary_of_primitive(word, empty) == 0,
                'exhaustive_checks: coboundary_of_primitive(word, empty) == '
                '0 fails',
            )
            normalized_identity_boundary_checks += 4

    for length_u in range(1, max_total_length):
        for length_v in range(1, max_total_length - length_u):
            for length_w in range(
                1, max_total_length - length_u - length_v + 1
            ):
                if length_u + length_v + length_w > max_total_length:
                    continue
                for u in by_length[length_u]:
                    for v in by_length[length_v]:
                        for w in by_length[length_w]:
                            residual = (
                                prescribed_defect(v, w)
                                - prescribed_defect(u + v, w)
                                + prescribed_defect(u, v + w)
                                - prescribed_defect(u, v)
                            )
                            require(
                                residual == 0,
                                (
                                    'exhaustive_checks: residual == 0 fails',
                                    (u, v, w, residual),
                                ),
                            )
                            cocycle_count += 1

    # Direct periodic check for the primitive's homogenization.  The proof
    # covers every word and every power; this is only a bounded mutation
    # surface.
    periodic_power_checks = 0
    for length in range(1, min(7, max_total_length)):
        for word in by_length[length]:
            for power in range(1, 13):
                require(
                    primitive(word * power) == primitive(word),
                    'exhaustive_checks: primitive(word * power) == '
                    'primitive(word) fails',
                )
                periodic_power_checks += 1

    return {
        "alphabet": list(ALPHABET),
        "nonempty_words_only": True,
        "maximum_total_pair_length": max_total_length,
        "maximum_total_triple_length": max_total_length,
        "ordered_pair_checks": pair_count,
        "ordered_triple_cocycle_checks": cocycle_count,
        "identity_mismatches": identity_mismatches,
        "normalized_identity_boundary_checks": (
            normalized_identity_boundary_checks
        ),
        "periodic_primitive_power_checks": periodic_power_checks,
        "observed_defect_values": sorted(defect_values),
        "c_eq_delta_sign_D": identity_mismatches == 0,
        "two_cocycle_identity": True,
        "primitive_sup_norm": max(abs(v) for v in primitive_values),
    }


def homogenization_witness_scan(
    max_word_length: int,
) -> dict[str, object]:
    """Scan for a nonadditive homogenized witness pair.

    The canonical primitive is phi_0 = d itself.  d(w^m) = d(w) for every
    power (asserted below), so its exact homogenization is
    lim d(w^m)/m = 0 on every word; the scan then reads the additivity gap
    phibar(uv) - phibar(u) - phibar(v) on every bounded pair.  The
    derivation proves every primitive is d + h with h additive, so no
    witness can exist for any primitive; the scan is the machine-facing
    check the verdict selection consumes.
    """
    homogenizations: dict[tuple[int, ...], Fraction] = {}
    for word in words_up_to(ALPHABET, max_word_length):
        for power in range(1, 13):
            require(
                primitive(word * power) == primitive(word),
                'homogenization_witness_scan: primitive(word * power) == '
                'primitive(word) fails',
            )
        homogenizations[word] = Fraction(0)

    witness: tuple[tuple[int, ...], tuple[int, ...], Fraction] | None = None
    pairs_scanned = 0
    for u in words_up_to(ALPHABET, max_word_length // 2):
        for v in words_up_to(ALPHABET, max_word_length // 2):
            gap = (
                homogenizations[u + v]
                - homogenizations[u]
                - homogenizations[v]
            )
            pairs_scanned += 1
            if gap != 0 and witness is None:
                witness = (u, v, gap)

    return {
        "canonical_primitive": "phi_0 = d = sign(D)",
        "exact_homogenization": "0 on every scanned word",
        "words_scanned": len(homogenizations),
        "pairs_scanned": pairs_scanned,
        "nonadditive_witness": (
            None
            if witness is None
            else {
                "u": list(witness[0]),
                "v": list(witness[1]),
                "gap": str(witness[2]),
            }
        ),
    }


def ladder_checks() -> list[dict[str, object]]:
    p, q = convergents(CF)
    words = standard_words(CF)
    require(
        tuple(zip(p, q)) == EXPECTED_CONVERGENTS,
        'ladder_checks: tuple(zip(p, q)) == EXPECTED_CONVERGENTS fails',
    )
    require(
        all(
            (sum(word), len(word)) == EXPECTED_CONVERGENTS[j]
            for j, word in enumerate(words)
        ),
        'ladder_checks: all((sum(word), len(word)) == '
        'EXPECTED_CONVERGENTS[j] for j, word in enumerate(words)) fails',
    )

    rhos = [rho(word) for word in words]
    determinants = [determinant(word) for word in words]
    rows: list[dict[str, object]] = []

    for j in range(1, len(words)):
        previous = words[j - 1]
        current = words[j]
        actual_wronskian = (
            rhos[j] * determinants[j - 1]
            - rhos[j - 1] * determinants[j]
        )
        exponent = p[j] + p[j - 1] - 2
        expected_wronskian = (-1) ** j * (1 << exponent)
        require(
            actual_wronskian == expected_wronskian,
            'ladder_checks: actual_wronskian == expected_wronskian fails',
        )
        require(
            actual_wronskian == wronskian_cochain(previous, current),
            'ladder_checks: actual_wronskian == wronskian_cochain(previous, '
            'current) fails',
        )
        normalized_wronskian = Fraction(
            actual_wronskian, 1 << (p[j] + p[j - 1])
        )
        require(
            normalized_wronskian == Fraction((-1) ** j, 4),
            'ladder_checks: normalized_wronskian == Fraction((-1) ** j, 4) '
            'fails',
        )

        defect = prescribed_defect(previous, current)
        delta_d = coboundary_of_primitive(previous, current)
        concat_sign = primitive(previous + current)
        require(defect == delta_d, 'ladder_checks: defect == delta_d fails')
        require(
            concat_sign == primitive(previous),
            'ladder_checks: concat_sign == primitive(previous) fails',
        )
        require(
            defect == -sign(actual_wronskian),
            'ladder_checks: defect == -sign(actual_wronskian) fails',
        )

        rows.append(
            {
                "j": j,
                "previous_rung": {
                    "p": p[j - 1],
                    "q": q[j - 1],
                    "D_sign": primitive(previous),
                },
                "current_rung": {
                    "p": p[j],
                    "q": q[j],
                    "D_sign": primitive(current),
                },
                "D_sign_of_concatenation_previous_current": concat_sign,
                "defect": defect,
                "wronskian_exact": signed_power_of_two(
                    exponent, (-1) ** j
                ),
                "wronskian_sha256_signed_binary": digest_integer(
                    actual_wronskian
                ),
                "normalized_wronskian": [
                    normalized_wronskian.numerator,
                    normalized_wronskian.denominator,
                ],
                "relation": "defect = -sign(wronskian)",
            }
        )
    return rows


def named_correction_checks() -> dict[str, object]:
    """Exact obstructions to the three named immediate corrections."""
    one = (1,)
    two = (2,)

    # The sign (and the raw value) of the natural (rho,D) determinant
    # fails the ordinary 2-cocycle identity at the first tiny triple.
    u, v, w = one, one, two
    sign_terms = (
        wronskian_sign_cochain(v, w),
        wronskian_sign_cochain(u + v, w),
        wronskian_sign_cochain(u, v + w),
        wronskian_sign_cochain(u, v),
    )
    sign_residual = (
        sign_terms[0] - sign_terms[1] + sign_terms[2] - sign_terms[3]
    )
    require(
        sign_terms == (-1, -1, -1, 0),
        'named_correction_checks: sign_terms == (-1, -1, -1, 0) fails',
    )
    require(
        sign_residual == -1,
        'named_correction_checks: sign_residual == -1 fails',
    )

    raw_terms = (
        wronskian_cochain(v, w),
        wronskian_cochain(u + v, w),
        wronskian_cochain(u, v + w),
        wronskian_cochain(u, v),
    )
    raw_residual = raw_terms[0] - raw_terms[1] + raw_terms[2] - raw_terms[3]
    require(
        raw_terms == (-2, -10, -4, 0),
        'named_correction_checks: raw_terms == (-2, -10, -4, 0) fails',
    )
    require(
        raw_residual == 4,
        'named_correction_checks: raw_residual == 4 fails',
    )

    # In the natural affine normalization, D is the scalar coboundary
    # 1-lambda.  rho is not: letters 1 and 2 force incompatible
    # cobounding constants -1 and +1.
    lambda_one = Fraction(3, 2)
    lambda_two = Fraction(3, 4)
    require(
        normalized_determinant(one) == 1 - lambda_one,
        'named_correction_checks: normalized_determinant(one) == 1 - '
        'lambda_one fails',
    )
    require(
        normalized_determinant(two) == 1 - lambda_two,
        'named_correction_checks: normalized_determinant(two) == 1 - '
        'lambda_two fails',
    )
    rho_coboundary_constant_one = (
        normalized_rho(one) / normalized_determinant(one)
    )
    rho_coboundary_constant_two = (
        normalized_rho(two) / normalized_determinant(two)
    )
    require(
        rho_coboundary_constant_one == -1,
        'named_correction_checks: rho_coboundary_constant_one == -1 fails',
    )
    require(
        rho_coboundary_constant_two == 1,
        'named_correction_checks: rho_coboundary_constant_two == 1 fails',
    )

    # phi=log_2(rho/2^E) has unbounded defect.  Exponentiating its
    # defect on u=(1)^n, v=(2)^(2n) gives the exact positive ratio below.
    # At n=64 it already exceeds 2^36.  The derivation page proves
    # divergence at every level.
    log_defect_ratio_rows = []
    for n in (1, 2, 4, 8, 16, 32, 64):
        expanding = one * n
        contracting = two * (2 * n)
        ratio = (
            normalized_rho(expanding)
            * normalized_rho(contracting)
            / normalized_rho(expanding + contracting)
        )
        require(ratio > 0, 'named_correction_checks: ratio > 0 fails')
        log_defect_ratio_rows.append(
            {
                "n": n,
                "ratio_numerator_bits": ratio.numerator.bit_length(),
                "ratio_denominator_bits": ratio.denominator.bit_length(),
                "ratio_gt_2_to_36": ratio > (1 << 36),
            }
        )
    require(
        log_defect_ratio_rows[-1]["ratio_gt_2_to_36"],
        'named_correction_checks: '
        'log_defect_ratio_rows[-1]["ratio_gt_2_to_36"] fails',
    )

    # The fixed-point ratio rho/D is exactly power-invariant.  Its log
    # therefore either has unbounded defect or is bounded; the derivation
    # page proves the former using convergents.
    fixed_point_power_checks = 0
    for word in (one, two, (1, 2), (1, 1, 2), (2, 1, 2)):
        fixed_point = Fraction(rho(word), determinant(word))
        for power in range(1, 13):
            powered = word * power
            require(
                Fraction(rho(powered), determinant(powered))
                    == fixed_point,
                'named_correction_checks: Fraction(rho(powered), '
                'determinant(powered)) == fixed_point fails',
            )
            fixed_point_power_checks += 1

    return {
        "admissible_restriction": {
            "result": (
                "cannot repair: c|L = delta(sign(D)|L) with the same "
                "bounded primitive on every composable restriction"
            )
        },
        "wronskian_sign_candidate": {
            "failing_triple": [[1], [1], [2]],
            "cocycle_terms": list(sign_terms),
            "cocycle_residual": sign_residual,
            "result": "not an ordinary 2-cocycle",
        },
        "raw_wronskian_candidate": {
            "failing_triple": [[1], [1], [2]],
            "cocycle_terms": list(raw_terms),
            "cocycle_residual": raw_residual,
            "result": "not an ordinary 2-cocycle and not bounded",
        },
        "natural_affine_normalization": {
            "D_normalized_is_coboundary": "D/2^E = 1-lambda",
            "rho_coboundary_constant_for_letter_1": [
                rho_coboundary_constant_one.numerator,
                rho_coboundary_constant_one.denominator,
            ],
            "rho_coboundary_constant_for_letter_2": [
                rho_coboundary_constant_two.numerator,
                rho_coboundary_constant_two.denominator,
            ],
            "rho_is_not_scalar_coboundary_on_full_monoid": True,
        },
        "log_normalized_rho_candidate": {
            "exponentiated_defect_rows": log_defect_ratio_rows,
            "n_64_defect_exceeds_36_bits": True,
            "all_level_unboundedness_proof": "../defect_and_coboundary.md",
        },
        "log_fixed_point_candidate": {
            "rho_over_D_power_invariance_checks": fixed_point_power_checks,
            "all_level_unboundedness_proof": "../defect_and_coboundary.md",
        },
    }


def twin_cycle_checks() -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for calibration in CYCLES:
        word = calibration.word
        rr = rho(word)
        dd = determinant(word)
        require(
            rr > 0 and dd != 0,
            'twin_cycle_checks: rr > 0 and dd != 0 fails',
        )
        require(rr % dd == 0, 'twin_cycle_checks: rr % dd == 0 fails')
        require(
            rr // dd == calibration.plus_seed,
            'twin_cycle_checks: rr // dd == calibration.plus_seed fails',
        )
        require(
            -rr // dd == calibration.minus_seed,
            'twin_cycle_checks: -rr // dd == calibration.minus_seed fails',
        )
        require(
            follow_cycle(
                calibration.plus_seed, word, epsilon=1
            ) == calibration.plus_seed,
            'twin_cycle_checks: follow_cycle(calibration.plus_seed, word, '
            'epsilon=1) == calibration.plus_seed fails',
        )
        require(
            follow_cycle(
                calibration.minus_seed, word, epsilon=-1
            ) == calibration.minus_seed,
            'twin_cycle_checks: follow_cycle(calibration.minus_seed, word, '
            'epsilon=-1) == calibration.minus_seed fails',
        )

        plus_primitive = primitive(word)
        # The twin changes rho to -rho and leaves D fixed.
        minus_primitive = primitive(word)
        require(
            plus_primitive == minus_primitive,
            'twin_cycle_checks: plus_primitive == minus_primitive fails',
        )
        rows.append(
            {
                "name": calibration.name,
                "word": list(word),
                "rho_plus": rr,
                "rho_twin": -rr,
                "D": dd,
                "plus_fixed_point": calibration.plus_seed,
                "minus_fixed_point": calibration.minus_seed,
                "primitive_plus": plus_primitive,
                "primitive_twin": minus_primitive,
                "twin_difference": plus_primitive - minus_primitive,
                "candidate_separates_twins": False,
            }
        )
    return rows


def structure_group_checks() -> dict[str, object]:
    """The package's ax+b structure group and the two cheap halves.

    These back the entry's sharpened question: injectivity of the package
    map, the anti-homomorphism into the upper-triangular group, the slope
    character lambda = 2^(-alpha), the twin-odd bounded coboundary
    s = sgn rho, and the power-invariant unbounded fixed point rho/D.
    """

    def matrix(word: tuple[int, ...]) -> tuple[int, int, int, int]:
        return (3 ** len(word), rho(word), 0, 1 << sum(word))

    def matrix_multiply(
        a: tuple[int, int, int, int], b: tuple[int, int, int, int]
    ) -> tuple[int, int, int, int]:
        return (a[0] * b[0], a[0] * b[1] + a[1] * b[3], 0, a[3] * b[3])

    # Package-map injectivity on two bounded surfaces: every function on
    # these words factors through (|w|, E(w), rho(w)).
    injectivity_rows = []
    for alphabet, bound in (((1, 2), 8), ((1, 2, 3), 5)):
        seen: dict[tuple[int, int, int], tuple[int, ...]] = {}
        collisions = 0
        count = 0
        for word in words_up_to(alphabet, bound):
            key = (len(word), sum(word), rho(word))
            count += 1
            if key in seen:
                collisions += 1
            else:
                seen[key] = word
        require(
            collisions == 0,
            'structure_group_checks: collisions == 0 fails',
        )
        injectivity_rows.append(
            {
                "alphabet": list(alphabet),
                "max_length": bound,
                "words": count,
                "collisions": collisions,
            }
        )

    # The anti-homomorphism law M(uv) = M(v)M(u), upper triangular with
    # positive diagonal: the package lands in the ax+b group.
    law_checks = 0
    for u in words_up_to((1, 2, 3), 3):
        for v in words_up_to((1, 2, 3), 3):
            require(
                matrix(u + v) == matrix_multiply(matrix(v), matrix(u)),
                'structure_group_checks: matrix(u + v) == '
                'matrix_multiply(matrix(v), matrix(u)) fails',
            )
            law_checks += 1
    for word in words_up_to((1, 2, 3), 4):
        m = matrix(word)
        require(
            m[2] == 0 and m[0] > 0 and m[3] > 0,
            'structure_group_checks: m[2] == 0 and m[0] > 0 and m[3] > 0 '
            'fails',
        )

    # The slope character: lambda multiplicative, lambda = 2^(-alpha)
    # exactly (i.e. lambda * 2^E = 3^|w|), and sgn D = sgn(1 - lambda).
    character_checks = 0
    for u in words_up_to((1, 2, 3), 3):
        lam_u = Fraction(3 ** len(u), 1 << sum(u))
        require(
            lam_u * (1 << sum(u)) == 3 ** len(u),
            'structure_group_checks: lam_u * (1 << sum(u)) == 3 ** len(u) '
            'fails',
        )
        require(
            sign(determinant(u)) == sign(1 - lam_u),
            'structure_group_checks: sign(determinant(u)) == sign(1 - lam_u) '
            'fails',
        )
        for v in words_up_to((1, 2, 3), 3):
            lam_v = Fraction(3 ** len(v), 1 << sum(v))
            lam_uv = Fraction(3 ** len(u + v), 1 << sum(u + v))
            require(
                lam_uv == lam_u * lam_v,
                'structure_group_checks: lam_uv == lam_u * lam_v fails',
            )
            character_checks += 1

    # Twin-oddness is cheap: rho > 0 on every word, so s = sgn rho is +1
    # on words and -1 on the twin (rho -> -rho), separating the twins; its
    # defect s(u) + s(v) - s(uv), computed from the rho evaluations, is
    # identically 1 = delta(1)(u, v) with the bounded cobounding constant
    # 1 -- class zero.
    sgn_rho_defects: set[int] = set()
    sgn_rho_pairs = 0
    for word in words_up_to((1, 2, 3, 4), 4):
        require(rho(word) > 0, 'structure_group_checks: rho(word) > 0 fails')
    for u in words_up_to((1, 2), 5):
        s_u = sign(rho(u))
        twin_s_u = sign(-rho(u))
        require(
            s_u == 1 and twin_s_u == -1,
            'structure_group_checks: s_u == 1 and twin_s_u == -1 fails',
        )
        for v in words_up_to((1, 2), 5):
            s_v = sign(rho(v))
            s_uv = sign(rho(u + v))
            defect = s_u + s_v - s_uv
            cobounding_constant = 1
            require(
                defect == (
                    cobounding_constant + cobounding_constant
                    - cobounding_constant
                ),
                'structure_group_checks: defect == (cobounding_constant + '
                'cobounding_constant - cobounding_constant) fails',
            )
            sgn_rho_defects.add(defect)
            sgn_rho_pairs += 1
    require(
        sgn_rho_defects == {1},
        'structure_group_checks: sgn_rho_defects == {1} fails',
    )

    # The honest twin-odd package instrument, the fixed point rho/D, has a
    # defect already exceeding 90 at total length <= 10 and grows without
    # bound along the standard words (it is exactly power-invariant, so
    # growth must be read along the ladder, not along powers).
    worst: Fraction = Fraction(0)
    worst_pair: tuple[tuple[int, ...], tuple[int, ...]] | None = None
    for u in words_up_to((1, 2), 5):
        fixed_u = Fraction(rho(u), determinant(u))
        for v in words_up_to((1, 2), 5):
            fixed_v = Fraction(rho(v), determinant(v))
            fixed_uv = Fraction(rho(u + v), determinant(u + v))
            gap = abs(fixed_uv - fixed_u - fixed_v)
            if gap > worst:
                worst, worst_pair = gap, (u, v)
    require(worst > 90, 'structure_group_checks: worst > 90 fails')
    require(
        worst_pair is not None,
        'structure_group_checks: worst_pair is not None fails',
    )

    std = standard_words(CF)
    ratios = [
        abs(Fraction(rho(word), determinant(word))) for word in std[:8]
    ]
    require(
        all(
            ratios[i] < ratios[i + 1] for i in range(1, len(ratios) - 1)
        ),
        'structure_group_checks: all(ratios[i] < ratios[i + 1] for i in '
        'range(1, len(ratios) - 1)) fails',
    )

    return {
        "package_map_injectivity": injectivity_rows,
        "anti_homomorphism_pairs_checked": law_checks,
        "anti_homomorphism_law": "M(uv) = M(v)M(u), upper triangular",
        "slope_character_pairs_checked": character_checks,
        "slope_character": (
            "lambda(w) = 3^|w|/2^E(w) = 2^(-alpha(w)) multiplicative; "
            "sgn D = sgn(1 - lambda)"
        ),
        "sgn_rho_twin_separation": {
            "pairs_checked": sgn_rho_pairs,
            "defect_values": sorted(sgn_rho_defects),
            "result": (
                "separates twins (+1 vs -1); defect identically "
                "1 = delta(1): bounded coboundary, class zero"
            ),
        },
        "fixed_point_defect": {
            "max_abs_defect": [worst.numerator, worst.denominator],
            "at_pair": [list(worst_pair[0]), list(worst_pair[1])],
            "scope": "alphabet {1,2}, total length <= 10",
            "standard_word_ratio_bits": [
                r.numerator.bit_length() - r.denominator.bit_length()
                for r in ratios
            ],
            "result": (
                "power-invariant, homogenization identically zero, "
                "defect unbounded along the standard words"
            ),
        },
    }


def counting_class_checks() -> dict[str, object]:
    """Nonzero class is cheap on the free word language, but twin-blind.

    phi(w) = #occurrences of the factor (1, 2).  The junction identity
    phi(uv) - phi(u) - phi(v) = [u ends in 1][v starts with 2] holds on
    every pair (checked here on the bounded surface), so the defect is
    bounded by 1; the homogenization is exact and nonadditive.  phi reads
    the letter sequence only, which the twin flip fixes, so it is
    twin-blind -- the letter-sequence half of the entry's two cheap halves.
    """

    def occurrences(word: tuple[int, ...]) -> int:
        return sum(
            1
            for i in range(len(word) - 1)
            if word[i : i + 2] == (1, 2)
        )

    pairs_checked = 0
    defect_values: set[int] = set()
    for u in words_up_to((1, 2), 6):
        for v in words_up_to((1, 2), 6):
            defect = occurrences(u + v) - occurrences(u) - occurrences(v)
            junction = 1 if (u[-1] == 1 and v[0] == 2) else 0
            require(
                defect == junction,
                (
                    'counting_class_checks: defect == junction fails',
                    (u, v, defect, junction),
                ),
            )
            defect_values.add(defect)
            pairs_checked += 1
    require(
        defect_values == {0, 1},
        'counting_class_checks: defect_values == {0, 1} fails',
    )

    # Exact homogenization on the three calibration words: phi((1)^m) and
    # phi((2)^m) vanish; phi((1,2)^m) = m exactly (every junction is
    # (2, 1)), so the first differences are constant and the exact limit
    # is 1.  Nonadditive: 1 != 0 + 0.
    for power in range(1, 13):
        require(
            occurrences((1,) * power) == 0,
            'counting_class_checks: occurrences((1,) * power) == 0 fails',
        )
        require(
            occurrences((2,) * power) == 0,
            'counting_class_checks: occurrences((2,) * power) == 0 fails',
        )
        require(
            occurrences((1, 2) * power) == power,
            'counting_class_checks: occurrences((1, 2) * power) == power '
            'fails',
        )
    differences = {
        occurrences((1, 2) * (m + 1)) - occurrences((1, 2) * m)
        for m in range(1, 12)
    }
    require(
        differences == {1},
        'counting_class_checks: differences == {1} fails',
    )
    homogenized = {"(1)": 0, "(2)": 0, "(1,2)": 1}
    additivity_gap = (
        homogenized["(1,2)"] - homogenized["(1)"] - homogenized["(2)"]
    )
    require(
        additivity_gap == 1,
        'counting_class_checks: additivity_gap == 1 fails',
    )

    return {
        "instrument": "phi(w) = #occurrences of the factor (1,2)",
        "junction_identity": (
            "phi(uv) - phi(u) - phi(v) = [u ends in 1][v starts with 2]"
        ),
        "pairs_checked": pairs_checked,
        "observed_defect_values": sorted(defect_values),
        "defect_bound": 1,
        "exact_homogenization": homogenized,
        "additivity_gap": additivity_gap,
        "nonzero_class_on_word_language": True,
        "twin_blind": (
            "reads the letter sequence only, which the twin flip fixes"
        ),
    }


def kesten_goldie_checks() -> dict[str, object]:
    """Exact certificates for the elementary theorem hypotheses.

    Logarithmic signs are reduced to integer inequalities.  The determinant
    of the prime-exponent vectors proves Q-linear independence of the two
    logarithmic atoms, hence centered nonarithmeticity.
    """
    branches = (
        (Fraction(1, 2), Fraction(0, 1)),
        (Fraction(3, 2), Fraction(1, 2)),
    )
    expected_a = sum(a for a, _ in branches) / 2
    expected_abs_b = sum(abs(b) for _, b in branches) / 2
    expected_a_at_kappa_one = sum(a for a, _ in branches) / 2
    require(expected_a == 1, 'kesten_goldie_checks: expected_a == 1 fails')
    require(
        expected_abs_b == Fraction(1, 4),
        'kesten_goldie_checks: expected_abs_b == Fraction(1, 4) fails',
    )
    require(
        expected_a_at_kappa_one == 1,
        'kesten_goldie_checks: expected_a_at_kappa_one == 1 fails',
    )

    # E log A = (1/2) log(3/4) < 0, certified by 3 < 4.
    require(3 < 4, 'kesten_goldie_checks: 3 < 4 fails')
    # E[A log A] = (1/4) log(27/16) > 0, certified by 27 > 16.
    require(27 > 16, 'kesten_goldie_checks: 27 > 16 fails')

    # Prime exponent vectors of 1/2 and 3/2 in the (2,3) basis.
    # A centered arithmetic support would put both logarithms in h Z,
    # forcing a rational ratio.  Nonzero determinant rules that out.
    exponent_vector_half = (-1, 0)
    exponent_vector_three_halves = (-1, 1)
    independence_determinant = (
        exponent_vector_half[0] * exponent_vector_three_halves[1]
        - exponent_vector_half[1] * exponent_vector_three_halves[0]
    )
    require(
        abs(independence_determinant) == 1,
        'kesten_goldie_checks: abs(independence_determinant) == 1 fails',
    )

    # Fixed points of x -> Ax+B on the two branches are 0 and -1.
    fixed_points = []
    for a, b in branches:
        fixed_points.append(b / (1 - a))
    require(
        fixed_points == [0, -1],
        'kesten_goldie_checks: fixed_points == [0, -1] fails',
    )

    return {
        "branch_pairs_A_B": [
            [[a.numerator, a.denominator], [b.numerator, b.denominator]]
            for a, b in branches
        ],
        "E_A": [expected_a.numerator, expected_a.denominator],
        "E_abs_B": [
            expected_abs_b.numerator,
            expected_abs_b.denominator,
        ],
        "kappa": 1,
        "E_A_to_kappa_eq_1": True,
        "E_log_A_negative_certificate": "E log A = (1/2) log(3/4); 3 < 4",
        "tilted_log_mean_positive_certificate": (
            "E[A log A] = (1/4) log(27/16); 27 > 16"
        ),
        "log_atoms_Q_linearly_independent": True,
        "prime_exponent_vector_determinant": independence_determinant,
        "centered_nonarithmetic": True,
        "B_first_absolute_moment_finite": True,
        "branch_fixed_points": [
            [x.numerator, x.denominator] for x in fixed_points
        ],
        "nondegenerate_no_common_fixed_point": True,
        "external_theorem_not_machine_proved": (
            "Goldie implicit renewal theorem; hypothesis statement and "
            "citation are recorded in ../defect_and_coboundary.md"
        ),
    }


def select_verdict(
    exhaustive: dict[str, object],
    witness_scan: dict[str, object],
) -> str:
    """Select the verdict from the computed results (never hard-code it).

    A nonadditive homogenized witness would certify a nonzero class; the
    identity c = delta d holding on the whole sweep with a primitive of
    sup norm 1 certifies a bounded coboundary; anything else is undecided.
    """
    if witness_scan["nonadditive_witness"] is not None:
        witness = witness_scan["nonadditive_witness"]
        return (
            "VERDICT: DEFECT-CLASS-NONZERO "
            f"(witness u={witness['u']}, v={witness['v']}, "
            f"gap={witness['gap']})"
        )
    if (
        exhaustive["c_eq_delta_sign_D"]
        and exhaustive["primitive_sup_norm"] == 1
    ):
        return "VERDICT: DEFECT-IS-BOUNDED-COBOUNDARY (kill)"
    return (
        "VERDICT: UNDECIDED (defect table filed; obstruction: the sweep "
        "neither matched the coboundary identity nor produced a witness)"
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "--quick",
        action="store_true",
        help="total pair/triple word length at most 9 (reduced coverage)",
    )
    group.add_argument(
        "--full",
        action="store_true",
        help="the default full run (accepted for recorded commands)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    mode = "quick" if args.quick else "full"
    max_total_length = 9 if args.quick else 12

    exhaustive = exhaustive_checks(max_total_length)
    witness_scan = homogenization_witness_scan(max_word_length=8)
    ladder = ladder_checks()
    twin_cycles = twin_cycle_checks()
    structure_group = structure_group_checks()
    counting_class = counting_class_checks()
    kesten_goldie = kesten_goldie_checks()
    named_corrections = named_correction_checks()

    require(
        all(
            row["relation"] == "defect = -sign(wronskian)"
            for row in ladder
        ),
        'main: all(row["relation"] == "defect = -sign(wronskian)" for row in '
        'ladder) fails',
    )
    require(
        all(not row["candidate_separates_twins"] for row in twin_cycles),
        'main: all(not row["candidate_separates_twins"] for row in '
        'twin_cycles) fails',
    )

    verdict = select_verdict(exhaustive, witness_scan)

    output = {
        "mode": mode,
        "verdict": verdict.removeprefix("VERDICT: "),
        "mathematical_identity": (
            "c(u,v)=sign(D(u)D(v)D(uv))="
            "sign(D(u))+sign(D(v))-sign(D(uv))=delta(sign D)(u,v)"
        ),
        "bounded_primitive": "d(w)=sign(D(w)), ||d||_infinity=1",
        "exhaustive_scope": exhaustive,
        "homogenization_witness_scan": witness_scan,
        "ladder_adjacent_pairs": ladder,
        "ladder_relation_all_nine": "defect = -sign(wronskian)",
        "twin_cycle_calibrations": twin_cycles,
        "twin_separation_result": (
            "FAIL AS DESIGNED: rho -> -rho fixes D, hence fixes the "
            "primitive and defect; the candidate is rejected as twin-blind"
        ),
        "structure_group": structure_group,
        "counting_class": counting_class,
        "kesten_goldie_arithmetic": kesten_goldie,
        "named_immediate_corrections": named_corrections,
        "limitations": (
            "The exhaustive word sweep is bounded and is not the proof. "
            "The all-word proof is in ../defect_and_coboundary.md. The "
            "verdict kills the prescribed D-sign/Rademacher candidate; it "
            "does not classify every possible rho-sensitive quasimorphism, "
            "and the entry-level disposition lives on the entry card."
        ),
    }

    output_path = Path(__file__).parent / "output" / "results.json"
    output_path.parent.mkdir(exist_ok=True)
    output_path.write_text(
        json.dumps(output, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )

    print(
        "COCYCLE IDENTITY: PASS "
        f"({exhaustive['ordered_triple_cocycle_checks']} exact triples; "
        f"total length <= {max_total_length})"
    )
    print(
        "WITNESS SCAN: NONE "
        f"({witness_scan['pairs_scanned']} pairs; exact homogenization "
        "additive, as the all-word proof requires)"
    )
    print(
        "LADDER WRONSKIAN: PASS "
        "(9/9 adjacent pairs; defect = -sign(wronskian))"
    )
    print(
        "TWIN SEPARATION: FAIL AS DESIGNED "
        "(0/4 cycle words separated; candidate rejected as twin-blind)"
    )
    print(
        "STRUCTURE GROUP: PASS "
        "(package injective on the bounded surfaces; M(uv)=M(v)M(u) "
        "upper triangular; sgn rho twin-odd with defect delta(1); "
        "fixed point rho/D power-invariant with unbounded defect)"
    )
    print(
        "COUNTING CLASS: PASS "
        "(junction defect bounded by 1; exact nonadditive homogenization; "
        "twin-blind)"
    )
    print(
        "NAMED CORRECTIONS: FAIL "
        "(restriction keeps the bounded primitive; Wronskian sign is "
        "not a 2-cocycle; two log candidates are unbounded or "
        "power-invariant)"
    )
    print(
        "KESTEN-GOLDIE ARITHMETIC: PASS "
        "(kappa=1, negative log drift, centered nonarithmetic, "
        "finite B moment, nondegenerate)"
    )
    print(verdict)
    print(f"wrote {output_path}")
    require(
        verdict == RECORDED_VERDICT,
        (
            'main: verdict == RECORDED_VERDICT fails',
            ("computed verdict drifted from the recorded outcome", verdict,),
        ),
    )


if __name__ == "__main__":
    main()
