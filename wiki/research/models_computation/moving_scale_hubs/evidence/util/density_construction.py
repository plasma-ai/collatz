"""Complete predecessor forests and signed exit certificates.

All parameter domains are fixed in these helpers. Every source is counted once.
Integer or rational checks carry the evidence; floating displays are diagnostic.
No density existence, asymptotic bound or independent verification is inferred.
"""

from __future__ import annotations

import math
from collections import Counter, deque
from fractions import Fraction


def step(n, c=1, q=3):
    return (q * n + c) // 2 if n & 1 else n // 2


def require(ok, detail):
    if not ok:
        raise AssertionError(detail)


class Forest:
    """One complete functional graph, with cycles collapsed for ancestor queries."""

    def __init__(self, N, c):
        self.N, self.c = N, c
        parent = {}
        for start in range(1, N + 1):
            y, steps = start, 0
            while y not in parent:
                z = step(y, c)
                parent[y] = z
                y, steps = z, steps + 1
                require(
                    steps < 100000 and y.bit_length() < 256,
                    ('unresolved path; no exact census', start, y, steps),
                )
        indegree = dict.fromkeys(parent, 0)
        for z in parent.values():
            indegree[z] += 1
        queue = deque(y for y in parent if not indegree[y])
        order = []
        while queue:
            y = queue.popleft()
            order.append(y)
            z = parent[y]
            indegree[z] -= 1
            if not indegree[z]:
                queue.append(z)
        cycle_nodes = {y for y in parent if indegree[y]}
        cycles, component = [], {}
        for y in sorted(cycle_nodes):
            if y in component:
                continue
            cycle, z = [], y
            while z not in cycle:
                cycle.append(z)
                z = parent[z]
            root = -min(cycle)
            for z in cycle:
                component[z] = root
            cycles.append(cycle)
        peak = {}
        for cycle in cycles:
            for y in cycle:
                peak[y] = max(cycle)
        for y in reversed(order):
            peak[y] = max(y, peak[parent[y]])
            component[y] = component[parent[y]]
        children = {y: [] for y in parent}
        for cycle in cycles:
            root = component[cycle[0]]
            children[root] = list(cycle)
        for y in order:
            z = parent[y]
            children[component[z] if z in cycle_nodes else z].append(y)
        tin, tout, euler = {}, {}, []
        for cycle in cycles:
            root = component[cycle[0]]
            stack = [(root, False)]
            while stack:
                y, end = stack.pop()
                if end:
                    tout[y] = len(euler)
                    continue
                tin[y] = len(euler)
                euler.append(y)
                stack.append((y, True))
                stack.extend((z, False) for z in children[y])
        self.parent, self.cycles, self.cyclic = parent, cycles, cycle_nodes
        self.component, self.peak = component, peak
        self.tin, self.tout, self.euler = tin, tout, euler

    def interval(self, a):
        key = self.component[a] if a in self.cyclic else a
        return self.tin[key], self.tout[key]

    def hits(self, n, a):
        lo, hi = self.interval(a)
        return lo <= self.tin[n] < hi

    def counts(self, N, A):
        prefix = [0]
        for n in self.euler:
            prefix.append(prefix[-1] + (1 <= n <= N))
        return [0] + [
            prefix[self.interval(a)[1]] - prefix[self.interval(a)[0]]
            for a in range(1, A + 1)
        ]

    def diagonal(self, A):
        # Offline prefix of sources by ordinary numerical size, Euler subtree query.
        bit = [0] * (len(self.euler) + 1)

        def prefix(j):
            value = 0
            while j:
                value += bit[j]
                j -= j & -j
            return value

        output = [0]
        for a in range(1, A + 1):
            j = self.tin[a] + 1
            while j < len(bit):
                bit[j] += 1
                j += j & -j
            lo, hi = self.interval(a)
            output.append(prefix(hi) - prefix(lo))
        return output


