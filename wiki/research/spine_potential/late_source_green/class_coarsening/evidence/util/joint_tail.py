"""Diagnostic joint fractional tail cone after actual shared transport."""
from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path
import numpy as np
from scipy.optimize import differential_evolution

OUT = Path(__file__).resolve().parent.parent / 'output'
OUT.mkdir(exist_ok=True)
a, b = 2**-.25, 1.5**.25

def ceil(x): return -((-x.numerator)//x.denominator)
def get_groups(N):
    groups = defaultdict(list)
    for x in range(ceil(N-1), ceil(2*N-1)):
        if x % 2 == 0: continue
        M = ((x+1)&-(x+1)).bit_length()-1
        v = (x+1) >> M
        if 3**M*v % 4 == 3: groups[M].append((3**M*v-1)//2)
    return {M:(A, list(range((lo:=ceil(((Fraction(3,2)**M*N+1)/2)-1))+(lo%2==0),
                             ceil(Fraction(3,2)**M*N),2))) for M,A in groups.items()}

def mul(poly, form):
    res = defaultdict(float)
    for e, c in poly.items():
        for j, v in enumerate(form):
            ee=list(e);ee[j]+=1
            res[tuple(ee)]+=c*v
    return dict(res)

def probe(N):
    groups=get_groups(Fraction(N))
    originals=sorted(set(y for A,O in groups.values() for y in O))
    rows={}
    for x in originals:
        y=x;p=0.;w=1.
        for h in range(256):
            p+=w;w*=b if y&1 else a;y=(3*y+1)//2 if y&1 else y//2
        if y not in (1,2): raise ArithmeticError('unresolved actual terminal')
        rows[x]=(p,w,y)
    forms=[]
    for M,(A,O) in groups.items():
        den=np.array([sum(rows[x][0] for x in O),
                      sum(rows[x][1] for x in O if rows[x][2]==1),
                      sum(rows[x][1] for x in O if rows[x][2]==2)])
        num=3**M*np.array([sum(rows[x][0] for x in A),
                      sum(rows[x][1] for x in A if rows[x][2]==1),
                      sum(rows[x][1] for x in A if rows[x][2]==2)])
        coeff=(b/2)**M*(1+(2/3)**M/float(N))
        forms.append((M,coeff,num,den))
    scale=np.array([1.,1.,1.])
    scale[1:]=sum(row[3][0] for row in forms)/sum(row[3][1:].sum() for row in forms)
    forms=[(M,w,num*scale/den[0],den*scale/den[0]) for M,w,num,den in forms]
    def obj(v):
        s=np.array([v[0],(1-v[0])*v[1],(1-v[0])*(1-v[1])])
        return sum(w*(num@s)/(den@s) for M,w,num,den in forms)
    opt=differential_evolution(lambda v:-obj(v),bounds=[(0,1),(0,1)],seed=0,
                               tol=1e-12,workers=1,polish=True)
    corners=[obj([1,0]),obj([0,1]),obj([0,0])]
    P={(0,0,0):1.35}
    for M,w,num,den in forms:P=mul(P,den)
    for i,(M,w,num,den) in enumerate(forms):
        term={(0,0,0):w}
        for j,(_,_,nj,dj) in enumerate(forms):term=mul(term,nj if i==j else dj)
        for e,c in term.items():P[e]-=c
    result={'N':str(N),'h':256,'tail_states':[1,2],
            'corners':corners,'max_diagnostic':-float(opt.fun),
            'argmax':list(map(float,opt.x)),
            'poly_min_coefficient':min(P.values()),
            'negative_coefficients':int(sum(v<0 for v in P.values())),
            'coefficient_count':len(P),
            'forms':[{'M':M,'w':w,'num':num.tolist(),'den':den.tolist()} for M,w,num,den in forms]}
    print(json.dumps({k:v for k,v in result.items() if k!='forms'}),flush=True)
    return result

result=[probe(Fraction(615)),probe(Fraction(1229,2)),probe(Fraction(1024))]
(OUT/'joint_tail.json').write_text(json.dumps(result,indent=2)+'\n')
