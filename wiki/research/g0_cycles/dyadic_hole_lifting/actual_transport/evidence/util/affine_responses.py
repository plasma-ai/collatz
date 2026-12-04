"""Exact, bounded first tests for permutation response, including K=15601.

No sampled conclusion is a uniform LOW or B-G2 theorem. Recipes retain
their actual units at the source; comparison after a permutation deliberately
keeps that recipe fixed, as required for the probabilistic superset event.
"""
import json
import math
from pathlib import Path
import gmpy2 as g

EVIDENCE = Path(__file__).resolve().parents[1]
HERE = EVIDENCE / 'output'
ASSETS = EVIDENCE / 'assets'
Q = g.mpq
Z = g.mpz
PERMS = [(3, 1, 1, 1), (1, 3, 1, 1), (1, 1, 3, 1), (1, 1, 1, 3)]

def need(ok, label):
    if not ok:
        raise ArithmeticError(label)

def log2(q):
    if not q:
        return None
    return float(g.log2(abs(q)))

class Source:
    def __init__(self, word):
        self.w = tuple(word)
        self.K = len(word)
        self.E = sum(word)
        self.D = (Z(1) << self.E) - Z(3)**self.K
        self.P = Q(Z(3)**(self.K-1), self.D)
        self.rho = Q(Z(3)**self.K, Z(1) << self.E)
        n = Z(0)
        self.S = [0]
        for e in word:
            n = 3*n + (Z(1) << self.S[-1])
            self.S.append(self.S[-1] + e)
        n0 = n
        self.nums = []
        for e in word:
            need(n > 0 and n % 2 and n % 3, 'literal positive numerator')
            self.nums.append(n)
            u = 3*n + self.D
            need(u % (Z(1) << e) == 0, 'literal division')
            n = u >> e
        need(n == n0, 'full cyclic closure')
        self.F0 = Q(n0, Z(3)**(self.K-1))
        need(1 <= self.F0 < Q(537, 17), 'deterministic initial numerator bound')
        self.h = math.floor(log2(self.P))

    def mu(self, i, j):
        return Q(Z(3)**(j-i), Z(1) << (self.S[j]-self.S[i]))

    def invsum(self, a, b):
        """sum_{k=a}^{b-1} 1/mu(a,k), by integer recurrence."""
        if a == b:
            return Q(0)
        num = den = Z(1)
        for k in range(b-2, a-1, -1):
            den *= 3
            num = den + (num << self.w[k])
        return Q(num, den)

    def value(self, gamma):
        return sum((v*Q(self.nums[i], self.D) for i, v in gamma.items()), Q(0))

def recipe(c):
    gamma = {}
    for s, coeff, u in zip((1, -1), c['coefficients'], c['units']):
        for i, v in coeff.items():
            i = int(i)
            gamma[i] = gamma.get(i, Q(0)) + s*Q(u)*int(v)
    return {i: v for i, v in gamma.items() if v}

def c_forward(block):
    val = inv = Q(1)
    for e in block[:3]:
        inv *= Q(2**e, 3)
        val += inv
    return val

def c_backward(block):
    # Boundary j=0 is type-fixed and can be omitted.
    return sum((Q(3**(4-j), 2**sum(block[j:])) for j in range(1, 4)), Q(0))

def decomposition(src, gamma):
    labs = sorted(gamma)
    a, m = labs[0], labs[-1]
    gm = {i: v*src.mu(a, i) for i, v in gamma.items()}
    lam = sum(gm.values(), Q(0))
    wa = src.P/src.rho*sum((src.mu(j, a) for j in range(a)), Q(0))
    out = lam*wa
    responses = []
    for left, right in zip(labs, labs[1:]+[src.K]):
        up = sum((v for i, v in gm.items() if i > left), Q(0))
        w = lam*src.P + up/3
        omega = w/src.mu(a, left)
        out += omega*src.invsum(left, right)
        responses.append(dict(left=left, right=right, log2_amplitude=log2(omega), zero=not w))
    actual = src.value(gamma)
    need(out == actual, 'full Abel / closure decomposition')
    return dict(gamma=gamma, labs=labs, a=a, m=m, gm=gm, lam=lam,
                value=actual, responses=responses)

