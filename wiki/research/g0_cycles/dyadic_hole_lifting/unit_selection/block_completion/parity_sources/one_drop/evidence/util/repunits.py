"""Finite end of the elementary repunit quotient classification, plus literals."""
from obligations import require
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
import json
import math
import time
from source import canonical, g, literal, mpz, strip, uod_word, val
from top_coefficients import oriented, desc

def repunit_check(limit):
    groups = defaultdict(list)
    for d in range(2, limit + 1):
        for a in range(1, d):
            if d % a:
                continue
            q = ((1 << d) - 1) // ((1 << a) - 1)
            r = 0
            while q % 3 == 0:
                q //= 3
                r += 1
            groups[q].append((d, a, r))
    unequal = []
    max_delta = 0
    pairs = 0
    for unit, patterns in groups.items():
        for i, p in enumerate(patterns):
            for q in patterns[i + 1:]:
                pairs += 1
                max_delta = max(max_delta, abs(p[2] - q[2]))
                if p[0] != q[0]:
                    unequal.append((unit, p, q))
                    require(unit in (1, 7) and p[0] <= 6 and (q[0] <= 6), 'exact obligation: unit in (1, 7) and p[0] <= 6 and (q[0] <= 6)')
                else:
                    require(tuple(sorted((p[1], q[1]))) in ((1, 2), (3, 6)), 'exact obligation: tuple(sorted((p[1], q[1]))) in ((1, 2), (3, 6))')
    require(max_delta <= 2, 'exact obligation: max_delta <= 2')
    return dict(limit=limit, pairs=pairs, max_ternary_difference=max_delta, unequal=unequal)

def literal_check(seed):
    src = literal(uod_word(seed)[0])
    hs, D = (src['h'], src['D'])
    J = min(hs) + 64
    top = src['byh'][J][0]
    groups = defaultdict(list)
    count = 0
    for m in range(1, 41):
        for d in range(1, 13):
            if J - m - d < min(hs):
                continue
            gg = (1 << math.gcd(m, d)) - 1
            Q = ((1 << d) - 1) // gg
            for b, c in product(src['byh'][J - m], src['byh'][J - m - d]):
                cs, z = oriented(src, (top, b, c), top)
                if not z:
                    continue
                require(cs[top] == (1 << m) * Q, 'exact obligation: cs[top] == (1 << m) * Q')
                s, t = (val(z, 2), val(z, 3))
                key = g.mpq((1 if z > 0 else -1) * cs[top], (mpz(1) << s) * mpz(3) ** t)
                groups[key].append((m, d, gg, s, t, cs, z))
                count += 1
    stats = Counter()
    examples = []
    close = []
    for key, rows in groups.items():
        first = rows[0]
        for other in rows[1:]:
            m, d, gg, s, t, cs, z = first
            mm, dd, ggg, ss, tt, css, zz = other
            require(m - s == mm - ss, 'exact obligation: m - s == mm - ss')
            require(abs(t - tt) <= 2, 'exact obligation: abs(t - tt) <= 2')
            q = ((1 << d) - 1) // gg
            qq = ((1 << dd) - 1) // ggg
            if d != dd and q > 1 and (qq > 1):
                require(d <= 6 and dd <= 6, 'exact obligation: d <= 6 and dd <= 6')
            if q == 1 or qq == 1:
                require(q in (1, 3, 9) and qq in (1, 3, 9), 'exact obligation: q in (1, 3, 9) and qq in (1, 3, 9)')
            stats['matched_comparisons'] += 1
            stats['unequal_units'] += (s, t) != (ss, tt)
            if (s, t) != (ss, tt) and len(examples) < 5:
                examples.append(dict(first=desc(src, cs, z), second=desc(src, css, zz), first_pattern=[m, d, gg], second_pattern=[mm, dd, ggg]))
        rows.sort(key=lambda v: strip(v[-1]))
        for a, b in zip(rows, rows[1:]):
            na, nb = (strip(a[-1]), strip(b[-1]))
            if 0 < nb - na < 2 * D:
                stats['adjacent_close'] += 1
                if len(close) < 5:
                    close.append(dict(first=desc(src, a[-2], a[-1]), second=desc(src, b[-2], b[-1]), gap=float(g.mpfr(nb - na) / D)))
    out = dict(seed=seed, J=J, forms=count, groups=len(groups), stats=dict(stats), examples=examples, close=close)
    print(json.dumps(out), flush=True)
    return out
if __name__ == '__main__':
    start = time.monotonic()
    out = {'finite_proof': repunit_check(63), 'regression': repunit_check(512), 'literal': [literal_check(s) for s in (2472, 1)]}
    out['seconds'] = time.monotonic() - start
    (Path(__file__).resolve().parents[1] / 'output' / 'repunits.json').write_text(json.dumps(out, indent=2))
    print(json.dumps({k: v for k, v in out.items() if k != 'literal'}), flush=True)
