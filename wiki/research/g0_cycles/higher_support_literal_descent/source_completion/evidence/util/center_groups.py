"""Native seeds from cyclic, height-adjacent or arbitrary three/four phase supports."""

from itertools import combinations
from completion_common import F, gcd, ph, phases, neighbors


def groups(xs, mode):
    K = len(xs)
    ans = set()
    if K < 3:
        return sorted(
            {
                tuple(sorted(((i + j) % K for j in range(size))))
                for i in range(K)
                for size in (3, 4)
            }
        )
    if mode == "cyclic":
        for size in (3, 4):
            if size > K:
                continue
            for i in range(K):
                ans.add(tuple(sorted(((i + j) % K for j in range(size)))))
    elif mode == "height":
        order = sorted(range(K), key=xs.__getitem__)
        for size in (3, 4):
            for i in range(K - size + 1):
                ans.add(tuple(sorted(order[i : i + size])))
    elif mode == "all":
        for size in (3, 4):
            ans.update(combinations(range(K), size))
    else:
        raise ValueError(mode)
    return sorted(ans)


def run(w, m, b, mode):
    xs = phases(w, m, b)
    K, A = (len(w), sum(w))
    q = xs[0].denominator
    if min(xs) <= 0:
        return dict(mode=mode, wrong_sign_source=True)
    support = groups(xs, mode)
    branches = []
    for div in range(1, gcd(K, A) + 1):
        if gcd(K, A) % div:
            continue
        k, a = (K // div, A // div)
        D = abs(2**a - m**k)
        Q = gcd(q, D)
        h = abs(b) * Q // gcd(abs(b) * Q, D)
        starts = {}
        for g in support:
            values = [xs[i] for i in g]
            for method, c in [
                ("arithmetic", sum(values, F(0)) / len(values)),
                ("harmonic", F(len(values)) / sum((1 / x for x in values))),
            ]:
                for odd in neighbors(Q * c / h, 1):
                    y = F(h * odd, Q)
                    if y <= 0:
                        continue
                    starts.setdefault(
                        y, dict(group=g, method=method, center=str(c), seed=str(y))
                    )
        r = ph.refine_graph(starts, k, m, b, (K, max(xs)), None)
        branches.append(r)
    return dict(mode=mode, groups=len(support), branches=branches)


def cyclic_starts(w, m, b, d, a):
    xs = phases(w, m, b)
    q = xs[0].denominator
    D = abs(2**a - m**d)
    Q = gcd(q, D)
    h = abs(b) * Q // gcd(abs(b) * Q, D)
    starts = {}
    for g in groups(xs, "cyclic"):
        vals = [xs[i] for i in g]
        for method, c in [
            ("arithmetic", sum(vals, F(0)) / len(vals)),
            ("harmonic", F(len(vals)) / sum((1 / x for x in vals))),
        ]:
            for odd in neighbors(Q * c / h, 1):
                y = F(h * odd, Q)
                if y > 0:
                    starts.setdefault(
                        y, dict(group=g, method=method, center=str(c), seed=str(y))
                    )
    return (xs, starts)
