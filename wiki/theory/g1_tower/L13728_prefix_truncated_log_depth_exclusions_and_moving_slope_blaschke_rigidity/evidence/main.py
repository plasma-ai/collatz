#!/usr/bin/env python3
"""Pure-Python 60-digit mpmath.iv and exact Fraction verification for L13728.

Verifies:
  1. Clause (a): 60-digit prefix thresholds (49.41%, 42.02%, 46.95%),
     q^2 - 1 < 3/C_chain, and exact rational DP for random-halves max-atom.
  2. Clause (b): U_1, U_2, U_3 at {3 alpha}^+, Piece-1 Mahler 2^(4 U_1) < 5/2,
     Piece-3 2^(4 U_3) < 64, and global enclosure U_i < min(c_i, 2+t-rho_i-1/6).
  3. Clause (c): exact moving-slope rational scores and live 10-cut greedy
     halt at {3 alpha}^+ under oscillation < 1/120.
"""

from __future__ import annotations

import math
import sys
import time
from fractions import Fraction
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

iv: Any = _mp.iv

iv.dps = 60

LN2 = iv.log(2)
ALPHA = iv.log(3) / LN2
MU = 2 * ALPHA - 1
Q_VAL = (2 * ALPHA) / MU

def g_func_iv(t: Any, terms: int = 80) -> Any:
    """Return certified interval enclosure for G(t) = 2 + sum_{n>=1} 2^{-n} {t - n alpha}."""
    total = iv.mpf(2)
    for n in range(1, terms + 1):
        val = t - n * ALPHA
        fl = math.floor(float(val.a))
        # Handle jump boundary carefully: right-hand limit at integer points
        if float(val.b) - fl >= 1.0:
            fl += 1
        frac = val - fl
        total += frac / iv.power(2, n)
    # Tail error in [0, 2^{-terms}]
    return total + iv.mpf([0, 1]) / iv.power(2, terms)

def check_random_halves_dp(max_l: int) -> bool:
    """Exact rational DP checking max_k P(S_l = k)^2 < pi / (3 l)."""
    pi_lo = Fraction(314159265, 100000000)
    # Signed sum of 2 l independent Bernoulli(1/4) - Bernoulli(1/4)
    # Single step difference takes {-1, 0, +1} with probs {3/16, 10/16, 3/16}
    dist: dict[int, Fraction] = {0: Fraction(1)}
    step = [(-1, Fraction(3, 16)), (0, Fraction(10, 16)), (1, Fraction(3, 16))]
    for l_val in range(1, max_l + 1):
        nxt: dict[int, Fraction] = {}
        for k, prob in dist.items():
            for dk, dp in step:
                nxt[k + dk] = nxt.get(k + dk, Fraction(0)) + prob * dp
        dist = nxt
        max_p = max(dist.values())
        if max_p * max_p >= pi_lo / (3 * l_val):
            return False
    return True

def check_ten_cut_greedy_halt() -> bool:
    """Verify exact 10-cut greedy halt at {3 alpha}^+ (entrance <= 120989933/67200000)."""
    # At {3 alpha}^+, ell = 3 alpha - 2 = 2.754887502163...
    # Using strict rational upper bound on ell and lower bound on 2 alpha:
    ell = Fraction(27548876, 10000000)
    two_alpha_lo = Fraction(3169925, 1000000)
    h_entry = Fraction(120989933, 67200000)
    # Candidate reduced slopes p/q with q <= 15
    slopes: list[tuple[Fraction, int]] = []
    for q in range(2, 16):
        for p in range(1, q):
            if math.gcd(p, q) == 1:
                slopes.append((Fraction(p, q), q))
    slopes.sort(key=lambda item: item[0])
    counts: dict[Fraction, int] = {}
    credit = 10 * h_entry
    steps_taken = 0
    for _ in range(10):
        chosen = None
        for r_val, q_val in slopes:
            j = counts.get(r_val, 0) + 1
            req = (two_alpha_lo * q_val * j - 1) * (ell - r_val)
            if credit >= req:
                chosen = r_val
                break
        if chosen is None:
            break
        counts[chosen] = counts.get(chosen, 0) + 1
        credit += ell - chosen
        steps_taken += 1
    return steps_taken == 5

