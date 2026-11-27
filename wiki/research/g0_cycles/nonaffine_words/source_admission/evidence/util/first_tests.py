"""Exact native minimum and fold controls; no uniform ordinary conclusion."""
from collections import Counter
from fractions import Fraction
from math import gcd
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[7]
HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)
UTIL = ROOT / 'wiki/research/g0_cycles/nonaffine_words/native_traces/evidence/util'
sys.path.insert(0, str(UTIL))
from arithmetic import beta, carry, conductor, halves, least_period, literal, step


def need(b, s):
    if not b:
        raise ValueError(s)


def native_minimum():
    # This reconstructs the entire
    # period-24 classification with unbounded Python integers, no cached verdict.
    d = 191
    w = list(map(int, '232112112221123122122514'))
    xs = literal(w, d)
    hs = halves(w)
    need(conductor(w) == d and any(h['plus'] for h in hs), 'plus-native domain')
    need((len(w), sum(w), min(xs)) == (24, 46, 47), 'source values')
    bounds = [0] + [beta(k) for k in range(1, 25)]
    found = least_period(d, 24, bounds)
    need(found == (24, [(47, 24, 46)]), 'complete least-period classification')
    return dict(d=d, word=w, phases=xs, halves=hs, bound=d*max(bounds),
                beta=bounds, least=found, maximum=max(xs), minimum=min(xs),
                high_minimum=min(xs) >= 3*d)


def signed_folds():
    sources = json.loads((UTIL.parent / 'assets/plus_sources.json').read_text())
    counts = Counter()
    examples = {}
    for src in sources:
        w, d = src['word'], src['d']
        xs = literal(w, d)
        K, A = len(w), sum(w)
        for r in range(2, gcd(K, A)+1, 2):
            if K % r or A % r:
                continue
            t, R = K//r, A//r
            W, N = [], []
            for i in range(K):
                weights = [(-1)**j * Fraction(2)**(sum(w[(i+a)%K] for a in range(j*t))-j*R)
                           for j in range(r)]
                W.append(sum(weights))
                N.append(sum(weights[j]*xs[(i+j*t)%K] for j in range(r)))
            for i in range(K):
                need(3*N[i]+d*W[i] == 2**w[i]*N[(i+1)%K], 'signed exact row')
                factor = -Fraction(2)**(R-sum(w[(i+a)%K] for a in range(t)))
                need(W[(i+t)%K] == factor*W[i], 'mass antiperiodicity')
                need(N[(i+t)%K] == factor*N[i], 'moment antiperiodicity')
            if any(v == 0 for v in W):
                counts['zero_mass'] += 1
                tag = 'zero_mass'
            else:
                factors = [2**w[i]*W[(i+1)%K]/W[i] for i in range(t)]
                product = Fraction(1)
                for f in factors:
                    product *= f
                need(product == -2**R and any(f < 0 for f in factors), 'negative return multiplier')
                counts['negative_return'] += 1
                tag = 'negative_return'
            counts[f'r={r}'] += 1
            if tag not in examples:
                examples[tag] = dict(d=d, word=w, r=r, W=list(map(str, W[:t+1])),
                                     N=list(map(str, N[:t+1])))
    return dict(counts=dict(counts), examples=examples)


def bool_word(bits):
    ones = [i for i, b in enumerate(bits) if b]
    if not ones:
        return None
    n = len(bits)
    return [(ones[(j+1)%len(ones)]-ones[j]) % n or n for j in range(len(ones))]


def boolean_fold():
    # State is the offset in the two equal-length parity blocks; pointwise
    # AND, OR and XOR emit a genuinely changed word of half the shortcut length.
    sources = json.loads((UTIL.parent / 'assets/plus_sources.json').read_text())
    counts = Counter()
    examples = {}
    for src in sources:
        d, w = src['d'], src['word']
        xs = literal(w, d)
        A, K = sum(w), len(w)
        bits = sum(([1]+[0]*(e-1) for e in w), [])
        need(len(bits) == A, 'binary encoding')
        for cut in halves(w):
            if not cut['plus']:
                continue
            offset = sum(w[:cut['cut']])
            b = (bits+bits)[offset:offset+A]
            u, v = b[:A//2], b[A//2:]
            for name, fun in [('and', lambda a,b:a&b), ('or', lambda a,b:a|b), ('xor', lambda a,b:a^b)]:
                f = bool_word([fun(a,b) for a,b in zip(u,v)])
                if f is None:
                    counts[name+'_zero'] += 1
                    continue
                D = 2**sum(f)-3**len(f)
                if D <= 0:
                    counts[name+'_negative'] += 1
                    continue
                q = conductor(f)
                admitted = d % q == 0
                counts[name+('_admitted' if admitted else '_nonintegral')] += 1
                key = name+('_admitted' if admitted else '_nonintegral')
                if key not in examples:
                    examples[key] = dict(d=d, source=w, cut=cut['cut'], target=f, q=q,
                                         anchor=str(Fraction(d*carry(f), D)))
    return dict(counts=dict(counts), examples=examples)


def lemma_checks():
    count = 0
    for d in range(1, 100, 2):
        if d % 3 == 0:
            continue
        for z in range(1, 301, 2):
            y, _ = step(z, d)
            g = gcd(z, d)
            need(gcd(y, d) == g, 'gcd invariance')
            need(y == g*step(z//g, d//g)[0], 'conjugacy')
            count += 1
    # The ordinary fixed word (2), scaled by d, tests q=1 at d>1.
    for d in (1, 5, 13, 191):
        w = [2, 2]
        Dh, E = 1, 7
        S, delta = 2, 0
        need(Dh*(d+d) == d*S and E*(d-d) == d*delta, 'scaled half equations')
        need(conductor(w) == 1, 'reduced conductor differs from ambient forcing')
    # Shared cyclotomic factors: r=5, (t,R)=(3,5).
    a, b, r = 32, 27, 5
    phi = sum(a**(r-1-j)*b**j for j in range(r))
    need((a-b, phi, gcd(a-b, phi)) == (5, 3841105, 5), 'ramified cyclotomic example')
    return dict(gcd_rows=count, shared_factor=dict(a=a,b=b,r=r,Dh=a-b,Phi=phi,gcd=gcd(a-b,phi)))


if __name__ == '__main__':
    results = {}
    for f in (lemma_checks, native_minimum, signed_folds, boolean_fold):
        results[f.__name__] = f()
        print(f.__name__, json.dumps(results[f.__name__]), flush=True)
        (OUT / 'first_tests.json').write_text(json.dumps(results, indent=2)+'\n')
