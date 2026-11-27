"""Match native lattice, distinct cardinality and height range in the finite seed comparison."""

import random
from completion_common import F, gcd, ph


def ceil(x):
    return -(-x.numerator // x.denominator)


def evaluate(xs, starts, m, b):
    result = {}
    rank = (len(xs), max(xs))
    for k, s in starts.items():
        r = ph.refine_graph(s, k, m, b, rank, None)
        result[k] = dict(
            hit=bool(r["hits"]), targets=len(r["hits"]), visited=r["visited"]
        )
    return result


def matched(xs, starts, w, m, b, seed):
    rnd = random.Random(seed)
    out = {}
    details = {}
    for k, s in starts.items():
        a = sum(w) * k // len(w)
        D = abs(2**a - m**k)
        Q = gcd(xs[0].denominator, D)
        h = abs(b) * Q // gcd(abs(b) * Q, D)
        indices = [(Q * x / h - 1) / 2 for x in s]
        if not all((t.denominator == 1 for t in indices)):
            raise ArithmeticError("exact evidence obligation")
        lo = min(min(xs), min(s))
        hi = max(max(xs), max(s))
        ilo = ceil((Q * lo / h - 1) / 2)
        ihi = int((Q * hi / h - 1) // 2)
        if not ihi - ilo + 1 >= len(s):
            raise ArithmeticError("exact evidence obligation")
        picked = rnd.sample(range(ilo, ihi + 1), len(s))
        ys = [F(h * (2 * t + 1), Q) for t in picked]
        if not len(set(ys)) == len(s):
            raise ArithmeticError("exact evidence obligation")
        if not all(
            ((Q * y / h).denominator == 1 and (Q * y / h).numerator % 2 for y in ys)
        ):
            raise ArithmeticError("exact evidence obligation")
        out[k] = {y: dict(method="matched_uniform", seed=str(y)) for y in ys}
        details[k] = dict(
            Q=Q, h=h, lo=str(lo), hi=str(hi), n=len(s), lattice_points=ihi - ilo + 1
        )
    return (out, details)


def old_randomizer(seed):
    rnd = random.Random(seed)

    def f(xs, starts):
        lo, hi = (min(xs), max(xs))
        out = {}
        for k, s in starts.items():
            ys = list(s)
            Q = max((y.denominator for y in ys))
            dens = sorted({y.denominator for y in ys})
            new = {}
            for y in ys:
                den = y.denominator
                for _ in range(100):
                    num = rnd.randrange(int(lo * den), int(hi * den) + 2)
                    if num % 2 == 0:
                        num += 1
                    z = F(num, den)
                    if z > 0 and z.denominator == den:
                        break
                new[z] = s[y]
            out[k] = new
        return out

    return f
