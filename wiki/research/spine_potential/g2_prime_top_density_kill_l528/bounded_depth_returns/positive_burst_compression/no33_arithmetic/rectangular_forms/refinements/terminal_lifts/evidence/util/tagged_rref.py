"""Price individual odd-tag lifts without an unnecessary full HNF transform."""

from common import require
from math import gcd
import time
import flint
from tagged import reduce_units, system

flint.ctx.threads = 1


def primitive(v):
    gg = 0
    for x in v:
        gg = gcd(gg, x)
    return [x // gg for x in v]


def run(n, name, L=None):
    start = time.monotonic()
    if L is None:
        L = n * n
    bits, rows, N, L = system(n, name, degree_override=L, anchor_scale=18)
    C = [0]
    for b in bits:
        C.append(C[-1] + b)
    M = 18 * n
    u = {h: h * (h - 1) // 2 + C[M + h] - C[M] for h in range(-2 * n, n + 2)}
    tag0 = {k * (L + 1): 1 for k in range(2 * n + 1) if u[n + 1 - k] == 0}
    rows.extend(({j: 1} for j in range(L + 1)))
    remaining, recipes, tag, maxbits = reduce_units(rows, N, tag0)
    pivots = {j for j, _ in recipes}
    used = sorted({j for row in remaining for j in row})
    free = [j for j in range(N) if j not in pivots]
    usedset = set(used)
    seeds = [{j: 1} for j in free if j not in usedset]
    if remaining:
        red = flint.fmpz_mat([[row.get(j, 0) for j in used] for row in remaining])
        rr, denominator, rank = red.rref()
        pp = [next((j for j in range(red.ncols()) if rr[i, j])) for i in range(rank)]
        pp_set = set(pp)
        for j in range(red.ncols()):
            if j in pp_set:
                continue
            v = [0] * red.ncols()
            v[j] = int(denominator)
            for i, k in enumerate(pp):
                v[k] = -int(rr[i, j])
            v = primitive(v)
            seeds.append({k: x for k, x in zip(used, v) if x})
    else:
        rank = 0
        denominator = 1
    best = None
    n_odd = 0
    tag_gcd = 0
    weights = [8**j * 9 ** (L - j) for j in range(L + 1)]
    for seed in seeds:
        tv = sum((x * seed.get(j, 0) for j, x in tag.items()))
        tag_gcd = gcd(tag_gcd, tv)
        if tv % 2 == 0:
            continue
        n_odd += 1
        rr = dict(seed)
        for j, recipe in reversed(recipes):
            x = sum((a * rr.get(k, 0) for k, a in recipe.items()))
            if x:
                rr[j] = x
        require(
            all((sum((a * rr.get(j, 0) for j, a in row.items())) == 0 for row in rows)),
            'all((sum((a * rr.get(j, 0) for j, a in row.items())) == 0 for row in rows))',
        )
        require(
            sum((a * rr.get(j, 0) for j, a in tag0.items())) == tv,
            'sum((a * rr.get(j, 0) for j, a in tag0.items())) == tv',
        )
        require(
            all((rr.get(j, 0) == 0 for j in range(L + 1))),
            'all((rr.get(j, 0) == 0 for j in range(L + 1)))',
        )
        coefficients = [rr.get(j, 0) for j in range(N)]
        rv = [
            sum((coefficients[k * (L + 1) + j] * weights[j] for j in range(L + 1)))
            for k in range(2 * n + 1)
        ]
        rv = primitive(rv)
        from fractions import Fraction as F

        m1 = sum((F(x) * F(8, 9) ** u[n + 1 - k] for k, x in enumerate(rv)), F(0))
        require(m1.numerator % 2 == 1, 'm1.numerator % 2 == 1')
        candidate = dict(
            poly_bits=max(map(abs, coefficients)).bit_length(),
            value_bits=max(map(abs, rv)).bit_length(),
            coefficients=coefficients,
            vector=rv,
            tag_value=str(tv),
        )
        if best is None or (candidate['value_bits'], candidate['poly_bits']) < (
            best['value_bits'],
            best['poly_bits'],
        ):
            best = candidate
    return dict(
        n=n,
        name=name,
        L=L,
        residual_rows=len(remaining),
        residual_columns=len(used),
        residual_rank=rank,
        rref_denominator_bits=abs(int(denominator)).bit_length(),
        seed_count=len(seeds),
        odd_count=n_odd,
        tag_gcd_in_unsaturated_basis=str(tag_gcd),
        witness=best,
        seconds=round(time.monotonic() - start, 3),
    )
