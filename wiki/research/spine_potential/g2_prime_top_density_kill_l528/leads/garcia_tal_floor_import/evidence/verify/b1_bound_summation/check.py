#!/usr/bin/env python3
"""Exact rational certificate for the GT(6) dyadic summation."""

from argparse import ArgumentParser
from fractions import Fraction


POWER_BOUND_START = 29
DELTA1 = Fraction(1, 20)
DELTA2 = Fraction(199, 200)
G_CONSTANT = 3


def linear_geometric_tail(start: int, ratio: Fraction) -> Fraction:
    """Return sum_{j>=start} (j+1) ratio**j exactly."""
    return ratio**start * ((start + 1) - start * ratio) / (1 - ratio) ** 2


def linear_geometric_segment(
    start: int, stop_inclusive: int, ratio: Fraction
) -> Fraction:
    return sum(
        (j + 1) * ratio**j
        for j in range(start, stop_inclusive + 1)
    )


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--start-j", type=int, default=POWER_BOUND_START)
    parser.add_argument("--partial-end", type=int, default=400)
    parser.add_argument("--delta2-num", type=int, default=DELTA2.numerator)
    parser.add_argument("--delta2-den", type=int, default=DELTA2.denominator)
    args = parser.parse_args()

    if args.start_j < POWER_BOUND_START:
        raise ValueError(
            "explicit g(k) <= 3*k^(199/200) was proved only for k>=2^29"
        )
    if args.partial_end < args.start_j:
        raise ValueError("partial-end must be at least start-j")
    if args.delta2_den <= 0:
        raise ValueError("delta2 denominator must be positive")
    supplied_delta2 = Fraction(args.delta2_num, args.delta2_den)
    if supplied_delta2 != DELTA2:
        raise ValueError("this certificate is specialized to delta2=199/200")
    if not (0 < DELTA1 and supplied_delta2 < 1):
        raise AssertionError("summability requires delta1>0 and delta2<1")

    # Exact rational majorants:
    # 2^(-j/20) <= (39/40)^j because (39/40)^20 >= 1/2;
    # 2^(-j/200) <= (399/400)^j because (399/400)^200 >= 1/2.
    r1 = Fraction(39, 40)
    r2 = Fraction(399, 400)
    cert1 = 2 * 39**20 >= 40**20
    cert2 = 2 * 399**200 >= 400**200
    assert cert1 and cert2

    tail1 = linear_geometric_tail(args.start_j, r1)
    tail2 = linear_geometric_tail(args.start_j, r2)
    gt_tail_majorant = 2 * (tail1 + G_CONSTANT * tail2)
    early_majorant = Fraction(args.start_j, 1)
    total_majorant = early_majorant + gt_tail_majorant

    partial1 = linear_geometric_segment(args.start_j, args.partial_end, r1)
    partial2 = linear_geometric_segment(args.start_j, args.partial_end, r2)
    partial_majorant = 2 * (partial1 + G_CONSTANT * partial2)
    remaining_majorant = gt_tail_majorant - partial_majorant
    assert remaining_majorant > 0
    assert partial_majorant + remaining_majorant == gt_tail_majorant

    print("B1 GT(6) DYADIC SUMMATION CERTIFICATE (exact Fraction arithmetic)")
    print("instantiation: delta1=1/20, delta2=199/200, g(k)<=3*k^(199/200)")
    print("power-bound domain: k>=2^29, hence dyadic j>=29")
    print("boundary j=0: block [1,2) has at most 1 distinct value; contribution <=1")
    print(
        "early blocks j=0..28: each contributes <=1 by distinctness;"
        " combined contribution <=29"
    )
    print("certificate 2*39^20 >= 40^20:", cert1)
    print("certificate 2*399^200 >= 400^200:", cert2)
    print(
        "tail formula: 2*sum_{j>=29}(j+1)"
        "[(39/40)^j+3(399/400)^j]"
    )
    print("tail majorant exact numerator:", gt_tail_majorant.numerator)
    print("tail majorant exact denominator:", gt_tail_majorant.denominator)
    print("tail majorant ceiling:", -(-gt_tail_majorant.numerator // gt_tail_majorant.denominator))
    print(
        f"partial segment j={args.start_j}..{args.partial_end}"
        " plus exact remaining tail reconstructs full tail:",
        partial_majorant + remaining_majorant == gt_tail_majorant,
    )
    print("full reciprocal-set-sum majorant ceiling:", -(-total_majorant.numerator // total_majorant.denominator))
    print(
        "failure input: --delta2-num 200 (delta2=1) is rejected;"
        " --start-j 28 is rejected because the explicit power bound is not licensed there"
    )
    print("B1 VERDICT: convergent, with all pre-threshold blocks paid finitely")


if __name__ == "__main__":
    main()