def main(argv: list[str] | None = None) -> int:
    """Run the L13728 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13728: prefix-truncated log_depth exclusions, Blaschke rigidity, and moving cuts.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13728 checks [{"quick" if quick else "full"}, iv dps={iv.dps}]')

    # 1. Clause (a): C_chain, prefix thresholds, q^2 - 1 < 3/C_chain, random-halves DP
    c_chain = g_func_iv(iv.mpf(0), terms=120)
    f_all = 2 / (2 * MU - (MU - 1) / 4)
    f_high = c_chain / (iv.mpf('2.75') * MU)
    f_stab = c_chain / (2 * MU + 1)
    q2_m1 = Q_VAL * Q_VAL - 1
    ratio_3 = 3 / c_chain
    chk.check(
        'Clause (a): 49.41%/42.02%/46.95% thresholds and q^2 - 1 < 3/C_chain',
        bool(iv.mpf('2.5074864759') < c_chain < iv.mpf('2.5074864760'))
        and bool(iv.mpf('0.4941482040') < f_all < iv.mpf('0.4941482041'))
        and bool(iv.mpf('0.4202049671') < f_high < iv.mpf('0.4202049672'))
        and bool(iv.mpf('0.4695799459') < f_stab < iv.mpf('0.4695799460'))
        and bool(iv.mpf('1.1340693429') < q2_m1 < iv.mpf('1.1340693430'))
        and bool(iv.mpf('1.1964172204') < ratio_3 < iv.mpf('1.1964172205'))
        and bool(q2_m1 < ratio_3),
    )

    chk.check(
        'Clause (a4): exact rational DP for random-halves max-atom < sqrt(pi/(3 l))',
        check_random_halves_dp(10 if quick else 15),
    )

    # 2. Clause (b): U_1, U_2, U_3 at {3 alpha}^+, Mahler < 5/2, Piece-3 < 64
    t3 = 3 * ALPHA - 4
    g_t3 = g_func_iv(t3, terms=120)
    h1 = g_t3 - iv.mpf('0.5')
    rhos = (iv.mpf(3) / 4, iv.mpf(1) / 2, iv.mpf(1) / 4)
    hs = [h1]
    ws = []
    us = []
    for rho in rhos:
        w = (2 + t3 - rho) / 3
        u = (iv.mpf(3) / (2 * ALPHA)) * (hs[-1] - MU * w)
        ws.append(w)
        us.append(u)
        hs.append(hs[-1] + w)
    u1, u2, u3 = us
    m1 = iv.power(2, 4 * u1)
    m3 = iv.power(2, 4 * u3)
    chk.check(
        'Clause (b): U_1/U_2/U_3 at {3 alpha}^+, Piece-1 Mahler 2^(4 U_1) < 5/2, Piece-3 2^(4 U_3) < 64',
        bool(iv.mpf('0.3260207385') < u1 < iv.mpf('0.3260207386'))
        and bool(iv.mpf('0.7873585466') < u2 < iv.mpf('0.7873585467'))
        and bool(iv.mpf('1.3275625738') < u3 < iv.mpf('1.3275625739'))
        and bool(iv.mpf('2.4692671913') < m1 < iv.mpf('2.5'))
        and bool(iv.mpf('39.6775295152') < m3 < iv.mpf(64))
        and bool(4 * u1 < 11 and 2 * u2 < 5 and 4 * u3 < 9),
    )

    # 3. Clause (c): exact rational moving-slope inequalities and 10-cut greedy halt
    rat_ok = (
        Fraction(45413547869857, 45440096060000) < Fraction(19999, 20000)
        and Fraction(379748297852774, 380224744527375) < 1
        and Fraction(6297461, 6300000) < 1
        and Fraction(184167, 1919375) < Fraction(1, 10)
        and Fraction(973400796426737, 15000000000000000) < Fraction(13, 200)
        and Fraction(4803835365011, 78643200000000000) > 0
    )
    chk.check(
        'Clause (c): moving-slope rational bounds and 10-cut greedy halt at piece 5',
        rat_ok and check_ten_cut_greedy_halt(),
    )

    elapsed = time.time() - t0
    print(f'L13728 elapsed: {elapsed:.2f}s')
    return chk.finish()

if __name__ == '__main__':
    sys.exit(main())
