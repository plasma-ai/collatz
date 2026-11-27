"""All-exponent direct-entry and bounded inverse-depth pair tests.

For a fixed finite target set the relative exponent is bounded by the
literal equation. No trajectory cap is used in the direct-entry decision.
The inverse-depth extension has its declared exponent limit and is only
a first test, not a classification of eventual returns.
"""
from block_redistribution import source, orbit, need
from template_checks import word, REPAIR
from pathlib import Path
import json

OUT = Path(__file__).resolve().parents[1] / 'output'


def step(x, d):
    n = 3*x+d
    e = (n & -n).bit_length()-1
    return n >> e


def check_pairs(X, Z):
    M = max(X)
    pos = {x:i for i,x in enumerate(X)}
    comparisons = 0
    for z in Z:
        # r >= 1 gives an odd number, so the normalization exponent is zero.
        for i, xi in enumerate(X):
            a, r = 2*xi, 1
            while a <= M+z:
                comparisons += 1
                for candidate, sign in ((z-a,1), (a-z,-1), (a+z,-1)):
                    j = pos.get(candidate)
                    if j is not None:
                        need(abs((1<<r)*xi+sign*X[j]) == z, 'direct seed equation')
                        return dict(labels=[i,j,r,sign], seed=str(z), comparisons=comparisons)
                a <<= 1
                r += 1
        # r = 0 gives an even sum or difference; retain all possible odd parts.
        a, s = 2*z, 1
        while a <= 2*M:
            for i, xi in enumerate(X):
                comparisons += 1
                for candidate, sign in ((a-xi,1), (xi-a,-1), (xi+a,-1)):
                    j = pos.get(candidate)
                    if j is not None:
                        n = abs(xi+sign*X[j])
                        need(n > 0 and n//(n & -n) == z, 'normalized seed equation')
                        return dict(labels=[i,j,0,sign], normalization=s,
                                    seed=str(z), comparisons=comparisons)
            a <<= 1
            s += 1
    return dict(labels=None, comparisons=comparisons)


def test(h, B, inverse_emax=8):
    sw, d, X, G = source(h, B)
    u = (1,)*(h-1)+(B-h+1,)
    tw = word(u, REPAIR)
    Y = orbit(tw, d)
    need(Y is not None and (len(set(Y)),max(Y)) < (len(X),max(X)), 'useful target')
    result = dict(h=h, B=B, K=len(X), target_offsets=REPAIR,
                  direct=check_pairs(X, Y))
    print(h, B, 'direct', result['direct'], flush=True)
    if result['direct']['labels'] is None:
        back = set()
        target = set(Y)
        for y in Y:
            for e in range(1, inverse_emax+1):
                n = (y << e)-d
                if n > 0 and n % 3 == 0:
                    z = n//3
                    need(z % 2 and step(z,d) == y, 'inverse literal edge')
                    if z not in target:
                        back.add(z)
        result['inverse_depth'] = 1
        result['inverse_emax'] = inverse_emax
        result['additional_preimages'] = len(back)
        result['one_edge_entry'] = check_pairs(X, sorted(back))
        print(h, B, 'one-edge', result['one_edge_entry'], flush=True)
    if result['direct']['labels'] is not None:
        witness = result['direct']
    else:
        witness = result['one_edge_entry']
    if witness['labels'] is not None:
        z = int(witness['seed'])
        steps = 0
        while z not in set(Y):
            z = step(z,d)
            steps += 1
            need(steps <= 1, 'witness entry depth')
        result['verified_entry_steps'] = steps
    return result


if __name__ == '__main__':
    data = []
    for h,B in ((3,5),(11,17),(121,191)):
        data.append(test(h,B))
        (OUT/'pair_entry.json').write_text(json.dumps(data, indent=2)+'\n')
