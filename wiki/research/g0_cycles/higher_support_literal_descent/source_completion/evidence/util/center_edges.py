"""Incident-layer and pooled-center tests using actual map edges."""

from completion_common import F, phases, neighbors, decode, odd_step, canonical


def cycles_in(pool, m, b):
    answer = set()
    for start in sorted(pool):
        seen, path = ({}, [])
        x = start
        while x in pool and x not in seen:
            seen[x] = len(path)
            path.append(x)
            x, _ = odd_step(x, m, b)
        if x in seen:
            answer.add(canonical(tuple(path[seen[x] :])))
    return sorted(answer, key=lambda v: (len(v), max(v)))


def run(w, m, b):
    xs = phases(w, m, b)
    if min(xs) <= 0:
        return dict(wrong_sign=True)
    K, A, q = (len(w), sum(w), xs[0].denominator)
    rank = (K, max(xs))
    out, whole_pool = ([], set())
    for size in (3, 4):
        for method in ("arithmetic", "harmonic"):
            centers = []
            layers = []
            for i in range(K):
                g = [xs[(i + j) % K] for j in range(size)]
                c = (
                    sum(g, F(0)) / size
                    if method == "arithmetic"
                    else F(size) / sum((1 / x for x in g))
                )
                centers.append(c)
                layers.append(set(neighbors(c, q)))
            pool = set.union(*layers)
            whole_pool.update(pool)
            edges = []
            for i, layer in enumerate(layers):
                edges.append(
                    [
                        (x, y, e)
                        for x in sorted(layer)
                        for y, e in [odd_step(x, m, b)]
                        if y in layers[(i + 1) % K]
                    ]
                )
            closed = []
            for x in sorted(layers[0]):
                z, word, path = decode(x, K, m, b)
                if z == x and all((path[i] in layers[i] for i in range(K))):
                    closed.append((x, word))
            pool_cycles = cycles_in(pool, m, b)
            orbit_rows = []
            for x in sorted(pool):
                z, word, path = decode(x, K, m, b)
                if z is None:
                    continue
                escaped = [
                    (j, y)
                    for j, y in enumerate(path + [z])
                    if y < min(xs) or y >= max(xs)
                ]
                if escaped:
                    orbit_rows.append((x, escaped[0]))
            out.append(
                dict(
                    size=size,
                    method=method,
                    centers=list(map(str, centers)),
                    layers=[list(map(str, sorted(v))) for v in layers],
                    edges=[[(str(x), str(y), e) for x, y, e in e] for e in edges],
                    empty_edge_layers=[i for i, e in enumerate(edges) if not e],
                    closed=[(str(x), v) for x, v in closed],
                    pool_size=len(pool),
                    pool_cycles=[list(map(str, c)) for c in pool_cycles],
                    escaping_prefixes=[
                        (str(x), (j, str(y))) for x, (j, y) in orbit_rows
                    ],
                )
            )
    all_cycles = cycles_in(whole_pool, m, b)
    return dict(
        word=w,
        m=m,
        b=b,
        phases=list(map(str, xs)),
        tests=out,
        combined_pool_size=len(whole_pool),
        combined_cycles=[list(map(str, c)) for c in all_cycles],
        combined_lower_cycles=[
            list(map(str, c))
            for c in all_cycles
            if 1 < len(c) and (len(c), max(c)) < rank
        ],
    )