def permutation_tests(src, dec, source_cache):
    free = [r for r in range(0, src.K-4, 4)
            if sorted(src.w[r:r+4]) == [1,1,1,3]
            and not any(r < i < r+4 for i in dec['labs'])]
    chosen = set(free[:2] + free[-1:])
    for left, right in zip([0]+dec['labs'], dec['labs']+[src.K]):
        eligible = [r for r in free if left <= r and r+4 <= right]
        if eligible:
            chosen.add(eligible[len(eligible)//2])
    counts = dict(before=0, internal=0, after=0)
    for r in sorted(chosen):
        for alt in PERMS:
            if tuple(src.w[r:r+4]) == alt:
                continue
            key = (r, alt)
            if key not in source_cache:
                source_cache[key] = Source(src.w[:r] + alt + src.w[r+4:])
            nxt = source_cache[key]
            actual = nxt.value(dec['gamma']) - dec['value']
            if r+4 <= dec['a']:
                pred = dec['lam']*src.P/src.rho*src.mu(r+4, dec['a'])*(c_backward(alt)-c_backward(src.w[r:r+4]))
                typ = 'before'
            else:
                need(r >= dec['a'], 'no partially crossing free block')
                up = sum((v for i, v in dec['gm'].items() if i > r), Q(0))
                w = dec['lam']*src.P + up/3
                pred = w/src.mu(dec['a'], r)*(c_forward(alt)-c_forward(src.w[r:r+4]))
                typ = 'after' if r >= dec['m'] else 'internal'
            need(pred == actual, 'permutation prediction, '+typ)
            counts[typ] += 1
    return counts

def main():
    data = json.loads((ASSETS/'residual_inputs.json').read_text())
    groups = [(s['word'], s['comparisons'], 'LOW') for s in data['low']]
    groups += [(s['word'], [s['detail']], 'nonperiodic') for s in data['nonperiodic']]
    report = dict(sources=[], identities=0, single_forms=0,
                  permutations=dict(before=0, internal=0, after=0))
    for word, comparisons, label in groups:
        src = Source(word)
        print('checking', label, src.K, flush=True)
        cache = {}
        rows = []
        for c in comparisons:
            dec = decomposition(src, recipe(c))
            counts = permutation_tests(src, dec, cache)
            for k, v in counts.items():
                report['permutations'][k] += v
            report['identities'] += 1
            single = []
            for coeff, u in zip(c['coefficients'], c['units']):
                gm = {int(i): Q(u)*v for i,v in coeff.items()}
                sd = decomposition(src, gm)
                report['single_forms'] += 1
                single.append(dict(strict=0 < sd['value'] < 1,
                                   log2_slopeP=log2(sd['lam']*src.P),
                                   responses=sd['responses']))
            units = [Q(u) for u in c['units']]
            V = max(log2(abs(1/u)) for u in units)
            rows.append(dict(labels=c.get('labels'), log2_slopeP=log2(dec['lam']*src.P),
                             V=V, V_over_h=V/src.h, gap=float(dec['value']),
                             responses=dec['responses'], single=single))
        report['sources'].append(dict(K=src.K, label=label, h=src.h,
                                     F0=float(src.F0), rows=rows))
        del cache
    forward = [c_forward(b)-1 for b in PERMS]
    backward = [c_backward(b) for b in PERMS]
    need(forward == [Q(v,27) for v in (152,98,62,38)], 'four forward values')
    need(backward == [Q(v,32) for v in (228,147,93,57)], 'four backward values')
    need(Q(8,9) - Q(114,27)/15 > Q(3,5), 'forward separation margin')
    for b in [(1,1,1,1)]+PERMS:
        need(c_forward(b)+Q(2**sum(b),81)*Q(537,17) <= Q(537,17), 'invariant numerator bound')
    (HERE/'affine_responses.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k != 'sources'}), flush=True)

if __name__ == '__main__':
    main()
