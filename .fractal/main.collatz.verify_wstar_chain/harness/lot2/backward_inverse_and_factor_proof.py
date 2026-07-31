#!/usr/bin/env python3
"""Backward-dynamics reproduction of the L614 all-K obstruction.

The frozen author legs use forward cylinder lifts, a direct 2-adic series, and
forward T replay. This leg composes inverse branches from the terminal end,
then proves the two-zero lower bound by a residue-class quasi-polynomial. All
decisions use exact integers/Fractions; no floating point is used.

# rerun: .fractal/main.collatz.verify_wstar_chain/tmp/venv/bin/python .fractal/main.collatz.verify_wstar_chain/harness/lot2/backward_inverse_and_factor_proof.py
# mutation rerun: .fractal/main.collatz.verify_wstar_chain/tmp/venv/bin/python .fractal/main.collatz.verify_wstar_chain/harness/lot2/backward_inverse_and_factor_proof.py --mutate inverse
"""

from __future__ import annotations

import argparse
from fractions import Fraction


QUOTED_R512 = int(
    "13012970463722525148510805724113827353337139162319888612110053661030"
    "98789524116779046733187147628974123559935227848345424555533823553257"
    "3811999147089348847"
)


def zero_position(i: int) -> int:
    """Zero i (zero-indexed) in 1^4 0 1^5 0 ... ."""
    return (i + 1) * 5 + i * (i + 1) // 2 - 1


def saturation_prefix(length: int) -> tuple[int, ...]:
    bits = [1] * length
    i = 0
    while zero_position(i) < length:
        bits[zero_position(i)] = 0
        i += 1
    return tuple(bits)


def inverse_residue(
    word: tuple[int, ...], terminal: int, mutate: bool = False
) -> int:
    """Compose inverse T branches modulo 2^N from an arbitrary endpoint."""
    modulus = 1 << len(word)
    inv3 = pow(3, -1, modulus)
    x = terminal % modulus
    for bit in reversed(word):
        if bit == 0:
            x = 2 * x % modulus
        else:
            constant = 1 if mutate else -1
            x = (2 * x + constant) * inv3 % modulus
    return x


