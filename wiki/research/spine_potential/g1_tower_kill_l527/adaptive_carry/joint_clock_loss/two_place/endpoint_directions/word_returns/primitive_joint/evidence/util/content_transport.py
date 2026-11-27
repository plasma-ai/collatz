"""Whole-prefix two-color content transport on one unchanged history.

Both continuations are tested before a greedy finite choice. The theorem
checked is the exact gcd law, not success of this selection rule.
"""
from local_checks import require, OUT
from pathlib import Path
import importlib.util
import math
import json
import partitions as ch
ex = ch.ex

def price(X, Y, N):
    g = math.gcd(X, Y)
    a, b = (Y // g, (X - Y) // g)
    require(a > 0 and b > 0 and (math.gcd(a, b) == 1), 'content_transport.py:19')
    defect = N - ex.v(g, 2) - ex.lg(ex.out(a) * ex.out(b))
    return (defect, ex.lg(max(a, b)), ex.out(g))

def main():
    result = []
    for name, x, E in ch.histories():
        ms, N, S = ex.hist(E)
        X = ms[1] << N[1]
        Y = E[0]['C']
        require(X == 3 ** E[0]['D'] * ms[0] + Y, 'content_transport.py:30')
        rows = []
        for j in range(1, len(E)):
            z = E[j]
            Xnew = 3 ** z['D'] * X + (1 << N[j]) * z['C']
            require(Xnew == ms[j + 1] << N[j + 1], 'content_transport.py:35')
            gold = math.gcd(ms[j], Y)
            variants = []
            for bit in (0, 1):
                Ynew = 3 ** z['D'] * Y + bit * (1 << N[j]) * z['C']
                p = math.gcd(ms[j + 1], Ynew)
                direct = math.gcd(ms[j + 1], Y if bit == 0 else X - Y)
                require(p == direct, 'content_transport.py:42')
                require(math.gcd(gold, p) == math.gcd(gold, z['C']), 'content_transport.py:43')
                defect, height, g = price(Xnew, Ynew, N[j + 1])
                require(g == p, 'content_transport.py:45')
                variants.append(dict(bit=bit, Y=Ynew, g=p, defect=defect, height=height, score=defect - 0.01 * height))
            overlap = math.gcd(gold, z['C'])
            p0, p1 = (v['g'] for v in variants)
            require(math.gcd(p0, p1) == overlap, 'content_transport.py:50')
            require(p0 * p1 <= ms[j + 1] * overlap, 'content_transport.py:51')
            require(sum((v['g'] ** 2 > ms[j + 1] * overlap for v in variants)) <= 1, 'content_transport.py:52')
            chosen = max(variants, key=lambda v: v['score'])
            rows.append(dict(j=j + 1, N=N[j + 1], bank=str(ms[j + 1]), old_g=str(gold), toll=str(z['C']), overlap=str(overlap), branches=[{k: str(v[k]) if k in ('g', 'Y') else v[k] for k in v} for v in variants], chosen=chosen['bit']))
            X, Y = (Xnew, chosen['Y'])
        final = price(X, Y, N[-1])
        result.append(dict(history=name, rows=rows, final_defect=final[0], final_height=final[1], final_g=str(final[2])))
        print(name, 'final defect', round(final[0], 4), 'N', N[-1], 'final outside gcd', final[2])
    (OUT / 'content_transport.json').write_text(json.dumps(result, indent=2) + '\n')
if __name__ == '__main__':
    main()
