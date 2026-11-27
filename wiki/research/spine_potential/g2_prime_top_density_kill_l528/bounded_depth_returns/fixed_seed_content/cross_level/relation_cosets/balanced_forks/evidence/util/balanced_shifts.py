"""Two failure times of one branch-balanced vector, with complete prefixes.

Only finite ordinary histories are used. Each reported pd cut is checked
against the full history through its repeated 2,3 cycle.
"""

import itertools
import json
import sys
from fractions import Fraction
from math import gcd
from pathlib import Path

sys.path.insert(0, sys.argv[1])
from util.checks import require
from util.relations import history, v2
from util.cosets import image


def measure(F, z0):
    g = gcd(*F)
    if not g:
        return dict(zero_form=True, value=0, Q=None)
    f = [a // g for a in F]
    e = f[0] * z0 + f[1]
    return dict(
        primitive=f,
        content=g,
        value=e,
        precision=v2(e) if e else None,
        Q=str(Fraction(2 ** v2(e), sum(map(abs, f)))) if e else None,
    )


def remove_three(n):
    n = abs(n)
    require(n, 'balanced_shifts: n')
    while n % 3 == 0:
        n //= 3
    return n


def pd_cuts(hist, ceiling=3):
    require(hist[0][-1] in (2, 3), 'balanced_shifts: hist[0][-1] in (2, 3)')
    ds = [v2(z) for z in hist[0]]
    return [
        t
        for t in range(len(hist[1]) - 2)
        if ds[t] <= ceiling
        and all(3 * ds[s] - 2 * (s - t) <= 3 * ds[t] for s in range(t, len(ds)))
    ]


def bank(z0, hist, ts):
    k = min(v2(hist[0][t] - hist[0][ts[0]]) for t in ts[1:])
    if max(ts) + k >= len(hist[1]):
        return None
    vals = [hist[0][t + k] for t in ts]
    even = [i for i, z in enumerate(vals) if z % 2 == 0]
    odd = [i for i, z in enumerate(vals) if z % 2]
    if len(even) != 2:
        return None
    i, j = even
    a, b = odd
    de, do = vals[i] - vals[j], vals[a] - vals[b]
    hh = min(v2(de), v2(do))
    if hh < 2 or max(ts) + k + hh >= len(hist[0]):
        return None
    g = gcd(de, do)
    c = [0] * 4
    c[i], c[j], c[a], c[b] = do // g, -do // g, -de // g, de // g
    initial = image(hist, ts, c, 0)
    require(
        initial[0] * z0 + initial[1] == 0,
        'balanced_shifts: initial[0] * z0 + initial[1] == 0',
    )
    ce = [int(t == i) - int(t == j) for t in range(4)]
    co = [int(t == a) - int(t == b) for t in range(4)]
    U, V = image(hist, ts, ce, k), image(hist, ts, co, k)
    N, M = max(ts), max(ts) + k
    require(
        U[0] * z0 + U[1] == 2**M * de,
        'balanced_shifts: U[0] * z0 + U[1] == 2 ** M * de',
    )
    require(
        V[0] * z0 + V[1] == 2**M * do,
        'balanced_shifts: V[0] * z0 + V[1] == 2 ** M * do',
    )
    rawH = 2**M * de * do // g
    gu, gv = gcd(*U), gcd(*V)
    uu, vv = [x // gu for x in U], [x // gv for x in V]
    alpha, beta = do // g * gu, de // g * gv
    static = gcd(alpha, beta)
    alpha, beta = alpha // static, beta // static
    det = uu[0] * vv[1] - uu[1] * vv[0]
    shifts = []
    for ell in range(1, hh + 1):
        oe = sum(hist[1][ts[i] + k : ts[i] + k + ell])
        oo = sum(hist[1][ts[a] + k : ts[a] + k + ell])
        require(
            all((hist[1][ts[i] + k + s] == hist[1][ts[j] + k + s] for s in range(ell))),
            'balanced_shifts: all((hist[1][ts[i] + k + s] == hist[1][ts[j] + k + s] for s in range(ell)))',
        )
        require(
            all((hist[1][ts[a] + k + s] == hist[1][ts[b] + k + s] for s in range(ell))),
            'balanced_shifts: all((hist[1][ts[a] + k + s] == hist[1][ts[b] + k + s] for s in range(ell)))',
        )
        F = image(hist, ts, c, k + ell)
        expect = [3**oe * (do // g) * u - 3**oo * (de // g) * v for u, v in zip(U, V)]
        require(F == expect, 'balanced_shifts: F == expect')
        require(
            F[0] * z0 + F[1] == rawH * (3**oe - 3**oo),
            'balanced_shifts: F[0] * z0 + F[1] == rawH * (3 ** oe - 3 ** oo)',
        )
        if oe != oo:
            r = abs(oe - oo)
            lte = 1 if r % 2 else 2 + v2(r)
            require(
                v2(F[0] * z0 + F[1]) == v2(rawH) + lte,
                'balanced_shifts: v2(F[0] * z0 + F[1]) == v2(rawH) + lte',
            )
        core = [x // (static * 3 ** min(oe, oo)) for x in F]
        require(
            core
            == [
                3 ** max(oe - oo, 0) * alpha * u - 3 ** max(oo - oe, 0) * beta * v
                for u, v in zip(uu, vv)
            ],
            'balanced_shifts: core == [3 ** max(oe - oo, 0) * alpha * u - 3 ** max(oo - oe, 0) * beta * v for u, v in zip(uu, vv)]',
        )
        core_g = gcd(*core)
        if det and core_g:
            require(
                remove_three(det) % remove_three(core_g) == 0,
                'balanced_shifts: remove_three(det) % remove_three(core_g) == 0',
            )
        shifts.append(
            dict(
                offset=ell,
                ones=[oe, oo],
                signed_r=oe - oo,
                core_content=core_g,
                form=measure(F, z0),
            )
        )
    for x, y in itertools.combinations(shifts, 2):
        gap = abs(x['signed_r'] - y['signed_r'])
        if gap and x['core_content'] and y['core_content']:
            common = remove_three(gcd(x['core_content'], y['core_content']))
            require(
                (3**gap - 1) % common == 0,
                'balanced_shifts: (3 ** gap - 1) % common == 0',
            )
    nonzero = [r for r in shifts if r['form']['Q'] is not None]
    best = max(nonzero, key=lambda r: Fraction(r['form']['Q']))
    first = nonzero[0]
    out = dict(
        seed=z0,
        cuts=ts,
        common=k,
        values=vals,
        within_contacts=[v2(de), v2(do)],
        coefficients=c,
        initial_multiplier=initial[0],
        genuine=bool(initial[0]),
        U=U,
        V=V,
        rawH=rawH,
        shifts=shifts,
        best_to_first=str(Fraction(best['form']['Q']) / Fraction(first['form']['Q'])),
    )
    return out


def main():
    rows = []
    tested = 0
    unique = 0
    improvements = []
    best = None
    for z0 in (28, 704, 837800, 63728128, 4092):
        hist = history(z0)
        cuts = pd_cuts(hist)
        n = 0
        for ts in itertools.combinations(cuts, 4):
            r = bank(z0, hist, ts)
            if r is None:
                continue
            tested += 1
            n += 1
            distinct = {
                t['signed_r'] for t in r['shifts'] if t['form']['Q'] is not None
            }
            if len(distinct) > 1:
                unique += 1
                if len(rows) < 12:
                    rows.append(r)
            if r['genuine'] and Fraction(r['best_to_first']) > 1:
                if len(improvements) < 6:
                    improvements.append(r)
                if best is None or Fraction(r['best_to_first']) > Fraction(
                    best['best_to_first']
                ):
                    best = r
            if n >= 3000:
                break
        print('source', z0, 'banks checked', n, flush=True)
    result = dict(
        tested=tested,
        distinct_shift_families=unique,
        examples=rows,
        improvements=improvements,
        best=best,
    )
    Path(sys.argv[2]).write_text(json.dumps(result, indent=2))
    print('checked', tested, 'with distinct r', unique)
    print(
        'best genuine second-failure improvement',
        None if best is None else (best['seed'], best['cuts'], best['best_to_first']),
    )


if __name__ == '__main__':
    main()
