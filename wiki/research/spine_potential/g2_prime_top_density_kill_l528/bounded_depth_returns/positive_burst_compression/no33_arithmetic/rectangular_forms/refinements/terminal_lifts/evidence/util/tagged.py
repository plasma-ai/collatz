"""Carry the first-tail constant through integral polynomial elimination.

Exact finite tests only: the tagged image ideal is computed by HNF, including
every nonunit residual pivot.  No coefficient-height extrapolation is made.
"""

from common import require
import heapq
import time
from math import gcd
import flint

flint.ctx.threads = 1
from common import system


def reduce_units(rows, N, tag):
    rows = [dict(r) for r in rows]
    tag = dict(tag)
    cols = [set() for _ in range(N)]
    for i, row in enumerate(rows):
        for j in row:
            cols[j].add(i)
    heap = []

    def push(i):
        row = rows[i]
        choices = [(len(cols[j]), j) for j, a in row.items() if abs(a) == 1]
        if choices:
            clen, j = min(choices)
            heapq.heappush(heap, ((len(row) - 1) * (clen - 1), len(row), i, j))

    for i in range(len(rows)):
        push(i)
    recipes = []
    maxbits = 1
    while heap:
        cost, oldlen, i, j = heapq.heappop(heap)
        row = rows[i]
        if j not in row or abs(row[j]) != 1:
            continue
        actual = (len(row) - 1) * (len(cols[j]) - 1)
        if actual > cost or len(row) != oldlen:
            push(i)
            continue
        pivot = row[j]
        recipe = {k: -v * pivot for k, v in row.items() if k != j}
        recipes.append((j, recipe))
        aa = tag.pop(j, 0)
        if aa:
            for k, v in recipe.items():
                new = tag.get(k, 0) + aa * v
                if new:
                    tag[k] = new
                else:
                    tag.pop(k, None)
        affected = set()
        for ii in list(cols[j] - {i}):
            rr = rows[ii]
            aa = rr.pop(j)
            cols[j].remove(ii)
            for k, v in recipe.items():
                new = rr.get(k, 0) + aa * v
                if new:
                    if k not in rr:
                        cols[k].add(ii)
                    rr[k] = new
                    maxbits = max(maxbits, abs(new).bit_length())
                elif k in rr:
                    del rr[k]
                    cols[k].remove(ii)
                affected.add(k)
            push(ii)
        for k in row:
            cols[k].remove(i)
        rows[i] = {}
        for k in affected:
            if len(cols[k]) <= 3:
                for ii in cols[k]:
                    push(ii)
    return ([r for r in rows if r], recipes, tag, maxbits)


def run(n, name, L=None, zero_r0=False, witness=False):
    start = time.monotonic()
    if L is None:
        L = n * n
    bits, rows, N, L = system(n, name, degree_override=L, anchor_scale=18)
    M = 18 * n
    C = [0]
    for b in bits:
        C.append(C[-1] + b)

    def u(h):
        return h * (h - 1) // 2 + C[M + h] - C[M]

    tag = {k * (L + 1): 1 for k in range(2 * n + 1) if u(n + 1 - k) == 0}
    original_tag = dict(tag)
    if zero_r0:
        rows.extend(({j: 1} for j in range(L + 1)))
    original = rows
    remaining, recipes, tag, maxbits = reduce_units(rows, N, tag)
    pivots = {j for j, _ in recipes}
    free = [j for j in range(N) if j not in pivots]
    used = sorted({j for row in remaining for j in row} | set(tag))
    data = [[row.get(j, 0) for row in remaining] + [tag.get(j, 0)] for j in used]
    H = []
    transform = None
    if data:
        mat = flint.fmpz_mat(data)
        if witness:
            hh, transform = mat.hnf(transform=True)
        else:
            hh = mat.hnf()
        H = [[int(x) for x in row] for row in hh.tolist()]
    gg = 0
    jstar = None
    for j, row in enumerate(H):
        if not any(row[:-1]) and row[-1]:
            gg = gcd(gg, row[-1])
            jstar = j
    out = dict(
        n=n,
        name=name,
        L=L,
        zero_r0=zero_r0,
        N=N,
        units=len(recipes),
        residual_rows=len(remaining),
        residual_columns=len({j for row in remaining for j in row}),
        free=len(free),
        tag_support=len(tag),
        tag_maxbits=max((abs(v).bit_length() for v in tag.values()), default=0),
        maxbits=maxbits,
        tag_image_gcd=str(gg),
        odd=gg % 2 == 1,
        seconds=round(time.monotonic() - start, 3),
    )
    if witness and jstar is not None:
        rr = {
            j: int(transform[jstar, i])
            for i, j in enumerate(used)
            if transform[jstar, i]
        }
        for j, recipe in reversed(recipes):
            x = sum((a * rr.get(k, 0) for k, a in recipe.items()))
            if x:
                rr[j] = x
        require(
            all(
                (
                    sum((a * rr.get(j, 0) for j, a in row.items())) == 0
                    for row in original
                )
            ),
            'all((sum((a * rr.get(j, 0) for j, a in row.items())) == 0 for row in original))',
        )
        tv = sum((a * rr.get(j, 0) for j, a in original_tag.items()))
        require(tv == gg, 'tv == gg')
        if zero_r0:
            require(
                all((rr.get(j, 0) == 0 for j in range(L + 1))),
                'all((rr.get(j, 0) == 0 for j in range(L + 1)))',
            )
        coeff = [rr.get(j, 0) for j in range(N)]
        weights = [8**j * 9 ** (L - j) for j in range(L + 1)]
        r = [
            sum((coeff[k * (L + 1) + j] * weights[j] for j in range(L + 1)))
            for k in range(2 * n + 1)
        ]
        den = 9 ** max((u(n + 1 - k) for k in range(2 * n + 1)))
        from fractions import Fraction

        moment = sum(
            (Fraction(x) * Fraction(8, 9) ** u(n + 1 - k) for k, x in enumerate(r)),
            Fraction(0),
        )
        require((moment * den).denominator == 1, '(moment * den).denominator == 1')
        require(
            (moment * den).numerator % 2 == gg % 2,
            '(moment * den).numerator % 2 == gg % 2',
        )
        out.update(
            poly_bits=max(map(abs, coeff)).bit_length(),
            value_bits=max(map(abs, r)).bit_length(),
            coefficients=coeff,
            vector=r,
        )
    return out
