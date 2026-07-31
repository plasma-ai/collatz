#!/usr/bin/env python3
"""Reach separation for LEDGER-CENSUS, with a correctly calibrated probe.

`ledger_census.py`'s section 6 used a crude "did the partial sum grow by
50% over a 10x longer run" test.  That threshold is wrong: at
s*c = 0.9975 the series diverges like n^{0.0025}/0.0025, which grows by
only ~21% per decade.  The probe's verdict rows are therefore discarded
and replaced here; the identity checks in that script are unaffected.

Correct discriminator: for sum_j a_j with a_j >= 0, the dyadic block sums
S_m = sum_{n in [2^m, 2^{m+1})} a_j tend to 0 for a convergent series and
stay bounded away from 0 for these power-law divergent ones.  Both
behaviours are read off directly.

The band case needs no probe at all and is stated analytically:
rho_j = c log2 j gives sum_j 2^{-s rho_j} = sum_j j^{-sc}, divergent iff
s*c <= 1, so a band-locked word is excluded iff some s > beta has
s < 1/c, i.e. iff c < 1/beta.  Exactly the strip.
"""

from __future__ import annotations

import json
import math
import sys
from fractions import Fraction

BETA = Fraction(138, 139)
S = Fraction(1391, 1400)  # 138/139 < S < 1

PROFILES = {
    # rho_j = log2 j on even j, rho_j = j on odd j.  NO envelope O(j^c)
    # exists (odd indices have exponential height), so the inherited
    # envelope criterion is silent; the summability form must decide.
    "half_density_dips_no_envelope": lambda j: (
        math.log2(j + 2) if j % 2 == 0 else float(j)
    ),
    # the attack's witness (5): rho_j = log2 j at powers of two, 2log2 j else
    "attack_witness_profile_5": lambda j: (
        math.log2(j + 2) if (j & (j - 1)) == 0 else 2 * math.log2(j + 2)
    ),
    # control: a genuinely convergent ledger far above the strip
    "control_rho_j_equals_j": lambda j: float(j),
}

rows = []
for name, rho in PROFILES.items():
    blocks = []
    for m in range(4, 22):
        lo, hi = 1 << m, 1 << (m + 1)
        blocks.append(sum(2.0 ** (-float(S) * rho(j)) for j in range(lo, hi)))
    first, last = blocks[0], blocks[-1]
    rows.append(
        {
            "profile": name,
            "s": str(S),
            "dyadic_block_sums_m=4,10,16,21": [
                blocks[0], blocks[6], blocks[12], blocks[17]
            ],
            "block_sum_ratio_last_over_first": last / first if first else None,
            "block_sums_tend_to_zero": last < first * 1e-3,
            "verdict": "converges (invisible to LEDGER-CENSUS)"
            if last < first * 1e-3
            else "diverges (EXCLUDED by LEDGER-CENSUS)",
        }
    )

analytic_band = []
for c in ("1.004", "1.007", "1.0072", "1.0073", "1.009", "2"):
    cf = Fraction(c)
    analytic_band.append(
        {
            "c": c,
            "1/c": float(1 / cf),
            "beta": str(BETA),
            "excluded_iff_c_lt_1_over_beta": cf < 1 / BETA,
            "old_strip_c_lt_200_over_199": cf < Fraction(200, 199),
        }
    )

json.dump(
    {
        "non_band_probe": rows,
        "band_analytic": analytic_band,
        "new_critical_exponent": str(1 / BETA),
        "old_critical_exponent": "200/199",
    },
    sys.stdout,
    indent=2,
)
print()
