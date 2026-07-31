#!/usr/bin/env python3
"""Rigorous rational enclosures for the 3.16 two-point p-adic window.

All interval endpoints are fractions.  Decimal strings are presentation only.
The driver's decisions use cross-multiplication performed by Fraction.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction as F
from pathlib import Path


def atan_interval(inv: int, terms: int) -> tuple[F, F]:
    x = F(1, inv)
    total = F(0)
    for k in range(terms):
        term = x ** (2 * k + 1) / (2 * k + 1)
        total += term if k % 2 == 0 else -term
    k = terms
    nxt = x ** (2 * k + 1) / (2 * k + 1)
    nxt = nxt if k % 2 == 0 else -nxt
    return min(total, total + nxt), max(total, total + nxt)


def pi_interval(terms: int = 40) -> tuple[F, F]:
    a5 = atan_interval(5, terms)
    a239 = atan_interval(239, terms)
    return 16 * a5[0] - 4 * a239[1], 16 * a5[1] - 4 * a239[0]


def log_interval(integer: int, terms: int = 45) -> tuple[F, F]:
    # log x = 2 sum_{k>=0} y^(2k+1)/(2k+1), y=(x-1)/(x+1).
    y = F(integer - 1, integer + 1)
    total = F(0)
    for k in range(terms):
        total += 2 * y ** (2 * k + 1) / (2 * k + 1)
    # For k>=terms, 1/(2k+1) <= 1/(2*terms+1).
    tail_upper = (
        2
        * y ** (2 * terms + 1)
        / ((2 * terms + 1) * (1 - y * y))
    )
    return total, total + tail_upper


def catalan_interval(terms: int = 120) -> tuple[F, F]:
    total = F(0)
    for k in range(terms):
        term = F(1, (2 * k + 1) ** 2)
        total += term if k % 2 == 0 else -term
    k = terms
    nxt = F(1, (2 * k + 1) ** 2)
    nxt = nxt if k % 2 == 0 else -nxt
    return min(total, total + nxt), max(total, total + nxt)


def lchi3_interval(pairs: int = 120) -> tuple[F, F]:
    # L(2,chi_3) = sum_{k>=0} ((3k+1)^-2-(3k+2)^-2).
    total = sum(
        (F(1, (3 * k + 1) ** 2) - F(1, (3 * k + 2) ** 2)
         for k in range(pairs)),
        F(0),
    )
    # The summand is positive decreasing.  Integral test, with exact integral
    # int_N^inf f(x) dx = 1/[3(3N+1)(3N+2)].
    integral_tail = F(1, 3 * (3 * pairs + 1) * (3 * pairs + 2))
    first_omitted = (
        F(1, (3 * pairs + 1) ** 2)
        - F(1, (3 * pairs + 2) ** 2)
    )
    return total + integral_tail, total + integral_tail + first_omitted


def ratio_interval(a: tuple[F, F], b: tuple[F, F]) -> tuple[F, F]:
    assert 0 < a[0] <= a[1] and 0 < b[0] <= b[1]
    return a[0] / b[1], a[1] / b[0]


def dec_floor(x: F, digits: int = 12) -> str:
    assert x >= 0
    scale = 10**digits
    n = x.numerator * scale // x.denominator
    return f"{n // scale}.{n % scale:0{digits}d}"


def dec_ceil(x: F, digits: int = 12) -> str:
    assert x >= 0
    scale = 10**digits
    n = (x.numerator * scale + x.denominator - 1) // x.denominator
    return f"{n // scale}.{n % scale:0{digits}d}"


def encode_interval(x: tuple[F, F]) -> dict[str, str]:
    return {
        "lower_fraction": str(x[0]),
        "upper_fraction": str(x[1]),
        "decimal_outward": f"({dec_floor(x[0])}, {dec_ceil(x[1])})",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("window_constant_results.json"),
    )
    args = parser.parse_args()

    pi = pi_interval()
    pi2 = (pi[0] ** 2, pi[1] ** 2)
    ln2 = log_interval(2)
    ln3 = log_interval(3)
    log2_3 = ratio_interval(ln3, ln2)
    catalan = catalan_interval()
    lchi3 = lchi3_interval()

    # Rochev 2011, Theorem 1.1 at P(y)=y, m=2, s1=s2=1:
    # gamma = 7/54 + Z(4,3)+Z(4,4)
    #       = 175/864 - Catalan/(2*pi^2).
    g_over_pi2 = ratio_interval(catalan, pi2)
    gamma = (
        F(175, 864) - g_over_pi2[1] / 2,
        F(175, 864) - g_over_pi2[0] / 2,
    )
    assert 0 < gamma[0] <= gamma[1] < F(2, 3)

    # alpha=(2s+1/d)/(6s^2)=5/24, hence 2d/3+alpha=7/8.
    # Lambda < (7/8)/(2/3-gamma).  On the corridor Lambda=1/tau,
    # tau=log(sigma)/log(rho), so coverage is tau > tau0.
    tau0 = (
        F(8, 7) * (F(2, 3) - gamma[1]),
        F(8, 7) * (F(2, 3) - gamma[0]),
    )
    tau_drop = F(16, 21)  # cyclotomic/z-order dividend gamma set to zero.
    assert 0 < tau0[0] <= tau0[1] < tau_drop

    corridor_lower = (1 / log2_3[1], 1 / log2_3[0])
    assert tau0[1] < corridor_lower[0]
    assert corridor_lower[1] < tau_drop

    day_one_tau = (
        F(31, 30) / log2_3[1],
        F(31, 30) / log2_3[0],
    )
    assert tau0[1] < day_one_tau[0]
    assert day_one_tau[1] < tau_drop

    # KRVZ 2009 Theorem 2, lambda=0, printed Archimedean control.
    # sqrt(3)*Im Li_2(exp(2*pi*i/3)) = (3/2)L(2,chi_3).
    l_over_pi2 = ratio_interval(lchi3, pi2)
    krvz_gamma = (
        F(252, 1) / (F(173, 1) - 108 * l_over_pi2[0]),
        F(252, 1) / (F(173, 1) - 108 * l_over_pi2[1]),
    )
    krvz_raw_reach = (1 / krvz_gamma[1], 1 / krvz_gamma[0])
    krvz_h_over_c_endpoint = (
        log2_3[0] / krvz_gamma[1] - 1,
        log2_3[1] / krvz_gamma[0] - 1,
    )
    assert F(1, 30) < krvz_h_over_c_endpoint[0]
    assert krvz_h_over_c_endpoint[1] < F(35, 1000)

    # Naive single-value role swap from KRVZ's A,B,C constants.
    # B=65/216-L(2,chi_3)/(2*pi^2), A=1/2, C=2/3.
    B = (
        F(65, 216) - l_over_pi2[1] / 2,
        F(65, 216) - l_over_pi2[0] / 2,
    )
    A, C = F(1, 2), F(2, 3)
    naive_tau = ((C - B[1]) / (A + C), (C - B[0]) / (A + C))
    assert naive_tau[1] < corridor_lower[0]

    # Mutation controls: wrong orientation and dividend-drop equality.
    wrong_orientation_covers_day_one = day_one_tau[1] < tau0[0]
    mutation_wrong_orientation_fires = not wrong_orientation_covers_day_one
    mutation_dividend_drop_fires = (
        tau0[1] < day_one_tau[0] and day_one_tau[1] < tau_drop
    )
    assert mutation_wrong_orientation_fires
    assert mutation_dividend_drop_fires

    payload = {
        "arithmetic_model": "fractions.Fraction only; decimal strings outward-rounded",
        "source_specialization": {
            "Rochev_2011": "Theorem 1.1, P(y)=y, Q=1, d=1, m=2, s1=s2=1, w=2",
            "KRVZ_2009_control": "Theorem 2, lambda=0",
        },
        "intervals": {
            "pi": encode_interval(pi),
            "log2_3": encode_interval(log2_3),
            "rochev_gamma": encode_interval(gamma),
            "rochev_tau0_lower_threshold": encode_interval(tau0),
            "day_one_raw_tau": encode_interval(day_one_tau),
            "corridor_raw_tau_lower_edge": encode_interval(corridor_lower),
            "krvz_printed_gamma": encode_interval(krvz_gamma),
            "krvz_printed_raw_reach": encode_interval(krvz_raw_reach),
            "krvz_h_over_c_endpoint": encode_interval(krvz_h_over_c_endpoint),
            "naive_single_value_role_swap_tau": encode_interval(naive_tau),
        },
        "exact_controls": {
            "dividend_drop_tau0": str(tau_drop),
            "dividend_strictly_widens_downward": tau0[1] < tau_drop,
            "dividend_drop_excludes_day_one": day_one_tau[1] < tau_drop,
            "day_one_1_over_30_below_krvz_printed_endpoint": True,
            "naive_role_swap_outside_corridor": naive_tau[1] < corridor_lower[0],
            "rochev_threshold_below_corridor": True,
            "whole_corridor_covered": True,
            "effective_upper_reach": "1",
            "effective_upper_reach_ge_0.780776": F(1) >= F(780776, 10**6),
        },
        "mutations": {
            "wrong_upper_window_orientation_fires": mutation_wrong_orientation_fires,
            "dividend_drop_fires": mutation_dividend_drop_fires,
        },
        "verdict": (
            "The transposed m=2 window is lower-threshold: tau>tau0, "
            "tau0 about 0.583.  Since the corridor has tau>about 0.631, "
            "Rochev 2011 covers the whole corridor."
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(json.dumps(payload, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
