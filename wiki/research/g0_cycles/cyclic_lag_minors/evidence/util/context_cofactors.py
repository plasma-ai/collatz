"""Two-sided affine-context annihilators, with primitive integer coefficients.

At fixed past weight F and future weight E, set
  2^F*x_i = m^h*x_(i-h) + c*B_i,
  2^E*x_(i+lag) = m^lag*x_i + c*C_i.
A primitive cofactor vector for [1,B,C] annihilates these three columns.
The resulting sum a_i*x_i has v2 >= E+1 on odd ordinary cycles and,
for m=3, v3 >= h. Its real bound is span(x_i)*sum(a_i>0 a_i).
All coefficient gcds and all cofactors are retained and checked.
"""

from collections import defaultdict, Counter
from fractions import Fraction as F
from functools import reduce
from itertools import combinations
from math import gcd
import json
import random
import sys
from arithmetic import cycle, v
from minor_windows import L2171, bareiss
from fixed_divisors import fast_core


def block_data(w, start, length, mult=3):
    C = E = 0
    for k in range(length):
        C = mult * C + (1 << E)
        E += w[(start + k) % len(w)]
    return (C, E)


def primitive_cofactor(points):
    n = len(points)
    a = []
    for i in range(n):
        a.append((-1) ** i * bareiss(points[:i] + points[i + 1 :]))
    g = reduce(gcd, a, 0)
    if not g:
        return (None, 0)
    a = [z // g for z in a]
    for j in range(n - 1):
        if sum((z * p[j] for z, p in zip(a, points))):
            raise RuntimeError("cofactor identity failed")
    return (a, g)


def odd_tail_bound(coeff, weights):
    """Every endpoint is odd: sum t_i*x_i = sum t_i + 2*sum t_i*z_i."""
    base = min((e + v(a, 2) for a, e in zip(coeff, weights) if a))
    constant = sum((a * (1 << e) for a, e in zip(coeff, weights)))
    return min(base + 1, v(constant, 2))


def row_sets(group, x, B, C, seed):
    if len(group) <= 12:
        return list(combinations(group, 4))
    result = set()
    for key in (None, lambda i: x[i], lambda i: (B[i], C[i]), lambda i: (C[i], B[i])):
        order = sorted(group, key=key)
        for j in range(len(order)):
            result.add(tuple(sorted((order[(j + k) % len(order)] for k in range(4)))))
    rng = random.Random(seed)
    for _ in range(128):
        result.add(tuple(sorted(rng.sample(group, 4))))
    return sorted(result)


def run(w, name, mult=3, offset=1, max_len=12):
    D, S, x = cycle(w, mult, offset)
    K = len(w)
    q = x[0].denominator
    ns = [int(z * q) for z in x]
    total = Counter()
    best = None
    best_bound = None
    for h in range(1, max_len + 1):
        B = []
        Fs = []
        for i in range(K):
            b, f = block_data(w, i - h, h, mult)
            B.append(b)
            Fs.append(f)
            if (1 << f) * x[i] != mult**h * x[(i - h) % K] + offset * b:
                raise RuntimeError("past identity failed")
        for lag in range(1, max_len + 1):
            C = []
            Es = []
            for i in range(K):
                c, e = block_data(w, i, lag, mult)
                C.append(c)
                Es.append(e)
                if (1 << e) * x[(i + lag) % K] != mult**lag * x[i] + offset * c:
                    raise RuntimeError("future identity failed")
            groups = defaultdict(list)
            for i in range(K):
                groups[Fs[i], Es[i]].append(i)
            stats = Counter()
            local_best = None
            for (past_weight, future_weight), group in sorted(groups.items()):
                if len(group) < 4:
                    continue
                stats["eligible_groups"] += 1
                for rows in row_sets(group, x, B, C, 1000 * h + lag):
                    stats["tested"] += 1
                    points = [[1, B[i], C[i]] for i in rows]
                    coeff, g = primitive_cofactor(points)
                    if coeff is None:
                        stats["context_rank_low"] += 1
                        continue
                    numerator = sum((a * ns[i] for a, i in zip(coeff, rows)))
                    if numerator == 0:
                        stats["zero"] += 1
                        continue
                    stats["nonzero"] += 1
                    theta = F(numerator, q)
                    vv2 = v(numerator, 2)
                    vv3 = v(numerator, 3)
                    guaranteed3 = h if mult == 3 else 0
                    guaranteed2 = odd_tail_bound(coeff, [future_weight] * len(coeff))
                    if guaranteed2 != future_weight + 1:
                        raise RuntimeError("equal-weight parity bound failed")
                    if vv2 < guaranteed2 or vv3 < guaranteed3:
                        raise RuntimeError("guaranteed valuations failed")
                    norm = F(fast_core(numerator), q)
                    support = [i for a, i in zip(coeff, rows) if a]
                    span = max((x[i] for i in support)) - min((x[i] for i in support))
                    cp = sum((a for a in coeff if a > 0))
                    upper = span * cp / F((1 << guaranteed2) * 3**guaranteed3)
                    observed_upper = span * cp / F((1 << vv2) * 3**vv3)
                    if abs(theta) > span * cp:
                        raise RuntimeError("real bound failed")
                    if norm > upper or norm > observed_upper:
                        raise RuntimeError("norm bound failed")
                    if q == 1 and norm < 1:
                        raise RuntimeError("integer floor failed")
                    stats["subunit"] += norm < 1
                    stats["structural_cert"] += upper < 1
                    stats["actual_digit_cert"] += observed_upper < 1
                    data = dict(
                        norm=str(norm),
                        norm_float=float(norm),
                        upper=str(upper),
                        upper_float=float(upper),
                        observed_upper=str(observed_upper),
                        observed_upper_float=float(observed_upper),
                        h=h,
                        lag=lag,
                        past_weight=past_weight,
                        future_weight=future_weight,
                        guaranteed_v2=guaranteed2,
                        rows=rows,
                        coeff=coeff,
                        cofactor_gcd=g,
                        B=[B[i] for i in rows],
                        C=[C[i] for i in rows],
                        valuations=[vv2, vv3],
                    )
                    if local_best is None or norm < F(local_best["norm"]):
                        local_best = data
                    if best is None or norm < F(best["norm"]):
                        best = data
                    if best_bound is None or upper < F(best_bound["upper"]):
                        best_bound = data
            total.update(stats)
            print(
                json.dumps(
                    dict(name=name, h=h, lag=lag, stats=dict(stats), best=local_best)
                ),
                flush=True,
            )
    print(
        json.dumps(
            dict(
                name=name,
                complete=True,
                K=K,
                D=str(D),
                S=str(S),
                q=str(q),
                stats=dict(total),
                best=best,
                best_structural=best_bound,
            )
        ),
        flush=True,
    )


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    if mode == "longcontrols":
        controls = (
            (61, 235, 41),
            (29, 7055, 41),
            (29, 3811, 41),
            (23, 41, 26),
            (49, 25, 22),
            (17, 23, 18),
            (53, 103, 17),
            (5, 347, 17),
            (5, 187, 17),
            (55, 41, 16),
        )
        for offset, start, expected in controls:
            word = []
            orbit = []
            seen = set()
            y = start
            while y not in seen and len(orbit) < 10000:
                seen.add(y)
                orbit.append(y)
                exponent = v(3 * y + offset, 2)
                word.append(exponent)
                y = 3 * y + offset >> exponent
            if y != start or len(word) != expected or min(orbit) != start:
                raise RuntimeError("long control reconstruction failed")
            run(word, f"offset{offset},min{start},K{expected}", 3, offset, max_len=8)
    elif mode == "controls":
        cases = [
            ([1, 1, 3], "19/5", 3, 1),
            ([1, 3], "5/7", 3, 1),
            ([1, 1, 3], "offset5", 3, 5),
            ([1, 3], "offset7", 3, 7),
            ([1, 2], "minus5", 3, -1),
            ([1, 1, 1, 2, 1, 1, 4], "minus17", 3, -1),
            ([1, 2], "negative5", 3, 1),
            ([1, 1, 1, 2, 1, 1, 4], "negative17", 3, 1),
            ([1, 1, 5], "five13", 5, 1),
            ([1, 3, 3], "five17", 5, 1),
            ([1, 2, 1, 2, 1, 3], "offset59", 3, 59),
        ]
        for w, name, m, c in cases:
            run(w, name, m, c, max_len=8)
    else:
        run(L2171, "L2171", max_len=int(sys.argv[1]) if mode.isdigit() else 12)
