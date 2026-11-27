"""Exact finite admission-correlation controls and binomial first tests.

Run from the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/admission_correlations/evidence/main.py

Enumerates every positive 3x-1 primitive cycle through odd period seven and
5x+1 cycle through odd period three. Checks all four nonfixed descending pairs,
correct selected-ideal coordinates, exact field ratios/norms, and the binomial
family for 1<=n<=12 at multipliers three and five. Exact integers, rational
arithmetic and SymPy; allow ten seconds and one GiB. No external inputs.
This does not classify ordinary-source suppliers or prove L526.
"""
from itertools import combinations
from fractions import Fraction
from math import gcd, lcm
import json
from pathlib import Path
import sympy as sp

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
OUT = HERE / 'output' / 'correlations.json'
CHECKER = Checker()

def require(label, condition):
    if not CHECKER.check(label, condition):
        raise SystemExit(CHECKER.finish())

def compositions(k, a):
    for cuts in combinations(range(1, a), k-1):
        p = (0,) + cuts + (a,)
        yield tuple(p[i+1]-p[i] for i in range(k))

def rho(e, y):
    s, r = 0, 0
    for i, z in enumerate(e):
        r += 2**s * y**(len(e)-1-i)
        s += z
    return r

def canonical(e):
    return min(e[i:]+e[:i] for i in range(len(e)))

