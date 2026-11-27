"""Exact same-word source test for the full-scale residual circuit."""


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


from fractions import Fraction as Q


def factors(n):
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def rank(rows):
    rows = [[Q(c) for c in row] for row in rows]
    r = 0
    for j in range(len(rows[0])):
        piv = next((i for i in range(r, len(rows)) if rows[i][j]), None)
        if piv is None:
            continue
        rows[r], rows[piv] = (rows[piv], rows[r])
        a = rows[r][j]
        rows[r] = [c / a for c in rows[r]]
        for i in range(len(rows)):
            if i != r:
                a = rows[i][j]
                rows[i] = [c - a * d for c, d in zip(rows[i], rows[r])]
        r += 1
    return r


def test(n):
    xs = [n]
    for _ in range(14):
        x = xs[-1]
        xs.append((3 * x + 1) // 2 if x % 2 else x // 2)
    vs = [x + 1 for x in xs]
    fs = [factors(vs[t]) for t in [0, 2, 4, 8, 9]]
    primes = sorted({2, 3}.union(*(set(f) for f in fs)))
    vectors = [[1] + [1 if p == 3 else -1 if p == 2 else 0 for p in primes]]
    for t, f in zip([2, 4, 8, 9], fs[1:]):
        vectors.append([t] + [f.get(p, 0) - fs[0].get(p, 0) for p in primes])
    need(Q(vs[4]) == Q(9 * vs[0] + 14, 16), "finite evidence obligation")
    need(Q(vs[9]) == Q(243 * vs[0] + 762, 512), "finite evidence obligation")
    residual = 2 * vs[9] * vs[0] - 3 * vs[4] ** 2
    need(residual == Q(3 * (n - 97), 128), "finite evidence obligation")
    return dict(
        source=n,
        parity="".join((str(x % 2) for x in xs[:14])),
        values=xs,
        head_marks=[vs[t] for t in [0, 2, 4, 8, 9]],
        phase_rank=rank(vectors),
        circuit_residual=str(residual),
        primes=primes,
        vectors=vectors,
    )


def main():
    rows = [test(97 + k * 2**14) for k in [0, 1, 2, 3]]
    need(len({r["parity"] for r in rows}) == 1, "finite evidence obligation")
    need(rows[0]["phase_rank"] == 4, "finite evidence obligation")
    need(all((r["phase_rank"] == 5 for r in rows[1:])), "finite evidence obligation")
    result = dict(
        rows=rows,
        interpretation="one circuit only at n=97; full free law at the other three sources",
    )
    return result
