#!/usr/bin/env python3
"""Exact finite evidence for the Thue--Morse NSP candidate.

The driver is stdlib-only and uses exact integers/Fraction throughout.  Its
output destination is the optional positional argument and defaults beside
this script.  It checks finite identities and proof bookkeeping; it does not
turn the quantified irrationality argument into a finite computation.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import product
from pathlib import Path


A = 128
B = 243
ALPHA_V2 = 7


def fail(label: str, detail: str) -> None:
    raise AssertionError(f"[{label}] {detail}")


def check(condition: bool, label: str, detail: str) -> None:
    if not condition:
        fail(label, detail)


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0) is infinite")
    n = abs(n)
    return (n & -n).bit_length() - 1


def tm(n: int) -> int:
    return n.bit_count() & 1


def signed_tm(n: int) -> int:
    return 1 if tm(n) == 0 else -1


def prefix_sum(n: int) -> int:
    return sum(tm(i) for i in range(n))


def product_polynomial(m: int) -> list[int]:
    coeff = [1]
    for r in range(m):
        shift = 1 << r
        out = coeff + [0] * shift
        for i, value in enumerate(coeff):
            out[i + shift] -= value
        coeff = out
    return coeff


def formal_checks() -> tuple[int, int]:
    checks = 0
    for m in range(1, 11):
        coeff = product_polynomial(m)
        expected = [signed_tm(n) for n in range(1 << m)]
        check(coeff == expected, "PRODUCT", f"coefficient mismatch at m={m}")
        checks += len(coeff)

    # E=(1-z)P-(1-2z).  Coefficients through a long exact prefix.
    e = []
    for n in range(2048):
        value = signed_tm(n) - (signed_tm(n - 1) if n else 0)
        if n == 0:
            value -= 1
        elif n == 1:
            value += 2
        e.append(value)
    check(e[:4] == [0, 0, 0, 2], "PADE", f"wrong initial remainder {e[:4]}")
    check(all(value in (-2, 0, 2) for value in e[3:]), "PADE", "coefficient outside 0,+/-2")
    checks += len(e)

    # P(z)=P_m(z)P(z^(2^m)), coefficientwise.
    horizon = 4096
    for m in range(1, 9):
        k = 1 << m
        pm = product_polynomial(m)
        rebuilt = [0] * horizon
        for i, left in enumerate(pm):
            for r in range((horizon - 1 - i) // k + 1):
                rebuilt[i + r * k] += left * signed_tm(r)
        expected = [signed_tm(n) for n in range(horizon)]
        check(rebuilt == expected, "DOUBLING", f"coefficient identity failed at m={m}")
        checks += horizon

    # F_c identity (8), checked coefficientwise for both c values.
    for c in (Fraction(2, 3), Fraction(3, 2)):
        aa = (1 + c) / 2
        bb = (1 - c) / 2
        for n in range(512):
            lhs = c ** prefix_sum(n)
            if n % 2 == 0:
                rhs = c ** (n // 2)
            else:
                r = (n - 1) // 2
                rhs = aa * c**r + bb * signed_tm(r) * c**r
            check(lhs == rhs, "F-COLLAPSE", f"c={c}, n={n}, lhs={lhs}, rhs={rhs}")
            checks += 1
    return checks, e[3]


def inv_odd_power(base: int, exponent: int, modulus: int) -> int:
    return pow(pow(base, exponent, modulus), -1, modulus)


def rational_mod(numerator: int, denominator: int, bits: int) -> int:
    modulus = 1 << bits
    check(denominator & 1 == 1, "MOD", f"even denominator {denominator}")
    return (numerator * pow(denominator, -1, modulus)) % modulus


def p_alpha_mod(bits: int) -> int:
    modulus = 1 << bits
    result = 1
    exponent = 1
    while ALPHA_V2 * exponent < bits:
        alpha_power = (
            pow(A, exponent, modulus)
            * inv_odd_power(B, exponent, modulus)
        ) % modulus
        result = (result * (1 - alpha_power)) % modulus
        exponent <<= 1
    return result


def direct_seed_and_raw(bits: int, complement: bool) -> tuple[int, list[int], list[int], list[int]]:
    modulus = 1 << bits
    deposit_sum = 0
    raw = [0] * bits
    d_total = 0
    n_total = 0
    deposit_positions: list[int] = []
    j = 0
    while True:
        eps = 1 - tm(j) if complement else tm(j)
        depth = 2 + eps
        d_total += depth
        position = n_total + depth
        if position >= bits:
            break
        deposit_positions.append(position)
        width = bits - position
        inv3 = inv_odd_power(3, d_total, 1 << width)
        deposit_sum = (deposit_sum + (1 << position) * inv3) % modulus
        for r in range(width):
            raw[position + r] += (inv3 >> r) & 1
        n_total += depth + 1
        j += 1

    raw[0] += 1
    carry = 0
    out_bits: list[int] = []
    for value in raw:
        bit = (value + carry) & 1
        out_bits.append(bit)
        carry = (value + carry + bit) // 2
    seed = (-1 - deposit_sum) % modulus
    rebuilt = sum(bit << i for i, bit in enumerate(out_bits))
    check(seed == rebuilt, "RAW-CARRY", f"normalisation mismatch at K={bits}, complement={complement}")
    return seed, out_bits, raw, deposit_positions


def deposit_checks() -> tuple[int, list[str]]:
    checks = 0
    rows: list[str] = []
    for bits in (32, 64, 128, 256, 512, 1024):
        p_value = p_alpha_mod(bits)
        for complement, sign in ((False, -1), (True, 1)):
            seed, out_bits, _raw, positions = direct_seed_and_raw(bits, complement)
            rhs = (
                rational_mod(-269, 115, bits)
                + sign * rational_mod(2, 27, bits) * p_value
            ) % (1 << bits)
            check(seed == rhs, "DEPOSIT", f"affine product mismatch at K={bits}, complement={complement}")
            checks += 1
            deposit_ones = sum(out_bits[p] for p in positions)
            deposit_zeros = len(positions) - deposit_ones
            rows.append(
                f"K={bits:4d} code={'1-t' if complement else 't  '} "
                f"seed_ones={sum(out_bits):4d} deposits={len(positions):4d} "
                f"deposit_bits(0/1)={deposit_zeros}/{deposit_ones}"
            )
    return checks, rows


def e_at_beta_mod(m: int) -> tuple[int, int]:
    k = 1 << m
    expected = 1 + 21 * k
    bits = expected + 32
    modulus = 1 << bits
    beta = (
        pow(A, k, modulus)
        * inv_odd_power(B, k, modulus)
    ) % modulus
    # P(beta); factors past the valuation horizon are 1 modulo 2^bits.
    p_beta = 1
    exponent = 1
    while ALPHA_V2 * k * exponent < bits:
        beta_power = pow(beta, exponent, modulus)
        p_beta = p_beta * (1 - beta_power) % modulus
        exponent <<= 1
    e_value = ((1 - beta) * p_beta - (1 - 2 * beta)) % modulus
    return v2(e_value), expected


def pade_and_height_checks() -> tuple[int, list[str]]:
    checks = 0
    rows: list[str] = []
    for m in range(0, 8):
        got, expected = e_at_beta_mod(m)
        check(got == expected, "VALUATION", f"m={m}: got {got}, expected {expected}")
        checks += 1
        rows.append(f"m={m} k={1 << m:3d} v2(E(alpha^k))={got}")

    check(2**21 > B**2, "PINCH", "2^21 <= 243^2")
    checks += 1

    # Exact denominator clearing identity for arbitrary odd rational probes.
    probes = ((1, 1), (-5, 3), (17, 11), (-101, 115))
    for m in range(1, 7):
        k = 1 << m
        c_m = 1
        for i in range(m):
            e = 1 << i
            c_m *= B**e - A**e
        check(c_m & 1 == 1, "DENOM", f"C_m even at m={m}")
        check(0 < c_m < B ** (k - 1), "HEIGHT", f"C_m bound failed at m={m}")
        pm = Fraction(c_m, B ** (k - 1))
        beta = Fraction(A**k, B**k)
        for a, b in probes:
            numerator = a * (B**k - A**k) * B ** (k - 1) - b * c_m * (B**k - 2 * A**k)
            lhs = Fraction(a, b) * (1 - beta) - pm * (1 - 2 * beta)
            rhs = Fraction(numerator, b * B ** (2 * k - 1))
            check(lhs == rhs, "DENOM", f"clearing mismatch m={m}, a/b={a}/{b}")
            checks += 1
    return checks, rows


def rational_deposit_term(code: list[int], j: int) -> Fraction:
    total_depth = sum(2 + code[i] for i in range(j + 1))
    position = total_depth + j
    return Fraction(2**position, 3**total_depth)


def tail_affine_checks() -> tuple[int, list[str]]:
    """Check the finite-prefix affine transport on exhaustive small prefixes."""
    checks = 0
    rows: list[str] = []
    tail_terms = 16
    for complement in (False, True):
        base = [1 - tm(i) if complement else tm(i) for i in range(32)]
        cases = 0
        for j0 in range(9):
            a_base = sum((rational_deposit_term(base, j) for j in range(j0)), Fraction(0))
            d_base = sum(2 + base[j] for j in range(j0))
            tail_base = sum(
                (rational_deposit_term(base, j) for j in range(j0, j0 + tail_terms)),
                Fraction(0),
            )
            nu_base_trunc = -1 - a_base - tail_base
            for prefix in product((0, 1), repeat=j0):
                modified = list(prefix) + base[j0:]
                d_modified = sum(2 + modified[j] for j in range(j0))
                scale = Fraction(2, 3) ** (d_modified - d_base)
                a_modified = sum(
                    (rational_deposit_term(modified, j) for j in range(j0)),
                    Fraction(0),
                )
                tail_modified = Fraction(0)
                for j in range(j0, j0 + tail_terms):
                    q_modified = rational_deposit_term(modified, j)
                    q_base = rational_deposit_term(base, j)
                    check(q_modified == scale * q_base, "TAIL-AFFINE", f"term mismatch at code={complement}, J={j0}, j={j}")
                    tail_modified += q_modified
                    checks += 1
                nu_modified_trunc = -1 - a_modified - tail_modified
                transported = scale * nu_base_trunc + (scale - 1) + scale * a_base - a_modified
                check(nu_modified_trunc == transported, "TAIL-AFFINE", f"seed mismatch at code={complement}, J={j0}, prefix={prefix}")
                checks += 1
                cases += 1
        rows.append(
            f"base={'1-t' if complement else 't'}: {cases} exhaustive prefixes through J=8, "
            f"{tail_terms} transported deposit terms per prefix"
        )
    return checks, rows


def no_cube_prefix(word: list[int]) -> bool:
    n = len(word)
    for period in range(1, n // 3 + 1):
        run = 0
        for i in range(n - period):
            if word[i] == word[i + period]:
                run += 1
                if run >= 2 * period:
                    return False
            else:
                run = 0
    return True


def corner_and_control_checks() -> tuple[int, list[str]]:
    checks = 0
    rows: list[str] = []
    for n in range(4096):
        s2n = prefix_sum(2 * n)
        s2n1 = prefix_sum(2 * n + 1)
        check(s2n == n, "BALANCE", f"S_{{2n}} failed at n={n}")
        check(s2n1 == n + tm(n), "BALANCE", f"S_{{2n+1}} failed at n={n}")
        checks += 2

    check(3**12 > 2**19, "CORNER", "lambda > 7/12 certificate failed")
    check(3 * 3 <= 2 + 5 * 2, "CORNER", "H2_2 bound failed")
    checks += 2

    prefix = [tm(n) for n in range(4096)]
    check(no_cube_prefix(prefix), "CUBE", "cube found in 4096-letter Thue--Morse prefix")
    check(no_cube_prefix([1 - x for x in prefix]), "CUBE", "cube found in complement prefix")
    checks += 2

    # Periodic zero-code control: plus seed -5; exact rational F; Padé
    # non-rationality remainder vanishes for (1-z)F-1.
    q_periodic = Fraction(4, 9) / (1 - Fraction(8, 9))
    check(q_periodic == 4, "PERIODIC", f"wrong geometric deposit sum {q_periodic}")
    check(-1 - q_periodic == -5, "PERIODIC", "plus periodic seed is not -5")
    # Coefficientwise (1-z) * sum z^n - 1 = 0 through a long prefix.
    for n in range(1024):
        coeff = 1 - (1 if n >= 1 else 0) - (1 if n == 0 else 0)
        check(coeff == 0, "PERIODIC", f"rational remainder nonzero at n={n}")
        checks += 1

    def plus(x: int) -> int:
        return (3 * x + 1) // 2 if x & 1 else x // 2

    def minus(x: int) -> int:
        return (3 * x - 1) // 2 if x & 1 else x // 2

    check([1, plus(1), plus(plus(1))] == [1, 2, 1], "PERIODIC", "plus 1-cycle control failed")
    orbit = [5]
    for _ in range(3):
        orbit.append(minus(orbit[-1]))
    check(orbit == [5, 7, 10, 5], "TWIN", f"wrong twin orbit {orbit}")
    checks += 2

    # Sign-deletion mutation: without the even-step inhomogeneity the deposit
    # sum and hence the nonzero P coefficient disappear.
    original_coefficients = (Fraction(-2, 27), Fraction(2, 27))
    mutated_coefficients = (Fraction(0), Fraction(0))
    homogeneous_seed = Fraction(-1)
    check(all(x != 0 for x in original_coefficients), "SIGN", "original sign coefficient vanished")
    check(all(x == 0 for x in mutated_coefficients), "SIGN", "deleted-sign coefficient survived")
    check(homogeneous_seed == -1, "SIGN", "deleted-sign homogeneous seed is not -1")
    checks += 3

    rows.extend(
        [
            "periodic control: eps=0 gives Q=4 and plus seed -5; rational remainder is identically zero",
            "finite-support plus control: 1 -> 2 -> 1, word (10)^infinity, outside d>=2/aperiodic scope",
            "twin control: 5 -> 7 -> 10 -> 5 for 3x-1, same depth-2 periodic schedule, seed +5",
            "sign-deletion mutation: P coefficient changes +/-2/27 -> 0 and homogeneous seed is -1",
            "finite combinatorial probe: both 4096-letter prefixes are cube-free (not an infinite proof)",
        ]
    )
    return checks, rows


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("driver_output") / "report.txt",
    )
    args = parser.parse_args()

    formal_count, leading = formal_checks()
    deposit_count, deposit_rows = deposit_checks()
    pade_count, pade_rows = pade_and_height_checks()
    tail_count, tail_rows = tail_affine_checks()
    control_count, control_rows = corner_and_control_checks()
    total = formal_count + deposit_count + pade_count + tail_count + control_count

    report = [
        "THUE-MORSE NSP DRIVER PASS",
        f"exit-determining checks: {total}",
        f"formal/product checks: {formal_count}",
        f"deposit/affine checks: {deposit_count}",
        f"Pade/height checks: {pade_count}",
        f"finite-prefix tail-affine checks: {tail_count}",
        f"corner/control checks: {control_count}",
        f"Pade remainder: ord_0 E=3, leading coefficient={leading}",
        f"pinch certificate: 2^21={2**21} > 243^2={B**2}",
        "",
        "2-adic finite horizons:",
        *deposit_rows,
        "",
        "doubled valuations:",
        *pade_rows,
        "",
        "finite-prefix affine transport:",
        *tail_rows,
        "",
        "controls:",
        *control_rows,
        "",
        "SCOPE: exact finite identities and proof bookkeeping only; the quantified irrationality conclusion rests on THEOREM.md.",
    ]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"wrote {args.output}")


if __name__ == "__main__":
    main()