def primitive(e):
    return all(e != e[:d]*(len(e)//d) for d in range(1,len(e)) if len(e)%d == 0)

def cycle(e, m, b):
    d = 2**sum(e)-m**len(e)
    if d == 0 or b*rho(e,m)%d:
        return None
    xs = [b*rho(e[i:]+e[:i],m)//d for i in range(len(e))]
    if min(xs) <= 0 or any(x%2 == 0 for x in xs):
        return None
    require('all(m*x+b == 2**z*xs[(i+1)%len(e)] for i,(x,z) in enumerate(zip(xs,e)))', all(m*x+b == 2**z*xs[(i+1)%len(e)] for i,(x,z) in enumerate(zip(xs,e))))
    return xs

def census(m,b,kmax):
    found = []
    # For b=-1: 2^A < m^K; for b=1: m^K < 2^A <= (m+1)^K.
    for k in range(1,kmax+1):
        for a in range(k, ((m+1)**k).bit_length()):
            if b == -1 and 2**a >= m**k:
                continue
            if b == 1 and not m**k < 2**a <= (m+1)**k:
                continue
            for e in compositions(k,a):
                if primitive(e) and canonical(e) == e:
                    xs = cycle(e,m,b)
                    if xs is not None:
                        found.append(dict(e=e, xs=xs, rank=(k,max(xs)), D=2**a-m**k))
    return sorted(found,key=lambda c:c['rank'])

def valuation(q,p):
    q=Fraction(q)
    n,d=q.numerator,q.denominator
    out=0
    while n%p == 0:
        n//=p; out+=1
    while d%p == 0:
        d//=p; out-=1
    return out

T=sp.Symbol('T')
def ratio(e,v,m):
    # Correct embeddings of the carry variables: Y_e=T^(LA/K).
    L=lcm(len(e),len(v))
    f=T**L-2
    pe=sp.rem(rho(e,T**(L*sum(e)//len(e))),f,T)
    pv=sp.rem(rho(v,T**(L*sum(v)//len(v))),f,T)
    r=sp.rem(pv*sp.invert(pe,f),f,T)
    norm=sp.resultant(f,r,T)
    return dict(degree=L, source=str(pe), target=str(pv), ratio=str(r),
                norm=str(norm), v2norm=valuation(norm,2), v3norm=valuation(norm,3),
                De=2**sum(e)-m**len(e), Dv=2**sum(v)-m**len(v),
                same_density=sum(e)*len(v)==sum(v)*len(e))

def main():
    evidence_parser(__doc__, quick=False).parse_args()
    minus=census(3,-1,7)
    five=census(5,1,3)
    pairs=[]
    for m,b,cs in [(3,-1,minus),(5,1,five)]:
        for src in cs:
            if len(src['e']) == 1:
                continue
            for tgt in cs:
                if len(tgt['e']) > 1 and tgt['rank'] < src['rank']:
                    pairs.append(dict(m=m,b=b,source=src,target=tgt,
                                      algebra=ratio(src['e'],tgt['e'],m)))

    # A genuine admitted minus cycle shows the alpha/alpha^A substitution matters.
    e=next(c['e'] for c in minus if 17 in c['xs'])
    K,A=len(e),sum(e)
    D=abs(2**A-3**K)
    g=next(g for g in range(D) if pow(g,K,D)==2%D and pow(g,A,D)==3%D)
    coordinate=dict(e=e,K=K,A=A,D=D,g=g,wrong_rho_alpha=rho(e,g)%D,
                    correct_rho_alphaA=rho(e,pow(g,A,D))%D)
    require("coordinate['wrong_rho_alpha'] != 0 and coordinate['correct_rho_alphaA'] == 0", coordinate['wrong_rho_alpha'] != 0 and coordinate['correct_rho_alphaA'] == 0)
    require("any(p['m']==3 and 17 in p['source']['xs'] and 5 in p['target']['xs'] for p in pairs)", any(p['m']==3 and 17 in p['source']['xs'] and 5 in p['target']['xs'] for p in pairs))
    require("any(p['m']==5 and max(p['source']['xs'])==83 and max(p['target']['xs'])==43 for p in pairs)", any(p['m']==5 and max(p['source']['xs'])==83 and max(p['target']['xs'])==43 for p in pairs))
    result=dict(minus_cycles=minus, five_cycles=five, nonfixed_lower_pairs=pairs,
                coordinate_counterexample=coordinate,
                negative_ordinary='Exact negations of all minus cycles and pair rows; rank uses absolute values.',
                changed_forcing='Leastness is supplied by L2650, outside this finite checker.')
    binomial=[]
    Y=sp.Symbol('Y')
    for n in range(1,13):
        e,v=(1,1,2*n+1),(1,n+1,n+1)
        A=sum(e)
        gamma=(Y+2**(n+1))/sp.Integer(2*(2**n+1))
        require('sp.rem(gamma*rho(e,Y)-rho(v,Y),Y**3-2**A,Y) == 0', sp.rem(gamma*rho(e,Y)-rho(v,Y),Y**3-2**A,Y) == 0)
        for m in (3,5):
            D=2**A-m**3
            admitted=rho(e,m)%abs(D) == 0
            unit=gcd(2**n+1,abs(D)) == 1
            sx=[Fraction(rho(e[i:]+e[:i],m),D) for i in range(3)]
            tx=[Fraction(rho(v[i:]+v[:i],m),D) for i in range(3)]
            if D > 0:
                require('max(tx)<max(sx)', max(tx)<max(sx))
            if admitted and unit:
                require('rho(v,m)%abs(D) == 0', rho(v,m)%abs(D) == 0)
            binomial.append(dict(n=n,m=m,D=D,source_admitted=admitted,
                                 multiplier_admissible=unit, positive=D>0,
                                 source_max=str(max(sx)),target_max=str(max(tx))))
    result['binomial_repair']=binomial
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(result,indent=2)+'\n')
    require('complete minus cycle words', {tuple(c['e']) for c in minus} == {(1,), (1,2), (1,1,1,2,1,1,4)})
    require('complete five cycle words', {tuple(c['e']) for c in five} == {(1,4), (1,3,3), (1,1,5)})
    require('complete nonfixed descending pairs', [(p['m'],p['source']['rank'],p['target']['rank']) for p in pairs] == [(3,(7,91),(2,7)),(5,(3,43),(2,3)),(5,(3,83),(2,3)),(5,(3,83),(3,43))])
    require('exact ratio norms', [p['algebra']['norm'] for p in pairs] == ['-1/58310051841196838410220873344614400','-343/1327104','-343/3240000','16/25'])
    require('norm valuations', [(p['algebra']['v2norm'],p['algebra']['v3norm']) for p in pairs] == [(-84,0),(-14,-4),(-6,-4),(4,0)])
    require('selected coordinate witness', (coordinate['g'],coordinate['wrong_rho_alpha'],coordinate['correct_rho_alphaA']) == (88,21,0))
    require('binomial input domain', len(binomial) == 24 and [(r['n'],r['m']) for r in binomial if r['source_admitted']] == [(2,5)])
    require('binomial control ratio', pairs[-1]['algebra']['ratio'] == '2*T/5 + 4/5')
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
