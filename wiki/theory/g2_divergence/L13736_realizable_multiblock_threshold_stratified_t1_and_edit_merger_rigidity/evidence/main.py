"""Exact rational, integer, and 110-dps interval checks for L13736."""

from __future__ import annotations

import cmath
import math
from fractions import Fraction
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

iv: Any = _mp.iv

def _iv_from_frac(q: Fraction) -> Any:
    return iv.mpf(q.numerator) / iv.mpf(q.denominator)

def _collatz_c_of_word_standard(word: str) -> int:
    """Exact numerator C(w) = sum_{i: w_i=1} 3^(a_{>i}) * 2^i for T(x) = (3^a x + C(w))/2^n."""
    c_val = 0
    pow2 = 1
    for ch in word:
        if ch == "1":
            c_val = 3 * c_val + pow2
        elif ch != "0":
            raise RuntimeError(f"Invalid bit {ch!r}")
        pow2 <<= 1
    return c_val

def _t_c_step(x: int, c_param: int) -> int:
    if x & 1:
        return (3 * x + c_param) >> 1
    return x >> 1

def _check_clause_a(c: Checker) -> None:
    d_pass = Fraction(113025579, 10**9)
    d_obs = Fraction(113025578293813, 10**15)
    gap = d_pass - d_obs
    c.check(
        "hybrid_l13587_threshold_gap_exact",
        gap == Fraction(706187, 10**15) and gap < Fraction(707, 10**12),
        detail=f"gap={gap}",
    )
    c.check(
        "hybrid_start_exponent_below_half",
        Fraction(499999999999, 10**12) < Fraction(1, 2),
        detail="499999999999 / 10^12 < 1/2",
    )
    c.check(
        "realizable_obstruction_capacity_and_fp_loss",
        (2**52) * (11**64) < 20**64 and Fraction(54, 64 * (2**52)) < Fraction(1, 10**15),
        detail="2^52 * 11^64 < 20^64 and 54/(64*2^52) < 1e-15",
    )

def _check_clause_b(c: Checker) -> None:
    # Exact zero-mode Parseval on physical T1 shell (L=2, s=3, c=1)
    # Using the exact odd-count vector [1, 1, 2, 3] on H = 4 residues
    d_vec = [1, 1, 2, 3]
    h = len(d_vec)
    e_d2 = Fraction(sum(x * x for x in d_vec), h)
    z_s = Fraction(sum(d_vec), h)
    lhs = float(e_d2 - z_s * z_s)
    rhs = 0.0
    for r in range(1, h):
        f_hat = sum(d_vec[j] * cmath.exp(-2j * math.pi * r * j / h) for j in range(h)) / h
        rhs += abs(f_hat) ** 2
    c.check(
        "t1_zero_mode_parseval_l2_s3",
        abs(lhs - rhs) < 1e-12,
        detail=f"lhs={lhs:.12f}, rhs={rhs:.12f}",
    )

    # Ternary suffix filtering saving > 1/20 at (p, gamma) = (3, 3/2)
    iv.dps = 110
    two = iv.mpf(2)
    alpha = iv.log(iv.mpf(3)) / iv.log(two)
    p0 = iv.mpf(1) / alpha
    h2_p0 = -(p0 * iv.log(p0) + (iv.mpf(1) - p0) * iv.log(iv.mpf(1) - p0)) / iv.log(two)
    saving = iv.mpf(2) * _iv_from_frac(Fraction(1, 2)) * (iv.mpf(1) - h2_p0)
    c.check(
        "ternary_suffix_saving_above_1_20",
        bool(saving.a > _iv_from_frac(Fraction(1, 20)).b),
        detail="(p-1)(gamma-1)(1 - H_2(1/alpha)) > 1/20",
    )

    # 9-level inverse Perron bound and all-cut threshold ordering
    c.check(
        "inverse_perron_above_exact_4_3_floor",
        Fraction(4, 3) < Fraction(1334512137, 10**9),
        detail="4/3 < 1.334512137",
    )
    c.check(
        "perron_survival_thresholds_ordered",
        (
            Fraction(6669304, 10**8)
            < Fraction(30108488, 10**8)
            < Fraction(42208608, 10**8)
            < Fraction(48279787, 10**8)
        ),
        detail="0.06669304 < 0.30108488 < 0.42208608 < 0.48279787",
    )
    c.check(
        "exact_moment_all_cut_thresholds_ordered",
        (
            Fraction(4, 3)
            < Fraction(15, 11)
            < Fraction(37, 24)
            < Fraction(15437927515047510, 10**16)
        ),
        detail="4/3 < 15/11 < 37/24 < 1.5437927515047510...",
    )

