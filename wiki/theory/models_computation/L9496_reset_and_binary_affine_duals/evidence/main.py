"""Replay all three exact duals, finite fits and native controls.

Run from the repository root with:
uv run --no-sync python wiki/theory/models_computation/L9496_reset_and_binary_affine_duals/evidence/main.py
Quick mode has the same complete coverage. Exact Python integers and Fractions;
no solver, floating-point data or private input. Expected runtime: a few seconds.
The infinite exclusions require the generator definitions and separating-inequality
argument on the owning claim. Arbitrary matrix families are not checked.
"""
import json
import math
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser

ASSETS = Path(__file__).resolve().parent / 'assets'
SINGLE_EDGES = [(4,34),(8,32),(13,34),(19,19),(23,5),(29,17),(31,15)]
CYCLES = [(3,-1,[5,7,10]),
          (3,-1,[17,25,37,55,82,41,61,91,136,68,34]),
          (5,1,[13,33,83,208,104,52,26]),
          (5,1,[17,43,108,54,27,68,34])]

def require(ok, message):
    if not ok:
        raise RuntimeError(message)

def target(n):
    return (3*n+1)//2 if n % 2 else n//2

def digits(n):
    out = []
    while n:
        out.append(n % 6)
        n //= 6
    return out

def run_poly(word, a, b, previous, kind, width):
    out, run = [0]*width, 0
    for digit in word:
        run = run+1 if previous and (b >> digit) & 1 else 0
        previous = (a >> digit) & 1
        require(run < width, 'polynomial degree coverage')
        if kind == 'sum':
            out[run] += 1
    if kind == 'terminal':
        out[run] += 1
    return out

def single_dual():
    margin = sum(w*(n % 2) for n,w in SINGLE_EDGES)
    length = sum(w*(len(digits(n))-len(digits(target(n)))) for n,w in SINGLE_EDGES)
    require(margin == 90 and length == 0, 'single-letter margin and length')
    count = 0
    for mask in range(64):
        for kind in ('terminal','sum'):
            p = [0]*4
            for n,weight in SINGLE_EDGES:
                source = run_poly(digits(n),63,mask,1,kind,4)
                dest = run_poly(digits(target(n)),63,mask,1,kind,4)
                for j in range(4):
                    p[j] += weight*(source[j]-dest[j])
            shifted = [sum(p[i]*math.comb(i,j)*2**(i-j) for i in range(j,4))
                       for j in range(4)]
            require(max(shifted) <= 0, 'all real growth at least two')
            require(sum(p) == 0, 'growth one is constant or length')
            count += 1
    return count

def exact_edges(filename, expected, low, high, odd_only=False):
    data = json.loads((ASSETS/filename).read_text())
    raw = data['edges']
    require(len(raw) == expected, 'complete edge count')
    require(len({r['source'] for r in raw}) == expected, 'distinct sources')
    edges = [(r['source'],Fraction(r['weight'])) for r in raw]
    require(all(type(n) is int and low <= n <= high and n > 1 and n % 3
                and y > 0 and (not odd_only or n % 2) for n,y in edges),
            'positive unit sources and weights')
    den = math.lcm(*(y.denominator for _,y in edges))
    rows = [(n,int(y*den)) for n,y in edges]
    require(sum(w*(n % 2) for n,w in rows) == den, 'normalized positive odd margin')
    return rows, den

def pair_dual():
    edges, den = exact_edges('pair_dual.json',46,35,398)
    require(den == 1264461494263251851169, 'pair denominator')
    length = sum(w*(len(digits(n))-len(digits(target(n)))) for n,w in edges)
    require(length == -217140215914230608430, 'pair length column')
    words = [(digits(n),digits(target(n)),w) for n,w in edges]
    count, maxima = 0, {2: None, 3: None}
    for a in range(1,64):
        for b in range(1,64):
            for previous in (0,1):
                for kind in ('terminal','sum'):
                    p = [0]*5
                    for source,dest,weight in words:
                        ps = run_poly(source,a,b,previous,kind,5)
                        pt = run_poly(dest,a,b,previous,kind,5)
                        for j in range(5):
                            p[j] += weight*(ps[j]-pt[j])
                    for g in (2,3):
                        value = sum(c*g**j for j,c in enumerate(p))
                        require(value <= 0, 'pair generator column')
                        maxima[g] = value if maxima[g] is None else max(maxima[g],value)
                        count += 1
                    if (a,b,previous,kind) == (1,2,1,'sum'):
                        require(p == [-293529892193080538418,76389676278849929988,0,0,0],
                                'arbitrary growth boundary polynomial')
                        require(sum(c*4**j for j,c in enumerate(p)) > 0, 'growth-four scope test')
    require(maxima == {2:0,3:0}, 'pair maximum columns')
    return count

