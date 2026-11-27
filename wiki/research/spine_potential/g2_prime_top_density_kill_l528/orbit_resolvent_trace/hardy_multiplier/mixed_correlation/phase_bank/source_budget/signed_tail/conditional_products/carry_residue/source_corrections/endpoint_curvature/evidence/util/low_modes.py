"""Original-source low endpoint harmonics and exact weight checks.

The source-9 Fourier integrals use the strip certificate in L4849.
Scalar identities and cutoff allowances are checked with rational arithmetic.
"""

from fractions import Fraction as Q
from math import comb
import numpy as np
from phase_certificate import helper, log_positive


def catalan(j):
    return comb(2 * j, j) // (j + 1)


def potential(Y):
    D = np.sqrt(Y * Y + 4)
    return (Y - D + 2) / 2 + log_positive((D + 2) / 4)


def exact_checks():
    rows = []
    for alpha in [Q(1, 2), Q(2, 5), Q(1, 3), Q(1, 4), Q(1, 10), Q(1, 100)]:
        Y = (1 - 2 * alpha) / (alpha * (1 - alpha))
        D = 1 / (alpha * (1 - alpha)) - 2
        if not D * D == Y * Y + 4:
            raise AssertionError('Required check: D * D == Y * Y + 4')
        if not alpha == 2 / (Y + 2 + D):
            raise AssertionError('Required check: alpha == 2 / (Y + 2 + D)')
        r2 = Y * alpha * alpha
        d = alpha - r2
        if not d == alpha * alpha / (1 - alpha):
            raise AssertionError('Required check: d == alpha * alpha / (1 - alpha)')
        if not r2 * r2 <= d < 1:
            raise AssertionError('Required check: r2 * r2 <= d < 1')
        if not r2 < Q(25, 144):
            raise AssertionError('Required check: r2 < Q(25, 144)')
        z = Y / (Y + 2) ** 2
        if not 0 <= z <= Q(1, 8):
            raise AssertionError('Required check: 0 <= z <= Q(1, 8)')
        for J in [0, 1, 2, 6, 12]:
            aj = sum((catalan(j) * z**j for j in range(J + 1)), Q(0)) / (Y + 2)
            if not 0 <= alpha - aj <= Q(1, 2**J) / (Y + 2):
                raise AssertionError(
                    'Required check: 0 <= alpha - aj <= Q(1, 2 ** J) / (Y + 2)'
                )
        rows.append(
            dict(
                alpha=str(alpha),
                Y=str(Y),
                density_gain_lower=str(d),
                r_fourth=str(r2 * r2),
            )
        )
    for j in range(16):
        if j:
            if not catalan(j) == sum(
                (catalan(i) * catalan(j - 1 - i) for i in range(j))
            ):
                raise AssertionError(
                    'Required check: catalan(j) == sum((catalan(i) * catalan(j - 1 - i) for i in range(j)))'
                )
        if not catalan(j) <= 4**j:
            raise AssertionError('Required check: catalan(j) <= 4 ** j')
    q = Q(5, 12)
    if not Q(1, 2) + 2 * q / (5 * (1 - q)) == Q(11, 14):
        raise AssertionError(
            'Required check: Q(1, 2) + 2 * q / (5 * (1 - q)) == Q(11, 14)'
        )
    if not Q(6, 7) - Q(11, 14) == Q(1, 14):
        raise AssertionError('Required check: Q(6, 7) - Q(11, 14) == Q(1, 14)')
    if not Q(9, 4) / (11**3 * 13**2) > Q(1, 100000):
        raise AssertionError(
            'Required check: Q(9, 4) / (11 ** 3 * 13 ** 2) > Q(1, 100000)'
        )
    for N in range(512):
        ell = N.bit_length()
        J = 2 * ell + 7
        if not Q(2, 2**J) <= Q(1, 64 * (N + 1) ** 2):
            raise AssertionError(
                'Required check: Q(2, 2 ** J) <= Q(1, 64 * (N + 1) ** 2)'
            )
        if not Q(1, 2**J) <= Q(1, 128 * (N + 1) ** 2):
            raise AssertionError(
                'Required check: Q(1, 2 ** J) <= Q(1, 128 * (N + 1) ** 2)'
            )
    for r in [Q(0), Q(1, 4), Q(1), Q(2), Q(100)]:
        if not 1 + 2 * r <= r * r + 2:
            raise AssertionError('Required check: 1 + 2 * r <= r * r + 2')
    a = [Q(1, 2)]
    for n in range(1, 7):
        a.append((sum((a[j] * a[n - 1 - j] for j in range(n))) - a[n - 1]) / 2)
    if not a[:4] == [Q(1, 2), Q(-1, 8), Q(0), Q(1, 128)]:
        raise AssertionError(
            'Required check: a[:4] == [Q(1, 2), Q(-1, 8), Q(0), Q(1, 128)]'
        )
    return dict(
        rational_rows=rows,
        alpha_series=list(map(str, a)),
        relative_tail_upper='11/14 times G',
        combined_cutoff_allowance='3/32',
        gradient_cutoff_allowance='1/64',
        cycle_weight_commutator_lower='1/28800000',
        cycle_curvature_even_cut_lower='1/8736',
        cycle_absorbed_supplier_growth='(B-A)/28392 - log(6)',
    )


