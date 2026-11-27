"""Exact monotone envelopes; no orbit or quadrature assumptions in the envelope."""

from tail_paths import require
from fractions import Fraction as F
from source_cutoff import ceil_log4, complete, full_pd, orbit


def scales(N):
    L = ceil_log4(N)
    return L + ceil_log4(L + 1) + 2


def envelope(R, upper):
    J = len(upper)
    d = max(0, J - R - 1)
    if d == 0:
        return F(0)
    if d <= 3:
        return F(d, 4) * upper[-1]
    return sum(upper[R + 4 :], F(0)) / 4 + F(3, 4) * upper[-1]


def generic(N, R):
    return envelope(R, [F(N, N + 4**r) for r in range(scales(N))])


def periodic_upper(N, K, p, R):
    alpha, beta = (2 * p + 2, 2 * K + 2 * p)
    return envelope(
        R,
        [min(F(N, N + 4**r), F(alpha, 2**r) + F(beta, 4**r)) for r in range(scales(N))],
    )


def periodic_all_cut_certificate(K, p, R):
    alpha, beta = (2 * p + 2, 2 * K + 2 * p)
    asym = F(alpha, 2 ** (R + 5)) + F(beta, 3 * 4 ** (R + 4))
    cap = F(1, 2**R)
    if asym >= cap:
        return dict(
            certified=False, reason='upper bound does not certify', asym=str(asym)
        )
    tests = []
    for L in range(40):
        N = 4**L
        bound = periodic_upper(N, K, p, R)
        tests.append(dict(L=L, N=N, bound=str(bound), passes=bound <= cap))
        J = scales(N)
        if J > R + 4:
            tail = asym + F(3, 4) * (F(alpha, 2 ** (J - 1)) + F(beta, 4 ** (J - 1)))
            if tail <= cap:
                return dict(
                    certified=all((t['passes'] for t in tests)),
                    asym=str(asym),
                    tail_from_N=N + 1,
                    tail_bound=str(tail),
                    tests=tests,
                )
    raise AssertionError('finite certification search exhausted')


def sharpness():
    count = 0
    for N in [1, 2, 3, 16, 65, 853, 1024, 16384, 2**20]:
        g = [F(N, N + 4**r) for r in range(scales(N))]
        for R in range(len(g) + 2):
            d = max(0, len(g) - R - 1)
            if d == 0:
                continue
            c = g[-1] if d <= 3 else g[R + 3]
            w = [min(c, v) for v in g]
            A = sum((w[r] - F(3, 4) * w[r - 1] for r in range(R + 1, len(w))), F(0))
            require(A == envelope(R, g), 'A == envelope(R, g)')
            require(
                all((w[r + 1] <= w[r] <= g[r] for r in range(len(w) - 1))),
                'all((w[r + 1] <= w[r] <= g[r] for r in range(len(w) - 1)))',
            )
            count += 1
    return count


def run(glide_records):
    from source_cutoff import ceil_log4

    out = dict(sharp_profiles=sharpness(), all_cut_certificates=[], long_cut=[])
    total = 0
    for item in glide_records:
        n, first = item['n'], item['first_collision_N']
        raw, K, p = complete(n)
        xs = orbit(n, max(2 * K + 2 * p + 1, 128))
        starts = full_pd(xs, K, p, 3)
        cuts = sorted(set([N for N in starts if 2 <= N < first] + [max(2, first - 1)]))
        cuts = [N for N in cuts if N < first]
        require(len(cuts) == item['cuts_tested'], 'glide cutoff coverage')
        R = ceil_log4(n.bit_length())
        require(
            all(generic(N, R) <= F(1, 2**R) for N in cuts), 'generic glide envelope'
        )
        total += len(cuts)
        cert = periodic_all_cut_certificate(K, p, R)
        require(cert['certified'], 'all-cut completed-source certificate')
        out['all_cut_certificates'].append(dict(n=n, K=K, p=p, R=R, certificate=cert))
        g, b = generic(2**20, R), periodic_upper(2**20, K, p, R)
        require(g > F(1, 2**R) >= b, 'long cut separates generic and periodic bounds')
        out['long_cut'].append(dict(n=n, R=R, generic=str(g), periodic=str(b)))
    for n in [1, 16, 27, 2**64, (4**32 - 1) // 3, 5, 13]:
        cuts = [4, 16, 64] if n == 13 else [4, 16, 64, 256, 1024]
        R = ceil_log4(n.bit_length())
        require(
            all(generic(N, R) <= F(1, 2**R) for N in cuts),
            'generic original-bank range',
        )
        total += len(cuts)
    require(
        all(generic(N, 0) <= 1 for N in [4, 16, 64, 256, 1024]),
        'generic formal-control range',
    )
    out['generic_cutoffs'] = total + 5
    return out
