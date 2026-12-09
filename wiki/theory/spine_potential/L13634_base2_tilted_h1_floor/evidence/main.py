"""Executable continuous 256-bit arb verification for L13634.

Verifies:
  1. Clause (a): exact zero-tolerance rational polynomial checks of
     F_(k,b)(z) >= F^(lb)(z; 1 - 1/k) for b in {1..4}, k in {1..4},
     z in {1/2, 3/4, 1, 3/2}, and independent cross-checks of the
     three-branch Legendre transform Phi(q_0; w) across all three regimes
     (z_c <= z_1, z_1 < z_c < z_2, and interior z_c >= z_2) plus two-sided
     straddling-ball enclosure soundness.
  2. Clause (b): Floor_2(2/5) enclosure and convexity chord bound
     Phi(q_0; w) <= (1 - w/2) H_2(q_0) with strict interior inequality.
  3. Clause (c): adaptive dyadic 256-bit flint.arb certifications across all
     w in [0, 1] at a_0 = 2/5, 173/400, 43250004/10^8, 43250005/10^8, 89/200.
"""

from __future__ import annotations

import math
from fractions import Fraction

import flint
from scipy.optimize import minimize_scalar

from tools import Checker, evidence_parser

flint.ctx.dps = 80
arb = flint.arb
ZERO = arb(0)
ONE = arb(1)
HALF = arb(1) / arb(2)
LN2 = arb(2).log()
ALPHA = arb(3).log() / LN2
P0 = ONE / ALPHA


def h2_arb_pt(x: flint.arb) -> flint.arb:
    """Exact binary entropy H_2(x) in 256-bit arb."""
    if x in (ZERO, ONE):
        return ZERO
    return -(x * x.log() + (ONE - x) * (ONE - x).log()) / LN2


def phi_tilted_arb(q0: flint.arb, w: flint.arb) -> flint.arb:
    """Certified two-sided 256-bit arb enclosure of Phi(q_0; w) for q_0 in (0, 1/2), w in [0, 1]."""
    if not (ZERO < q0 < HALF and ZERO <= w <= ONE):
        raise ValueError('phi_tilted_arb requires q0 in (0, 1/2) and w in [0, 1]')
    hq = h2_arb_pt(q0)
    if w == ZERO:
        return hq
    if w == ONE:
        return HALF * hq
    if not (ZERO < w < ONE):
        raise ValueError('phi_tilted_arb: non-exact w ball touches endpoint 0 or 1')
    z1 = q0 / (ONE - q0)
    z2 = z1.sqrt()
    c_w = (arb(2) ** w) - ONE
    if not (ZERO < c_w < ONE):
        raise RuntimeError('phi_tilted_arb: c_w ball exited (0, 1)')
    zc = c_w / (ONE + (ONE - c_w * c_w).sqrt())
    if not (ZERO < zc < ONE):
        raise RuntimeError('phi_tilted_arb: zc ball exited (0, 1)')
    if zc <= z1:
        return hq - HALF * w
    if zc >= z2:
        return HALF * hq
    if z1 < zc < z2:
        return HALF * (ONE + zc * zc).log() / LN2 - q0 * zc.log() / LN2
    # Branch-straddling ball: form a certified two-sided hull over every branch
    # whose domain intersects the ball (every branch formula is finite on 0 < zc < 1).
    candidates: list[flint.arb] = []
    if not (zc > z1):
        candidates.append(hq - HALF * w)
    if not (zc < z2):
        candidates.append(HALF * hq)
    if not (zc <= z1 or zc >= z2):
        candidates.append(HALF * (ONE + zc * zc).log() / LN2 - q0 * zc.log() / LN2)
    if not candidates:
        raise RuntimeError('phi_tilted_arb: no active branch candidate for ball')
    hull = candidates[0]
    for cand in candidates[1:]:
        hull = hull.union(cand)
    return hull


