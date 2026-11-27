"""Full-successor periodic trials and permanent spatial-isolation credits."""

from tail_paths import require
from collections import Counter
from fractions import Fraction as F
from source_cutoff import ceil_log4, complete, full_pd, orbit
from envelope import scales, periodic_all_cut_certificate


def eventual_support(n, a=3, c=1, V=3):
    raw, K, p = complete(n, a, c)
    xs = orbit(n, K + 3 * p + 1, a, c)
    starts = [t for t in full_pd(xs, K, p, V) if t < K + 2 * p]
    require(
        any((K <= t < K + p for t in starts)), 'any((K <= t < K + p for t in starts))'
    )

    def at(t):
        return raw[t] if t < len(raw) else raw[K + (t - K) % p]

    deltas = set()
    for h in range(1, K + p + 1):
        counts = Counter((at(t + h) - at(t) for t in starts))
        deltas.update((d for d, count in counts.items() if count >= 2))
    support = {0} | deltas | {-d for d in deltas}
    forbidden = {d - e for d in support for e in support}
    states = set(raw[1:]) if K else set(raw)
    transient = raw[1:K]
    isolated = [
        x for x in transient if all((x == y or x - y not in forbidden for y in states))
    ]
    return dict(
        n=str(n),
        a=a,
        c=c,
        V=V,
        K=K,
        p=p,
        R=ceil_log4(n.bit_length()),
        source_bits=n.bit_length(),
        support=sorted(support),
        support_size=len(support),
        isolated_count=len(isolated),
        isolated_states=[str(x) for x in isolated],
    )


def isolation_certificate(K, p, R, D):
    alpha, beta = (2 * p + 2, 2 * K + 2 * p)
    lower = F(D, 4**R + D)
    limit_bound = F(alpha, 2 ** (R + 2)) + F(beta, 3 * 4 ** (R + 1)) - F(3, 4) * lower
    cap = F(1, 2**R)
    out = dict(
        lower_w_R=str(lower),
        limit_upper=str(limit_bound),
        cap=str(cap),
        certified=limit_bound < cap,
    )
    if out['certified']:
        for L in range(max(60, R + 12, ceil_log4(K + p) + 12)):
            J = scales(4**L)
            boundary = F(3, 4) * (F(alpha, 2 ** (J - 1)) + F(beta, 4 ** (J - 1)))
            if J > R and limit_bound + boundary <= cap:
                out.update(
                    valid_for_N_at_least=max(K + p, 4 ** max(0, L - 1) + 1),
                    finite_boundary=str(boundary),
                    finite_bound=str(limit_bound + boundary),
                )
                break
        else:
            raise AssertionError('finite tail certification exhausted')
    return out


def direct_trial(n, a, c, N, r):
    raw, K, p = complete(n, a, c)
    L = 2**r
    require(L >= p and N >= K + 2 * p + 2 * L, 'L >= p and N >= K + 2 * p + 2 * L')
    xs = orbit(n, N + 1, a, c)
    m = L // p
    weights = [N - K - j * p for j in range(1, m + 1)]
    Z = 2 * sum(weights)
    q = {0: Z}
    for j, w in enumerate(weights, 1):
        q[j * p] = -w
        q[-j * p] = -w
    require(sum(q.values()) == 0, 'sum(q.values()) == 0')
    product = Counter()
    for t, x in enumerate(xs[1 : N + 1], 1):
        for h, coeff in q.items():
            product[t + h, x] += coeff
    bias = F(sum((v * v for h, v in q.items() if h)), Z * Z)
    energy = F(sum((v * v for v in product.values())), Z * Z)
    cost = bias + F(1, 4**r) * energy
    bound = F(2 * p + 2, L) + F(2 * K, L * L)
    require(bias <= F(2 * p, L), 'bias <= F(2 * p, L)')
    require(energy <= 2 * K + 2 * L, 'energy <= 2 * K + 2 * L')
    require(cost <= bound, 'cost <= bound')
    return dict(
        n=n,
        a=a,
        c=c,
        N=N,
        r=r,
        K=K,
        p=p,
        bias=str(bias),
        full_successor_energy=str(energy),
        cost=str(cost),
        bound=str(bound),
        terminal=xs[N],
    )


