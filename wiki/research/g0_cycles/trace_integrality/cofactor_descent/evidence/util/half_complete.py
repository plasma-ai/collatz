"""Complete half-lattice return test in the forcing bounds of fixed controls.

This is not an ordinary-cell census.  Its inputs are the three retained
changed-forcing sources, and its purpose is to test bounded local halving
on ordinary integer orbit segments.
"""

from fractions import Fraction
import json
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
P = HERE/"output"


def need(test, message):
    if not test:
        raise ArithmeticError(message)


def ceil(q):
    return -((-q.numerator) // q.denominator)


def floor(q):
    return q.numerator // q.denominator


def lowbit(n):
    return n & -n


def image(r, v, d, cap):
    if (r+d) % 2:
        return None
    target = ((r+d) % 16) // 2
    if not target:
        return None
    numerator = 3*d + 2*lowbit(target) - lowbit(r)
    if numerator % 2**v:
        return None
    nxt = numerator // 2**v
    return nxt if abs(nxt) <= cap else None


out = []
for src in json.loads((P/'halving.json').read_text())['half_lattice']:
    if not src['label'].startswith('changed'):
        continue
    zz, vv, b = src['source_lifts'], src['schedule'], src['b']
    k, a = len(zz), sum(vv)
    need(b > 0 and b % 2 and 2**a > 3**k, 'source hypotheses')
    c, s = 0, 0
    for i, v in enumerate(vv):
        c += 3**(k-1-i) * 2**s
        s += v
    base = [Fraction(c, 2**a-3**k)]
    for v in vv:
        base.append((3*base[-1]+1) / 2**v)
    need(base[-1] == base[0], 'unit forcing base closure')
    q = Fraction(zz[0], b)
    lower, upper = ceil(2*base[0]-q), floor(8*base[0]-q)
    hits = []
    candidates = 0
    for seed in range(lower, upper+1):
        if (zz[0]+b*seed) % 2:
            continue
        candidates += 1
        d, ys, ds = seed, [], []
        for i, v in enumerate(vv):
            numerator = zz[i] + b*d
            if numerator % 2 or numerator <= 0:
                break
            y = numerator // 2
            f = lowbit(y)
            if f > 4:
                break
            ys.append(y); ds.append(d)
            step = 3*d + 2*f - lowbit(zz[i])
            if step % 2**v:
                break
            d = step // 2**v
        else:
            if d == seed:
                need(all(3*ys[i]+b*lowbit(ys[i]) == 2**vv[i]*ys[(i+1)%k]
                         for i in range(k)), 'target rows')
                hits.append(dict(seed=seed, corrections=ds, target_lifts=ys))

    residues = [z*pow(b, -1, 16) % 16 for z in zz]
    finite_checks = []
    for cap in (3, 7, 31, 127, 511, 2047):
        active = {d for d in range(-cap, cap+1) if (residues[0]+d) % 2 == 0}
        seen = set()
        steps = 0
        while active:
            signature = (steps % k, tuple(sorted(active)))
            need(signature not in seen, 'a bounded local correction survived')
            seen.add(signature)
            i = steps % k
            active = {nxt for d in active
                      if (nxt := image(residues[i], vv[i], d, cap)) is not None}
            steps += 1
            need(steps <= k*(2*cap+1), 'finite state path bound')
        finite_checks.append(dict(cap=cap, elimination_steps=steps))
    out.append(dict(source=src['label'], K=k, A=a,
                    unit_base=str(base[0]), normalized_source=str(q),
                    complete_delta_interval=[lower, upper],
                    candidates=candidates, hits=hits,
                    finite_state_checks=finite_checks))

need(all(not row['hits'] for row in out), 'half-lattice control return exists')
(P/'half_complete.json').write_text(json.dumps(out, indent=2)+'\n')
print(json.dumps(out, indent=2))