def binary_read(n, zero, one):
    require(n > 0, 'positive binary input')
    while not n % 2:
        n //= 2
    x,y,length = 1,0,0
    while n:
        bit = n % 2
        n //= 2
        a,b,c,d,e,f = one if bit else zero
        x,y = a*x+b*y+e, c*x+d*y+f
        length += 1
    return x,y,length

def binary_dual():
    edges, den = exact_edges('binary_dual.json',65,11,389,True)
    require(den == 1163013443167674885738063322956, 'binary denominator')
    largest = None
    count = 0
    for code0 in range(64):
        zero = tuple((code0 >> j) & 1 for j in range(6))
        for code1 in range(64):
            one = tuple((code1 >> j) & 1 for j in range(6))
            residual = [0,0,0]
            for n,weight in edges:
                source,dest = binary_read(n,zero,one),binary_read(target(n),zero,one)
                for j in range(3):
                    residual[j] += weight*(source[j]-dest[j])
            require(max(residual) <= 0, 'binary coordinate and length columns')
            require(residual[2] == -32342017713876373861740231940, 'binary length value')
            largest = max(residual[:2]) if largest is None else max(largest,*residual[:2])
            count += 2
            for _,_,cycle in CYCLES:
                balance = [0,0,0]
                for n,t in zip(cycle,cycle[1:]+cycle[:1]):
                    source,dest = binary_read(n,zero,one),binary_read(t,zero,one)
                    if not n % 2:
                        require(source == dest, 'native halving identity')
                    for j in range(3):
                        balance[j] += source[j]-dest[j]
                require(balance == [0,0,0], 'native full-cycle telescoping')
    require(largest == 0, 'binary maximum coordinate')
    zero,one = (0,0,2,0,0,1),(0,2,2,1,0,0)
    column = sum(w*(binary_read(n,zero,one)[0]-binary_read(target(n),zero,one)[0])
                 for n,w in edges)
    require(column == 1000557881235695650250129761760, 'bound-two scope witness')
    require(binary_read(7,zero,one)[0] == 4 and binary_read(11,zero,one)[0] == 18,
            'scope witness is not a payer')
    return count

def pair_value(n, spec):
    if spec == 'length':
        return len(digits(n))
    a,b,g,previous,kind = spec
    require(1 <= a < 64 and 1 <= b < 64 and g in (2,3)
            and previous in (0,1) and kind in ('terminal','sum'), 'fit template domain')
    x,total = 1,0
    for digit in digits(n):
        x = g*x if previous and (b >> digit) & 1 else 1
        total += x
        previous = (a >> digit) & 1
    return total if kind == 'sum' else x

def finite_fits():
    fits = json.loads((ASSETS/'finite_fits.json').read_text())
    require(len(fits) == 2, 'both full finite fits')
    counts = []
    for i,fit in enumerate(fits):
        sources = fit['sources']
        require(len(set(sources)) == len(sources), 'distinct fit sources')
        coeffs = [(Fraction(c),sp) for c,sp in fit['readout']]
        require(all(c > 0 for c,_ in coeffs), 'positive finite-fit coefficients')
        def h(n):
            return sum((c*pair_value(n,sp) for c,sp in coeffs),Fraction(0))
        require(all(n > 1 and n % 3 and h(n)-h(target(n)) >= n % 2 for n in sources),
                'every retained fit inequality')
        for row in fit['failures']:
            n,t = row['source'],row['target']
            require(n not in sources and n > 1 and n % 3 and t == target(n), 'fresh literal failure')
            drop = h(n)-h(t)
            require(drop == Fraction(row['delta']) and drop < n % 2, 'exact failed payment')
        require(fit['failures'][0]['source'] == (82 if i == 0 else 83), 'first fit failure')
        counts.append(len(sources))
    return counts

def controls():
    margins = []
    for a,c,cycle in CYCLES:
        for n,t in zip(cycle,cycle[1:]+cycle[:1]):
            require(((a*n+c)//2 if n % 2 else n//2) == t, 'literal native cycle')
        margins.append(sum(n % 2 for n in cycle))
    require(margins == [2,7,3,3], 'native positive odd margins')
    require(any(not n % 3 for n in CYCLES[2][2]), 'five-map unit-domain caveat')
    return True

def main():
    evidence_parser(__doc__).parse_args()
    cc = Checker()
    cc.check('native cycles and unit-domain caveat', controls())
    cc.check('all 128 single-letter polynomial columns, all integer growth', single_dual() == 128)
    cc.check('all 31752 pair-guarded generator columns', pair_dual() == 31752)
    cc.check('all 8192 normalized binary columns and native cycle balances', binary_dual() == 8192)
    cc.check('complete finite readouts and exact fresh failures', finite_fits() == [53,74])
    return cc.finish()

if __name__ == '__main__':
    raise SystemExit(main())