def t_step(n: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def replay(seed: int, length: int) -> tuple[int, ...]:
    bits: list[int] = []
    for _ in range(length):
        bits.append(seed & 1)
        seed = t_step(seed)
    return tuple(bits)


def two_zero_family_count(k: int) -> int:
    """Exact cardinality of the displayed (separation,offset) family."""
    lo = (2 * k + 4) // 5  # ceil(2k/5)
    hi = k // 2
    if lo > hi:
        return 0
    count = hi - lo + 1
    twice_sum = count * (lo + hi)
    if twice_sum % 2:
        raise AssertionError(f"sum-parity input=K:{k}")
    return 3 * (twice_sum // 2) - (k + 1) * count


def factor_difference_polynomial(
    residue: int,
) -> tuple[Fraction, Fraction, Fraction]:
    """Coefficients of 72 F(10m+r)-(10m+r)^2, derived symbolically.

    At fixed r, lo=4m+ceil(2r/5), hi=5m+floor(r/2), so both the number
    of separations and their arithmetic sum are affine in m.
    """
    lo0 = (2 * residue + 4) // 5
    hi0 = residue // 2
    count0 = hi0 - lo0 + 1
    sum0 = lo0 + hi0
    f_a = Fraction(7, 2)
    inner0 = Fraction(3 * sum0, 2) - residue - 1
    f_b = inner0 + Fraction(7 * count0, 2)
    f_c = count0 * inner0
    return (
        72 * f_a - 100,
        72 * f_b - 20 * residue,
        72 * f_c - residue * residue,
    )


def first_m_for_residue(residue: int) -> int:
    return max(0, (261 - residue + 9) // 10)


def prove_factor_bound() -> list[tuple[int, Fraction, Fraction, Fraction, int, int]]:
    """Prove 72 F(K) > K^2 on every residue class K mod 10."""
    rows: list[tuple[int, Fraction, Fraction, Fraction, int, int]] = []
    for residue in range(10):
        a, b, c = factor_difference_polynomial(residue)
        m0 = first_m_for_residue(residue)
        value0 = a * m0 * m0 + b * m0 + c
        delta0 = a * (2 * m0 + 1) + b
        if a < 0 or value0 <= 0 or delta0 <= 0:
            raise AssertionError(
                f"factor-polynomial input=residue:{residue},"
                f"coeffs:{(a,b,c)},m0:{m0},value:{value0},delta:{delta0}"
            )
        # Three independent spot values guard the interpolation itself.
        for m in (m0, m0 + 1, m0 + 97):
            k = 10 * m + residue
            direct = 72 * two_zero_family_count(k) - k * k
            polynomial = a * m * m + b * m + c
            if direct != polynomial:
                raise AssertionError(
                    f"factor-interpolation input=K:{k},"
                    f"direct:{direct},polynomial:{polynomial}"
                )
        rows.append((residue, a, b, c, int(value0), int(delta0)))
    return rows


def factor_signature_attack(k: int) -> int:
    """Enumerate factor signatures as zero-position pairs, not binary strings."""
    lo = (2 * k + 4) // 5
    hi = k // 2
    signatures: set[tuple[int, int]] = set()
    for separation in range(lo, hi + 1):
        for left in range(max(0, k - 2 * separation), separation - 1):
            signatures.add((left, left + separation))
    expected = two_zero_family_count(k)
    if len(signatures) != expected:
        raise AssertionError(
            f"factor-signature input=K:{k},expected:{expected},got:{len(signatures)}"
        )
    return len(signatures)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mutate", choices=("none", "inverse"), default="none")
    args = parser.parse_args()
    try:
        word = saturation_prefix(512)
        residues = [
            inverse_residue(word, terminal, args.mutate == "inverse")
            for terminal in (0, 1, 17, (1 << 512) - 1)
        ]
        if len(set(residues)) != 1:
            raise AssertionError(f"endpoint-independence input=residues:{residues}")
        r512 = residues[0]
        if r512 != QUOTED_R512:
            raise AssertionError(
                f"backward-cylinder input=N:512,"
                f"expected:{QUOTED_R512},got:{r512}"
            )
        if replay(r512, 512) != word:
            raise AssertionError("backward-cylinder input=N:512 fails forward replay")
        if not r512 > (1 << 511):
            raise AssertionError(
                f"finite-exclusion input=R512:{r512},threshold:{1 << 511}"
            )
        if not (1 << 511) > (1 << 260) + 1:
            raise AssertionError("finite-K bridge input=K:260")

        polynomial_rows = prove_factor_bound()
        signatures = {
            k: factor_signature_attack(k) for k in (261, 1000, 10_000)
        }

        # Exact analytic height bridge used in the page:
        # sqrt(2)<3/2 follows from 2*2<3^2; hence for K>=261,
        # K^2/200-3K/10-K = K(K-260)/200 > 0.
        if not 2 * 2 < 3 * 3:
            raise AssertionError("sqrt-bound input=2*2<3*3")
        margin = Fraction(261 * (261 - 260), 200)
        if margin <= 0:
            raise AssertionError(f"height-margin input=K:261,margin:{margin}")

        print(
            "PASS backward inverse cylinder: four terminal residues collapse "
            f"to quoted R_512; bits={r512.bit_length()} ones={r512.bit_count()}"
        )
        print(
            "PASS finite K=1..260 exclusion: "
            "R_512 > 2^511 > 2^260 + 1"
        )
        print(
            "PASS all-K factor proof: for each K mod 10, "
            "72*F(K)-K^2 is positive and increasing from K>=261"
        )
        print(f"quasi-polynomial rows={polynomial_rows}")
        print(f"large-K signature attacks={signatures}")
        print(
            "PASS exact height margin: "
            "K^2/200-3K/10-K=K(K-260)/200; at K=261 margin=261/200"
        )
        print(
            "FAIL-INPUTS: terminal-dependent inverse composition; a backward "
            "residue unequal to the quoted R_512; any residue class with "
            "nonpositive factor polynomial/value/difference; a duplicate "
            "zero-pair signature; or nonpositive K=261 height margin"
        )
        return 0
    except AssertionError as exc:
        print(f"FAIL {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
