#!/usr/bin/env python3
"""Evidence for L144 (ancestry-rate recomputation).

What this checks
----------------
1. TABLES from the congruence definition, derived independently per
   sign: at k = 3, eps = +1 the live set is {2, 8, 11, 17, 20, 26}
   with determined classes (1, 5, 7, 2, 4, 8) mod 9, the six lift
   trios partition U27, and the unit clause bites exactly on
   {5, 14, 23} (labels == 2 mod 3 with 3 | c: no O-edge). The
   negation gauge a -> -a mod 27 carries the (-1)-live set onto the
   (+1)-live set -- checked on the finished tables, never used to
   build them.
2. BRACKETS (i): for each k and each sign, a floor certificate
   (positive rational u with F(u) >= r_lo u, exact) and a ceiling
   certificate (valid lift selection sigma and positive rational v
   with M_sigma v <= r_hi v, exact), NESTED inside the statement's
   pinned brackets [L, H]/10^9 -- so rho*(k, eps) in [L, H]/10^9 is
   certified per sign. The evidence's own 10^-9-grid pins agree
   between the signs as integers at every level.
3. GAMMA POWER CHECKS (ii): gamma_3 in (0.3868, 0.3869) both signs
   via rho_lo^10000 > 2^3868 and rho_hi^10000 < 2^3869 on the
   pinned grid rationals (pure bigint); gamma_5 in (0.4068, 0.4069)
   the same way (consumed by the calibration comparison of 5).
4. LADDER (iii): strict rise pin_hi(k) < pin_lo(k+1) for k = 2, 3, 4
   as integer comparisons, and rho_hi(5)^16 < 2^7 certifying
   gamma_5 < 7/16.
5. LANDSCAPE (iv), level 3, both signs: an exact ceiling certificate
   for EVERY one of the 729 selections (max over them bounds the
   friendliest Perron from above) and an exact floor certificate for
   the float sweep's argmax (bounding it from below); power checks
   pin the friendliest exponent in (0.4612, 0.4614). Calibration:
   from the certified exponent bounds, adversary cost at level 3
   (>= 4612 - 3869 mils) strictly exceeds the k = 3..5 ladder gain
   (<= 4069 - 3868 mils). The lower landscape half -- every
   selection's Perron >= rho* -- is Lemma 2 of the proof page, not a
   computation.

Exact integer/Fraction arithmetic in every check; floats only in
the searches that produce candidate vectors and selections.
Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.2 s (--quick: tables + k = 2, 3 brackets + gamma_3),
~2.5 s (default = full: all levels, ladder, and the 729-selection
landscape certified exactly at both signs).
"""

from __future__ import annotations

import sys
from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser

# ------------------------------------------------------------- tables

# Statement pins: rho*(k, eps) in [L, H]/10^9, same integers per sign.
PINS = {
    2: (1249851588, 1249851590),
    3: (1307498761, 1307498765),
    4: (1321567143, 1321567147),
    5: (1325820562, 1325820568),
}


def units(k: int) -> list[int]:
    """Return sorted unit residues mod 3^k."""
    return [a for a in range(1, 3**k) if a % 3 != 0]