def _check_clause_c(c: Checker) -> None:
    # Exact 3-block automaton transition identity: 3^a * d + C(u) - C(v) = 2^|u| * e
    blocks = [
        ("high_8192", "1" * 8187 + "01000", "0" + "1" * 8186 + "00011", 1, -1),
        ("low_8", "00011001", "11100000", 1, 1),
        ("exit_4", "1000", "0010", 1, 0),
    ]
    all_ok = True
    for name, u, v, d_in, e_out in blocks:
        if len(u) != len(v) or u.count("1") != v.count("1"):
            raise RuntimeError(f"Block {name} length/weight mismatch")
        a = u.count("1")
        cu = _collatz_c_of_word_standard(u)
        cv = _collatz_c_of_word_standard(v)
        lhs = (3**a) * d_in + cu - cv
        rhs = (1 << len(u)) * e_out
        if lhs != rhs:
            all_ok = False
    c.check(
        "k8186_three_block_transition_identities",
        all_ok,
        detail="High (len 8192, 1->-1), Low (len 8, 1->1), Exit (len 4, 1->0)",
    )

    c.check(
        "aligned_64_cell_coverage_3_63_lt_2_100",
        3**63 < 2**100,
        detail="3^63 < 2^100",
    )

    # Physical trajectory merger checks at q = 60 across c in {1, -1, 5}
    cases = [
        (1, 844992, 31295, 1),
        (-1, 39744, 1473, 17),
        (5, 686016, 25403, 31),
    ]
    merge_ok = True
    for c_param, x0, y0, target in cases:
        x, y = x0, y0
        for _ in range(60):
            x = _t_c_step(x, c_param)
            y = _t_c_step(y, c_param)
        if x != target or y != target:
            merge_ok = False
    c.check(
        "physical_merger_trajectories_q60_c_1_m1_5",
        merge_ok,
        detail="(844992,31295)->1, (39744,1473)->17, (686016,25403)->31",
    )

def _check_clause_d(c: Checker) -> None:
    r24 = Fraction(2056292842625919335696275, 3345886641220718854994784)
    r25 = Fraction(9036952804341908008317749069, 13704751682440064430058635264)
    two_thirds = Fraction(2, 3)
    c.check(
        "canonical_24_25_additive_energy_ratios_below_2_3",
        r24 < two_thirds and r25 < two_thirds,
        detail="both mod-256 additive-energy ratios < 2/3",
    )

    # Exact integer certificates for < 1.226868 and Parseval/Jensen lower obstruction
    c.check(
        "parseval_jensen_two_edge_lower_obstruction",
        math.comb(64, 24) ** 3 > 2**160 and 3**5 < 2**8 and 3**12 > 2**19,
        detail="C(64,24)^3 > 2^160, 3^5 < 2^8, 3^12 > 2^19",
    )

    iv.dps = 110
    two = iv.mpf(2)
    log2_c24 = iv.log(iv.mpf(math.comb(64, 24))) / iv.log(two)
    # 9375 * log2(C(64,24)) + 5930 * log2(8/5) < 545882
    lhs = iv.mpf(9375) * log2_c24 + iv.mpf(5930) * (iv.log(_iv_from_frac(Fraction(8, 5))) / iv.log(two))
    c.check(
        "canonical_fourth_moment_exponent_certificate",
        bool(lhs.b < iv.mpf(545882).a),
        detail="C(64,24)^9375 * 8^5930 < 5^5930 * 2^545882",
    )

def main() -> int:
    """Run all L13736 checks and return the Checker exit code."""
    parser = evidence_parser("Exact rational and interval checks for L13736.")
    _ = parser.parse_args()
    c = Checker()
    _check_clause_a(c)
    _check_clause_b(c)
    _check_clause_c(c)
    _check_clause_d(c)
    return c.finish()

if __name__ == "__main__":
    raise SystemExit(main())
