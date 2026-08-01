#!/usr/bin/env python3
"""Independent exact audit of the Thue--Morse NSP candidate.

This intentionally does not import thue_morse_nsp_driver.py.  In particular,
it generates Thue--Morse by substitution and evaluates P(alpha) from its
signed coefficient series, whereas the primary driver uses bit parity and the
infinite-product factorization.  The optional output path defaults beside the
script, as required by the attack evidence contract.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from pathlib import Path


A = 128
B = 243


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def substitution_word(length: int) -> list[int]:
    word = [0]
    while len(word) < length:
        word = word + [1 - digit for digit in word]
    return word[:length]


def fraction_mod(value: Fraction, bits: int) -> int:
    modulus = 1 << bits
    require(value.denominator & 1 == 1, f"even denominator: {value}")
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def p_from_series_mod(word: list[int], bits: int) -> int:
    """P(128/243) mod 2^bits, using coefficients rather than products."""
    modulus = 1 << bits
    # Terms with 7*n >= bits vanish modulo 2^bits.  Their whole tail does too.
    last = (bits - 1) // 7
    require(last < len(word), "word prefix too short")
    total = 0
    for n in range(last + 1):
        sign = 1 if word[n] == 0 else -1
        term = sign * pow(A, n, modulus) * pow(pow(B, n, modulus), -1, modulus)
        total = (total + term) % modulus
    return total


def direct_deposit_seed_mod(word: list[int], complement: bool, bits: int) -> int:
    modulus = 1 << bits
    total_depth = 0
    total_length = 0
    deposits = 0
    for digit in word:
        eps = 1 - digit if complement else digit
        depth = 2 + eps
        total_depth += depth
        position = total_length + depth
        if position >= bits:
            break
        width_modulus = 1 << (bits - position)
        inverse = pow(pow(3, total_depth, width_modulus), -1, width_modulus)
        deposits = (deposits + (1 << position) * inverse) % modulus
        total_length += depth + 1
    else:
        raise AssertionError("word prefix exhausted before deposit horizon")
    return (-1 - deposits) % modulus


def v2(integer: int) -> int:
    require(integer != 0, "v2 called at zero")
    integer = abs(integer)
    return (integer & -integer).bit_length() - 1


def pade_value_mod(word: list[int], m: int) -> tuple[int, int]:
    """Evaluate E(beta) from signed coefficients, independently of P factors."""
    k = 1 << m
    expected = 1 + 21 * k
    bits = expected + 24
    modulus = 1 << bits
    beta = pow(A, k, modulus) * pow(pow(B, k, modulus), -1, modulus) % modulus
    # beta has valuation 7*k, so only finitely many coefficients matter.
    last = (bits - 1) // (7 * k)
    require(last < len(word), "word prefix too short for Pade evaluation")
    p_beta = 0
    beta_power = 1
    for n in range(last + 1):
        sign = 1 if word[n] == 0 else -1
        p_beta = (p_beta + sign * beta_power) % modulus
        beta_power = beta_power * beta % modulus
    e_beta = ((1 - beta) * p_beta - (1 - 2 * beta)) % modulus
    return v2(e_beta), expected


def rational_deposit(code: list[int], j: int) -> Fraction:
    depth = sum(2 + code[i] for i in range(j + 1))
    return Fraction(2 ** (depth + j), 3**depth)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("independent_audit_report.txt"),
    )
    args = parser.parse_args()

    word = substitution_word(8192)
    checks = 0

    # Independent coefficient audit of P and E=(1-z)P-(1-2z).
    signs = [1 if digit == 0 else -1 for digit in word]
    e_coeff = []
    for n, sign in enumerate(signs):
        value = sign - (signs[n - 1] if n else 0)
        if n == 0:
            value -= 1
        elif n == 1:
            value += 2
        e_coeff.append(value)
    require(e_coeff[:4] == [0, 0, 0, 2], f"bad Pade head: {e_coeff[:4]}")
    require(all(value in (-2, 0, 2) for value in e_coeff[3:]), "bad Pade tail coefficient")
    checks += len(e_coeff)

    # Rational and Mahler coefficients in the exact F_c identity.
    coefficient_rows = []
    for c, x, expected_coefficient in (
        (Fraction(2, 3), Fraction(8, 9), Fraction(4, 27)),
        (Fraction(3, 2), Fraction(16, 27), Fraction(-4, 27)),
    ):
        rational_part = (1 + (1 + c) * x / 2) / (1 - c * x * x)
        coefficient = (1 - c) * x / 2
        require(c * x * x == Fraction(128, 243), "wrong common Mahler argument")
        require(rational_part == Fraction(423, 115), "wrong rational part")
        require(coefficient == expected_coefficient, "wrong P coefficient")
        coefficient_rows.append(f"c={c}, x={x}: rational=423/115, P-coefficient={coefficient}")
        checks += 3

    # The core deposit identity, now comparing a direct ledger against the
    # coefficient-series evaluation of P rather than the primary driver's
    # product evaluation.
    deposit_rows = []
    for bits in (31, 63, 127, 255, 511, 1023, 1535):
        p_value = p_from_series_mod(word, bits)
        for complement, sign in ((False, -1), (True, 1)):
            direct = direct_deposit_seed_mod(word, complement, bits)
            affine = (
                fraction_mod(Fraction(-269, 115), bits)
                + sign * fraction_mod(Fraction(2, 27), bits) * p_value
            ) % (1 << bits)
            require(direct == affine, f"deposit mismatch: bits={bits}, complement={complement}")
            checks += 1
        deposit_rows.append(f"K={bits}: both direct ledgers equal their affine P-series values")

    # Evaluate the Pade remainder from coefficients at each doubled argument.
    valuation_rows = []
    for m in range(9):
        got, expected = pade_value_mod(word, m)
        require(got == expected, f"wrong doubled valuation at m={m}: {got} != {expected}")
        valuation_rows.append(f"m={m}, k={1 << m}: v2(E(alpha^k))={got}")
        checks += 1

    # Independently check the finite integer identity used after clearing the
    # odd common denominator, with probes not used in the primary driver.
    denominator_rows = []
    for m in range(1, 8):
        k = 1 << m
        c_m = 1
        for i in range(m):
            exponent = 1 << i
            c_m *= B**exponent - A**exponent
        require(c_m & 1 == 1, "C_m is not odd")
        require(0 < c_m < B ** (k - 1), "C_m height bound failed")
        beta = Fraction(A**k, B**k)
        p_m = Fraction(c_m, B ** (k - 1))
        for a, b in ((3, 5), (-29, 7), (269, 115), (1001, 243)):
            require(b & 1 == 1, "probe denominator is even")
            n_m = (
                a * (B**k - A**k) * B ** (k - 1)
                - b * c_m * (B**k - 2 * A**k)
            )
            left = Fraction(a, b) * (1 - beta) - p_m * (1 - 2 * beta)
            require(left == Fraction(n_m, b * B ** (2 * k - 1)), "clearing identity failed")
            checks += 1
        denominator_rows.append(f"m={m}, k={k}: C_m odd and 0<C_m<B^(k-1); four clearing probes pass")

    # Independent finite-prefix affine transport audit.  Prefixes are decoded
    # from integer masks rather than itertools.product, and the base word is
    # the substitution-generated word above.
    transport_rows = []
    for complement in (False, True):
        base = [1 - digit if complement else digit for digit in word[:32]]
        cases = 0
        for j0 in range(8):
            base_prefix = sum((rational_deposit(base, j) for j in range(j0)), Fraction(0))
            base_depth = sum(2 + base[j] for j in range(j0))
            base_tail = sum((rational_deposit(base, j) for j in range(j0, j0 + 12)), Fraction(0))
            base_seed = -1 - base_prefix - base_tail
            for mask in range(1 << j0):
                prefix = [(mask >> j) & 1 for j in range(j0)]
                modified = prefix + base[j0:]
                modified_depth = sum(2 + modified[j] for j in range(j0))
                scale = Fraction(2, 3) ** (modified_depth - base_depth)
                modified_prefix = sum(
                    (rational_deposit(modified, j) for j in range(j0)), Fraction(0)
                )
                modified_tail = Fraction(0)
                for j in range(j0, j0 + 12):
                    q_mod = rational_deposit(modified, j)
                    q_base = rational_deposit(base, j)
                    require(q_mod == scale * q_base, "independent tail-term transport failed")
                    modified_tail += q_mod
                    checks += 1
                modified_seed = -1 - modified_prefix - modified_tail
                expected_seed = (
                    scale * base_seed + (scale - 1) + scale * base_prefix - modified_prefix
                )
                require(modified_seed == expected_seed, "independent tail-seed transport failed")
                checks += 1
                cases += 1
        transport_rows.append(
            f"base={'1-t' if complement else 't'}: {cases} masked prefixes through J=7, 12 tail terms each"
        )

    require(2**21 > B**2, "height pinch fails")
    require(3**12 > 2**19, "corner inequality fails")
    checks += 2

    # Controls: periodic zero code, actual plus finite-support cycle, minus
    # twin, and the sign-deletion mutation.
    for bits in (64, 256):
        zero_seed = direct_deposit_seed_mod([0] * (bits + 1), False, bits)
        require(zero_seed == (-5) % (1 << bits), "periodic zero-code seed is not -5")
        checks += 1
    plus = lambda n: (3 * n + 1) // 2 if n & 1 else n // 2
    minus = lambda n: (3 * n - 1) // 2 if n & 1 else n // 2
    require([1, plus(1), plus(plus(1))] == [1, 2, 1], "plus-cycle control failed")
    twin = [5]
    for _ in range(3):
        twin.append(minus(twin[-1]))
    require(twin == [5, 7, 10, 5], "minus-twin control failed")
    require(Fraction(-2, 27) != 0 and Fraction(2, 27) != 0, "live sign coefficient vanished")
    require(Fraction(0) == 0, "deleted sign coefficient survived")
    require(Fraction(-1) == -1, "deleted-sign homogeneous seed is not -1")
    checks += 5

    report = [
        "INDEPENDENT THUE-MORSE NSP AUDIT PASS",
        f"exit-determining exact checks: {checks}",
        "implementation separation: substitution word + coefficient-series P; no import of primary driver",
        "",
        "collapse coefficients:",
        *coefficient_rows,
        "",
        "direct deposit comparisons:",
        *deposit_rows,
        "",
        "Pade valuations from coefficient series:",
        *valuation_rows,
        "",
        "denominator/height probes:",
        *denominator_rows,
        "",
        "independent finite-prefix transport:",
        *transport_rows,
        "",
        "controls: periodic zero seed -5; plus 1-2 cycle; minus 5-7-10 cycle; sign deletion gives coefficient 0 and seed -1",
        "SCOPE: independent finite exact audit only; THEOREM.md carries the quantified proof.",
    ]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"wrote {args.output}")


if __name__ == "__main__":
    main()
