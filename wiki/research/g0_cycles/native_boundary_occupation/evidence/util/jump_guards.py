"""Complete nondegenerate numerator-content unit coincidences at fixed jump.

F=-b+rho(t+a), G=-d+sigma(t+c), sigma/rho=3^k/2^h.
The enumeration is algebraic: source heights and slope exponents are not cut off.
Degenerate equal input/output anchors are checked separately.
"""

from paths import output_path
from collections import defaultdict
from fractions import Fraction as F
from math import gcd
from nb import P, split, core
import json
import sys
import time

PAIRS = defaultdict(list)
for a in P:
    for c in P:
        if a != c:
            PAIRS[c - a].append((a, c))
DIFS = sorted(PAIRS)
CORES = sorted(
    {
        d
        for v in DIFS
        for d in range(1, abs(v) + 1)
        if core(abs(v)) % d == 0 and gcd(d, 6) == 1
    }
)
MAX2 = max((split(abs(d))[1] for d in DIFS))
MAX3 = max((split(abs(d))[2] for d in DIFS))


def all_guards(h, k, keep_floor=0):
    U, V = (3**k, 2**h)
    D = V - U
    if not (D and h > 0 and (k > 0)):
        raise ArithmeticError('Failed exact obligation: D and h > 0 and (k > 0)')
    targets = defaultdict(list)
    for da in DIFS:
        targets[-U * da % abs(D)].append(da)
    candidates = 0
    guards = set()
    ntests = 0
    for s in CORES:
        r3 = s
        for j in range(k + 2 * MAX3 + 1):
            r = r3
            for i in range(h + 2 * MAX2 + 1):
                ntests += 1
                for sign in (-1, 1):
                    R = sign * r
                    das = targets.get(R % abs(D), ())
                    if das:
                        candidates += len(das)
                        for da in das:
                            xa = (R + U * da) // D
                            for a, c in PAIRS[da]:
                                x = xa - a
                                if x <= keep_floor:
                                    continue
                                for db in DIFS:
                                    if db * R <= 0 or core(abs(db)) % s:
                                        continue
                                    if U * V * da * db % R:
                                        continue
                                    rho = F(V * db, R)
                                    content = F(
                                        core(rho.numerator), core(rho.denominator)
                                    )
                                    if content.denominator != 1:
                                        continue
                                    for b, d in PAIRS[-db]:
                                        yy = rho * (x + a) - b
                                        if yy.denominator != 1 or yy <= keep_floor:
                                            continue
                                        y = int(yy)
                                        sigma = F(U, V) * rho
                                        if not sigma * (x + c) - d == y:
                                            raise ArithmeticError(
                                                'Failed exact obligation: sigma * (x + c) - d == y'
                                            )
                                        guards.add(
                                            (
                                                x,
                                                y,
                                                a,
                                                b,
                                                c,
                                                d,
                                                str(rho),
                                                str(sigma),
                                                int(content),
                                            )
                                        )
                r *= 2
            r3 *= 3
    deg_y = {
        int(z)
        for b in P
        for d in P
        if b != d
        for z in [F(U * b - V * d, D)]
        if z.denominator == 1 and z > 0
    }
    deg_x = {
        int(z)
        for a in P
        for c in P
        if a != c
        for z in [F(U * c - V * a, D)]
        if z.denominator == 1 and z > 0
    }
    out = dict(
        h=h,
        k=k,
        D=D,
        tests=ntests,
        congruences=candidates,
        floor=keep_floor,
        guards=sorted(guards),
        degenerate_y=sorted(deg_y),
        degenerate_x=sorted(deg_x),
    )
    return out


if __name__ == '__main__':
    tasks = [tuple(map(int, t.split(','))) for t in sys.argv[1:]] or [
        (8, 5),
        (19, 12),
        (65, 41),
        (84, 53),
        (485, 306),
    ]
    out = []
    for h, k in tasks:
        t = time.monotonic()
        r = all_guards(h, k, 0)
        gs = r['guards']
        summary = {z: v for z, v in r.items() if z != 'guards'}
        summary.update(
            guards=len(gs),
            max_min=max((min(g[0], g[1]) for g in gs), default=0),
            above_floor=sum((min(g[0], g[1]) > 304641 for g in gs)),
            seconds=time.monotonic() - t,
        )
        if gs:
            summary['largest_simultaneous_guard'] = max(
                gs, key=lambda g: min(g[0], g[1])
            )
        out.append(summary)
        print(summary, flush=True)
        if gs:
            print(
                'largest simultaneous entrance',
                max(gs, key=lambda g: min(g[0], g[1])),
                flush=True,
            )
    with open(output_path(__file__), 'w') as f:
        json.dump(out, f, indent=2)
