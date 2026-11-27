"""Complete bounded-height integer-cofactor first-return test in a fixed cell.

For multiplier m, forcing b=+1/-1 and prescribed balanced v, the inverse
cyclic affine operator has one sign. With canonical forcings b*2^h and
0<=h<=2, every positive cofactor lies between base and 4*base, where base
is the rational unit-forcing solution with h=0. Enumerate integer Z_0 in
that exact interval, force h=v2(Z_i), and apply the exact row. This
preserves every determinant prime power; no rational target is admitted.
The count census is finite evidence, not a theorem for unbounded K.
"""
from fractions import Fraction
import json, math
from pathlib import Path
P = Path(__file__).resolve().parents[1] / 'output'

def cell(K, A, m=3, b=1):
    l = A // K
    t = A - l * K
    if not math.gcd(K, A) == 1:
        raise ArithmeticError('Failed obligation: math.gcd(K, A) == 1')
    v = [l + (i * t % K + t >= K) for i in range(K)]
    D = 2 ** A - m ** K
    if not b * D > 0:
        raise ArithmeticError('Failed obligation: b * D > 0')
    R = 0
    power = 1
    for a in v:
        R = m * R + power
        power <<= a
    base = []
    cur = Fraction(b * R, D)
    for a in v:
        base.append(cur)
        cur = (m * cur + b) / 2 ** a
    if not (cur == base[0] and all((q > 0 for q in base))):
        raise ArithmeticError('Failed obligation: cur == base[0] and all((q > 0 for q in base))')
    bounds = [((q.numerator + q.denominator - 1) // q.denominator, 4 * q.numerator // q.denominator) for q in base]
    low, high = bounds[0]
    hits = []
    full = 0
    for z0 in range(low, high + 1):
        z = z0
        zs = []
        hs = []
        for i, a in enumerate(v):
            if not bounds[i][0] <= z <= bounds[i][1]:
                break
            h = (z & -z).bit_length() - 1
            if h > 2:
                break
            numerator = m * z + b * (1 << h)
            if numerator % (1 << a):
                break
            zs.append(z)
            hs.append(h)
            z = numerator >> a
        else:
            full += 1
            if z != z0:
                continue
            e = [v[i] - hs[i] + hs[(i + 1) % K] for i in range(K)]
            if min(e) < 1:
                continue
            xs = [z >> h for z, h in zip(zs, hs)]
            if not all((m * x + b == (1 << a) * y for x, a, y in zip(xs, e, xs[1:] + xs[:1]))):
                raise ArithmeticError('Failed obligation: all((m * x + b == (1 << a) * y for x, a, y in zip(xs, e, xs[1:] + xs[:1])))')
            hits.append(dict(word=e, states=xs, lifts=zs, heights=hs))
    return dict(K=K, A=A, m=m, b=b, initial_interval=[low, high], starts=max(0, high - low + 1), full_paths=full, hits=hits)
if __name__ == '__main__':
    rows = []
    for K in range(2, 81):
        for A in range((3 ** K).bit_length(), 2 * K):
            if math.gcd(K, A) > 1:
                continue
            r = cell(K, A)
            if not not r['hits']:
                raise ArithmeticError("Failed obligation: not r['hits']")
            rows.append(r)
    for K in [306, 665]:
        A = (3 ** K).bit_length()
        if math.gcd(K, A) == 1:
            r = cell(K, A)
            if not not r['hits']:
                raise ArithmeticError("Failed obligation: not r['hits']")
            rows.append(r)
    controls = [cell(2, 3, 3, -1), cell(7, 11, 3, -1), cell(2, 5, 5, 1), cell(3, 7, 5, 1)]
    expected = [{5, 7}, {17, 25, 37, 55, 41, 61, 91}, {1, 3}, None]
    for r, x in zip(controls, expected):
        if x is not None:
            if not any((set(h['states']) == x for h in r['hits'])):
                raise ArithmeticError("Failed obligation: any((set(h['states']) == x for h in r['hits']))")
    if not any((set(h['states']) == {13, 33, 83} for h in controls[-1]['hits'])):
        raise ArithmeticError("Failed obligation: any((set(h['states']) == {13, 33, 83} for h in controls[-1]['hits']))")
    if not any((set(h['states']) == {17, 27, 43} for h in controls[-1]['hits'])):
        raise ArithmeticError("Failed obligation: any((set(h['states']) == {17, 27, 43} for h in controls[-1]['hits']))")
    out = dict(cells=len(rows), starts=sum((r['starts'] for r in rows)), ordinary_hits=sum((len(r['hits']) for r in rows)), rows=rows, controls=controls)
    (P / 'unit_carry.json').write_text(json.dumps(out, indent=2) + '\n')
    print({k: v for k, v in out.items() if k not in ['rows', 'controls']})
    print('large cells', [(r['K'], r['A'], r['initial_interval'], r['full_paths']) for r in rows if r['K'] > 80])
    print('controls', [(r['m'], r['b'], r['K'], [h['states'] for h in r['hits']]) for r in controls])
