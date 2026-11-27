"""Recompute the finite certificates for the source-phase filter construction."""

from collections import Counter
from fractions import Fraction
from itertools import product

from flint import arb, ctx, fmpq

from phase_guard import require
from phase_orbits import orbit, complete, full_pd, depth
from phase_moments import lift, moment_gap, primitive_four_relation
from phase_filters import radial_cycle_tests, cycle_moment
from phase_quadrature import quadrature
import phase_pade
import phase_budget
import phase_windows
import phase_periodic


def source_checks():
    """Check literal depths, source forcing, terminal lifts and first resonances."""
    maps = [(3, 1), (3, -1), (5, 1)]
    for a, c in maps:
        words = {}
        for n in range(64):
            xs = orbit(n, 7, a, c)
            w = tuple(x % 2 for x in xs[:6])
            require(w not in words, 'length-six parity residues are bijective')
            words[w] = n
        require(set(words) == set(product([0, 1], repeat=6)), 'all parity words')
    require(
        depth(1) == 1 and all(x % 2 for x in orbit(1, 8, 3, -1)),
        'signed depth is not the initial odd-run length',
    )
    require(
        depth(3) == 2 and orbit(3, 2, 3, -1) == [3, 4],
        'signed depth-two counterexample',
    )
    require(
        depth(3) == 2 and orbit(3, 2, 5, 1) == [3, 8],
        'quinary depth-two counterexample',
    )
    pd_bounds = []
    for rho, H in [(Fraction(1, 2), 3), (Fraction(7, 10), 9)]:
        r = max(rho, 1 - rho)
        tail = (2 * r + r * r) * r ** (2 * (H // 3)) / (1 - r * r)
        lower = (1 - rho) ** H * (1 - tail)
        require(lower > 0, 'literal-depth cylinder union bound')
        pd_bounds.append(dict(rho=str(rho), H=H, lower=str(lower)))
    configs = [
        (1, 3, 1),
        (16, 3, 1),
        (18, 3, 1),
        (27, 3, 1),
        ((4**8 - 1) // 3, 3, 1),
        (2**14, 3, 1),
        (5, 3, -1),
        (13, 5, 1),
        (7, 5, 1),
    ]
    lifts = []
    for n, a, c in configs:
        xs = orbit(n, 9, a, c)
        A = lift(xs[:8], a)
        require(A[0] == 256, 'original lifted source')
        for t in range(8):
            require(
                A[t + 1] * 2 == A[t] * (a if xs[t] % 2 else 1),
                'lifted successor including terminal monomial',
            )
        for h in [0, 1, 3]:
            require(
                orbit(n + 256 * h, 9, a, c) == [xs[t] + h * A[t] for t in range(9)],
                'same-word seed derivative including terminal state',
            )
        require(lift(xs[:7], a) == [v // 2 for v in A[:8]], 'prefix covering')
        require(moment_gap(xs[:8], 2, a)['generic'] == 120, 'lifted fourth moment')
        lifts.append(dict(n=n, a=a, c=c, states=xs, lift=A))
    xs = orbit(18, 4)
    require(primitive_four_relation(xs) == [-6, 5, 8, -7], 'primitive source relation')
    require(
        sum(x * y for x, y in zip(lift(xs), [-6, 5, 8, -7])) == -2,
        'primitive relation is absent in the lift',
    )
    values = [moment_gap(xs, r) for r in range(1, 14)]
    require(
        all(v['gap'] == 0 for v in values[:-1]) and values[-1]['gap'] == 4416984,
        'first missing relation has odd degree thirteen',
    )
    for N, r, expected in [(5, 13, 133981848), (7, 2, 0), (7, 3, 54), (8, 2, 12)]:
        require(
            moment_gap(orbit(18, N), r)['gap'] == expected, 'extended source resonance'
        )
    require(
        all(moment_gap(orbit(18, 5), r)['gap'] == 0 for r in range(1, 13)),
        'no earlier resonance at the next full shallow cut',
    )
    basin, K, p = complete(18)
    require(
        (K, p) == (13, 2) and {4, 5, 7, 8} <= set(full_pd(basin, K, p)),
        'all signed-comparison cuts are full pd of depth at most two',
    )
    # Independently multiply the cycle graph to check the closed moment formula.
    for m in [1, 2, 3, 4]:
        xs = orbit(1, 2 * m)
        power = Counter({(0, 0): 1})
        for r in range(1, 5):
            nxt = Counter()
            for (t, x), v in power.items():
                for j, y in enumerate(xs):
                    nxt[t + j, x + y] += v
            power = nxt
            require(
                sum(v * v for v in power.values()) == cycle_moment(m, r),
                'cycle moment formula versus graph multiplication',
            )
    return dict(pd_bounds=pd_bounds, lifts=lifts, source18_moments=values)


def log_checks():
    """Certify the retained N=8 logarithmic and complete mass-increment bounds."""
    ctx.prec = 256
    values = phase_pade.moments(8, 16)
    intervals = {}
    for name in ['actual', 'generic']:
        mu = [fmpq(z[name], 8 ** z['r']) for z in values]
        intervals[name] = (quadrature(mu, 8, 8, 1), quadrature(mu, 8, 8, 0))
    ml, mh = intervals['actual']
    wl, wh = intervals['generic']
    require(ml > arb('1.81992851598') and mh < arb('1.82451385140'), 'N8 actual mass')
    require(wl > arb('1.85810300811') and wh < arb('1.86171149122'), 'N8 lifted mass')
    require(
        wl - mh > arb('0.03358915672') and wh - ml < arb('0.04178297524'),
        'N8 signed correction enclosure',
    )
    v4 = phase_pade.moments(4, 16)
    m4_upper = quadrature([fmpq(z['actual'], 4 ** z['r']) for z in v4], 8, 4, 0)
    require(
        ml - m4_upper > arb('0.447'),
        'signed repayment does not pay complete mass growth',
    )
    return dict(
        intervals={k: [str(x) for x in v] for k, v in intervals.items()},
        mass_increment_lower=str(ml - m4_upper),
    )


def run(checker):
    """Report every completed family and propagate the first failed obligation."""
    ctx.threads = 1
    records = {}
    records['sources'] = source_checks()
    checker.check('literal source, depth, lift and integer resonance controls', True)
    records['pade'] = phase_pade.run()
    checker.check(
        'five strict all-interval rational Bernstein sign certificates',
        len(records['pade']) == 5,
    )
    records['logarithms'] = log_checks()
    checker.check(
        'ball-enclosed moment quadrature and complete growth comparison', True
    )
    records['radial'] = radial_cycle_tests()
    records['windows'] = phase_windows.run()
    checker.check(
        '24 exact complete-pd nonlinear window identities',
        len(records['windows']) == 24,
    )
    positive = {
        (z['n'], z['A'], z['B'], z['scale']): Fraction(z['increment'])
        for z in records['windows']
    }
    require(
        positive[1, 8, 16, 0] > 0
        and positive[16, 4, 8, 0] > 0
        and positive[27, 70, 128, 0] > 0,
        'local monotonicity counterexamples',
    )
    records['periodic'] = phase_periodic.run()
    checker.check(
        '216 exact periodic-support and original-polynomial cost checks',
        sum(len(z['rows']) for z in records['periodic']) == 216,
    )
    records['budgets'] = phase_budget.run()
    ceilings = {
        'one': ('2.183410', '2.236835'),
        'source16': ('2.954370', '3.004635'),
        'source18': ('3.815343', '3.884205'),
        'source27': ('4.845931', '5.210897'),
        'n_j': ('3.921701', '3.988346'),
        'power': ('3.821119', '3.884686'),
        'signed_cycle': ('2.634673', '2.672109'),
        'quinary_cycle': ('3.386255', '3.676449'),
        'quinary_finite': ('4.846329', '6.236838'),
        'quadratic': ('4.846329', '6.236838'),
        'doubling': ('4.846329', '6.236838'),
        'formal_marking': ('3.364498', '4.413590'),
    }
    for row in records['budgets']['cuts']:
        if row['N'] in [64, 256]:
            threshold = ceilings[row['name']][int(row['N'] == 256)]
            require(
                arb(row['budget']['mass_upper']) < arb(threshold),
                'displayed mass upper bound',
            )
    for row, threshold in zip(
        records['budgets']['complete_window_bounds'],
        ['1.039448', '1.632255', '3.838362'],
    ):
        bound = next(v for v in row['windows'] if v['B'] == 256)
        require(
            arb(bound['combined_debt_upper']) < arb(threshold),
            'complete finite-window debt',
        )
    checker.check(
        '37 full finite-mass budgets with exact rational trial costs and scale tails',
        len(records['budgets']['cuts']) == 37,
    )
    return records