def derive_tables(
    k: int, eps: int
) -> tuple[dict[int, int], dict[int, bool], dict[int, list[int]]]:
    """Return level-k tables at sign eps from the congruence definition.

    Returns (e_map, live, lifts): E-edge a -> 2a mod 3^k; O-edge from
    a iff a == 2 eps (mod 3) and c = (2a - eps)/3 mod 3^(k-1) is a
    unit (the unit clause), with lift trio {c + t 3^(k-1)}.
    """
    m = 3**k
    e_map, live, lifts = {}, {}, {}
    for a in units(k):
        e_map[a] = 2 * a % m
        live[a] = False
        if (2 * a - eps) % 3 == 0:
            c = (2 * a - eps) // 3 % (m // 3)
            if c % 3 != 0:
                live[a] = True
                lifts[a] = [c + t * (m // 3) for t in range(3)]
    return e_map, live, lifts


# ------------------------------------------- certificates (all exact)


def f_min(
    u: dict[int, Fraction],
    e_map: dict[int, int],
    live: dict[int, bool],
    lifts: dict[int, list[int]],
) -> dict[int, Fraction]:
    """Evaluate the concave min-system F(u)(a) = u(2a) + [a live] min u(trio)."""
    return {
        a: u[e_map[a]] + (min(u[b] for b in lifts[a]) if live[a] else 0) for a in e_map
    }


def float_direction(
    e_map: dict[int, int],
    live: dict[int, bool],
    lifts: dict[int, list[int]],
    iters: int,
) -> dict[int, float]:
    """Run float value iteration on F to produce a candidate direction."""
    u = dict.fromkeys(e_map, 1.0)
    for _ in range(iters):
        w = {
            a: u[e_map[a]] + (min(u[b] for b in lifts[a]) if live[a] else 0.0)
            for a in e_map
        }
        mx = max(w.values())
        u = {a: w[a] / mx for a in e_map}
    return u


def floor_certificate(
    e_map: dict[int, int],
    live: dict[int, bool],
    lifts: dict[int, list[int]],
    u_float: dict[int, float],
    denom: int,
) -> Fraction:
    """Compute exact floor certificate r_lo = min F(u)/u (proof Lemma 1)."""
    u = {a: Fraction(max(1, round(u_float[a] * denom)), denom) for a in e_map}
    fu = f_min(u, e_map, live, lifts)
    r_lo = min(fu[a] / u[a] for a in e_map)
    if not all(fu[a] >= r_lo * u[a] for a in e_map):
        raise RuntimeError('exact floor certificate inequality failed')
    return r_lo


def matrix_apply(
    v: dict[int, Fraction],
    e_map: dict[int, int],
    live: dict[int, bool],
    sigma: dict[int, int],
) -> dict[int, Fraction]:
    """Evaluate (M_sigma v)(a) = v(2a) + [a live] v(sigma(a))."""
    return {a: v[e_map[a]] + (v[sigma[a]] if live[a] else 0) for a in e_map}


def perron_vector_float(
    e_map: dict[int, int],
    live: dict[int, bool],
    sigma: dict[int, int],
    iters: int,
) -> dict[int, float]:
    """Run float power iteration on M_sigma + I for a candidate Perron vector.

    The shift breaks the periodicity of the doubling permutation part while
    preserving eigenvectors.
    """
    v = dict.fromkeys(e_map, 1.0)
    for _ in range(iters):
        w = {a: v[a] + v[e_map[a]] + (v[sigma[a]] if live[a] else 0.0) for a in e_map}
        mx = max(w.values())
        v = {a: w[a] / mx for a in e_map}
    return v


def ceiling_certificate(
    e_map: dict[int, int],
    live: dict[int, bool],
    lifts: dict[int, list[int]],
    u_float: dict[int, float],
    denom: int,
    iters: int = 4000,
) -> Fraction:
    """Compute exact ceiling certificate via the active selection at u_float."""
    sigma = {a: min(lifts[a], key=lambda b: u_float[b]) for a in e_map if live[a]}
    v_f = perron_vector_float(e_map, live, sigma, iters)
    v = {a: Fraction(max(1, round(v_f[a] * denom)), denom) for a in e_map}
    mv = matrix_apply(v, e_map, live, sigma)
    r_hi = max(mv[a] / v[a] for a in e_map)
    if not all(mv[a] <= r_hi * v[a] for a in e_map):
        raise RuntimeError('exact ceiling certificate inequality failed')
    return r_hi


def bracket(
    k: int, eps: int, iters: int = 6000, denom: int = 10**12
) -> tuple[Fraction, Fraction]:
    """Compute two-sided exact bracket for rho*(k, eps), derived per sign."""
    e_map, live, lifts = derive_tables(k, eps)
    u_float = float_direction(e_map, live, lifts, iters)
    r_lo = floor_certificate(e_map, live, lifts, u_float, denom)
    r_hi = ceiling_certificate(e_map, live, lifts, u_float, denom)
    if r_lo > r_hi:
        raise RuntimeError(f'inverted exact bracket for k={k}, eps={eps}')
    return r_lo, r_hi


def grid_pin(r_lo: Fraction, r_hi: Fraction, grid: int = 10**9) -> tuple[int, int]:
    """Return integer pin (floor(grid * r_lo), ceil(grid * r_hi))."""
    lo = r_lo.numerator * grid // r_lo.denominator
    hi = -(-r_hi.numerator * grid // r_hi.denominator)
    if not (Fraction(lo, grid) <= r_lo and r_hi <= Fraction(hi, grid)):
        raise RuntimeError('integer grid pin failed exact enclosure')
    return lo, hi


def power_gap(rational: Fraction, mils: int, exponent: int = 10000) -> int:
    """Return sign of rational^exponent - 2^mils as exact bigint comparison.

    Returns +1 if rational^10000 > 2^mils (so log2 rational > mils/10000).
    """
    lhs = rational.numerator**exponent
    rhs = 2**mils * rational.denominator**exponent
    return (lhs > rhs) - (lhs < rhs)


# ---------------------------------------------------------- landscape


def landscape_level3(
    eps: int, checker: Checker, denom: int = 10**6
) -> tuple[Fraction, Fraction]:
    """Certify the friendliest of the 729 level-3 selections at sign eps."""
    e_map, live, lifts = derive_tables(3, eps)
    live_list = [a for a in e_map if live[a]]
    best_est: Fraction | None = None
    best_sigma: dict[int, int] | None = None
    hi_all = Fraction(0)
    for choice in product(range(3), repeat=len(live_list)):
        sigma = {a: lifts[a][t] for a, t in zip(live_list, choice)}
        v_f = perron_vector_float(e_map, live, sigma, 500)
        # exact ceiling for THIS selection (bounds its Perron above)
        v = {a: Fraction(max(1, round(v_f[a] * denom)), denom) for a in e_map}
        mv = matrix_apply(v, e_map, live, sigma)
        r_hi = max(mv[a] / v[a] for a in e_map)
        hi_all = max(hi_all, r_hi)
        est = min(mv[a] / v[a] for a in e_map)  # exact floor, same v
        if best_est is None or est > best_est:
            best_est, best_sigma = est, sigma
    if best_sigma is None:
        raise RuntimeError('no selection found in level-3 landscape')
    # exact floor for the argmax selection (CW lower form: M v >= r v
    # with v > 0 bounds its Perron from below), tighter vector
    v_f = perron_vector_float(e_map, live, best_sigma, 4000)
    v = {a: Fraction(max(1, round(v_f[a] * 10**9)), 10**9) for a in e_map}
    mv = matrix_apply(v, e_map, live, best_sigma)
    r_lo = min(mv[a] / v[a] for a in e_map)
    if not all(mv[a] >= r_lo * v[a] for a in e_map):
        raise RuntimeError('argmax exact floor certificate failed')
    checker.check(
        f'(iv) eps={eps:+d}: friendly floor <= 729-max ceiling (exact)',
        r_lo <= hi_all,
    )
    checker.check(
        f'(iv) eps={eps:+d}: friendliest exponent > 0.4612 '
        '(argmax floor^10000 > 2^4612)',
        power_gap(r_lo, 4612) > 0,
    )
    checker.check(
        f'(iv) eps={eps:+d}: friendliest exponent < 0.4614 '
        '(all-729 ceiling^10000 < 2^4614)',
        power_gap(hi_all, 4614) < 0,
    )
    return r_lo, hi_all


# --------------------------------------------------------------- main


def main() -> int:
    """Run all L144 verification checks."""
    arguments = evidence_parser(
        'Verify L144: level-k one-step ancestry-engine tables, '
        'two-sided exact Perron brackets k = 2..5 both signs nested '
        'in the statement pins, gamma power checks, ladder, and the '
        'level-3 selection landscape.'
    ).parse_args()
    checker = Checker()
    levels = (2, 3) if arguments.quick else (2, 3, 4, 5)

    # 1. tables (derived per sign; gauge checked on finished tables)
    e_map, live, lifts = derive_tables(3, +1)
    live_set = sorted(a for a in e_map if live[a])
    checker.check(
        'tables: k=3 eps=+1 live set is {2, 8, 11, 17, 20, 26}',
        live_set == [2, 8, 11, 17, 20, 26],
    )
    checker.check(
        'tables: determined classes mod 9 are (1, 5, 7, 2, 4, 8)',
        [(2 * a - 1) // 3 % 9 for a in live_set] == [1, 5, 7, 2, 4, 8],
    )
    checker.check(
        'tables: six lift trios partition U27',
        sorted(b for a in live_set for b in lifts[a]) == units(3),
    )
    checker.check(
        'tables: unit clause bites exactly on {5, 14, 23}',
        sorted(a for a in e_map if a % 3 == 2 and not live[a]) == [5, 14, 23],
    )
    _e2, live_m, _l2 = derive_tables(3, -1)
    checker.check(
        'tables: negation gauge carries (-1)-live onto (+1)-live '
        '(structural check on finished tables)',
        sorted(-a % 27 for a in _e2 if live_m[a]) == live_set,
    )

    # 2. brackets nested in the statement pins, per sign; own-pin
    #    integers identical between the signs
    grid = 10**9
    own_pins = {}
    for k in levels:
        for eps in (+1, -1):
            r_lo, r_hi = bracket(k, eps)
            pin_l, pin_h = PINS[k]
            checker.check(
                f'(i) k={k} eps={eps:+d}: certified bracket nested in '
                f'[{pin_l}, {pin_h}]/10^9',
                Fraction(pin_l, grid) <= r_lo <= r_hi <= Fraction(pin_h, grid),
            )
            own_pins[(k, eps)] = grid_pin(r_lo, r_hi)
    for k in levels:
        checker.check(
            f"(i) k={k}: evidence's own grid pins identical per sign",
            own_pins[(k, +1)] == own_pins[(k, -1)],
        )

    # 3. gamma power checks on the statement pins (pure bigint)
    for eps in (+1, -1):
        lo = Fraction(PINS[3][0], grid)
        hi = Fraction(PINS[3][1], grid)
        checker.check(
            f'(ii) eps={eps:+d}: gamma_3 > 0.3868 (lo^10000 > 2^3868)',
            power_gap(lo, 3868) > 0,
        )
        checker.check(
            f'(ii) eps={eps:+d}: gamma_3 < 0.3869 (hi^10000 < 2^3869)',
            power_gap(hi, 3869) < 0,
        )

    if not arguments.quick:
        # 4. ladder: strict rise + below the 7/16 line
        checker.check(
            '(iii) ladder strictly rising (pin_hi(k) < pin_lo(k+1), k = 2, 3, 4)',
            all(PINS[k][1] < PINS[k + 1][0] for k in (2, 3, 4)),
        )
        rho5_hi = Fraction(PINS[5][1], grid)
        checker.check(
            '(iii) gamma_5 < 7/16 (rho_hi(5)^16 < 2^7)',
            rho5_hi**16 < 2**7,
        )
        rho5_lo = Fraction(PINS[5][0], grid)
        checker.check(
            '(iii) gamma_5 > 0.4068 (lo^10000 > 2^4068)',
            power_gap(rho5_lo, 4068) > 0,
        )
        checker.check(
            '(iii) gamma_5 < 0.4069 (hi^10000 < 2^4069)',
            power_gap(rho5_hi, 4069) < 0,
        )

        # 5. landscape at level 3, both signs, certified exactly
        for eps in (+1, -1):
            landscape_level3(eps, checker)
        # calibration: adversary cost > ladder gain, off the certified
        # exponent bounds in mils (friendly > 4612, gamma_3 < 3869;
        # gamma_5 < 4069, gamma_3 > 3868)
        checker.check(
            '(iv) adversary cost at level 3 exceeds the k = 3..5 '
            'ladder gain (4612 - 3869 > 4069 - 3868 mils)',
            4612 - 3869 > 4069 - 3868,
        )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
