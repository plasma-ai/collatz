"""Finite controls for the graph phase, width, and support countermodel.

The three-row factor also has an exact symbolic check. FFT tests are
floating diagnostics, not norm enclosures or a proof of the infinite claims.
Two compressed stages check the prescribed construction without expanding
any descending block. The all-stage proofs are on the claim pages.
"""

from fractions import Fraction
from math import exp

import numpy as np
import sympy as sp

from .analytic_controls import stage, v2
from .kernel_controls import require


def triple_test(grid=16384):
    u = np.exp(2j * np.pi * np.arange(grid) / grid)
    C = 2 + 2 * u.real
    t = 1 + np.sqrt(9 - C)
    z = (t + np.sqrt(t * t - 4)) / 2
    W = np.sqrt(z)
    q0, q1, q2 = (W, (u**2 + u**3) / (W + 1 / W), u**5 / W)
    err = max(
        float(np.max(np.abs(q0 * q0 + np.abs(q1) ** 2 + np.abs(q2) ** 2 - 4))),
        float(np.max(np.abs(q1 * q0 + q2 * np.conj(q1) - u**2 - u**3))),
        float(np.max(np.abs(q2 * q0 - u**5))),
    )
    require(err < 2e-14, 'finite control failed: err < 2e-14')
    r1 = -(u**2 + u**3) / (z + 1)
    coeff = np.fft.fft(r1) / grid
    neg1 = coeff[-1]
    require(abs(neg1) > 1e-07, 'finite control failed: abs(neg1) > 1e-07')
    m = np.log(z)
    mc = np.fft.fft(m) / grid
    analytic_log = np.zeros(grid, dtype=complex)
    analytic_log[0] = -mc[0] / 2
    analytic_log[1 : grid // 2] = -mc[1 : grid // 2]
    f = np.exp(np.fft.ifft(analytic_log) * grid)
    phase = f * W
    k = np.fft.fft(phase * W) / grid
    phase_error = float(np.max(np.abs(np.abs(phase) - 1)))
    positive_rhs_error = float(np.max(np.abs(k[1:64])))
    require(
        phase_error < 1e-13 and positive_rhs_error < 1e-13,
        'finite control failed: phase_error < 1e-13 and positive_rhs_error < 1e-13',
    )
    require(
        abs(k[0] - exp(float(np.mean(m)) / 2)) < 1e-13,
        'finite control failed: abs(k[0] - exp(float(np.mean(m)) / 2)) < 1e-13',
    )
    return {
        'prefix': [3, 5, 8],
        'spectral_factor_identity_error': err,
        'r1_negative_first_coefficient': [float(neg1.real), float(neg1.imag)],
        'spatial_phase_modulus_error': phase_error,
        'positive_rhs_error': positive_rhs_error,
        'branch_point_polynomial': 'u^2-6u+1',
        'interior_branch_point': '3-2*sqrt(2)',
        'standing': 'numerical identities supplement the exact branch proof',
    }


def marked_width_test(family, N, grid=16384):
    bits = []
    j = 0
    while len(bits) < N:
        bits += stage(j, family)['word']
        j += 1
    aa = np.zeros(grid)
    bb = np.zeros(grid)
    aa[:N] = bits[:N]
    bb[:N] = 1 - np.array(bits[:N])
    A = np.fft.fft(aa)
    B = np.fft.fft(bb)
    a2, b2 = (np.abs(A) ** 2, np.abs(B) ** 2)
    C = 1 + a2 + b2
    discr = 1 + 2 * (a2 + b2) + (a2 - b2) ** 2
    H = (C + np.sqrt(discr)) / 2
    require(
        np.all(C >= H - 1e-08) and np.all(C <= 2 * H + 1e-08),
        'finite control failed: np.all(C >= H - 1e-08) and np.all(C <= 2 * H + 1e-08)',
    )
    M = float(np.mean(np.log(H)))
    log_time_energy = float(np.mean(np.log(C)))
    ratio = exp(log_time_energy - M)
    require(
        1 - 1e-12 <= ratio <= 2 + 1e-12,
        'finite control failed: 1 - 1e-12 <= ratio <= 2 + 1e-12',
    )
    return {
        'family': family,
        'N': N,
        'time_grid': grid,
        'spatial_span': 1,
        'logarithmic_mass': M,
        'time_only_trial_excess': ratio,
        'pointwise_ratio_maximum': float(np.max(C / H)),
        'standing': 'formal marked tape; not an integer Collatz orbit',
    }


def compressed_support_tape(stages=2):
    """Exact positive, distinct, H2(1), height-bounded tape; wrong forcing.

    Descending blocks are stored by endpoints and length, never enumerated.
    Choose every ascent from an interval containing at most one old ascent
    value. This test also checks the finite instances directly.
    """
    source = 201
    current = source
    highest = source
    length = 1
    seen_odd = {source}
    rows = []
    first_next = None
    for j in range(stages):
        L = (length + 201) ** 8
        base = highest + 1 if highest % 2 else highest + 2
        require(
            base % 2 == 0 and base > highest,
            'finite control failed: base % 2 == 0 and base > highest',
        )
        top = base + 2 * (L - 1)
        ascent = []
        while 3 * current < 2 * top:
            lower = (4 * current + 2) // 3
            upper = 3 * current // 2
            nxt = lower + (1 - lower) % 4
            while nxt in seen_odd:
                nxt += 4
            require(nxt <= upper, 'finite control failed: nxt <= upper')
            require(
                nxt > current and v2(nxt + 1) == 1,
                'finite control failed: nxt > current and v2(nxt + 1) == 1',
            )
            require(
                2 * (nxt + 1) <= 3 * (current + 1),
                'finite control failed: 2 * (nxt + 1) <= 3 * (current + 1)',
            )
            seen_odd.add(nxt)
            if first_next is None:
                first_next = nxt
            ascent.append(nxt)
            length += 1
            current = nxt
        require(current < top, 'finite control failed: current < top')
        require(
            2 * (top + 1) <= 3 * (current + 1),
            'finite control failed: 2 * (top + 1) <= 3 * (current + 1)',
        )
        R = length
        excess_lower = Fraction(L + 1, 8 * (R + 1) ** 4)
        anchor_upper_squared = Fraction(8 * (R + 1) ** 6, (L + 1) ** 2)
        require(excess_lower > 1, 'finite control failed: excess_lower > 1')
        require(
            anchor_upper_squared < 1, 'finite control failed: anchor_upper_squared < 1'
        )
        rows.append(
            {
                'stage': j,
                'prefix_length': str(R),
                'block_length': str(L),
                'block_top': str(top),
                'block_bottom': str(base),
                'ascent_count': len(ascent),
                'excess_ratio_lower_integer': str(
                    excess_lower.numerator // excess_lower.denominator
                ),
                'phase_anchor_upper_squared_fraction': [
                    str(anchor_upper_squared.numerator),
                    str(anchor_upper_squared.denominator),
                ],
            }
        )
        length += L
        highest = top
        current = base
    require(
        first_next != (3 * source + 1) // 2,
        'finite control failed: first_next != (3 * source + 1) // 2',
    )
    return {
        'source': source,
        'first_next': first_next,
        'actual_collatz_successor': (3 * source + 1) // 2,
        'standing': 'explicit non-orbit countermodel, failure of transfer at first step',
        'rows': rows,
    }


def exact_triple_factor():
    u, z = sp.symbols('u z', nonzero=True)
    r1 = u**2 + u**3
    r2 = u**5
    conjugate_r1 = u**-2 + u**-3
    require(sp.expand(r2 * conjugate_r1 - r1) == 0, 'three-row off-diagonal factor')
    t = z + 1 / z
    c = (4 - t) * (t + 2)
    require(
        sp.factor(z + 1 / z + c * z / (z + 1) ** 2 - 4) == 0,
        'three-row diagonal spectral-factor equation',
    )
    beta = 3 - 2 * sp.sqrt(2)
    require(sp.simplify(beta + 1 / beta - 6) == 0, 'interior branch point')
    require(sp.simplify(beta**2 + beta**3) != 0, 'nonzero branch numerator')
    return {'prefix': [3, 5, 8], 'symbolic_identities': 4}


def run_checks():
    widths = [
        marked_width_test(family, n)
        for family in ('L4901_k1', 'L4902')
        for n in (64, 256, 512)
    ]
    return {
        'exact_three_row_factor': exact_triple_factor(),
        'phase_and_factor_diagnostic': triple_test(),
        'width_diagnostics': widths,
        'compressed_support_tape': compressed_support_tape(),
    }