def check_clause_a_finite(chk: Checker) -> None:
    """Directly verify F_(k,b)(z) >= F^(lb)(z; 1 - 1/k) for b <= 4 and Phi cross-checks."""
    ok_lb = True
    for b in range(1, 5):
        n = 1 << b
        a_cnt: list[int] = []
        for x in range(n):
            v, c = x, 0
            for _ in range(b):
                if v & 1:
                    c += 1
                    v = (3 * v + 1) >> 1
                else:
                    v >>= 1
            a_cnt.append(c)
        for zf in (Fraction(1, 2), Fraction(3, 4), Fraction(1, 1), Fraction(3, 2)):
            wt = [zf**ai for ai in a_cnt]
            gam = [
                sum((wt[y] * wt[(y + d) % n] for y in range(n)), Fraction(0))
                for d in range(n)
            ]
            for k in (1, 2, 3, 4):
                ak = sum((g**k for g in gam), Fraction(0))
                # Exact zero-tolerance rational polynomial forms of Clause (a):
                #   diagonal:   A_(k,b)(z) > (1 + z^2)^(k b)
                #   mean-shift: 2^(b(k - 1)) A_(k,b)(z) >= (1 + z)^(2 k b)
                diag_ok = ak > (1 + zf * zf) ** (k * b)
                mean_ok = (1 << (b * (k - 1))) * ak >= (1 + zf) ** (2 * k * b)
                if not (diag_ok and mean_ok):
                    ok_lb = False
    chk.check(
        'Clause (a) exact zero-tolerance finite-b check F_(k,b)(z) >= F^(lb)(z; 1 - 1/k) for b<=4',
        ok_lb,
    )

    # Cross-check Phi(q0; w) across all three regimes (z_c <= z_1, z_1 < z_c < z_2,
    # and interior z_c >= z_2) against numerical minimization + strict convexity chord.
    # At a_0 = 2/5, exact thresholds are w_1 ~= 0.925484 and w_2 ~= 0.980490.
    a0_25 = arb(2) / arb(5)
    q0_25 = (P0 - a0_25) / (ONE - a0_25)
    hq_25 = h2_arb_pt(q0_25)
    z1_25 = q0_25 / (ONE - q0_25)
    z2_25 = z1_25.sqrt()
    q0_f = float(q0_25.mid())
    w_grid = (
        Fraction(0),
        Fraction(1, 5),
        Fraction(1, 2),
        Fraction(4, 5),
        Fraction(9, 10),
        Fraction(93, 100),
        Fraction(19, 20),
        Fraction(97, 100),
        Fraction(99, 100),
        Fraction(1),
    )
    phi_ok = True
    branch_hits = {'b1': 0, 'b2': 0, 'b3': 0}
    for wf_frac in w_grid:
        w_a = arb(wf_frac.numerator) / arb(wf_frac.denominator)
        w_f = float(wf_frac)
        val_arb = phi_tilted_arb(q0_25, w_a)
        if wf_frac in (Fraction(0), Fraction(1)):
            expected_end = hq_25 if wf_frac == 0 else HALF * hq_25
            if not (val_arb.contains(expected_end) and expected_end.contains(val_arb)):
                phi_ok = False
        else:
            # Strict convexity chord inequality for interior w in (0, 1) (zero tolerance)
            if not (val_arb < (ONE - HALF * w_a) * hq_25):
                phi_ok = False
            c_w = (arb(2) ** w_a) - ONE
            zc = c_w / (ONE + (ONE - c_w * c_w).sqrt())
            if zc <= z1_25:
                branch_hits['b1'] += 1
            elif z1_25 < zc < z2_25:
                branch_hits['b2'] += 1
                # Strict Legendre gap over max(H_2 - w/2, H_2/2) on the middle branch
                if not (val_arb > (hq_25 - HALF * w_a).max(HALF * hq_25)):
                    phi_ok = False
            elif zc >= z2_25:
                branch_hits['b3'] += 1
            else:
                phi_ok = False
        res = minimize_scalar(
            lambda u, wf=w_f: (
                max(
                    math.log2(1.0 + math.exp(u)) - 0.5 * wf,
                    0.5 * math.log2(1.0 + math.exp(2.0 * u)),
                )
                - q0_f * u / math.log(2.0)
            ),
            bounds=(-8.0, 4.0),
            method='bounded',
            options={'xatol': 1e-12},
        )
        if abs(float(val_arb.mid()) - float(res.fun)) > 1e-8:
            phi_ok = False

    # Verify two-sided soundness of phi_tilted_arb on a ball straddling w_1, and loud
    # failure on out-of-domain inputs.
    w1_exact = ((ONE + z1_25) ** 2 / (ONE + z1_25 * z1_25)).log() / LN2
    eps = arb(1) / arb(1000)
    w_straddle = (w1_exact - eps / arb(2)).union(w1_exact + eps)
    hull_val = phi_tilted_arb(q0_25, w_straddle)
    pt_lo = phi_tilted_arb(q0_25, w1_exact - eps / arb(4))
    pt_mid = phi_tilted_arb(q0_25, w1_exact + eps / arb(2))
    pt_hi = phi_tilted_arb(q0_25, w1_exact + eps)
    # hull_val must enclose both Branch-1 and Branch-2 points inside w_straddle
    straddle_ok = (
        hull_val.contains(pt_lo)
        and hull_val.contains(pt_mid)
        and hull_val.contains(pt_hi)
        and bool(pt_lo > pt_mid > pt_hi)
    )
    out_of_domain_raised = False
    try:
        phi_tilted_arb(q0_25, ZERO.union(arb(1) / arb(100)))
    except ValueError:
        out_of_domain_raised = True

    all_regimes_hit = (
        branch_hits['b1'] >= 1 and branch_hits['b2'] >= 1 and branch_hits['b3'] >= 1
    )
    floor2_25 = (ONE - a0_25) * hq_25 / (arb(2) - hq_25)
    chk.check(
        'Clause (a)-(b) Phi(q_0; w) 3-branch formula '
        f'(hits b1={branch_hits["b1"]}, b2={branch_hits["b2"]}, b3={branch_hits["b3"]}), '
        'straddling-ball enclosure, convexity chord, and Floor_2(2/5)',
        phi_ok
        and all_regimes_hit
        and straddle_ok
        and out_of_domain_raised
        and bool(arb('0.555421300378') < floor2_25 < arb('0.555421300379')),
    )


