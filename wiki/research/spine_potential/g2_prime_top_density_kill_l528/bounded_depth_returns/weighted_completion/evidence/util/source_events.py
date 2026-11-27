"""Exact tests of the unclean-column comparison with a finite upper deposit.

The reference c is the deposit at a finite horizon, not an asserted infinite
Collatz limit.  All tested times precede that horizon.  The infinite statement
is a conditional proof in the source_budget research note, not an inference from these samples.
"""

from __future__ import annotations

import math
from fractions import Fraction as Q

from .common import need
from .return_data import data, normalize


def ceil_clock(p, qq, C, t, hint):
    k = hint
    while Q(p) ** k * C < qq**t:
        k += 1
    while Q(p) ** (k - 1) * C >= qq**t:
        k -= 1
    return k


def row_test(D, L, t, cstar, eta):
    p, qq, z0 = (D['p'], D['q'], D['vals'][0])
    C = 1 + cstar
    xi = z0 + cstar
    R = xi / C
    eps = eta / C
    ct = Q(D['E'][t], D['P'][t])
    need(
        0 <= cstar - ct <= eta and 0 <= eps <= Q(1, 4),
        'source_events: 0 <= cstar - ct <= eta and 0 <= eps <= Q(1, 4)',
    )
    k = ceil_clock(p, qq, C, t, L['O'][t])
    al = Q(p) ** k / qq**t
    w = C * al
    y = xi * al
    need(1 <= w < p, 'source_events: 1 <= w < p')
    actual_al = Q(p) ** L['O'][t] / qq**t
    clock = L['O'][t] - k
    need(clock in (0, 1), 'source_events: clock in (0, 1)')
    need(actual_al == al * p**clock, 'source_events: actual_al == al * p ** clock')
    bad_clock = w <= 1 / (1 - eps)
    bad_value = any(
        Q(j, R) <= w <= Q(j) / (R - eps) for j in range(1, math.floor(p * R) + 1)
    )
    phi = Q(L['u'][t]) / actual_al
    ideal_phi = Q(math.floor(y)) / al
    if clock:
        need(bad_clock, 'source_events: bad_clock')
    if not bad_clock and (not bad_value):
        need(phi == ideal_phi, 'source_events: phi == ideal_phi')
    error = abs(phi - ideal_phi) / C
    need(error <= 1 + eps, 'source_events: error <= 1 + eps')
    return dict(
        t=t,
        clock_event=bool(clock),
        value_event=bool(phi != ideal_phi),
        covered=bool(bad_clock or bad_value),
        error=str(error),
        phi=str(phi / C),
        ideal_phi=str(ideal_phi / C),
        w=str(w),
        R=str(R),
    )


def run(tag, seed, length, begin):
    D = data(tag, seed, length)
    L = normalize(D)
    cstar = Q(D['E'][-1], D['P'][-1])
    while Q(cstar - Q(D['E'][begin], D['P'][begin]), 1 + cstar) > Q(1, 4):
        begin += 1
    eta = cstar - Q(D['E'][begin], D['P'][begin])
    rows = [row_test(D, L, t, cstar, eta) for t in range(begin, length)]
    averages = []
    for q in (8, 19, 65, 84, 485):
        if begin + q >= length:
            continue
        means = [
            sum(Q(e['phi']) for e in rows[t : t + q]) / q
            for t in range(0, len(rows) - q + 1, max(1, q // 2))
        ]
        means_ideal = [
            sum(Q(e['ideal_phi']) for e in rows[t : t + q]) / q
            for t in range(0, len(rows) - q + 1, max(1, q // 2))
        ]
        averages.append(
            dict(
                q=q,
                actual_range=str(max(means) - min(means)),
                ideal_range=str(max(means_ideal) - min(means_ideal)),
            )
        )
    return dict(
        map=tag,
        seed=str(seed),
        begin=begin,
        end=length,
        eps=str(eta / (1 + cstar)),
        rows=len(rows),
        clock_events=sum(e['clock_event'] for e in rows),
        actual_errors=sum(e['value_event'] for e in rows),
        max_error=str(max(Q(e['error']) for e in rows)),
        witnesses=[e for e in rows if e['value_event']][:3],
        averages=averages,
    )
