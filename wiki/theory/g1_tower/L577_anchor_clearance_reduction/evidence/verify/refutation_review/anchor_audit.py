from math import gcd


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def valuation(x):
    d = 0
    while x % 2 == 0:
        x //= 2
        d += 1
    return d


def check(n, width):
    x = [n]
    while len(x) <= width + 1 or x[-1] % 2 == 0 or x[-2] % 2:
        x.append(step(x[-1]))
    s = len(x) - 1  # An anchor strictly after every queried time.
    end = s + 1
    while (n + 1)**3 * 27**end * 2**(2*s) >= 32**end:
        end *= 2
    while len(x) < end:
        x.append(step(x[-1]))
    a = [valuation(y + 1) for y in x]
    b = [3*d - 2*j for j, d in enumerate(a)]
    anchors = [j for j, y in enumerate(x) if y % 2 and (j == 0 or x[j-1] % 2 == 0)]
    best = [max(b[k:]) for k in range(s + 1)]
    for k in range(width + 1):
        later = max(b[r] for r in anchors if r > k)
        assert best[k] == max(b[k], later)
        witness = max((r for r in anchors if r >= k), key=b.__getitem__)
        assert b[witness] >= b[s] and b[witness] == max(b[witness:])
    pairs = 0
    for r, p in zip(anchors, anchors[1:]):
        e, f = r + a[r], p + a[p]
        if f > s:
            break
        g = p - e
        q, q1 = best[e] + 2*e, best[f] + 2*f
        assert q == max(0, max(b[t] + 2*e for t in anchors if t > e))
        reset, carry = max(0, 3*a[p] - 2*g), q1 - 2*(f-e)
        assert q == max(reset, carry)
        m, mp = (x[r]+1) >> a[r], (x[p]+1) >> a[p]
        assert x[e] == 3**a[r]*m - 1 and g == valuation(x[e])
        assert mp * 2**(g+a[p]) == 3**a[r]*m + 2**g - 1
        assert (2**g - 1) % gcd(m, mp) == 0
        depths = [a[k] for k in range(r, p) if b[k] == best[k]]
        for k in range(r, e):
            assert (b[k] == best[k]) == (5*a[k] >= q)
        assert bool(depths) == (b[r] == best[r])
        if depths:
            assert min(depths) == (q + 4)//5
        if (n, r) in ((3, 0), (9, 0), (23, 0), (27, 18)):
            print(n, r, x[p], a[r], g, a[p], m, mp, q, q1, reset, carry)
        pairs += 1
    return pairs


seeds = [*range(1, 257), 2**32 - 1]
print("seed r next d g d_next m m_next Q Q_next reset carry")
pairs = sum(check(n, 40) for n in seeds)
print("seeds", len(seeds), "time queries", 41*len(seeds), "block pairs", pairs)
