"""Certified positive endpoint-phase correlation on source 9, window 4->6.

Analytic strip, rational phase and logarithm series, binary64 arithmetic
model. See L4849 for the complete error bounds and scope.
"""

from fractions import Fraction as Q
import numpy as np
import certified_roots as helper


def log_positive(z):
    m, e = np.frexp(z)
    m = m * 2
    e = e - 1
    v = (m - 1) / (m + 1)
    if not (v.min() >= 0 and v.max() <= 1 / 3 + 2 ** (-52)):
        raise AssertionError(
            'Required check: v.min() >= 0 and v.max() <= 1 / 3 + 2 ** (-52)'
        )
    power = v.copy()
    acc = np.zeros_like(v)
    for j in range(24):
        acc += power / (2 * j + 1)
        power *= v * v
    log2_lo = 2 * sum((Q(1, 3) ** (2 * j + 1) / (2 * j + 1) for j in range(40)), Q(0))
    log2_tail = 2 * Q(1, 3) ** 81 / (81 * (1 - Q(1, 9)))
    log2_mid = float(log2_lo + log2_tail / 2)
    if not max(abs(Q(log2_mid) - log2_lo), abs(Q(log2_mid) - log2_lo - log2_tail)) < Q(
        1, 2**52
    ):
        raise AssertionError(
            'Required check: max(abs(Q(log2_mid) - log2_lo), abs(Q(log2_mid) - log2_lo - log2_tail)) < Q(1, 2 ** 52)'
        )
    return 2 * acc + e * log2_mid


def run(spec):
    Ls, Lu = spec['grid']
    rr, ii, root_error = helper.roots(Lu)
    si = np.arange(Ls, dtype=np.int64)[:, None]
    ui = np.arange(Lu, dtype=np.int64)[None, :]
    d = spec['sheared_exponents']
    re = np.zeros((Ls, Lu))
    im = np.zeros((Ls, Lu))
    Y = {}
    for t, dx in enumerate(d):
        idx = (2 * t * si + dx * ui) % Lu
        re += rr[idx]
        im += ii[idx]
        if t + 1 >= 4:
            Y[t + 1] = re * re + im * im
    means = {}
    for N in [5, 6]:
        means['M' + str(N)] = float(np.sum(log_positive(1 + Y[N])) / (Ls * Lu))
    for N in [4, 5]:
        z = (Y[N] + 2 + np.sqrt(Y[N] * Y[N] + 4)) / 2
        means['H' + str(N)] = float(np.sum(log_positive(z)) / (Ls * Lu))
    grid = Q(means['M5']) + Q(means['M6']) - Q(means['H4']) - Q(means['H5'])
    analytic = 96 / (helper.exp_lower(Q(64, 5), 80) - 1)
    arithmetic = Q(1, 10**7)
    if not analytic < Q(1, 3000):
        raise AssertionError('Required check: analytic < Q(1, 3000)')
    if not grid > Q(43, 5000):
        raise AssertionError('Required check: grid > Q(43, 5000)')
    lower = grid - analytic - arithmetic
    if not lower > Q(1, 125):
        raise AssertionError('Required check: lower > Q(1, 125)')
    return dict(
        n=9,
        window=[4, 6],
        lambda_value='1',
        sizes=[Ls, Lu],
        means=means,
        grid_difference=float(grid),
        root_component_error_upper='1/2^52',
        quadrature_error_upper='1/3000',
        arithmetic_error_upper=str(arithmetic),
        certified_lower='1/125',
        scope='Author certificate under ordinary binary64 round-to-nearest arithmetic.',
    )
