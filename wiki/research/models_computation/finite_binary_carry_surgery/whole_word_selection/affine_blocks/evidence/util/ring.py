"""Exact fixed-weight necklaces, phase numerators, and multiplication ideals."""

import math
from collections import defaultdict
from time import monotonic

from flint import ctx, fmpq_poly, fmpz_mat, fmpz_poly

from .checks import require

ctx.threads = 1


def necklaces(p, k):
    a = [0] * (p + 1)

    def rec(t, per, ones):
        if ones > k or ones + p - t + 1 < k:
            return
        if t > p:
            if ones == k and p % per == 0:
                word = "".join(map(str, a[1:]))
                yield max((word[j:] + word[:j] for j in range(p)))
            return
        a[t] = a[t - per]
        yield from rec(t + 1, per, ones + a[t])
        if a[t - per] == 0:
            a[t] = 1
            yield from rec(t + 1, t, ones + 1)

    yield from rec(1, 1, 0)


def polynomial(w):
    p, k = (len(w), w.count("1"))
    ds = [k * j - p * i for i, j in enumerate((j for j, c in enumerate(w) if c == "1"))]
    shift = min(ds)
    v = [0] * k
    for d in ds:
        a, b = divmod(d - shift, k)
        v[b] += 1 << a
    if math.gcd(p, k) == 1:
        require(
            v[0] == 1 and all((t > 0 and t & t - 1 == 0 for t in v)),
            "v[0] == 1 and all((t > 0 and t & t - 1 == 0 for t in v))",
        )
    return v


def matrix(v):
    k = len(v)
    return fmpz_mat(
        [[v[(i - j) % k] * (2 if i < j else 1) for j in range(k)] for i in range(k)]
    )


def orbit(w, base=3):
    p, k = (len(w), w.count("1"))
    den = 2**p - base**k
    loc = [j for j, c in enumerate(w) if c == "1"]
    num = sum((base ** (k - 1 - i) * 2**j for i, j in enumerate(loc)))
    initial = num
    vals = []
    for c in w:
        vals.append(num)
        z = base * num + den if c == "1" else num
        require(z % 2 == 0, "z % 2 == 0")
        num = z // 2
    require(num == initial, "num == initial")
    return (den, vals)


def divides(v, w):
    k = len(v)
    f = fmpq_poly([-2] + [0] * (k - 1) + [1])
    g, inv, _ = fmpq_poly(v).xgcd(f)
    require(g == 1, "g == 1")
    q = inv * fmpq_poly(w) % f
    return all((int(a.denominator) & int(a.denominator) - 1 == 0 for a in q))


def inspect_type(p, k):
    start = monotonic()
    f = fmpz_poly([-2] + [0] * (k - 1) + [1])
    D = 2**p - 3**k
    data = []
    groups = defaultdict(list)
    for w in necklaces(p, k):
        v = polynomial(w)
        n = abs(int(f.resultant(fmpz_poly(v))))
        require(n % 2 == 1, "n % 2 == 1")
        d, labels = orbit(w)
        require(d == D, "d == D")
        ds = [
            k * j - p * i
            for i, j in enumerate((j for j, c in enumerate(w) if c == "1"))
        ]
        row = {
            "w": w,
            "v": v,
            "norm": n,
            "S": labels[0],
            "maxnum": max(labels),
            "conductor": D // math.gcd(D, labels[0]),
            "width": max(ds) - min(ds),
        }
        groups[n].append(len(data))
        data.append(row)
    eligible = [i for i, d in enumerate(data) if d["norm"] % D == 0]
    hits = []
    checked = 0
    for i in eligible:
        s = data[i]
        for j, t in enumerate(data):
            if j == i or t["norm"] % s["norm"]:
                continue
            checked += 1
            if divides(s["v"], t["v"]):
                hits.append(
                    {
                        "source": i,
                        "target": j,
                        "descent": t["maxnum"] < s["maxnum"],
                        "associate": t["norm"] == s["norm"],
                    }
                )
    classes = []
    for norm, inds in groups.items():
        if len(inds) == 1:
            classes.append(inds)
        elif norm == 1:
            classes.append(inds)
        else:
            ideals = defaultdict(list)
            for i in inds:
                h = matrix(data[i]["v"]).transpose().hnf()
                key = tuple((int(h[a, b]) for a in range(k) for b in range(k)))
                ideals[key].append(i)
            classes.extend(ideals.values())
    nontrivial = [c for c in classes if len(c) > 1]
    bad_width = []
    ties = []
    for c in nontrivial:
        smallest = min(c, key=lambda i: data[i]["maxnum"])
        if data[smallest]["width"] > min((data[i]["width"] for i in c)):
            bad_width.append(c)
        if len({data[i]["maxnum"] for i in c}) != len(c):
            ties.append(c)
    res = {
        "p": p,
        "k": k,
        "D": D,
        "data": data,
        "eligible": eligible,
        "hits": hits,
        "pair_checks": checked,
        "classes": classes,
        "width_counterexamples": bad_width,
        "maximum_ties": ties,
    }
    summary = {
        "p": p,
        "k": k,
        "D": D,
        "words": len(data),
        "eligible": len(eligible),
        "eligible_hits": len(hits),
        "eligible_descents": sum((h["descent"] for h in hits)),
        "eligible_associate_hits": sum((h["associate"] for h in hits)),
        "nontrivial_classes": len(nontrivial),
        "width_counterexamples": len(bad_width),
        "maximum_ties": len(ties),
        "seconds": round(monotonic() - start, 3),
    }
    return (res, summary)
