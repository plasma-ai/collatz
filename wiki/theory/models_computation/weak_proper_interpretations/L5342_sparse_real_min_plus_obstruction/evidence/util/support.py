"""Exact finite examples; the universal argument is in the owning proof."""


def run(check):
    from itertools import product
    import random

    rng = random.Random(5342)

    def mul(a, b, d):
        out = 0
        for i in range(d):
            for k in range(d):
                if a & 1 << i * d + k:
                    for j in range(d):
                        if b & 1 << k * d + j:
                            out |= 1 << i * d + j
        return out

    def monoid(a, b, d):
        ident = sum((1 << i * d + i for i in range(d)))
        vals = {ident}
        queue = [ident]
        for x in queue:
            for y in (a, b):
                z = mul(x, y, d)
                if z not in vals:
                    vals.add(z)
                    queue.append(z)
        return vals

    def connected(a, b, d):
        U = a | b
        R = U | sum((1 << i * d + i for i in range(d)))
        for _ in range(d):
            R |= mul(R, R, d)
        return R == (1 << d * d) - 1

    def structural(a, b, d):
        M = monoid(a, b, d)
        if 0 in M:
            return None
        smallest = None
        for x in M:
            S = {x}
            Q = [x]
            for z in Q:
                for g in (a, b):
                    for y in (mul(g, z, d), mul(z, g, d)):
                        if y not in S:
                            S.add(y)
                            Q.append(y)
            if smallest is None or len(S) < len(smallest):
                smallest = S
        Es = [e for e in smallest if mul(e, e, d) == e]
        check(Es, "minimal idempotent exists")
        e = min(Es)
        local = {mul(mul(e, x, d), e, d) for x in M}
        check(
            all(
                (any((mul(x, y, d) == mul(y, x, d) == e for y in local)) for x in local)
            ),
            "local monoid is a group",
        )
        reflex = [i for i in range(d) if e & 1 << i * d + i]
        row = lambda z, i: z >> i * d & (1 << d) - 1
        for i in range(d):
            union = 0
            for j in reflex:
                if e & 1 << i * d + j:
                    union |= row(e, j)
            check(row(e, i) == union, "idempotent row factorization")
        rows = {row(e, i) for i in reflex}
        for x in local:
            check({row(x, i) for i in reflex} == rows, "group permutes reflexive rows")
        if connected(a, b, d):
            for i in reflex:
                for j in reflex:
                    if row(e, i) != row(e, j):
                        check(
                            not e & 1 << i * d + j,
                            "component reflexive classes antichain",
                        )
        return {
            "size": len(M),
            "minimal_ideal": len(smallest),
            "local_group": len(local),
            "e": e,
        }

    stats = {
        "total_pairs": 0,
        "nonkilling": 0,
        "strongly_connected_nonkilling": 0,
        "largest_monoid": 0,
        "largest_group": 0,
    }
    SC = []
    for a, b in product(range(16), repeat=2):
        stats["total_pairs"] += 1
        r = structural(a, b, 2)
        if r is None:
            continue
        stats["nonkilling"] += 1
        stats["largest_monoid"] = max(stats["largest_monoid"], r["size"])
        stats["largest_group"] = max(stats["largest_group"], r["local_group"])
        if connected(a, b, 2):
            stats["strongly_connected_nonkilling"] += 1
            SC.append((a, b))
    samples3 = []
    for _ in range(30):
        a = rng.randrange(512)
        b = rng.randrange(512)
        r = structural(a, b, 3)
        if r is not None:
            samples3.append({"a": a, "b": b, **r})
