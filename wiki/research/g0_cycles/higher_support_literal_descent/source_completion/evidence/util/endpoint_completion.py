"""Finite positive-root completion; every accepted edge and seam is literal."""

from collections import deque, Counter
from completion_common import F, gcd, ph, neighbors, decode, numerators, canonical


def run(initial, d, m, b, source_rank, cap=20000):
    todo = deque(sorted(initial))
    parents = {x: None for x in initial}
    origins = {x: x for x in initial}
    data = {}
    hits = {}
    rejected = {}
    counts = Counter()
    H = ph.maximum_root(d, m, b)
    bound = max([H + 2] + list(initial))

    def record(target, word, seed, how, path=None):
        c = canonical(tuple(target))
        rank = (len(c), max(c))
        trail = []
        at = seed
        while parents[at] is not None:
            before, kind = parents[at]
            trail.append(dict(kind=kind, before=str(before), after=str(at)))
            at = before
        trail.reverse()
        row = dict(
            kind=how,
            values=list(map(str, target)),
            word=word,
            period=rank[0],
            maximum=str(rank[1]),
            conductor=c[0].denominator,
            seed=str(seed),
            start=initial[origins[seed]],
            path=path,
            route=trail,
        )
        if 1 < rank[0] and rank < source_rank:
            hits.setdefault(c, row)
        else:
            rejected.setdefault(c, row)

    while todo and len(data) < cap:
        x = todo.popleft()
        if x in data:
            continue
        y, w, xs = decode(x, d, m, b)
        if y is None:
            data[x] = dict(kind="invalid")
            counts["invalid"] += 1
            continue
        early = ph.early_cycle(xs, y)
        if early:
            i, j, target = early
            record(target, w[i:j], x, "early")
            data[x] = dict(kind="early", cycle=target)
            counts["early"] += 1
            continue
        D, N = numerators(w, m)
        z = F(b * N[0], D)
        if z <= 0:
            data[x] = dict(kind="wrong_sign")
            counts["wrong_sign"] += 1
            continue
        if b > 0 and (not min(x, z) < y < max(x, z)):
            raise ArithmeticError(
                "endpoint strictly between nonreturn input and positive root"
            )
        if z > H or (b > 0 and y > bound):
            raise ArithmeticError("root or endpoint finite bound")
        Q = gcd(x.denominator, abs(D))
        edges = [("root", v) for v in neighbors(z, Q)]
        if b > 0:
            edges.append(("literal", y))
        data[x] = dict(
            kind="refine",
            endpoint=y if b > 0 else None,
            word=w,
            values=xs,
            root=z,
            edges=edges,
        )
        counts["refine"] += 1
        for kind, v in edges:
            if v > bound or x.denominator % v.denominator:
                raise ArithmeticError("native finite lattice")
            if v not in parents:
                parents[v] = (x, kind)
                origins[v] = origins[x]
                todo.append(v)
    done = set()
    for start in data:
        if start in done:
            continue
        seen = {}
        path = []
        x = start
        while (
            x in data
            and data[x]["kind"] == "refine"
            and (x not in seen)
            and (x not in done)
        ):
            seen[x] = len(path)
            path.append(x)
            x = data[x]["endpoint"]
        if x in seen:
            lap = path[seen[x] :]
            values = [v for z in lap for v in data[z]["values"]]
            words = [e for z in lap for e in data[z]["word"]]
            first = ph.early_cycle(values, x)
            if first is None:
                raise ArithmeticError("literal block cycle must close")
            i, j, target = first
            record(target, words[i:j], x, "endpoint_cycle", list(map(str, lap)))
        done.update(path)
    for c, row in hits.items():
        target = tuple(map(F, row["values"]))
        w = tuple(row["word"])
        if len(set(target)) != len(target):
            raise ArithmeticError("primitive target")
        for i, x in enumerate(target):
            if m * x + b != 2 ** w[i] * target[(i + 1) % len(target)]:
                raise ArithmeticError("all literal rows and seam")
    return dict(
        length=d,
        initial=len(initial),
        visited=len(data),
        complete=not todo,
        counts=dict(counts),
        bound=str(bound),
        hits=list(hits.values()),
        rejected=list(rejected.values()),
    )
