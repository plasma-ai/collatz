"""Finite tests of the complete original-weight joint window likelihood.

The recurrence keeps the complete actual future, including every cycle tail.
Integer windows are exact; aggregate weighted diagnostics are floating point.
"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import log2, exp2
from pathlib import Path
import json
import sys

@lru_cache(None)
def window(x, a=3, b=1):
    k = max(1, x.bit_length() - 1)
    o = 0
    y = x
    for _ in range(k):
        if y & 1:
            o += 1
            y = (a * y + b) // 2
        else:
            y //= 2
    return (y, k, o)

def val3(n):
    s = 0
    while n % 3 == 0:
        n //= 3
        s += 1
    return s

def trace(z, G=28, a=3, b=1):
    x = z
    O = K = 0
    alive = True
    out = []
    for g in range(G):
        y, k, o = window(x, a, b)
        O += o
        K += k
        alive = alive and 2 * y > z
        out.append((O, K, alive, y))
        x = y
    return out

def band(H, G=28):
    W = 0.0
    full = [0.0] * G
    killed = [0.0] * G
    counts = [0] * G
    for z in range(2 ** H, 2 ** (H + 1)):
        wz = exp2(1.4 * val3(z + 1) - 1.75 * log2(z + 1))
        W += wz
        for g, (O, K, alive, _) in enumerate(trace(z, G)):
            q = exp2(O * log2(1.5) - K * log2(1.25))
            full[g] += wz * q
            if alive:
                killed[g] += wz * q
                counts[g] += 1
    return dict(H=H, full_over_W=[v / W for v in full], killed_over_W=[v / W for v in killed], survivors=counts)

def exact_panel(z, G=28, a=3, b=1):
    rows = trace(z, G, a, b)
    checks = []
    for g, (O, K, alive, y) in enumerate(rows, 1):
        q = F(3 ** O * 2 ** (2 * K - O), 5 ** K)
        checks.append(dict(g=g, O=O, K=K, alive=alive, endpoint=str(y), q_log2=O * log2(1.5) - K * log2(1.25)))
        if not q > 0:
            raise ValueError('Failed mathematical obligation: q > 0')
    return dict(z=str(z), a=a, b=b, trace=checks)

def main():
    alpha = log2(3)
    s = log2(1.5) / alpha
    d = log2(1.25)
    delta = s - d
    a0 = log2((1 + 1.5 ** 9) / 2) / 9 - d
    out = dict(constants=dict(s=s, d=d, delta=delta, initial_exponent=a0, single_atom_28=28 * delta - 1), bands=[], panels=[])
    for H in range(8, int(sys.argv[2]) + 1):
        dct = band(H)
        out['bands'].append(dct)
        print('H', H, 'full', [round(dct['full_over_W'][g - 1], 6) for g in (1, 2, 3, 8, 16, 28)], flush=True)
    for z in (13, 20, 27, 31, 81809, 63728127):
        out['panels'].append(exact_panel(z))
    for H in (4, 8, 12, 20, 40, 80, 160, 320):
        out['panels'].append(exact_panel(2 ** (H + 1) - 1))
    out['valuation_panel'] = []
    for u in (0, 1, 4, 16, 64, 256):
        for v in (1, 4, 16, 64, 256):
            z = 2 ** u * 3 ** v - 1
            H = z.bit_length() - 1
            if H < 4:
                continue
            O, K, alive, y = trace(z)[-1]
            logtest = O * log2(1.5) - K * log2(1.25) + 1.4 * v - 1.75 * log2(z + 1) + H / 2 - 3
            if not val3(z + 1) == v:
                raise ValueError('Failed mathematical obligation: val3(z + 1) == v')
            out['valuation_panel'].append(dict(u=u, v=v, H=H, O=O, K=K, alive=alive, endpoint=str(y), atom_lower_ratio_log2=logtest))
    out['panels'].append(exact_panel(10, a=3, b=-1))
    out['panels'].append(exact_panel(208, a=5, b=1))
    Path(sys.argv[1]).write_text(json.dumps(out, indent=2) + '\n')
    print(out['constants'])
    print('largest valuation-panel atom diagnostic', max(out['valuation_panel'], key=lambda r: r['atom_lower_ratio_log2']))
if __name__ == '__main__':
    main()
