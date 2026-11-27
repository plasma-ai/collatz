"""Unequal-weight repair of two-sided affine annihilators.

Search is declared: all quadruples among the 20 smallest labels, plus
the successful equal-weight row windows. Past lengths 3,6,9,12,15,17,20,24;
future lengths 3,6,9,12,16,20. Past translations have their dyadic
denominators cleared by a power of two; all cofactor content is charged.
"""

from fractions import Fraction as F
from itertools import combinations
from collections import Counter
from math import lcm
import json
from arithmetic import cycle, v
from minor_windows import L2171
from fixed_divisors import fast_core
from context_cofactors import block_data, primitive_cofactor, odd_tail_bound


def minimum_affine(w, x):
    K = len(w)
    imin = min(range(K), key=lambda i: x[i])
    ab = {imin: (F(1), F(0))}
    a = F(1)
    b = F(0)
    for j in range(1, K // 2 + 1):
        exp = w[(imin + j - 1) % K]
        a, b = (3 * a / (1 << exp), (3 * b + 1) / (1 << exp))
        ab[(imin + j) % K] = (a, b)
    a = F(1)
    b = F(0)
    for j in range(1, (K + 1) // 2):
        exp = w[(imin - j) % K]
        a, b = ((1 << exp) * a / 3, ((1 << exp) * b - 1) / 3)
        ab[(imin - j) % K] = (a, b)
    if len(ab) != K:
        raise RuntimeError("incomplete affine paths")
    for i, (a, b) in ab.items():
        if a * x[imin] + b != x[i]:
            raise RuntimeError("minimum affine identity failed")
    return (imin, ab)


def run():
    w = L2171
    K = len(w)
    _, _, x = cycle(w)
    q = x[0].denominator
    ns = [int(y * q) for y in x]
    small = sorted(range(K), key=lambda i: x[i])[:20]
    sets = sorted(
        {*combinations(sorted(small), 4), (25, 259, 265, 271), (26, 260, 266, 272)}
    )
    imin, ab = minimum_affine(w, x)
    used = sorted(set((i for rows in sets for i in rows)))
    denom = lcm(*(z.denominator for i in used for z in ab[i]))
    AA = {i: int(ab[i][0] * denom) for i in used}
    BB = {i: int(ab[i][1] * denom) for i in used}
    total = Counter()
    best = None
    best_bound = None
    best_affine = None
    largest_cap = None
    for h in (3, 6, 9, 12, 15, 17, 20, 24):
        data = [block_data(w, i - h, h) for i in range(K)]
        Fmax = max((f for b, f in data))
        B = [b << Fmax - f for b, f in data]
        for lag in (3, 6, 9, 12, 16, 20):
            datac = [block_data(w, i, lag) for i in range(K)]
            C = [c for c, e in datac]
            Es = [e for c, e in datac]
            stats = Counter()
            local = None
            for rows in sets:
                stats["tested"] += 1
                coeff, g = primitive_cofactor([[1, B[i], C[i]] for i in rows])
                if coeff is None:
                    stats["context_rank_low"] += 1
                    continue
                nonzero = [(a, i) for a, i in zip(coeff, rows) if a]
                num = sum((a * ns[i] for a, i in nonzero))
                if not num:
                    stats["zero"] += 1
                    continue
                stats["nonzero"] += 1
                guaranteed2 = odd_tail_bound(coeff, [Es[i] for i in rows])
                guaranteed3 = h + min((v(a, 3) for a, i in nonzero))
                vv2 = v(num, 2)
                vv3 = v(num, 3)
                if vv2 < guaranteed2 or vv3 < guaranteed3:
                    raise RuntimeError("divisibility failed")
                norm = F(fast_core(num), q)
                cp = sum((a for a, i in nonzero if a > 0))
                span = max((x[i] for a, i in nonzero)) - min((x[i] for a, i in nonzero))
                upper = span * cp / F((1 << guaranteed2) * 3**guaranteed3)
                if norm > upper:
                    raise RuntimeError("bound failed")
                stats["subunit"] += norm < 1
                stats["structural_cert"] += upper < 1
                alpha = sum((a * AA[i] for a, i in nonzero))
                beta = sum((a * BB[i] for a, i in nonzero))
                modulus = (1 << guaranteed2) * 3**guaranteed3
                affine_bound = abs(alpha * x[imin] + beta) / denom / modulus
                if affine_bound < norm:
                    raise RuntimeError("affine bound failed")
                stats["affine_height_cert"] += affine_bound < 1
                result = dict(
                    h=h,
                    lag=lag,
                    rows=rows,
                    coeff=coeff,
                    gcd=g,
                    norm=str(norm),
                    norm_float=float(norm),
                    upper=str(upper),
                    upper_float=float(upper),
                    guaranteed=[guaranteed2, guaranteed3],
                    actual=[vv2, vv3],
                    alpha=str(F(alpha, denom)),
                    beta=str(F(beta, denom)),
                    affine_bound=str(affine_bound),
                    affine_bound_float=float(affine_bound),
                )
                if alpha:
                    lo, hi = sorted(
                        (
                            F(-modulus * denom - beta, alpha),
                            F(modulus * denom - beta, alpha),
                        )
                    )
                    root = F(-beta, alpha)
                    result.update(
                        minimum_interval=[str(lo), str(hi)], zero_root=str(root)
                    )
                    if affine_bound < 1 and lo < 1 and (root.denominator > 1):
                        if largest_cap is None or hi > F(
                            largest_cap["minimum_interval"][1]
                        ):
                            largest_cap = result
                if best_affine is None or affine_bound < F(best_affine["affine_bound"]):
                    best_affine = result
                if local is None or norm < F(local["norm"]):
                    local = result
                if best is None or norm < F(best["norm"]):
                    best = result
                if best_bound is None or upper < F(best_bound["upper"]):
                    best_bound = result
            total.update(stats)
            print(
                json.dumps(dict(h=h, lag=lag, stats=dict(stats), best=local)),
                flush=True,
            )
    print(
        json.dumps(
            dict(
                complete=True,
                smallest20=small,
                stats=dict(total),
                best=best,
                best_structural=best_bound,
                best_affine=best_affine,
                largest_minimum_cap=largest_cap,
            )
        ),
        flush=True,
    )


if __name__ == "__main__":
    run()
