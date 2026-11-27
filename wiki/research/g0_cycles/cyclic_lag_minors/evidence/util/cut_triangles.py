"""Broader all-cut triangle test: all triples of the 60 smallest labels.

Precompute canonical dyadic affine coordinates once per cut. For a
quadratic polynomial, its prime-to-six fixed divisor is precisely the
prime-to-six coefficient content. This is cross-checked against Newton
evaluation before the larger search.
"""

from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm
import random
import json
from arithmetic import cycle
from minor_windows import L2171
from fixed_divisors import affine, fast_core
from canonical_cuts import all_cuts


class CutData:
    def __init__(self, w, mult=3, offset=1):
        self.K = len(w)
        self.mult = mult
        self.data = []
        A = sum(w)
        for c in range(self.K):
            ab = affine(w, c, self.K - 1, mult, offset)
            uv = [None] * self.K
            for j, (u, v, E) in enumerate(ab):
                uv[(c + j) % self.K] = (u << A - E, v << A - E)
            self.data.append(uv)

    def divisor(self, rows, lag):
        K = self.K
        r, s, t = rows
        used = {*(i % K for i in rows), *((i + lag) % K for i in rows)}
        cuts = sorted({0, *((j + 1) % K for j in used)}) if self.mult == 3 else range(K)
        result = 1
        for cut in cuts:
            uv = self.data[cut]
            ur, vr = uv[r]
            uy, vy = uv[(r + lag) % K]
            a = uv[s][0] - ur
            b = uv[s][1] - vr
            c = uv[(s + lag) % K][0] - uy
            d = uv[(s + lag) % K][1] - vy
            aa = uv[t][0] - ur
            bb = uv[t][1] - vr
            cc = uv[(t + lag) % K][0] - uy
            dd = uv[(t + lag) % K][1] - vy
            A = a * cc - aa * c
            B = a * dd + b * cc - aa * d - bb * c
            C = b * dd - bb * d
            g = fast_core(gcd(gcd(A, B), C))
            if not g:
                return 0
            result = lcm(result, g)
        return result


def run():
    rng = random.Random(14926)
    for w, m, c in (
        ([1, 1, 3], 3, 1),
        ([1, 1, 1, 2, 1, 1, 4], 3, -1),
        ([1, 1, 5], 5, 1),
        (L2171, 3, 1),
    ):
        data = CutData(w, m, c)
        for _ in range(60):
            rows = rng.sample(range(len(w)), 3)
            lag = rng.randrange(1, 9)
            fast = data.divisor(rows, lag)
            slow, _ = all_cuts(w, rows, [(), (0,), (lag,)], m, c)
            if fast != slow:
                raise RuntimeError("coefficient/Newton disagreement")
    print(json.dumps(dict(algorithm_cross_checks=240, status="passed")), flush=True)
    w = L2171
    K = len(w)
    _, _, x = cycle(w)
    q = x[0].denominator
    n = [int(y * q) for y in x]
    data = CutData(w)
    small = sorted(sorted(range(K), key=lambda i: x[i])[:60])
    for lag in (1, 2, 3, 5):
        sets = set(combinations(small, 3))
        sets.update(((251, 258, 266), (5, 262, 270), (4, 261, 269), (256, 262, 266)))
        nonzero = improved = success = 0
        best = None
        for r, s, t in sorted(sets):
            z = (n[s] - n[r]) * (n[(t + lag) % K] - n[(r + lag) % K]) - (
                n[t] - n[r]
            ) * (n[(s + lag) % K] - n[(r + lag) % K])
            if not z:
                continue
            nonzero += 1
            G = data.divisor((r, s, t), lag)
            if not G:
                raise RuntimeError("nonzero minor, zero cut polynomial")
            raw = F(fast_core(z), q * q)
            normalized = raw / G
            improved += G > 1
            success += normalized < 1
            if best is None or normalized < F(best["normalized"]):
                best = dict(
                    rows=[r, s, t],
                    divisor=G,
                    raw=str(raw),
                    normalized=str(normalized),
                    normalized_float=float(normalized),
                )
        print(
            json.dumps(
                dict(
                    lag=lag,
                    smallest60=small,
                    count=len(sets),
                    nonzero=nonzero,
                    improved=improved,
                    success=success,
                    best=best,
                )
            ),
            flush=True,
        )


if __name__ == "__main__":
    run()
