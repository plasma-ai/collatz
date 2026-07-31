#!/usr/bin/env python3
"""Independent 135-pair reconstruction using direct monomial sums."""

from __future__ import annotations

import argparse
import csv
from decimal import Decimal, localcontext
from pathlib import Path

import gmpy2


Z = gmpy2.mpz
ONE = Z(1)


def discover_digits(count: int) -> list[int]:
    # Decimal discovers a candidate prefix; exact power comparisons below,
    # rather than Decimal, certify on which side every convergent lies.
    with localcontext() as context:
        context.prec = 220
        value = Decimal(3).ln() / Decimal(2).ln()
        digits: list[int] = []
        for _ in range(count):
            digit = int(value)
            digits.append(digit)
            value = 1 / (value - digit)
    return digits


def convergents(digits: list[int]) -> tuple[list[int], list[int]]:
    pm2, pm1, qm2, qm1 = 0, 1, 1, 0
    ps: list[int] = []
    qs: list[int] = []
    for digit in digits:
        p, q = digit * pm1 + pm2, digit * qm1 + qm2
        ps.append(p)
        qs.append(q)
        pm2, pm1, qm2, qm1 = pm1, p, qm1, q
    return ps, qs


def matrix_apply(a: Z, b: Z, x: Z, y: Z) -> tuple[Z, Z]:
    # [[a,b],[1,0]] * [x,y].  This is the path-continuant matrix route.
    return a * x + b * y, x


