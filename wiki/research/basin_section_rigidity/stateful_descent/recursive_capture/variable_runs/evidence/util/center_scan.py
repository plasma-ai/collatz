"""Follow actual integer packet tails, retaining every reduced known-cycle head.

Supplier test only: no failure of this restricted center set is a failure of
complete capture. No complete smaller orbit is queried. Decoder gives all
reduced heads to the listed centers; the suffix is the maximal available
whole cycle at that center. Every output is replayed on the literal integers.
"""
from paths import OUT, ASSETS
import json
import time
from pathlib import Path
from fractions import Fraction as F
from core import step, counts, inverse
from heads import heads, CYCLES, inv_word, forward_rational

def v3(n):
    a = 0
    while n and n % 3 == 0:
        n //= 3
        a += 1
    return a

def test(c, r, q, depth=128):
    cyc = CYCLES[c + 1]
    ac, bc = counts(cyc)
    n = c + 2 ** (bc * r) * q
    x = c + 3 ** (ac * r) * q
    z = F(c + 1)
    g = ''
    a = b = 0
    first_abs = None
    first_descent = None
    successes = []
    first_unpaid_abs = None
    for t in range(depth + 1):
        if x < n and first_descent is None:
            first_descent = t
        for dest in (0, -2, -8):
            hs = heads(z, dest)
            if dest == 0 and hs and (first_abs is None):
                first_abs = t
            ad, bd = counts(CYCLES[dest])
            for ah, bh, h in hs:
                reserve = ac * r + a - ah + v3(q)
                if reserve < 0:
                    continue
                k = reserve // ad
                H = inv_word(h) + inv_word(CYCLES[dest]) * k
                m = inverse(x, H)
                if not (m is not None and m >= 0):
                    raise RuntimeError((c, r, q, g, dest, h))
                if m < n:
                    y = m
                    for _ in H:
                        y, _ = step(y)
                    if not y == x:
                        raise RuntimeError('y == x')
                    successes.append(dict(t=t, b=b, dest=dest - 1, h=h, suffix_cycles=k, m=m, g=g, inverse=H, companion=str(z), source_counts=[ac * r + a, bc * r + b], head_counts=[ah + ad * k, bh + bd * k]))
            if dest == 0 and hs and (not successes) and (first_unpaid_abs is None):
                first_unpaid_abs = t
        if successes or first_descent is not None:
            break
        x, ch = step(x)
        z = forward_rational(ch, z)
        g += ch
        da, db = counts(ch)
        a += da
        b += db
    return dict(c=c, r=r, q=q, n=n, first_abs=first_abs, first_descent=first_descent, successes=successes, tail_time=t, tail_word=g, first_unpaid_abs=first_unpaid_abs)
if __name__ == '__main__':
    start = time.monotonic()
    rows = [test(-3, r, 1) for r in range(1, 101)]
    rows += [test(-3, r, q) for q in (12, 60) for r in (4, 6, 10, 16, 18, 23, 32, 39, 42, 64, 100)]
    result = dict(rows=rows, seconds=time.monotonic() - start)
    (OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(result, indent=2))
    print('rows', len(rows), 'seconds', result['seconds'])
    for row in rows:
        print(row['r'], row['q'], row['first_abs'], row['first_descent'], [(s['t'], s['dest'], str(s['m']), s['companion']) for s in row['successes'][:3]], 'depth', row['tail_time'])
