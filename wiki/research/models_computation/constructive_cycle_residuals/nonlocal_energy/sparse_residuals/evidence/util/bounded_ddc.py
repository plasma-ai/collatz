"""Complete exact DDC decision, cubic forms via quadratic residue buckets.
For each e<=ceil(log_3(5 max a)), use a cheapest distinct odd coordinate
at the required residue. A success at larger e already succeeds at the cap.
Retains original D and all numerators. Positive sources only.
"""

import itertools
from residual_helpers import source, vals, require


def decide(w, p=3, c=1):
    D, ns, ls = source(w, p, c)
    require(all(n > 0 for n in ns), 'positive source for crude cost')
    n = len(ns)
    low = min(ns)
    high = max(ns)
    z = 0
    ps = None
    pairbest = None

    def finish(terms, kind):
        N = sum(t * ns[i] for t, i in terms)
        S = sum(abs(t) * ns[i] for t, i in terms)
        a, b, s = vals(N, p)
        M = (1 << a) * p**b
        require(N != 0 and S < D * M, 'extracted strict nonzero crude certificate')
        return dict(
            success=True,
            kind=kind,
            terms=[(t, ls[i]) for t, i in terms],
            N=N,
            S=S,
            M=M,
            v2=a,
            vp=b,
            D=D,
            ns=ns,
            ls=ls,
        )

    for i, j in itertools.combinations(range(n), 2):
        N = ns[i] - ns[j]
        if N == 0:
            z += 1
            continue
        a, b, s = vals(N, p)
        M = (1 << a) * p**b
        S = ns[i] + ns[j]
        if ps is None or s < ps:
            ps = s
        if pairbest is None or S * pairbest[1] < pairbest[0] * M:
            pairbest = (S, M)
        if S < D * M:
            return finish(((1, i), (-1, j)), 'pair')
    for i in range(n):
        a, b, s = vals(ns[i], p)
        if ns[i] < D * p**b:
            return finish(((1, i),), 'odd1')
        for j in range(n):
            if i == j:
                continue
            for t in (2, -2):
                N = ns[i] + t * ns[j]
                a, b, s = vals(N, p)
                if ns[i] + 2 * ns[j] < D * p**b:
                    return finish(((1, i), (t, j)), 'odd2')
    M = 1
    e = 0
    checks = 0
    order = sorted(range(n), key=ns.__getitem__)
    while M * D <= 5 * high:
        e += 1
        M *= p
        bound = M * D
        active = [i for i in order if ns[i] < bound]
        residues = {}
        r = {i: ns[i] % M for i in active}
        for i in active:
            bucket = residues.setdefault(r[i], [])
            if len(bucket) < 3:
                bucket.append(i)
        for mag in (1, 2):
            act = [i for i in active if mag * ns[i] + low < bound]
            for jj, j in enumerate(act):
                for k in act[jj + 1 :]:
                    cost = mag * (ns[j] + ns[k])
                    if cost + low >= bound:
                        break
                    for s, t in ((mag, mag), (mag, -mag), (-mag, mag), (-mag, -mag)):
                        target = (-s * r[j] - t * r[k]) % M
                        checks += 1
                        for i in residues.get(target, []):
                            if i == j or i == k:
                                continue
                            if cost + ns[i] >= bound:
                                break
                            return finish(((1, i), (s, j), (t, k)), 'odd3')
    return dict(
        success=False,
        D=D,
        ns=ns,
        ls=ls,
        ps=ps,
        pairbest=pairbest,
        zeros=z,
        max_e=e,
        checks=checks,
    )
