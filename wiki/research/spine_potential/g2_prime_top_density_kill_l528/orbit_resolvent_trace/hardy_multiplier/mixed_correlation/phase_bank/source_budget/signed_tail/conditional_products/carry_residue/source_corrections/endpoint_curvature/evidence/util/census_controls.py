"""Finite exact tests for mass/collision and original packet implications."""

from collections import Counter
from fractions import Fraction
from orbit_data import T, orbit, depth, full_pd, packet_labels


def prefix(n, N, a=3, c=1):
    xs = [n]
    for _ in range(N):
        xs.append(T(xs[-1], a, c))
    return xs


def energy(xs):
    count = Counter()
    for h in range(1, len(xs)):
        for t in range(len(xs) - h):
            count[h, xs[t + h] - xs[t]] += 1
    P = sum((v * (v - 1) // 2 for v in count.values()))
    N = len(xs)
    return (P, 2 * N * N - N + 4 * P)


def moment2(poly):
    return sum((v * v for v in poly.values()))


def density(terms):
    result = Counter()
    for t, x in terms:
        for u, y in terms:
            result[t - u, x - y] += 1
    return result


def row(n, N, a=3, c=1):
    xs = prefix(n, N, a, c)
    labels = packet_labels(xs[:-1])
    terms = {k: [] for k in ('A1', 'A0', 'B')}
    for i, lab in enumerate(labels):
        terms[lab].append((i + 1, xs[i + 1]))
    U = density(terms['A1']) + density(terms['A0'] + terms['B'])
    Z = density(terms['A1'] + terms['A0']) + density(terms['B'])
    P, E = energy(xs[:-1])
    PQ, EQ = energy(xs[1:])
    counts = dict(Counter(labels))
    out = dict(
        n=str(n),
        N=N,
        a=a,
        c=c,
        P=P,
        E=E,
        PQ=PQ,
        EQ=EQ,
        packet_counts=counts,
        EU=moment2(U),
        EZ=moment2(Z),
        psi_quadratic_coefficient=moment2(Z) - moment2(U),
    )
    out['strict_count'] = 10 * counts.get('B', 0) > 17 * (
        counts.get('A0', 0) + counts.get('A1', 0)
    )
    if a == 3:
        complete, (K, _) = orbit(n, a, c, cap=20000)
        if not K is not None:
            raise AssertionError('Required check: K is not None')
        p = len(complete) - K
        j = N if N < len(complete) else K + (N - K) % p
        out.update(
            K=K, period=p, full_pd=full_pd(complete, K, j), terminal_depth=depth(xs[-1])
        )
    return out


def rational_innovations():
    tested = 0
    for n in [1, 3, 9, 27, 64, 85]:
        xs = prefix(n, 16)
        for N in range(1, 16):
            for s in [-1, 1]:
                for u in [-1, 1]:
                    F = sum((s**t * u ** xs[t] for t in range(N)))
                    m = s**N * u ** xs[N]
                    source = u**n
                    Q = F + m - source
                    if not Q + source == F + m:
                        raise AssertionError('Required check: Q + source == F + m')
                    for r in range(4):
                        lam = Fraction(1, 4**r)

                        def W(y):
                            return lam * y / (1 + lam * y)

                        innovation = (
                            lam
                            * (1 + 2 * F * m)
                            / ((1 + lam * F * F) * (1 + lam * (F + m) ** 2))
                        )
                        J = (
                            lam
                            * (1 + 2 * Q * source)
                            / ((1 + lam * Q * Q) * (1 + lam * (F + m) ** 2))
                        )
                        if not innovation == W((F + m) ** 2) - W(F * F):
                            raise AssertionError(
                                'Required check: innovation == W((F + m) ** 2) - W(F * F)'
                            )
                        if not W(Q * Q) - W(F * F) + J == innovation:
                            raise AssertionError(
                                'Required check: W(Q * Q) - W(F * F) + J == innovation'
                            )
                        tested += 1
    return tested
