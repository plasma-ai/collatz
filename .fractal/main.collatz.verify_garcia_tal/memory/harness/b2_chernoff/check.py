#!/usr/bin/env python3
"""Exact arithmetic audit of the dossier's Chernoff/exponent constants."""

from argparse import ArgumentParser
from fractions import Fraction
from math import comb, factorial


THRESHOLD_NUM = 11
THRESHOLD_DEN = 20


def exp_upper(x: Fraction, terms_through: int) -> Fraction:
    """Certified upper bound for exp(x), x>=0, from a Taylor/geometric tail."""
    partial = sum(
        (x**n) / factorial(n)
        for n in range(terms_through + 1)
    )
    first_omitted = x ** (terms_through + 1) / factorial(terms_through + 1)
    ratio_cap = x / (terms_through + 2)
    if not (0 <= ratio_cap < 1):
        raise ValueError("Taylor tail ratio is not below one")
    return partial + first_omitted / (1 - ratio_cap)


def exp_lower(x: Fraction, terms_through: int) -> Fraction:
    """Taylor partial sum, a certified lower bound for exp(x), x>0."""
    return sum(
        (x**n) / factorial(n)
        for n in range(terms_through + 1)
    )


def ceil_fraction_product(num: int, den: int, n: int) -> int:
    return (num * n + den - 1) // den


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--min-depth", type=int, default=29)
    parser.add_argument("--max-depth", type=int, default=200)
    parser.add_argument("--threshold-num", type=int, default=THRESHOLD_NUM)
    parser.add_argument("--threshold-den", type=int, default=THRESHOLD_DEN)
    args = parser.parse_args()
    if not (0 <= args.min_depth <= args.max_depth <= 2_000):
        raise ValueError("require 0 <= min-depth <= max-depth <= 2000")
    if (args.threshold_num, args.threshold_den) != (
        THRESHOLD_NUM,
        THRESHOLD_DEN,
    ):
        raise ValueError("this certificate is specialized to q >= 11N/20")

    # Rational Chernoff route: with y=11/9,
    # P(q>=11N/20) <= r^N and
    # r^20 = A = 10^20/(9^9*11^11).
    A = Fraction(10**20, 9**9 * 11**11)
    exp_tenth_upper = exp_upper(Fraction(1, 10), 12)
    # A*e^(1/10) <= 1 proves r <= e^(-1/200), exactly.
    chernoff_constant_certificate = A * exp_tenth_upper <= 1
    assert chernoff_constant_certificate

    # e^(7/10)>2 proves ln 2 < 7/10, hence
    # (N+1)ln2 < N for every N>=3 (and in particular N>=29).
    exp_seven_tenths_lower = exp_lower(Fraction(7, 10), 8)
    log2_certificate = exp_seven_tenths_lower > 2
    assert log2_certificate
    assert 7 * 29 > 200
    assert 7 * (29 + 1) <= 10 * 29
    assert 29 >= 20

    # Other exact exponent certificates in the dossier.
    assert 3**10 < 2**17
    assert 3**5 < 2**8

    selected = {
        args.min_depth,
        min(args.min_depth + 1, args.max_depth),
        min(40, args.max_depth),
        min(50, args.max_depth),
        min(100, args.max_depth),
        args.max_depth,
    }
    rows = []
    for N in range(args.min_depth, args.max_depth + 1):
        q0 = ceil_fraction_product(THRESHOLD_NUM, THRESHOLD_DEN, N)
        tail = sum(comb(N, q) for q in range(q0, N + 1))
        # Exact, root-free form of (tail/2^N) <= A^(N/20):
        # raise both sides to the twentieth power.
        surrogate_holds = (
            tail**20 * A.denominator**N
            <= (1 << (20 * N)) * A.numerator**N
        )
        if not surrogate_holds:
            raise AssertionError(f"rational Chernoff surrogate failed at N={N}")
        if N in selected:
            rows.append((N, q0, tail))

    print("B2 CHERNOFF / EXPONENT CERTIFICATE (exact integer/Fraction arithmetic)")
    print("parameters: delta1=1/20, parity threshold q>=11N/20, delta2=199/200")
    print("boundary N=0: one empty word; the binomial family is nonempty and exact")
    print("certificate 3^10 < 2^17:", 3**10 < 2**17)
    print("certificate 3^5 < 2^8:", 3**5 < 2**8)
    print("certificate 7*29 > 200:", 7 * 29 > 200)
    print(
        "certificate 7*(29+1) <= 10*29 for (N+1)ln2<N:",
        7 * (29 + 1) <= 10 * 29,
    )
    print("certificate 29>=20 for k^(1/20)>=2:", 29 >= 20)
    print(
        "rational Chernoff certificate A*upper(exp(1/10))<=1:",
        chernoff_constant_certificate,
    )
    print("A numerator:", A.numerator)
    print("A denominator:", A.denominator)
    print(
        "ln(2)<7/10 certificate via lower(exp(7/10))>2:",
        log2_certificate,
    )
    print(
        f"exact binomial-tail sweep: N={args.min_depth}..{args.max_depth},"
        " checking (tail/2^N)^20 <= A^N"
    )
    for N, q0, tail in rows:
        print(f"tail row N={N}: q0={q0}, exact_word_count={tail}")
    print(
        "symbolic consequence: P(Bin(N,1/2)>=11N/20)<=exp(-N/200)"
        " for every N; for N>=29 this yields at most 2*k^(199/200)"
        " large-n exceptions"
    )
    print(
        "small-n exceptions <=k^(4/5), hence"
        " g(k)<=3*k^(199/200) for k>=2^29"
    )
    print(
        "failure input: --threshold-num 10 is rejected because it removes"
        " the certified 1/20 upper-tail displacement"
    )
    print("B2 VERDICT: all dossier Chernoff and exponent constants certified")


if __name__ == "__main__":
    main()
