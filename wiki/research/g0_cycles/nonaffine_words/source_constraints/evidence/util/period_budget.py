"""Exhaust all nonconstant native cycles up to a stated odd-period budget."""
from pathlib import Path
HERE = Path(__file__).resolve().parents[1] / 'assets'
import json
from fractions import Fraction as Q
from pathlib import Path
from native_half import minimum_bound
from carry_surgery import canon, cycle, carry

def exhaust(d, budget):
    bounds = [(minimum_bound(k, (3 ** k).bit_length(), d), k) for k in range(1, budget + 1)]
    B, k = max(bounds)
    found = {}
    for z in range(1, B, 2):
        x = z
        w = []
        for n in range(1, budget + 1):
            y = 3 * x + d
            e = (y & -y).bit_length() - 1
            x = y >> e
            w.append(e)
            if x < z:
                break
            if x == z:
                if n > 1:
                    ys, v = cycle(w, 3, d)
                    if not len(v) == n:
                        raise ValueError('len(v) == n')
                    found[canon(v)] = dict(word=v, period=n, clock=sum(v), minimum=str(Q(min(ys), d)), maximum=str(Q(max(ys), d)))
                break
    return dict(forcing=d, budget=budget, minimum_bound=B, worst_k=k, odd_starts=len(range(1, B, 2)), cycles=list(found.values()))

def main():
    w = json.loads((HERE / 'half251.json').read_text())['source']
    xs, v = cycle(w, 3, 251)
    if not (len(v) == 50 and min(xs) == 1445):
        raise ValueError('len(v) == 50 and min(xs) == 1445')
    i = next((i for i in range(50) if sum((w + w)[i:i + 25]) == 40))
    w = w[i:] + w[:i]
    xs = xs[i:] + xs[:i]
    cu, D = carry(w[:25])
    cv, _ = carry(w[25:])
    E = 2 ** 40 + 3 ** 25
    from math import gcd
    if not ((cu - cv) % E == 0 and D // gcd(D, cu + cv) == 251):
        raise ValueError('(cu - cv) % E == 0 and D // gcd(D, cu + cv) == 251')
    r = exhaust(251, 49)
    if not (r['cycles'] and min((z['period'] for z in r['cycles'])) == 40):
        raise ValueError("r['cycles'] and min((z['period'] for z in r['cycles'])) == 40")
    if not all((z['period'] > 25 for z in r['cycles'])):
        raise ValueError("all((z['period'] > 25 for z in r['cycles']))")
    B = r['minimum_bound']
    primitive_returns = {}
    for k in range(1, 50):
        if not (3 * B + 251) ** k < B ** k << (3 ** k).bit_length():
            raise ValueError('(3 * B + 251) ** k < B ** k << (3 ** k).bit_length()')
    for seed in range(1, B, 2):
        x = seed
        f = []
        for k in range(1, 50):
            y = 3 * x + 251
            e = 0
            while y % 2 == 0:
                y //= 2
                e += 1
            x = y
            f.append(e)
            if x == seed:
                primitive_returns[k] = primitive_returns.get(k, 0) + 1
                if not (k == 1 or (k == 40 and canon(f) == canon(r['cycles'][0]['word']))):
                    raise ValueError("k == 1 or (k == 40 and canon(f) == canon(r['cycles'][0]['word']))")
                break
    if not primitive_returns == {1: 1, 40: 40}:
        raise ValueError('primitive_returns == {1: 1, 40: 40}')
    r['full_replay_return_phases'] = primitive_returns
    out = dict(source=dict(word=w, phases=xs, q=251, t=25, R=40, minimum=str(Q(min(xs), 251)), maximum=str(Q(max(xs), 251)), delta=(cu - cv) // E), exclusion=r)
    pass
    pass
    for z in r['cycles']:
        pass
    return out
