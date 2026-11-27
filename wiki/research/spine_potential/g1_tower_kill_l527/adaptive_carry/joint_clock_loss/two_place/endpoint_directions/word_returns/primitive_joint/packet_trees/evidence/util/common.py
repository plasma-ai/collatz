"""Exact arithmetic and original-integer word replay; no cached verdicts."""
from __future__ import annotations
import json
import math
from fractions import Fraction as F
from functools import reduce
from pathlib import Path
from types import SimpleNamespace
from tools import Checker

HERE=Path(__file__).resolve().parents[1]
OUT=HERE/'output'
checker=Checker(quiet=True)
checks_performed=0

def require(ok, label):
    global checks_performed
    checks_performed += 1
    if not checker.check(label, bool(ok)):
        raise ArithmeticError(label)

def lg(n):
    n = abs(n)
    s = max(n.bit_length() - 60, 0)
    return s + math.log2(n >> s)

def v(n, p):
    if n == 0:
        raise ValueError('valuation of zero')
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k

def out(n):
    n = abs(n)
    n >>= v(n, 2)
    while n % 3 == 0:
        n //= 3
    return n

def hist(E):
    ms = [E[0]['m']] + [x['m2'] for x in E]
    N = [0]
    S = [0]
    for x in E:
        N.append(N[-1] + x['K'])
        S.append(S[-1] + x['D'])
    return (ms, N, S)

ex=SimpleNamespace(lg=lg,v=v,out=out,hist=hist)

def replay(row):
    """Replay every odd run and intervening letter, including shallow runs."""
    x=int(row['original_integer']); clock=0; edges=row['edges']; h=row['h']
    for edge in edges:
        require(clock==edge['t'], 'consecutive original word clocks')
        depth=v(x+1,2); phase=v(x+1,3)
        bank=(x+1)//(2**depth*3**phase)
        require((depth,phase,bank)==(edge['d'],edge['w'],edge['m']), 'actual initial phase and bank')
        require(depth>=h, 'deep initial run')
        for _ in range(depth):
            require(x%2==1, 'actual odd run')
            x=(3*x+1)//2; clock+=1
        require(x%2==0, 'actual odd-run exit')
        toll=0; odds=0; previous=1
        for k in range(edge['G']):
            bit=x%2
            if bit and not previous:
                require(v(x+1,2)<h, 'no omitted deep checkpoint')
            if bit:
                toll*=3; odds+=1; x=(3*x+1)//2
            else:
                toll+=2**k; x//=2
            clock+=1; previous=bit
        require(x%2==1 and previous==0, 'next actual checkpoint')
        next_depth=v(x+1,2); next_phase=v(x+1,3)
        next_bank=(x+1)//(2**next_depth*3**next_phase)
        require(next_depth>=h, 'next deep run')
        require(toll%3**next_phase==0, 'exact ternary toll normalization')
        require((depth+phase+odds-next_phase,edge['G']+next_depth,toll//3**next_phase,next_bank,odds,depth+phase)
                ==(edge['D'],edge['K'],edge['C'],edge['m2'],edge['o'],edge['zeta']), 'complete word-derived edge')
        require(2**edge['K']*next_bank==3**edge['D']*bank+edge['C'], 'normalized edge identity')
        require(all(math.gcd(n,6)==1 for n in (bank,next_bank,edge['C'])), 'positive ordinary six-unit banks and toll')
    return row['name'],int(row['original_integer']),edges

def records():
    return [replay(row) for row in json.loads((HERE/'assets/words.json').read_text())]

def leaves(E):
    ms, ns, ss = ex.hist(E)
    terms = [3 ** ss[-1] * ms[0]]
    terms += [(1 << ns[i]) * 3 ** (ss[-1] - ss[i + 1]) * e["C"]
              for i, e in enumerate(E)]
    require(sum(terms) == (1 << ns[-1]) * ms[-1], "full word")
    common = reduce(math.gcd, terms)
    require(ms[0] % common == 0, "source full gcd")
    return [x // common for x in terms], ns

def node(a, b):
    g = math.gcd(a, b)
    h = (a + b) // g
    q = ex.out(a // g) * ex.out(b // g)
    s = ex.out(h)
    kappa = ex.v(a + b, 2) - min(ex.v(a, 2), ex.v(b, 2))
    phi = F(h, q * s)
    return dict(g=g, h=h, q=q, phi=phi, kappa=kappa)
