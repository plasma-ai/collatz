#!/usr/bin/env python3
"""Integer certificates for the exceptional-theta seam in Corollary B.

This does not numerically decide any equality.  It checks the four integer
power inequalities used in ../corollary_chain_audit.md.  There, with

    mu = log_2(3), R = 19*mu - 29, theta = log_10(R),

the equality F_theta(10) = 9 is algebraic from the definition of theta.
"""

import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent

checks = {
    # 19*mu > 30, hence R > 1.
    "R_gt_1__3pow19_gt_2pow30": 3**19 > 2**30,
    # 57*mu < 91, hence R < 4/3.
    "R_lt_4over3__3pow57_lt_2pow91": 3**57 < 2**91,
    # (4/3)^8 < 10, hence theta < 1/8.
    "four_thirds_pow8_lt_10": 4**8 < 10 * 3**8,
    # log_2(9/8) > 1/8.
    "alpha_gt_1over8": 9**8 > 2 * 8**8,
}

mu = math.log2(3)
R = 19 * mu - 29
theta = math.log(R, 10)
alpha = math.log2(9 / 8)
x0 = (theta / alpha) ** (1 / (1 - theta))
F10 = (10**theta + (2 - mu) * 10) / (mu - 1)

result = {
    "checks": checks,
    "all_integer_certificates_pass": all(checks.values()),
    "orientation_only_not_used_as_certification": {
        "R": R,
        "theta": theta,
        "alpha": alpha,
        "x0": x0,
        "J0": max(2, math.ceil(x0) + 1),
        "F_theta_10": F10,
    },
}

(HERE / "exceptional_theta.json").write_text(
    json.dumps(result, indent=2, sort_keys=True) + "\n"
)
print(json.dumps(result, sort_keys=True))
raise SystemExit(0 if result["all_integer_certificates_pass"] else 1)
