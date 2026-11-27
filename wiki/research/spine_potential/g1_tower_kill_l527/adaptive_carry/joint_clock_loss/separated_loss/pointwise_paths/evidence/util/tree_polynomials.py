from paths import HERE, ASSETS
from checks import require as need
import sys, math, json
from pathlib import Path
from weighted_trees import optimize
from finite_horizon import inverse_family, forward_family

def row(es):
    D = sum((e[0] for e in es))
    K = 0
    xs = [3 ** D]
    m = 1
    for d, k, c in es:
        D -= d
        xs.append(3 ** D * c << K)
        q, r = divmod(3 ** d * m + c, 1 << k)
        need(r == 0 and math.gcd(q, 6) == 1, 'r == 0 and math.gcd(q, 6) == 1')
        m = q
        K += k
    need(m == 1 and sum(xs) == 1 << K, 'm == 1 and sum(xs) == 1 << K')
    return xs
results = []
for typ in ('inverse', 'forward'):
    for s in (1, 2, 3, 4):
        for bump in (0, 1):
            h = 2
            a = 3 ** h
            if typ == 'inverse':
                base, banks = inverse_family(h, s)
                k = base['K'] + bump * base['period']
                z = 1 << k
                bs = [1]
                for j in range(s):
                    bs.append((z * bs[-1] - 1) // a)
                need(all((z * bs[j] - 1 == a * bs[j + 1] for j in range(s))), 'all((z * bs[j] - 1 == a * bs[j + 1] for j in range(s)))')
                entry = a.bit_length()
                c = (bs[-1] << entry) - a
                es = [(h, entry, c)] + [(h, k, 1)] * s
                clock = k
                height = bs[-1].bit_length()
                horizon = (height + 1).bit_length()
            else:
                b = 1 << h
                c = b - 3
                period = 1 << h * s - 1
                d = 1 + period * (1 + bump)
                z = 3 ** d
                m = 1
                for j in range(s):
                    m, r = divmod(z * m + c, b)
                    need(r == 0 and math.gcd(m, 6) == 1, 'r == 0 and math.gcd(m, 6) == 1')
                close = (a * m).bit_length()
                cc = (1 << close) - a * m
                es = [(d, h, c)] * s + [(h, close, cc)]
                clock = d * math.log2(3)
                height = m.bit_length()
                horizon = (height + 1).bit_length()
            r = optimize(row(es), 'all')
            info = {q: r[q] for q in ('n', 'N', 'S', 'J', 'L', 'Phi', 'weighted', 'G', 'tree')}
            info.update(kind=typ, s=s, bump=bump, clock=clock, J_over_clock=r['J'] / clock, bank_bits=height, horizon=horizon)
            results.append(info)
            print(json.dumps(info), flush=True)
(HERE / 'tree_polynomials.json').write_text(json.dumps(results, indent=2) + '\n')