def family_checks():
    finite = []
    for m in range(3, 33):
        row = eventual_support(2**m)
        require(set(row['support']) == {-1, 0, 1}, "set(row['support']) == {-1, 0, 1}")
        require(row['isolated_count'] >= m - 3, "row['isolated_count'] >= m - 3")
        finite.append(
            dict(
                family='power',
                m=m,
                support=row['support'],
                isolated=row['isolated_count'],
            )
        )
        if m >= 6 and m % 2 == 0:
            row = eventual_support((2**m - 1) // 3)
            require(
                set(row['support']) == {-1, 0, 1}, "set(row['support']) == {-1, 0, 1}"
            )
            require(row['isolated_count'] >= m - 3, "row['isolated_count'] >= m - 3")
            finite.append(
                dict(
                    family='odd_completion',
                    m=m,
                    support=row['support'],
                    isolated=row['isolated_count'],
                )
            )
    Q = 256
    y = F(1, 4) - F(3, Q)
    worst = F(3, 2 * 16) + y / 6 + F(2, 3 * Q) - F(3, 4) * y / (1 + y)
    require(worst < 0, 'worst < 0')
    small = []
    for family in ['power', 'odd_completion']:
        for m in range(1, 67):
            if family == 'odd_completion' and (m < 2 or m % 2):
                continue
            n = 2**m if family == 'power' else (2**m - 1) // 3
            R = ceil_log4(n.bit_length())
            if R >= 4:
                continue
            raw, K, p = complete(n)
            cert = periodic_all_cut_certificate(K, p, R)
            require(cert['certified'], "cert['certified']")
            small.append(dict(family=family, m=m, R=R, certified=True))
    huge = []
    for m in [2**20, 2**80, 2**280]:
        for family, B in [('power', m + 1), ('odd_completion', m - 1)]:
            R = ceil_log4(B)
            cert = isolation_certificate(m - 1, 2, R, m - 3)
            require(
                cert['certified'] and F(cert['limit_upper']) < 0,
                "cert['certified'] and F(cert['limit_upper']) < 0",
            )
            huge.append(dict(family=family, m=str(m), R=R, certificate=cert))
    return dict(
        finite_support_checks=finite,
        worst_limit_upper=str(worst),
        small_family_cases=small,
        giant_cases=huge,
    )


def small_uniform_certificates():
    """The four rational profiles used in the all-family proof."""
    out = []
    expected = [
        (16, F(1, 17), F(253, 512)),
        (64, F(1, 17), F(253, 1024)),
        (256, F(3, 68), F(1419, 16384)),
        (256, F(1, 34), F(1103, 16384)),
    ]
    for R, (last, maximum, tail) in enumerate(expected):
        certificate = periodic_all_cut_certificate(4**R, 2, R)
        require(certificate['certified'], 'uniform small-family certificate')
        require(certificate['tail_from_N'] == last + 1, 'finite endpoint')
        require(
            max(F(v['bound']) for v in certificate['tests']) == maximum,
            'finite envelope maximum',
        )
        require(F(certificate['tail_bound']) == tail, 'uniform later tail')
        out.append(dict(R=R, certificate=certificate))
    return out


def run():
    out = dict(trials=[], sources=[], families=family_checks())
    cases = [
        (1, 3, 1),
        (16, 3, 1),
        (27, 3, 1),
        (2**64, 3, 1),
        ((4**32 - 1) // 3, 3, 1),
        (2081751768559, 3, 1),
        (93571393692802302, 3, 1),
        (5, 3, -1),
        (17, 3, -1),
        (13, 5, 1),
    ]
    for n, a, c in cases:
        row = eventual_support(n, a, c)
        row['isolation_certificate'] = isolation_certificate(
            row['K'], row['p'], row['R'], row['isolated_count']
        )
        row['periodic_certificate'] = periodic_all_cut_certificate(
            row['K'], row['p'], row['R']
        )
        out['sources'].append(row)
        for r in [4, 5]:
            N = max(256, row['K'] + 2 * row['p'] + 2 * 2**r)
            out['trials'].append(direct_trial(n, a, c, N, r))
    out['small_uniform_certificates'] = small_uniform_certificates()
    for n, a, c in [(5, 3, -1), (17, 3, -1), (13, 5, 1)]:
        _, K, p = complete(n, a, c)
        require(
            periodic_all_cut_certificate(K, p, ceil_log4(n.bit_length()))['certified'],
            'signed and quinary positive cycles satisfy the all-cut bound',
        )
    return out
