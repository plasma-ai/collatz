"""Exact ordered-tuple relation counts and forcing controls."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations_with_replacement
import math
from common import T, orbit, depth, full_pd, packet_labels


def data(n, N, a=3, c=1):
    xs = [n]
    for _ in range(N):
        xs.append(T(xs[-1], a, c))
    o = 0
    slopes = []
    for t, x in enumerate(xs[:N]):
        slopes.append(2 ** (N - t) * a**o)
        o += x % 2
    return (xs[:N], slopes)


def relation_moments(xs, slopes, k, witness=False):
    orig = Counter()
    lift = Counter()
    reps = defaultdict(dict)
    for inds in combinations_with_replacement(range(len(xs)), k):
        freq = Counter(inds)
        mult = math.factorial(k) // math.prod(
            (math.factorial(c) for c in freq.values())
        )
        h = sum(inds)
        d = sum((xs[i] for i in inds))
        e = sum((slopes[i] for i in inds))
        orig[h, d] += mult
        lift[h, d, e] += mult
        if witness:
            reps[h, d][e] = inds
    A = sum((c * c for c in orig.values()))
    B = sum((c * c for c in lift.values()))
    if A < B:
        raise AssertionError('Coarsening cannot lose positive integer collisions')
    pair = None
    if witness:
        for (h, d), group in reps.items():
            if len(group) > 1:
                rows = list(group.items())
                pair = dict(
                    left=rows[0][1],
                    right=rows[1][1],
                    time_sum=h,
                    spatial_sum=d,
                    lift_sums=[rows[0][0], rows[1][0]],
                )
                break
    return (A, B, pair)


def exact_controls():
    rows = []
    for n, N, a, c in [
        (27, 26, 3, 1),
        (5, 18, 3, -1),
        (7, 24, 5, 1),
        (2**20, 20, 3, 1),
        ((4**8 - 1) // 3, 16, 3, 1),
    ]:
        xs, slopes = data(n, N, a, c)
        lifted, _ = data(n + 2**N * 17, N, a, c)
        if lifted != [x + 17 * b for x, b in zip(xs, slopes)]:
            raise AssertionError('exact original integer lift')
        A2, B2, _ = relation_moments(xs, slopes, 2)
        A3, B3, rel = relation_moments(xs, slopes, 3, True)
        row = dict(
            n=n,
            N=N,
            a=a,
            c=c,
            A2=A2,
            B2=B2,
            A3=A3,
            B3=B3,
            rho2=A2 - B2,
            rho3=A3 - B3,
            relation=rel,
            repeated_states=N - len(set(xs)),
            lift_identity_verified=True,
        )
        if (n, N) == (27, 26):
            whole, (start, _) = orbit(n)
            row['full_pd'] = full_pd(whole, start, N)
            row['depth'] = depth(whole[N])
            row['odd'] = sum((x % 2 for x in xs))
            row['packet_counts'] = dict(Counter(packet_labels(xs)))
            r = 0
            while Q(1, 4**r) * N * N * A3 >= Q(A3 - B3, 2):
                r += 1
            lam = Q(1, 4**r)
            lower = lam**3 * (A3 - B3) - lam**4 * N * N * A3
            if not (A2 == B2 and lower > 0 and row['full_pd']):
                raise AssertionError('strict-count packet witness')
            row.update(r=r, source_minus_lift_lower=str(lower))
        rows.append(row)
    tapes = [[202, 208, 206, 212]]
    ys = []
    for j, d in enumerate([5, 11, 1925, 1937]):
        ys.extend([6 * (10**9 + (3 * j + k) ** 2) + 5 for k in [1, 2, 3]])
        ys.extend([4 * d, 2 * d, d])
    tapes.append([1] + ys[:-1])
    for xs in tapes:
        N = len(xs)
        o = 0
        slopes = []
        for t, x in enumerate(xs):
            slopes.append(2 ** (N - t) * 3**o)
            o += x % 2
        failures = [T(x) - y for x, y in zip(xs, xs[1:])]
        lifted = [x + 17 * b for x, b in zip(xs, slopes)]
        shifted_failures = [T(x) - y for x, y in zip(lifted, lifted[1:])]
        if failures != shifted_failures or not any(failures):
            raise AssertionError('formal forcing defects must persist')
        A2, B2, _ = relation_moments(xs, slopes, 2)
        A3, B3, _ = relation_moments(xs, slopes, 3)
        rows.append(
            dict(
                control='non-orbit' if N == 4 else 'formal packet prefix',
                N=N,
                forcing_failures=sum((x != 0 for x in failures)),
                lift_preserves_defects=True,
                rho2=A2 - B2,
                rho3=A3 - B3,
            )
        )
    return rows
