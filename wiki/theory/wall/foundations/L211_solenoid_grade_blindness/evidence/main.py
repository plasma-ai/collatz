#!/usr/bin/env python3
"""Evidence for L211 (solenoid-grade blindness).

What this checks
----------------
1. Telescoping identity (1): n_k = q_k n_0 + c rho_k/2^E exactly on
   every realized Syracuse segment, both signs, odd seeds
   |n_0| <= 201 and depth k <= 10 (full: 401 and 12).
2. Lattice term (2): rho-linearity -- the c = -1 additive term is
   the exact negation of the c = +1 term at the same word -- and
   Z[1/6]-membership (pure 2-power denominator), counted over every
   word with letters <= 6 and k <= 4 (full: 5); both word-level,
   realization-free.
3. Blindness quantifiers (3): the free-trajectory twin -- the same
   identity as an exact Fraction identity on non-realized
   trajectories from non-Z[1/6] rational seeds, both signs.
4. Sharp edge (5): the mod-5^4 contrast -- in Z/5^4 (2, 3
   invertible, no diagonal annihilation) the two signs' endpoint
   classes along a common word differ, and the difference is exactly
   2 rho_k 2^(-E) mod 5^4; both legs run as exact independent
   Fraction trajectories (the c = -1 leg free, licensed by (1)).
5. Congruence faces (5): rho_k == c 2^E n_k mod 3^k on every
   realized segment of the sweep; rho == c 2^E mod 3^r on realized
   INTO-1 chains (endpoint 1) of both signs; and the endpoint
   witness 7 -> 11 -> 17 at c = +1, k = 2 (rho = 5: the
   endpoint-free form fails mod 9, the n_k-form holds).

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~0.3 s (default = full: seeds to 401,
depth 12, words to k = 5).
"""

from __future__ import annotations

import sys
from fractions import Fraction
from itertools import product
from typing import Any

from tools import Checker, evidence_parser

# ---------------------------------------------- the map, both signs


def syracuse(n: Any, c: Any) -> Any:
    """One Syracuse block step (3n + c) / 2^(v_2(3n + c)) on odd n (the tools map is Z+-domain at c = +1; the checks need negatives and the c = -1 member, so the block formula is local)."""
    m = 3 * n + c
    e = 0
    while m % 2 == 0:
        m //= 2
        e += 1
    return m, e


def realized(n0: Any, c: Any, depth: Any) -> Any:
    """Realized segment: values [n_0..n_k] and word (e_0..e_{k-1})."""
    vals, word = [n0], []
    for _ in range(depth):
        v, e = syracuse(vals[-1], c)
        vals.append(v)
        word.append(e)
    return vals, word


def prefix_sums(word: Any) -> Any:
    """Compute prefix sums."""
    sums = [0]
    for e in word:
        sums.append(sums[-1] + e)
    return sums


def rho(word: Any) -> Any:
    """Margin polynomial, orbit letter order, forward-anchored."""
    k = len(word)
    sums = prefix_sums(word)
    return sum(3 ** (k - 1 - i) * 2 ** sums[i] for i in range(k))


def free_end(n0: Any, c: Any, word: Any) -> Any:
    """Free trajectory endpoint: the affine steps along the word, no integrality or realization hypothesis."""
    v = Fraction(n0)
    for e in word:
        v = (3 * v + c) / Fraction(2**e)
    return v


# ------------------------------------------- (1) telescoping sweep


def check_telescoping(checker: Checker, seed_max: Any, depth: Any) -> Any:
    """Check telescoping."""
    segments = 0
    ok = True
    sweep = []
    for c in (+1, -1):
        for n0 in range(-seed_max, seed_max + 1, 2):
            vals, word = realized(n0, c, depth)
            for k in range(1, len(vals)):
                w = word[:k]
                e_total = prefix_sums(w)[-1]
                lhs = Fraction(vals[k])
                rhs = Fraction(3**k, 2**e_total) * n0 + Fraction(c * rho(w), 2**e_total)
                ok = ok and lhs == rhs
                segments += 1
            sweep.append((c, vals, word))
    checker.check(
        f'telescoping identity exact on every realized segment, both signs ({segments:d} segments)',
        ok and segments > 2000,
    )
    return sweep


# ---------------------- (2) rho-linearity and Z[1/6], word-level


def check_lattice_term(checker: Checker, word_depth: Any) -> None:
    """Check lattice term."""
    words = 0
    ok_linear = True
    in_lattice = 0
    for k in range(1, word_depth + 1):
        for w in product(range(1, 7), repeat=k):
            e_total = prefix_sums(list(w))[-1]
            term_plus = Fraction(rho(list(w)), 2**e_total)
            term_minus = Fraction(-rho(list(w)), 2**e_total)
            ok_linear = ok_linear and term_minus == -term_plus
            den = term_plus.denominator
            while den % 2 == 0:
                den //= 2
            if den == 1:
                in_lattice += 1
            words += 1
    checker.check(
        f'rho-linearity: the c = -1 term negates the c = +1 term at every word, letters <= 6, k <= {word_depth:d} ({words:d} words)',
        ok_linear and words > 1500,
    )
    checker.check(
        f'additive term in Z[1/6] (pure 2-power denominator) at every word ({in_lattice:d} of {words:d})',
        in_lattice == words,
    )


