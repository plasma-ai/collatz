#!/usr/bin/env python3
"""Exact sign certificate for the route's window inequality (author check).

The inequality is Rochev 2011, Theorem 1.1, equation (1.13), specialized
to the two Tschakaloff values in R1(a):

    Lambda < (2d/3 + alpha)/(2d/3 - gamma).

Here d=1, m=2, s_1=s_2=1, hence s=2, alpha=5/24,
beta=7/54, and gamma=beta+Z(4,3)+Z(4,4).  No floating-point
operation participates in a decision.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction as F
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("window_falsifier_results.json"),
    )
    args = parser.parse_args()

    d = 1
    m = 2
    s1 = s2 = 1
    s = s1 + s2
    alpha = (F(2 * s, 1) + F(1, d)) / (6 * s * s)
    # Rochev (1.9), P(y)=p*y^d branch.  The fraction bar is verified
    # visually on the preserved primary page 179.
    beta = F(2 * s, 1) + F(3, 1)   # numerator of Rochev (1.10)
    beta /= 6 * (F(s, 1) + 1) ** 2
    assert alpha == F(5, 24)
    assert beta == F(7, 54)

    # Elementary rigorous upper bounds for the two positive Z terms.
    # pi^2 > 9.  For decreasing f, sum_{n>=0} f(n) is at most
    # f(0)+int_0^infty f(x)dx.  Thus
    # Z(4,3) < (1/9+1/12)/9 = 7/324 and
    # Z(4,4) < (1/16+1/16)/9 = 1/72.
    z43_upper = F(7, 324)
    z44_upper = F(1, 72)
    gamma_lower = beta
    gamma_upper = beta + z43_upper + z44_upper
    assert 0 < gamma_lower < gamma_upper < F(2, 3)

    numerator = F(2 * d, 3) + alpha  # 7/8
    # gamma>beta implies 2/3-gamma < 2/3-beta = 29/54.
    threshold_lower = numerator / (F(2 * d, 3) - beta)
    assert threshold_lower == F(189, 116)

    c, h = 30, 1
    # Lambda < log_2(3) < 8/5, certified by 3^5 < 2^8.
    lambda_upper = F(8, 5)
    power_certificate = pow(3, 5) < pow(2, 8)
    assert power_certificate

    # The decisive exponent in Rochev's proof is
    # E = 2d/3 + alpha - (2d/3-gamma)*Lambda.
    # Use gamma>beta and Lambda<8/5; this gives a strict exact lower bound.
    exponent_lower = (
        numerator - (F(2 * d, 3) - beta) * lambda_upper
    )
    assert exponent_lower == F(17, 1080) > 0
    assert lambda_upper < threshold_lower

    # Equivalent exact tau-coordinate certificate.  Gamma>beta gives
    # tau0<(2/3-beta)/(7/8)=116/189, while log_2(3)<8/5 gives the
    # corridor lower edge 1/log_2(3)>5/8.
    tau0_upper_from_beta = (F(2 * d, 3) - beta) / numerator
    corridor_tau_lower_lower = F(5, 8)
    assert tau0_upper_from_beta == F(116, 189)
    assert tau0_upper_from_beta < corridor_tau_lower_lower

    # With the full dividend deleted, tau0=16/21.  The exact inequality
    # 2^21<3^16 says 1/log_2(3)<16/21, so a nonempty corridor segment is
    # then lost.
    dividend_drop_tau0 = F(16, 21)
    dividend_drop_loses_corridor_certificate = pow(2, 21) < pow(3, 16)
    assert dividend_drop_loses_corridor_certificate
    day_one_tau_upper = F(31, 30) / F(3, 2)  # log_2(3)>3/2 from 3^2>2^3.
    day_one_drop_certificate = pow(3, 2) > pow(2, 3)
    assert day_one_drop_certificate
    assert day_one_tau_upper == F(31, 45) < dividend_drop_tau0

    # Content-coupled negative controls.
    drop_mpoint_alpha_lower = (
        F(2 * d, 3) - (F(2 * d, 3) - beta) * lambda_upper
    )
    mutation_drop_mpoint_alpha_fires = drop_mpoint_alpha_lower <= 0
    mutation_reverse_window_orientation_fires = not (
        lambda_upper > threshold_lower
    )
    assert mutation_drop_mpoint_alpha_fires
    assert mutation_reverse_window_orientation_fires

    payload = {
        "scope": {
            "source": "Rochev 2011 Theorem 1.1, equations (1.8)-(1.13)",
            "specialization": {
                "P": "y",
                "Q": "1",
                "d": d,
                "m": m,
                "s1": s1,
                "s2": s2,
                "place": "2-adic",
                "c": c,
                "h": h,
            },
        },
        "exact_constants": {
            "alpha": str(alpha),
            "beta": str(beta),
            "gamma_lower": str(gamma_lower),
            "gamma_upper": str(gamma_upper),
            "threshold_strict_lower": str(threshold_lower),
            "lambda_strict_upper": str(lambda_upper),
            "decisive_exponent_strict_lower": str(exponent_lower),
            "tau0_strict_upper_from_beta": str(tau0_upper_from_beta),
            "corridor_tau_strict_lower_from_3^5_lt_2^8": str(
                corridor_tau_lower_lower
            ),
            "dividend_drop_tau0": str(dividend_drop_tau0),
            "day_one_tau_strict_upper_from_3^2_gt_2^3": str(
                day_one_tau_upper
            ),
        },
        "certificates": {
            "3^5_lt_2^8": power_certificate,
            "3^2_gt_2^3": day_one_drop_certificate,
            "2^21_lt_3^16": dividend_drop_loses_corridor_certificate,
            "gamma_interval_inside_(0,2/3)": True,
            "lambda_lt_threshold": True,
            "tau0_lt_corridor_by_rational_chain": True,
            "dividend_drop_excludes_day_one": True,
        },
        "mutations": {
            "drop_mpoint_alpha_fires": mutation_drop_mpoint_alpha_fires,
            "reverse_window_orientation_fires": (
                mutation_reverse_window_orientation_fires
            ),
        },
        "verdict": (
            "PASS: (c,h)=(30,1) satisfies the p-adic two-point Hankel "
            "window by a strict exponent margin > 17/1080."
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(json.dumps(payload, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
