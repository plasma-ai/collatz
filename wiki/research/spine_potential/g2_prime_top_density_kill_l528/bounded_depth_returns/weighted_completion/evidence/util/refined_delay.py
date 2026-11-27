"""Exact delay/periodic-word tests. Formal trajectories stay explicitly formal."""

import math
from collections import defaultdict
from fractions import Fraction as Q

from .common import need
from .refined_transport import data


def formal_periodic(length=2400, z0=2):
    z = Q(z0)
    P = 1
    E = 0
    O = 0
    states = []
    levels = []
    counts = []
    for t in range(length):
        w = Q(P + E, 2**t)
        a = levels[-1] if levels else 0
        while 3 ** (a + 1) <= w:
            a += 1
        while 3**a > w:
            a -= 1
        states.append(z)
        levels.append(a)
        counts.append(O)
        if t % 3 == 0:
            need(
                z == Q(9, 8) ** (t // 3) * (z0 + 4) - 4, 'exact expanding formal branch'
            )
        # The periodic future deposit is exactly (4,6,9).
        f = (4, 6, 9)[t % 3]
        need(Q(P, 2**t) * (z0 + 4) == z + f, 'exact formal finite-deposit shadow')
        b = int(t % 3 != 2)
        E = 3**b * E + (1 - b) * 2**t
        P *= 3**b
        O += b
        z = Q(3**b * z + (1 - b), 2)
    occupancy = []
    # Formal depths (2,1,0) make precisely the first two slots globally pd.
    for A in (0, 1, 2, 4):
        groups = defaultdict(list)
        for t in range(length):
            if t % 3 == 2:
                continue
            for a in range(min(A, levels[t]) + 1):
                h = levels[t] - a
                if h < 12:
                    continue
                U = math.floor(states[t] / 3**a)
                groups[h, U].append(t)
        best = max((len(ts) for ts in groups.values()), default=0)
        need(
            best == 1, 'fixed residual cap eventually gives singleton formal occupancy'
        )
        occupancy.append(dict(A=A, min_h=12, max_occupancy=best))
    # Finite positive integer prefixes exist; they are different seeds.
    actual = []
    for N in (1, 2, 4, 8, 16, 32):
        seed = 8**N - 5
        D = data('collatz', seed, 3 * N + 1)
        need(
            D['exps'][: 3 * N] == [1, 1, 0] * N,
            'literal integer realizes prescribed finite prefix',
        )
        need(D['vals'][3 * N] == 9**N - 4, 'exact endpoint')
        need(D['exps'][3 * N] == 0, 'prescribed infinite periodic continuation fails')
        actual.append(
            dict(
                N=N,
                seed=str(seed),
                prefix_steps=3 * N,
                endpoint=str(D['vals'][3 * N]),
                next_actual_bit=0,
            )
        )
    return dict(
        formal_positive_z0=z0,
        formal_c_infinity=4,
        formal_pd_density='2/3',
        max_level=max(levels),
        occupancy=occupancy,
        finite_integer_prefixes=actual,
    )


def rational_phase_spacing():
    cases = 0
    # Test the exact arithmetic used in the spacing proof, including all
    # relevant prime-tick comparisons up to 128 ordinary steps.
    for q in range(1, 129):
        e = 0
        while 3**e < 2**q:
            e += 1
        for k in (e - 1, e):
            if k < 0:
                continue
            ratio = Q(3**k, 2**q)
            need(
                ratio != 1 and abs(ratio - 1) >= Q(1, 2**q),
                'nonzero integer power difference supplies spacing',
            )
            cases += 1
    return cases


def run():
    result = dict(spacing_checks=rational_phase_spacing(), periodic=formal_periodic())
    return result