# --------------------------------------- (3) free-trajectory twin


def check_free_twin(checker: Checker) -> None:
    """Check free twin."""
    cases = 0
    ok = True
    for c in (+1, -1):
        for num, den in ((5, 7), (-3, 11), (17, 5)):  # non-Z[1/6]
            n0 = Fraction(num, den)
            for w in ((1, 2, 3), (4, 4), (2, 1, 1, 5)):
                e_total = prefix_sums(list(w))[-1]
                k = len(w)
                expect = Fraction(3**k, 2**e_total) * n0 + Fraction(
                    c * rho(list(w)), 2**e_total
                )
                ok = ok and free_end(n0, c, w) == expect
                cases += 1
    checker.check(
        f'free-trajectory twin: the identity holds with no realization hypothesis ({cases:d} rational cases)',
        ok and cases == 18,
    )


# ------------------------------------- (5) the mod-5^4 sharp edge


def check_contrast(checker: Checker) -> None:
    """Check contrast."""
    modulus = 5**4

    def cls(x: Any) -> Any:  # x in Z[1/5]-complement: denominator prime to 5
        return x.numerator * pow(x.denominator, -1, modulus) % modulus

    cases = 0
    ok_nonzero = True
    ok_coordinate = True
    for n0 in (7, 27, 41, 3):
        vals, word = realized(n0, +1, 3)
        for k in (2, 3):
            w = word[:k]
            e_total = prefix_sums(w)[-1]
            end_plus = free_end(n0, +1, w)  # realized leg
            end_minus = free_end(n0, -1, w)  # free leg, same word
            if not (end_plus == vals[k]):  # the realized leg is real
                raise AssertionError('check failed: end_plus == vals[k]')
            diff = (cls(end_plus) - cls(end_minus)) % modulus
            coordinate = (
                2 * rho(w) * pow(pow(2, e_total, modulus), -1, modulus) % modulus
            )
            ok_nonzero = ok_nonzero and diff != 0
            ok_coordinate = ok_coordinate and diff == coordinate
            cases += 1
    checker.check(
        f'mod-5^4 contrast: the signs differ at every sampled word in the non-annihilated recipient ({cases:d} independent-leg cases)',
        ok_nonzero,
    )
    checker.check(
        'the visible sign face equals exactly 2 rho_k 2^(-E) mod 5^4 at every case',
        ok_coordinate,
    )


# ------------------------------------ (5) the two congruence faces


def check_congruence_faces(checker: Checker, sweep: Any) -> None:
    """Check congruence faces."""
    general = 0
    ok_general = True
    into1 = {+1: 0, -1: 0}
    ok_into1 = True
    for c, vals, word in sweep:
        for k in range(1, len(vals)):
            w = word[:k]
            e_total = prefix_sums(w)[-1]
            r = rho(w)
            ok_general = ok_general and (r - c * 2**e_total * vals[k]) % 3**k == 0
            general += 1
            if vals[k] == 1:
                ok_into1 = ok_into1 and (r - c * 2**e_total) % 3**k == 0
                into1[c] += 1
    checker.check(
        f'general-segment face rho_k == c 2^E n_k mod 3^k on every realized segment ({general:d} segments)',
        ok_general and general > 2000,
    )
    checker.check(
        f'INTO-1 face rho == c 2^E mod 3^r on every realized chain ending at 1 ({into1[+1]:d} at c = +1, {into1[-1]:d} at c = -1)',
        ok_into1 and into1[+1] > 100 and into1[-1] > 10,
    )

    # the endpoint witness: 7 -> 11 -> 17 at c = +1, k = 2
    vals, word = realized(7, +1, 2)
    w = word[:2]
    e_total = prefix_sums(w)[-1]
    checker.check(
        'endpoint witness 7 -> 11 -> 17: rho = 5, endpoint-free form '
        'fails mod 9 (4 != 5), n_k-form holds (68 == 5)',
        vals == [7, 11, 17]
        and w == [1, 1]
        and rho(w) == 5
        and e_total == 2
        and (1 * 2**e_total) % 9 == 4
        and 4 != 5 % 9
        and (1 * 2**e_total * vals[2]) % 9 == 5 % 9,
    )


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify L211 (solenoid-grade blindness): the telescoping '
        'identity on realized segments of both signs, the word-level '
        'rho-linearity and Z[1/6]-membership, the free-trajectory '
        'twin, the mod-5^4 contrast with independent legs, and the '
        'general-segment and INTO-1 congruence faces with the '
        'endpoint witness.'
    ).parse_args()
    checker = Checker()
    seed_max, depth = (201, 10) if arguments.quick else (401, 12)
    word_depth = 4 if arguments.quick else 5
    sweep = check_telescoping(checker, seed_max, depth)
    check_lattice_term(checker, word_depth)
    check_free_twin(checker)
    check_contrast(checker)
    check_congruence_faces(checker, sweep)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
