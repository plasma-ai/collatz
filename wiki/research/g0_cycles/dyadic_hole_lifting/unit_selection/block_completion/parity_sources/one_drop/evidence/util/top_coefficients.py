"""Exact first tests of shared-label cancellation on literal UOD sources.

Scratch only. All predicates use integer numerators; logarithms are reporting.
"""
from obligations import require
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import json
import math
import time
from source import canonical, g, literal, mpz, strip, uod_word, val

def oriented(src, labs, top):
    cs = {t: int(c) for t, c in canonical(src, labs).items() if c}
    if cs.get(top, 0) < 0:
        cs = {t: -c for t, c in cs.items()}
    z = sum((c * src['n'][t] for t, c in cs.items()), mpz(0))
    return (cs, z)

def desc(src, cs, z=None):
    if z is None:
        z = sum((c * src['n'][t] for t, c in cs.items()), mpz(0))
    out = dict(vector=sorted(cs.items()), heights=[src['h'][t] for t in sorted(cs)])
    if not z:
        return out | {'zero': True}
    return out | dict(branch=[val(z, 2), val(z, 3)], sign=1 if z > 0 else -1, strict=bool(strip(z) < src['D']), log_norm=float(g.log2(g.mpfr(strip(z)) / src['D'])))

def classify(limit=160):
    groups = defaultdict(list)
    for w in range(2, limit + 1):
        for d in range(1, w):
            gg = (1 << math.gcd(w, d)) - 1
            top = ((1 << w) - (1 << w - d)) // gg
            groups[top].append((w, d))
    collisions = []
    for c, pats in groups.items():
        if len(pats) < 2:
            continue
        require(c & c - 1 == 0, 'exact obligation: c & c - 1 == 0')
        m = c.bit_length() - 1
        require(all((w - d == m and m % d == 0 for w, d in pats)), 'exact obligation: all((w - d == m and m % d == 0 for w, d in pats))')
        collisions.append(dict(coefficient=str(c), patterns=pats))
    return dict(limit=limit, groups=len(groups), collisions=len(collisions), examples=collisions[:8])

def run(seed):
    src = literal(uod_word(seed)[0])
    hs, D, byh = (src['h'], src['D'], src['byh'])
    H = min(hs)
    out = dict(seed=seed, h0=H, hmax=max(hs))
    J = H + 22
    a, b, c, e = [byh[h][0] for h in (J, J - 6, J - 8, J - 9)]
    c1, z1 = oriented(src, (a, b, c), a)
    c2, z2 = oriented(src, (a, b, e), a)
    require(c1[a] == c2[a] == 64, 'exact obligation: c1[a] == c2[a] == 64')
    delta = {t: c1.get(t, 0) - c2.get(t, 0) for t in set(c1) | set(c2)}
    delta = {t: c for t, c in delta.items() if c}
    gdel = math.gcd(*delta.values())
    prim = {t: c // gdel for t, c in delta.items()}
    can = {t: int(v) for t, v in canonical(src, tuple(prim)).items() if v}
    require(prim == can or prim == {t: -v for t, v in can.items()}, 'exact obligation: prim == can or prim == {t: -v for t, v in can.items()}')
    out['unequal_heights'] = dict(first=desc(src, c1, z1), second=desc(src, c2, z2), delta=desc(src, delta), primitive=prim)
    stats = Counter()
    examples = []
    controls = []
    for m, d, e in ((6, 2, 3), (12, 3, 4), (24, 6, 8), (60, 10, 12), (120, 20, 24)):
        for low_offset in (0, 8, 32):
            J = H + low_offset + m + max(d, e)
            if J > max(hs):
                continue
            a = byh[J][0]
            left, right = ([], [])
            for b, c in product(byh[J - m], byh[J - m - d]):
                cs, z = oriented(src, (a, b, c), a)
                require(cs[a] == 1 << m, 'exact obligation: cs[a] == 1 << m')
                if z:
                    left.append((b, c, cs, z))
            for bp, cp in product(byh[J - m], byh[J - m - e]):
                cs, z = oriented(src, (a, bp, cp), a)
                require(cs[a] == 1 << m, 'exact obligation: cs[a] == 1 << m')
                if z:
                    right.append((bp, cp, cs, z))
            for b, c, c1, z1 in left:
                for bp, cp, c2, z2 in right:
                    if b == bp:
                        continue
                    stats['pairs'] += 1
                    if (val(z1, 2), val(z1, 3), z1 > 0) != (val(z2, 2), val(z2, 3), z2 > 0):
                        continue
                    stats['equal_units'] += 1
                    delta = {t: c1.get(t, 0) - c2.get(t, 0) for t in set(c1) | set(c2)}
                    delta = {t: c for t, c in delta.items() if c}
                    zz = z1 - z2
                    require(sum(delta.values()) == 0, 'exact obligation: sum(delta.values()) == 0')
                    require(sum((c * (1 << J - hs[t]) for t, c in delta.items())) == 0, 'exact obligation: sum((c * (1 << J - hs[t]) for t, c in delta.items())) == 0')
                    gap_num = abs(strip(z1) - strip(z2))
                    if not gap_num or gap_num >= 2 * D:
                        continue
                    stats['close'] += 1
                    require(strip(zz) < D, 'exact obligation: strip(zz) < D')
                    sup = sorted(delta)
                    bad = []
                    for labs in combinations(sup, 2):
                        vv = {labs[0]: 1, labs[1]: -1}
                        if strip(src['n'][labs[0]] - src['n'][labs[1]]) < D:
                            bad.append(['pair', list(labs)])
                    for labs in combinations(sup, 3):
                        vv = canonical(src, labs)
                        nz = sum((cc * src['n'][t] for t, cc in vv.items()), mpz(0))
                        if nz and strip(nz) < D:
                            bad.append(['triangle', list(labs)])
                    stats['close_without_strict_pair_or_triangle'] += not bad
                    if len(examples) < 10:
                        examples.append(dict(m=m, d=d, e=e, J=J, first=desc(src, c1, z1), second=desc(src, c2, z2), delta=desc(src, delta, zz), gap=float(g.mpfr(gap_num) / D), strict_support=bad))
            if len(controls) < 4 and left and right:
                b, c, c1, z1 = left[0]
                bp, cp, c2, z2 = next((v for v in right if v[0] != b))
                r = ((1 << m) - 1) * ((1 << math.gcd(d, e)) - 1) // (((1 << d) - 1) * ((1 << e) - 1))
                p = (1 << m) + ((1 << m) - 1) // ((1 << e) - 1)
                controls.append(dict(m=m, d=d, e=e, p=p, q=r, ratio=f'{p // math.gcd(p, r)}/{r // math.gcd(p, r)}'))
    out['matched_power_two'] = dict(stats=dict(stats), examples=examples, coefficients=controls)
    print(json.dumps(out), flush=True)
    return out
if __name__ == '__main__':
    start = time.monotonic()
    result = {'classification': classify(), 'sources': [run(s) for s in (2472, 1, 2, 3, 4)]}
    result['seconds'] = time.monotonic() - start
    (Path(__file__).resolve().parents[1] / 'output' / 'top_coefficients.json').write_text(json.dumps(result, indent=2))
    print(json.dumps({'classification': result['classification'], 'seconds': result['seconds']}), flush=True)
