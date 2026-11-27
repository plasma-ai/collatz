"""Replay fixed completed sources and exact all-scale window witnesses."""

from fractions import Fraction as Q
from common import T, orbit, depth, full_pd, pairs, group_energy, bank_lower, bank_upper


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def collisions(xs):
    return sum(v * (v - 1) // 2 for v in pairs(xs).values())


def completed_sources(spec):
    r, M = spec['seed'], spec['length']
    base = [r]
    for _ in range(M):
        base.append(T(base[-1]))
    odd = sum(x % 2 for x in base[:M])
    modulus = 3**odd
    rows = []
    for exponent in spec['exponents']:
        numerator = 2**exponent - base[M]
        require(
            numerator > 0 and numerator % modulus == 0, 'exact completion parameter'
        )
        lift = numerator // modulus
        n = r + 2**M * lift
        xs = [n]
        for _ in range(M + 1):
            xs.append(T(xs[-1]))
        require(xs[M] == 2**exponent, 'completed endpoint')
        require([x % 2 for x in xs[:M]] == [x % 2 for x in base[:M]], 'common word')
        require(xs[M] % 2 == 0, 'appended even boundary determines all measured depths')
        require(len(set(xs)) == len(xs), 'distinct states through the measured prefix')
        for k in spec['cuts']:
            require(1 <= depth(xs[k]) <= 3, 'shallow odd cut')
            require(
                all(
                    depth(xs[t]) <= depth(xs[k]) + 2 * (t - k) // 3
                    for t in range(k, M + 1)
                ),
                'finite pd inequalities',
            )
            require(collisions(xs[:k]) == 0, 'collision-free measured prefix')
        rows.append(
            dict(exponent=exponent, seed_bits=n.bit_length(), cuts=spec['cuts'])
        )
    # After the power-of-two endpoint, every depth is at most one, proving
    # the infinite continuation of every checked full-pd inequality.
    values = set()
    z = 1
    while z not in values:
        values.add(z)
        z = 2 * z % 441
    require(
        T(T(1, 21), 21) == 116 and 116 not in values and len(values) == 42,
        'arbitrary odd multiplier completion step is not available',
    )
    return rows


def window(spec):
    n, A, B, R = (spec[k] for k in ['n', 'A', 'B', 'R'])
    xs, (start, repeat) = orbit(n, cap=30000)
    require(
        start is not None and start > B and repeat == 2,
        'complete distinct source window',
    )
    odd = [0]
    for x in xs:
        odd.append(odd[-1] + x % 2)
    require(n < 2**A, 'beyond the original binary horizon')
    require(
        all(10 * odd[t] > 17 * (t - odd[t]) for t in range(A, B + 1)),
        'strict count at every intermediate prefix',
    )
    cuts = [k for k in range(A, B + 1) if depth(xs[k]) <= 3 and full_pd(xs, start, k)]
    require(cuts[0] == A and cuts[-1] == B, 'both endpoints are shallow full-pd cuts')
    PF = collisions(xs[:B])
    PQ = collisions(xs[1 : B + 1])
    EF = 2 * B * B - B + 4 * PF
    EQ = 2 * B * B - B + 4 * PQ
    old_upper = bank_upper(A, R=R)
    lower_F = bank_lower(B, EF, R=R) - old_upper
    lower_Q = bank_lower(B, EQ, R=R) - old_upper
    if spec['kind'] == 'sigma':
        sigA = Q(xs[A] * 2**A, 3 ** odd[A])
        sigB = Q(xs[B] * 2**B, 3 ** odd[B])
        charge = sigB / sigA - 1
        require(charge >= 0, 'log ratio bounded above by ratio minus one')
        relevant = lower_Q
    else:
        charge = 4 * (n + 1) * Q(3, 4) ** A * (1 - Q(3, 4) ** (B - A))
        relevant = min(lower_F, lower_Q)
    require(relevant > Q(spec['gap_min']), 'retained rational bank increase')
    require(charge < Q(spec['charge_max']), 'retained rational charge bound')
    require(relevant > charge, 'the proposed full-window inequality fails')
    if 'P_B' in spec:
        require(PF == PQ == spec['P_B'], 'no accumulated pair collisions')
    return dict(
        n=n,
        A=A,
        B=B,
        kind=spec['kind'],
        cycle_start=start,
        full_pd_cuts=cuts,
        P_F_B=PF,
        P_Q_B=PQ,
        source_lower=str(lower_F),
        successor_lower=str(lower_Q),
        charge_upper=str(charge),
    )


def joining(spec):
    n, N, r = (spec[k] for k in ['n', 'N', 'r'])
    xs, (start, _) = orbit(n)
    require(start is not None and start > N, 'complete original prefix')
    par = [x % 2 for x in xs[:N]]
    o = sum(par)
    e = N - o
    EF = group_energy(xs[:N], par)
    EQ = group_energy(xs[1 : N + 1], par)
    require(
        (xs[N], depth(xs[N]), o, e, EF, EQ) == (53, 1, 39, 22, 5709, 5705),
        'joining witness pins',
    )
    require(
        full_pd(xs, start, N) and 10 * o > 17 * e and n < 2**N, 'joining hypotheses'
    )
    lam = Q(1, 4**r)
    lower = (EF - EQ) * lam**2 - (o * o + e * e) * EF * lam**3
    require(lower > 3 * lam**2, 'strictly positive joining with exact remainder')
    return dict(n=n, N=N, r=r, lower=str(lower), fourth_source=EF, fourth_successor=EQ)