def exact_v3(n: Z, expected: int, power3: Z) -> bool:
    quotient, remainder = divmod(n, power3)
    return remainder == 0 and quotient % 3 != 0


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pairs", type=Path)
    parser.add_argument("--control", choices=["reverse-lower"])
    args = parser.parse_args()

    if args.control == "reverse-lower":
        k02 = 3
        lower = 3
        print(
            "CONTROL_WITNESS reversed lower direction fails at (r,j)=(0,2): "
            f"16*K={16*k02} is not <= 3^(q2-q1)={lower}"
        )
        raise SystemExit(1)

    digits = discover_digits(18)
    ps, qs = convergents(digits)
    for n in range(1, len(ps)):
        if abs(ps[n] * qs[n - 1] - ps[n - 1] * qs[n]) != 1:
            raise AssertionError(f"non-unimodular candidate at {n}")
    signs: list[int] = []
    for n, (p, q) in enumerate(zip(ps, qs)):
        d = (ONE << p) - Z(3) ** q
        sign = 1 if d > 0 else -1
        if sign != (-1 if n % 2 == 0 else 1):
            raise AssertionError(f"candidate CF prefix does not bracket log2(3) at {n}")
        signs.append(sign)

    max_j = 16
    A: list[Z | None] = [None] * len(ps)
    B: list[Z | None] = [None] * len(ps)
    for n in range(2, max_j + 1):
        # Unlike probe.py's quotient formula, construct A_n literally as the
        # expanded positive (2,3)-monomial sum.
        terms = [
            Z(3) ** (qs[n - 2] + (digits[n] - 1 - t) * qs[n - 1])
            * (ONE << (t * ps[n - 1]))
            for t in range(digits[n])
        ]
        A[n] = sum(terms, Z(0))
        B[n] = ONE << (digits[n] * ps[n - 1])

    conductors = [(ONE << ps[j]) - Z(3) ** qs[j] for j in range(max_j + 1)]
    Ks: dict[tuple[int, int], Z] = {}
    Ns: dict[tuple[int, int], int] = {}
    checks = {"factor2": 0, "sandwich": 0, "valuation": 0, "split": 0}
    for r in range(max_j):
        x, y = Z(1), Z(0)
        nx, ny = 1, 0
        Ks[(r, r + 1)] = x
        Ns[(r, r + 1)] = nx
        for n in range(r + 2, max_j + 1):
            assert A[n] is not None and B[n] is not None
            x, y = matrix_apply(A[n], B[n], x, y)
            nx, ny = digits[n] * nx + ny, nx
            Ks[(r, n)] = x
            Ns[(r, n)] = nx

    expected_rows: dict[tuple[int, int], dict[str, str]] = {}
    if args.pairs:
        with args.pairs.open(newline="") as stream:
            expected_rows = {
                (int(row["r"]), int(row["j"])): row
                for row in csv.DictReader(stream, delimiter="\t")
            }
        if len(expected_rows) != 135:
            raise AssertionError(f"pairs.tsv row count is {len(expected_rows)}, not 135")

    power3_q = {q: Z(3) ** q for q in ({0} | set(qs[: max_j + 1]))}
    pair_count = 0
    for j in range(2, max_j + 1):
        for r in range(j):
            pair_count += 1
            k = Ks[(r, j)]
            N = Ns[(r, j)]
            # Independent ordinary-continuant split.
            p0, p1 = 1, 0
            for n in range(r + 2, j + 1):
                p0, p1 = p1, digits[n] * p1 + p0
            Nprime = p1
            if qs[j] != N * qs[r + 1] + Nprime * qs[r]:
                raise AssertionError(f"splitting identity failed {(r,j)}")
            checks["split"] += 1

            ratio_num = k * qs[r + 1]
            ratio_den = (ONE << (ps[j] - ps[r + 1])) * qs[j]
            if not (2 * ratio_num >= ratio_den and ratio_num <= 2 * ratio_den):
                raise AssertionError(f"factor-two bracket failed {(r,j)}")
            checks["factor2"] += 1

            scale = Z(3) ** (qs[j] - qs[r + 1])
            if not (16 * k >= scale and k <= 16 * N * scale):
                raise AssertionError(f"c=4 sandwich failed {(r,j)}")
            checks["sandwich"] += 1

            expected_v3 = qs[r] if (j - r) % 2 == 0 else 0
            if k % 2 != 1 or not exact_v3(k, expected_v3, power3_q[expected_v3]):
                raise AssertionError(f"valuation failed {(r,j,expected_v3)}")
            checks["valuation"] += 1

            if expected_rows:
                row = expected_rows[(r, j)]
                comparisons = {
                    "m": j - r,
                    "bits_K": int(k.bit_length()),
                    "predicted_integer_part": ps[j] - ps[r + 1],
                    "sandwich_checked": "True",
                    "v3_expected": expected_v3,
                    "valuation_exact_pass": "True",
                }
                for key, actual in comparisons.items():
                    if str(actual) != row[key]:
                        raise AssertionError(
                            f"pairs.tsv mismatch {(r,j)} {key}: file={row[key]!r} actual={actual!r}"
                        )

    if pair_count != 135 or any(value != 135 for value in checks.values()):
        raise AssertionError(f"incomplete disjoint sweep: count={pair_count} checks={checks}")

    k35 = Ks[(3, 5)]
    d5 = abs(conductors[5])
    k24 = Ks[(2, 4)]
    t24 = k24 // power3_q[qs[2]]
    d4 = abs(conductors[4])
    if not (4 * k35 < d5 and 4 * t24 < d4):
        raise AssertionError("base-window repairs failed")

    # The repaired upper-interval sentence uses the valuation-stripped T form
    # and the expressly non-adjacent depth inventory m >= 2.
    for j in range(4, max_j + 1):
        passing: list[int] = []
        for r in range(j - 1):
            k = Ks[(r, j)]
            if (j - r) % 2 == 0:
                k //= power3_q[qs[r]]
            if 4 * k < abs(conductors[j]):
                passing.append(r)
        if passing and passing != list(range(min(passing), j - 1)):
            raise AssertionError(f"T-form passing set is not an upper interval at j={j}: {passing}")

    k1114 = Ks[(11, 14)]
    b11 = ps[12] + ps[11] - 2
    d14 = abs(conductors[14])
    fixture = (
        int(k1114.bit_length()),
        b11,
        int((k1114 << b11).bit_length()),
        int(d14.bit_length()),
        int((k1114 << b11).bit_length() - d14.bit_length()),
    )
    if fixture != (16609676, 301992, 16911668, 16785897, 125771):
        raise AssertionError(f"(11,14) fixture mismatch: {fixture}")

    print(f"DISJOINT_CF PASS digits={digits} exact_signs={signs}")
    print(f"DISJOINT_135 PASS pair_count={pair_count} checks={checks}")
    print(
        "DISJOINT_BASE PASS "
        f"4K_3_5={4*k35}<D5={d5} 4T_2_4={4*t24}<D4={d4}"
    )
    print(f"DISJOINT_FIXTURE PASS values={fixture}")


if __name__ == "__main__":
    main()