def flux_checks(forest):
    c = forest.c
    rows, total = [], 0
    for a in (1, 2, 3, 5, 7, 27, 31, 41, 127, 703):
        defect = int(a not in forest.cyclic)
        bound = 2 * max(128, step(a, c) + 1)
        f = [False] + [forest.hits(n, a) for n in range(1, 2 * bound + 2)]
        S, even, odd, A, G, C = ([Fraction(0)] for _ in range(6))
        residue = (3 + c) // 2
        for n in range(1, 2 * bound + 2):
            S.append(S[-1] + Fraction(f[n], n))
            even.append(even[-1] + Fraction(f[n] and not n % 2, n))
            odd.append(odd[-1] + Fraction(f[n] and n % 2, n))
            A.append(A[-1] + Fraction(f[n] * (3 * (n % 3 == residue) - 1), 2 * n))
            G.append(
                G[-1]
                + f[n]
                * (
                    -Fraction(1, 2 * n)
                    + (Fraction(3, 2 * n - c) if n % 3 == residue else 0)
                )
            )
            C.append(C[-1] + (Fraction(f[n], n * (3 * n + c)) if n % 2 else 0))
        for X in range(1, bound + 1):
            b = (2 * X - c) // 3
            boundary = even[2 * X] - even[X] - odd[X] + odd[b]
            correction = Fraction(defect * (step(a, c) <= X), a)
            require(G[X] + correction == boundary, ('size flux', c, a, X))
            root_C = (
                Fraction(defect, a * (3 * a + c))
                if a % 2 and step(a, c) <= X
                else Fraction(0)
            )
            require(G[X] == A[X] + c * (C[b] - root_C), ('affine correction', c, a, X))
            require(
                sum(f[n] for n in range(2, X + 1, 2))
                == sum(f[1 : X // 2 + 1]) + defect * (not a % 2 and a <= X),
                ('parity root exception', c, a, X),
            )
            total += 1
        X = a
        b = (2 * X - c) // 3
        boundary = even[2 * X] - even[X] - odd[X] + odd[b]
        rows.append(
            dict(
                a=a,
                periodic=not defect,
                X=X,
                Ta=step(a, c),
                G=str(G[X]),
                boundary=str(boundary),
                proposed_one_over_a_lhs=str(G[X] + Fraction(1, a)),
                exact_root_correction=str(Fraction(defect * (step(a, c) <= X), a)),
            )
        )
    return dict(checked_levels=total, examples=rows)


def spatial_witnesses(forest):
    """Complete-mask witnesses against pointwise exponent and bias shortcuts."""
    c = forest.c
    residue = (3 + c) // 2
    bias = []
    for x in (1161, 1263) if c == 1 else (321,):
        b, H = (3 * x + 1) // 2, 65536
        F = sum(forest.peak[n] >= H for n in range(1, b + 1))
        Fr = sum(forest.peak[n] >= H for n in range(1, b + 1) if n % 3 == residue)
        low = sum(forest.peak[n] >= H for n in range(1, 256))
        require(low == 0 and 32 * (3 * Fr - F) > F, ('relative bias', c, x))
        bias.append(dict(x=x, b=b, H=H, F=F, Delta=3 * Fr - F, low=low))
    tree = None
    if c == 1:
        root, x = 703, 16384
        a, b = x // 2, (3 * x + 1) // 2
        mask = [False] + [forest.hits(n, root) for n in range(1, 2 * x + 1)]
        F, Fa, Fb, F2 = (sum(mask[1 : y + 1]) for y in (x, a, b, 2 * x))
        Fr = sum(mask[n] for n in range(1, b + 1) if n % 3 == residue)
        require(F == Fa + Fr + 1, 'nonperiodic root defect')
        require(F2 == 2 * F and 3 * Fr != Fb, 'local doubling counterexample')
        tree = dict(root=root, x=x, F=F, Fa=Fa, Fb=Fb, F2=F2, Fr=Fr)
    return dict(bias=bias, tree=tree)


def census(N=1 << 18):
    output = []
    A = 8191
    for c in (1, -1):
        f = Forest(N, c)
        E = f.diagonal(A)
        small = f.counts(256, A)
        direct, direct_E = Counter(), Counter()
        for n in range(1, 257):
            y, seen = n, set()
            while y not in seen:
                if y <= A:
                    direct[y] += 1
                    if n <= y <= 256:
                        direct_E[y] += 1
                seen.add(y)
                y = step(y, c)
        require(all(small[a] == direct[a] for a in range(1, A + 1)), 'direct census')
        require(all(E[a] == direct_E[a] for a in range(1, 257)), 'direct E')
        panels, crossings = [], []
        counts_by_N = {}
        for cutoff in (1 << 16, N):
            counts = f.counts(cutoff, A)
            counts_by_N[cutoff] = counts
            for X in (64, 128, 256, 512, 1024, 2048, 4096):
                roots = [a for a in range(X, 2 * X) if a % 3]
                argD = max(roots, key=lambda a: a * counts[a])
                argE = max(roots, key=lambda a: E[a])
                M = Fraction(argD * counts[argD], cutoff)
                square = Fraction(
                    sum((a * counts[a]) ** 2 for a in roots), X * cutoff**2
                )
                emoment = Fraction(sum(E[a] ** 2 for a in roots), X)
                tails = {
                    str(t): sum(a * counts[a] >= t * cutoff for a in roots)
                    for t in (1, 2, 4, 8, 16, 32, 64, 128)
                }
                panels.append(
                    dict(
                        N=cutoff,
                        X=X,
                        root_count=len(roots),
                        argD=argD,
                        max_aD=str(M),
                        max_aD_float=float(M),
                        max_aD_exponent=math.log(float(M), X),
                        argE=argE,
                        max_E=E[argE],
                        max_E_exponent=math.log(E[argE], X),
                        S2=str(square),
                        E_S2=str(emoment),
                        S1p2=sum((a * counts[a] / cutoff) ** 1.2 for a in roots) / X,
                        S1p5=sum((a * counts[a] / cutoff) ** 1.5 for a in roots) / X,
                        tail_counts=tails,
                    )
                )
            for relation in ('above', 'below'):
                candidates = [
                    a
                    for a in range(3, A + 1)
                    if a % 3
                    and (
                        (a * counts[a] > cutoff * E[a])
                        if relation == 'above'
                        else (a * counts[a] < cutoff * E[a])
                    )
                ]
                if candidates:
                    a = candidates[0]
                    crossings.append(
                        dict(
                            N=cutoff,
                            relation=relation,
                            a=a,
                            count=counts[a],
                            aD=str(Fraction(a * counts[a], cutoff)),
                            E=E[a],
                        )
                    )
        exact_escape = []
        for R in (64, 256, 1024, 4096, 16384):
            for H in (4096, 65536, 1048576, R**3):
                exact_escape.append(
                    dict(R=R, H=H, N=sum(f.peak[n] >= H for n in range(1, R)))
                )
        selected = []
        for a in (1, 2, 3, 5, 7, 27, 31, 41, 127, 703, 8191):
            selected.append(
                dict(
                    a=a,
                    E=E[a],
                    finite_counts={str(k): v[a] for k, v in counts_by_N.items()},
                    peak=f.peak[a],
                    periodic=a in f.cyclic,
                )
            )
        peak = 0
        square_failures = []
        for x in range(1, N + 1):
            peak = max(peak, f.peak[x])
            if x >= 127 and peak >= x * x:
                square_failures.append(x)
        output.append(
            dict(
                c=c,
                N=N,
                nodes=len(f.parent),
                unresolved=0,
                prefix_square_failures=square_failures,
                cycles=f.cycles,
                largest_visited=max(f.parent),
                direct_checks=dict(source_count=256, target_count=A),
                flux=flux_checks(f),
                spatial_witnesses=spatial_witnesses(f),
                panels=panels,
                crossing_examples=crossings,
                selected=selected,
                escape=exact_escape,
            )
        )
    return output


def block_coefficients(x, m):
    den = 3**m
    endpoints = Counter({x: den})
    for _ in range(m):
        new = Counter()
        for y, value in endpoints.items():
            if y == 1:
                continue
            require(value % 3 == 0, ('denominator', x, m, y, value))
            new[y // 2] += value
            new[(3 * y + 1) // 2] += value // 3
        endpoints = new
    M, tail = max(endpoints), 0
    coeff = {}
    for n in range(M, 0, -1):
        tail += endpoints[n]
        coeff[n] = den * (n <= x) - tail
    return den, coeff, M + 1


def exit_transport(charges, K, c):
    """First exit or repeat, preserving every signed integer coefficient."""
    memo, walks = {}, 0

    def label(n):
        nonlocal walks
        y, path, seen = n, [], set()
        while y < K and y not in memo and y not in seen:
            path.append(y)
            seen.add(y)
            y = step(y, c)
            walks += 1
        value = y if y >= K else memo.get(y, 0)
        for v in path:
            memo[v] = value
        return value

    groups, witness = Counter(), []
    for n, value in charges.items():
        if not value:
            continue
        z = label(n)
        if value > 0:
            witness.append((n, value, z))
        if z:
            groups[z] += value
    return {z: v for z, v in groups.items() if v}, walks, witness


def mergers():
    rows = []
    for c in (1, -1):
        for x in (31, 127, 511):
            for m in (1, 4, 8):
                den, coeff, K = block_coefficients(x, m)
                old = coeff
                previous = sum(max(v, 0) for v in old.values())
                panels = []
                for j in range(9):
                    ceiling = K * 2**j
                    new, steps, witness = exit_transport(old, ceiling, c)
                    positive = sum(max(v, 0) for v in new.values())
                    require(
                        positive <= previous,
                        ('transport contraction', c, x, m, ceiling),
                    )
                    if j in (0, 1, 4, 8):
                        direct, _, _ = exit_transport(coeff, ceiling, c)
                        require(
                            new == direct,
                            ('same sources after regrouping', c, x, m, ceiling),
                        )
                    panels.append(
                        dict(
                            K=ceiling,
                            positive=str(Fraction(positive, den)),
                            exit_count=len(new),
                            positive_groups=sum(v > 0 for v in new.values()),
                            new_steps=steps,
                            positive_witness=witness
                            if j == 1 and len(witness) <= 10
                            else [],
                            labels=list(new.items()) if len(new) <= 4 else [],
                        )
                    )
                    old, previous = new, positive
                    if not positive:
                        break
                rows.append(dict(c=c, x=x, m=m, panels=panels))
    return rows


def horizon_obstruction():
    rows = []
    for ell in range(1, 13):
        x = 2 ** (ell + 1)
        n = x - 1
        den, coeff, K = block_coefficients(x, 1)
        transported = Counter()
        origins = []
        target = 2 * 3**ell - 1
        for z, value in coeff.items():
            y = z
            for _ in range(ell):
                y = step(y)
            transported[y] += value
            if y == target:
                origins.append(z)
        require(origins == [n], ('unique all-odd origin', ell, origins))
        require(
            Fraction(transported[target], den) == Fraction(2, 3),
            ('unpaid positive charge', ell),
        )
        rows.append(
            dict(
                ell=ell, x=x, source=n, target=target, support=K - 1, coefficient='2/3'
            )
        )
    return rows


def affine_cancellation():
    """Two disjoint exact triangle families; no recursive closure is assumed."""
    rows = []
    for c in (1, -1):
        for x in (32, 64, 127, 288, 511, 1024, 4096):
            den, coeff, _ = block_coefficients(x, 1)
            triangles = []
            for u in range(1, x // 2 + 1):
                wnum = 2 * u - c
                if (
                    4 * u > x
                    and 8 * u <= 3 * x - (4 if c == -1 else 0)
                    and wnum % 3 == 0
                ):
                    w = wnum // 3
                    triangles.append((2 * u, u, w))
            for n in range(1, x + 1):
                if n % 8 == (3 if c == 1 else 5) and 9 * n + 5 * c > 8 * x:
                    u, v = (3 * n + c) // 2, (9 * n + 5 * c) // 8
                    triangles.append((n, u, v))
            used = set()
            for p, u, v in triangles:
                require(
                    len({p, u, v}) == 3 and not used.intersection((p, u, v)),
                    'disjoint affine matching',
                )
                used.update((p, u, v))
                require(
                    (coeff[p], coeff[u], coeff[v]) == (2, -1, -1),
                    ('signed triangle', c, x, p, u, v),
                )
                if not p % 2:
                    require(step(p, c) == u and step(v, c) == u, 'low triangle')
                else:
                    require(
                        step(p, c) == u and step(u, c) == 2 * v and step(2 * v, c) == v,
                        'high triangle',
                    )
                for n in (p, u, v):
                    coeff[n] = 0
            remaining = [n for n, value in coeff.items() if value > 0]
            require(
                len(remaining) == x - x // 2 - len(triangles),
                'exact positive coefficient reduction',
            )
            rows.append(
                dict(
                    c=c,
                    x=x,
                    triangles=len(triangles),
                    remaining_positive_count=len(remaining),
                    remaining_even=sorted(n for n in remaining if not n % 2)[:4],
                    residual_raw_mass=str(Fraction(2 * len(remaining), den)),
                )
            )
    return rows


def cancellation_ceiling():
    """First test of explicit ceiling proposals, not evidence of a uniform bound."""
    rows = []
    points = sorted(
        {127, 128, 255, 511, 703, 1023, 1819, 2047, 3071, 4095, 6143, 6171, 8191}
    )
    for c in (1, -1):
        for x in points:
            for m in (1, 4, 8):
                den, coeff, base = block_coefficients(x, m)
                old, panels = coeff, []
                for K in sorted(
                    {max(base, 64 * x), max(base, 256 * x), max(base, x * x)}
                ):
                    old, steps, _ = exit_transport(old, K, c)
                    pos = sum(max(v, 0) for v in old.values())
                    panels.append(
                        dict(
                            K=K,
                            positive=str(Fraction(pos, den)),
                            positive_groups=sum(v > 0 for v in old.values()),
                            remaining_labels=len(old),
                            new_steps=steps,
                        )
                    )
                rows.append(dict(c=c, x=x, m=m, panels=panels))
    return rows


def cancellation_with_survivors():
    rows = []
    for c in (1, -1):
        for K in (256, 1024, 4096):
            labels = {}
            for n in range(1, K):
                y, seen, path = n, set(), []
                while y < K and y not in labels and y not in seen:
                    seen.add(y)
                    path.append(y)
                    y = step(y, c)
                z = y if y >= K else labels.get(y, 0)
                for v in path:
                    labels[v] = z
            for m in (1, 4, 8):
                successes, count, tested = [], 0, 0
                for x in range(2, K):
                    den, coeff, base = block_coefficients(x, m)
                    if base > K:
                        break
                    tested += 1
                    groups, surviving_positive = Counter(), 0
                    for n, v in coeff.items():
                        if labels[n]:
                            groups[labels[n]] += v
                            surviving_positive += max(v, 0)
                    upper = sum(max(v, 0) for v in groups.values())
                    if not upper and surviving_positive:
                        count += 1
                        if len(successes) < 3:
                            successes.append(
                                dict(
                                    x=x,
                                    raw_positive=str(Fraction(surviving_positive, den)),
                                    grouped=list(groups.items())
                                    if len(groups) <= 4
                                    else [],
                                    surviving_labels=len(groups),
                                )
                            )
                rows.append(
                    dict(
                        c=c,
                        K=K,
                        m=m,
                        tested=tested,
                        nontrivial_zero_certificates=count,
                        examples=successes,
                    )
                )
    return rows


def depth_sums():
    rows = []
    scale = 1 << 70
    for c, q in ((1, 3), (-1, 3), (1, 5)):
        for a in (1, 3, 31, 703):
            level = [a]
            earlier = set()
            panel = []
            for k in range(33):
                lo = sum(a * scale // n for n in level)
                hi = lo + len(level)
                if k in (0, 1, 2, 4, 8, 12, 16, 24, 32):
                    panel.append(
                        dict(
                            k=k,
                            nodes=len(level),
                            W_interval=[
                                float(Fraction(lo, scale)),
                                float(Fraction(hi, scale)),
                            ],
                            numerator_bounds=[lo, hi],
                            denominator=scale,
                            least=min(level),
                            largest=max(level),
                            repeated_at_earlier_depth=sum(n in earlier for n in level),
                        )
                    )
                if k == 32:
                    break
                earlier.update(level)
                new = []
                for y in level:
                    inverse = [2 * y]
                    if (2 * y - c) % q == 0:
                        n = (2 * y - c) // q
                        if n > 0 and n % 2:
                            inverse.append(n)
                    residue = (q + c) // 2
                    expected = Fraction(1, 2 * y) + (
                        Fraction(q, 2 * y - c) if y % q == residue else 0
                    )
                    require(
                        sum((Fraction(1, n) for n in inverse), Fraction(0)) == expected,
                        ('critical local flux', q, c, y),
                    )
                    new.extend(inverse)
                require(
                    len(set(new)) == len(new), ('duplicate at fixed depth', q, c, a, k)
                )
                level = new
            rows.append(dict(q=q, c=c, a=a, panel=panel))
    return rows


def ordering():
    scale, N = 1 << 70, 1 << 18
    output = []
    for c in (1, -1):
        f = Forest(N, c)
        fluxes, overlaps = [], []
        for a in (1, 3, 31, 703):
            for X in (2048, 8192, 65536):
                b = (2 * X - c) // 3
                pos = [n for n in range(X + 1, 2 * X + 1) if not n % 2 and f.hits(n, a)]
                neg = [n for n in range(b + 1, X + 1) if n % 2 and f.hits(n, a)]
                p = sum(scale // n for n in pos)
                q = sum(scale // n for n in neg)
                lo, hi = (
                    Fraction(a * (p - q - len(neg)), scale),
                    Fraction(a * (p + len(pos) - q), scale),
                )
                fluxes.append(
                    dict(
                        a=a,
                        X=X,
                        periodic=a in f.cyclic,
                        scaled_size_flux_interval=[str(lo), str(hi)],
                        displayed_interval=[float(lo), float(hi)],
                    )
                )
        H = 4096
        top = (3 * H - 2) // 2
        for R in (64, 256, 1024):
            counts = f.counts(R - 1, top)
            labels = Counter()
            for n in range(1, R):
                if f.peak[n] < H:
                    continue
                y = n
                while y < H:
                    y = step(y, c)
                require(H <= y <= top, ('first crossing', c, n, y))
                labels[y] += 1
            Nescape = sum(labels.values())
            total = sum(counts[H : top + 1])
            maximum = max(counts[H : top + 1])
            require(
                maximum <= Nescape <= total, ('marginal versus first entrance', c, R)
            )
            require(
                Nescape == sum(f.peak[n] >= H for n in range(1, R)),
                'complete escape count',
            )
            overlaps.append(
                dict(
                    R=R,
                    H=H,
                    Nescape=Nescape,
                    marginal_sum=total,
                    marginal_max=maximum,
                    first_entry_fibres=len(labels),
                    first_entries=sorted(labels.items()),
                )
            )
        output.append(dict(c=c, size_flux=fluxes, first_entry=overlaps))
    return output


def summable_mass():
    """Summable mass has a uniform truncation error; finite density does not."""
    scale, N, A = 1 << 70, 1 << 18, 8191
    result = []
    for c in (1, -1):
        f = Forest(N, c)
        panels = []
        for cutoff in (1 << 16, N):
            prefix, counts = [0], [0]
            for n in f.euler:
                present = 1 <= n <= cutoff
                prefix.append(prefix[-1] + (scale // (n * (n + 1)) if present else 0))
                counts.append(counts[-1] + present)

            def mass(a):
                if a not in f.parent:
                    return 0, 0
                lo, hi = f.interval(a)
                return prefix[hi] - prefix[lo], counts[hi] - counts[lo]

            for a in range(1, A + 1):
                if a in f.cyclic:
                    continue
                inverse = [2 * a]
                if (2 * a - c) % 3 == 0:
                    z = (2 * a - c) // 3
                    if z > 0 and z % 2:
                        inverse.append(z)
                value, hits = mass(a)
                require(
                    value
                    == (scale // (a * (a + 1)) if a <= cutoff else 0)
                    + sum(mass(z)[0] for z in inverse),
                    ('summable root recurrence', c, a),
                )
                require(
                    hits == (a <= cutoff) + sum(mass(z)[1] for z in inverse),
                    ('count root recurrence', c, a),
                )
            windows = []
            for X in (64, 256, 1024, 4096):
                roots = range(X, 2 * X)
                a = max(roots, key=lambda a: mass(a)[0])
                lower = Fraction(mass(a)[0], scale)
                upper = max(Fraction(sum(mass(z)), scale) for z in roots) + Fraction(
                    1, cutoff + 1
                )
                windows.append(
                    dict(
                        X=X,
                        argmax_lower=a,
                        max_mass_interval=[str(lower), str(upper)],
                        displayed_interval=[float(lower), float(upper)],
                    )
                )
            selected = []
            for a in (1, 3, 31, 703, 8191):
                lo, count = mass(a)
                upper = Fraction(lo + count, scale) + Fraction(1, cutoff + 1)
                selected.append(
                    dict(
                        a=a,
                        mass_interval=[str(Fraction(lo, scale)), str(upper)],
                        displayed_interval=[lo / scale, float(upper)],
                    )
                )
            panels.append(
                dict(
                    N=cutoff,
                    above_height=max(f.peak[n] for n in range(1, cutoff + 1)),
                    uniform_tail_bound=str(Fraction(1, cutoff + 1)),
                    windows=windows,
                    selected=selected,
                )
            )
        result.append(
            dict(q=3, c=c, panels=panels, inverse_rows_checked=2 * (A - len(f.cyclic)))
        )
    # A control with explicitly unpaid starts. No finite growth trace is called divergent.
    N5, unknown = 256, []
    masses = Counter()
    for n in range(1, N5 + 1):
        y, seen, t = n, set(), 0
        weight = Fraction(1, n * (n + 1))
        while y not in seen and t < 10000 and y.bit_length() <= 512:
            if y <= 128:
                masses[y] += weight
            seen.add(y)
            y, t = step(y, q=5), t + 1
        if y not in seen:
            unknown.append(n)
    unresolved_mass = sum((Fraction(1, n * (n + 1)) for n in unknown), Fraction(0))
    result.append(
        dict(
            q=5,
            c=1,
            N=N5,
            unresolved_starts=unknown,
            unresolved_mass=str(unresolved_mass),
            unresolved_mass_float=float(unresolved_mass),
            tail_mass=str(Fraction(1, N5 + 1)),
            selected=[
                dict(
                    a=a,
                    lower=str(masses[a]),
                    upper=str(
                        min(
                            Fraction(1),
                            masses[a] + unresolved_mass + Fraction(1, N5 + 1),
                        )
                    ),
                )
                for a in (1, 3, 31, 127)
            ],
        )
    )
    return result