def certify_tilted_floor_for_a0(
    a0_frac: Fraction,
    lb_frac: Fraction,
    ub_frac: Fraction,
    w_wit_frac: Fraction,
) -> tuple[bool, int]:
    """Certify lb_frac < Floor_2^(tilt)(a0_frac) < ub_frac over all w in [0, 1]."""
    a0 = arb(a0_frac.numerator) / arb(a0_frac.denominator)
    q0 = (P0 - a0) / (ONE - a0)
    hq = h2_arb_pt(q0)
    g_a0 = (ONE - a0) * hq
    lb_arb = arb(lb_frac.numerator) / arb(lb_frac.denominator)
    ub_arb = arb(ub_frac.numerator) / arb(ub_frac.denominator)
    l_star = HALF * lb_arb
    if not (ZERO < q0 < HALF and ZERO < l_star < HALF and g_a0 > lb_arb):
        return False, 0

    stack = [(arb(i) / arb(64), arb(i + 1) / arb(64), 0) for i in range(64)]
    intervals = 0
    while stack:
        wl, wh, dep = stack.pop()
        lhs = (ONE - a0) * phi_tilted_arb(q0, wh)
        rhs = l_star * (arb(2) - wl)
        if lhs > rhs:
            intervals += 1
            continue
        if dep >= 24:
            return False, intervals
        wm = (wl + wh) * HALF
        stack.append((wl, wm, dep + 1))
        stack.append((wm, wh, dep + 1))

    w_wit = arb(w_wit_frac.numerator) / arb(w_wit_frac.denominator)
    val_wit = arb(2) * (ONE - a0) * phi_tilted_arb(q0, w_wit) / (arb(2) - w_wit)
    return bool(lb_arb < val_wit < ub_arb), intervals


def main() -> int:
    """Run all L13634 verification checks."""
    parser = evidence_parser('Verify L13634: universal Base-2 tilted H1 floor.')
    parser.parse_args()
    chk = Checker()
    check_clause_a_finite(chk)

    cases = (
        (
            'a_0 = 2/5',
            Fraction(2, 5),
            Fraction(55673219, 10**8),
            Fraction(55673220, 10**8),
            Fraction(93419, 10**5),
        ),
        (
            'a_0 = 173/400',
            Fraction(173, 400),
            Fraction(50000007, 10**8),
            Fraction(50000008, 10**8),
            Fraction(89649, 10**5),
        ),
        (
            'a_0 = 43250004/10^8 (> 1/2)',
            Fraction(43250004, 10**8),
            Fraction(1, 2),
            Fraction(50000002, 10**8),
            Fraction(89649, 10**5),
        ),
        (
            'a_0 = 89/200',
            Fraction(89, 200),
            Fraction(47666934, 10**8),
            Fraction(47666935, 10**8),
            Fraction(87960, 10**5),
        ),
    )
    for label, a0_f, lb_f, ub_f, w_f in cases:
        ok, n_iv = certify_tilted_floor_for_a0(a0_f, lb_f, ub_f, w_f)
        chk.check(
            f'Clause (c) continuous 256-bit arb cert at {label} ({n_iv} w-intervals)',
            ok,
        )

    # Upper witness < 1/2 at a_0 = 43250005/10^8 pinning unique root a_tilt* in (0.43250004, 0.43250005)
    a_hi = arb(43250005) / arb(10**8)
    q_hi = (P0 - a_hi) / (ONE - a_hi)
    w_hi = arb(89649) / arb(10**5)
    val_hi = arb(2) * (ONE - a_hi) * phi_tilted_arb(q_hi, w_hi) / (arb(2) - w_hi)
    chk.check(
        f'Clause (c.3) upper witness at 43250005/10^8 gives {float(val_hi.upper()):.10f} < 1/2',
        bool(val_hi < HALF),
    )

    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