def source_nine(spec):
    Ls, Lu = spec['grid']
    rr, ii, root_error = helper.roots(Lu)
    si = np.arange(Ls, dtype=np.int64)[:, None]
    ui = np.arange(Lu, dtype=np.int64)[None, :]
    dx = spec['sheared_exponents']
    re = np.zeros((Ls, Lu))
    im = np.zeros((Ls, Lu))
    H = np.zeros(3)
    G = 0.0
    delta = 0.0
    delta_potential = 0.0
    alpha_total = 0.0
    curvature_total = 0.0
    modes = []
    max_approx = 0.0
    for t, x in enumerate(dx):
        idx = (2 * t * si + x * ui) % Lu
        mr, mi = (rr[idx], ii[idx])
        if t in [4, 5]:
            Y = re * re + im * im
            alpha = 2 / (Y + 2 + np.sqrt(Y * Y + 4))
            zr = alpha * (mr * re + mi * im)
            zi = alpha * (mi * re - mr * im)
            vals = [
                float(np.mean(zr)),
                float(np.mean(zr * zr - zi * zi)),
                float(np.mean(zr * zr * zr - 3 * zr * zi * zi)),
            ]
            h = np.array(vals)
            H += h
            gain = float(np.mean(log_positive(1 / alpha) - log_positive(1 + Y)))
            G += gain
            Yn = (re + mr) ** 2 + (im + mi) ** 2
            change = float(np.mean(log_positive(1 + Yn) - log_positive(1 + Y)))
            delta += change
            pchange = potential(Yn) - potential(Y)
            pmean = float(np.mean(pchange))
            curvature = alpha * (Yn - Y) - pchange
            if not float(curvature.min()) > -1e-12:
                raise AssertionError('Required check: float(curvature.min()) > -1e-12')
            delta_potential += pmean
            alpha_total += float(np.mean(alpha))
            curvature_total += float(np.mean(curvature))
            J = 2 * t.bit_length() + 7
            z = Y / (Y + 2) ** 2
            ca = np.zeros_like(Y)
            for j in range(J, -1, -1):
                ca = ca * z + catalan(j)
            aj = ca / (Y + 2)
            err = float(np.max(np.sqrt(Y) * (alpha - aj)))
            max_approx = max(max_approx, err)
            if not err <= 2 ** (-J - 1) + 1e-14:
                raise AssertionError('Required check: err <= 2 ** (-J - 1) + 1e-14')
            modes.append(
                dict(
                    N=t,
                    G=gain,
                    H=vals,
                    innovation=change,
                    potential_innovation=pmean,
                    alpha_baseline=float(np.mean(alpha)),
                    curvature=float(np.mean(curvature)),
                    alpha_cutoff=J,
                    beta_error_sample=err,
                )
            )
        re += mr
        im += mi
    denom = helper.exp_lower(Q(64, 5), 80) - 1
    arithmetic = Q(1, 10**7)
    Hbounds = []
    Hintervals = []
    for k, h in enumerate(H, 1):
        analytic = 48 * k / denom
        lo = Q(float(h)) - analytic - arithmetic
        hi = Q(float(h)) + analytic + arithmetic
        Hbounds.append(dict(k=k, grid=float(h), lower=float(lo), upper=float(hi)))
        Hintervals.append((lo, hi))
    c3 = 2 * H[0] - H[1] + 2 * H[2] / 3
    if not Hintervals[0][0] > Q(1, 250):
        raise AssertionError('Required check: Hintervals[0][0] > Q(1, 250)')
    if not Hintervals[1][1] < Q(-1, 4000):
        raise AssertionError('Required check: Hintervals[1][1] < Q(-1, 4000)')
    if not Hintervals[2][1] < Q(-1, 50000):
        raise AssertionError('Required check: Hintervals[2][1] < Q(-1, 50000)')
    c3_lower = 2 * Hintervals[0][0] - Hintervals[1][1] + Q(2, 3) * Hintervals[2][0]
    if not c3_lower > Q(1, 128):
        raise AssertionError('Required check: c3_lower > Q(1, 128)')
    p_analytic = 400 / denom
    p_lower = Q(delta_potential) - p_analytic - arithmetic
    if not p_lower > Q(1, 5):
        raise AssertionError('Required check: p_lower > Q(1, 5)')
    if not abs(delta_potential - (alpha_total + 2 * H[0] - curvature_total)) < 1e-12:
        raise AssertionError(
            'Required check: abs(delta_potential - (alpha_total + 2 * H[0] - curvature_total)) < 1e-12'
        )
    return dict(
        source=9,
        window=[4, 6],
        sizes=[Ls, Lu],
        modes=modes,
        summed_harmonics=Hbounds,
        G_grid=G,
        C3_grid=float(c3),
        delta_grid=delta,
        tail_after_three_grid=float(delta - G - c3),
        harmonic_sign_certificates=[
            'H1>1/250',
            'H2<-1/4000',
            'H3<-1/50000',
            'C3>1/128',
        ],
        potential_delta_grid=delta_potential,
        potential_delta_error=float(p_analytic + arithmetic),
        potential_delta_certified_lower='1/5',
        alpha_baseline_total=alpha_total,
        curvature_total=curvature_total,
        max_beta_approximation_sample=max_approx,
        arithmetic_allowance=str(arithmetic),
        certificate_scope='Author binary64 model and analytic Fourier-coefficient strip bounds.',
    )
