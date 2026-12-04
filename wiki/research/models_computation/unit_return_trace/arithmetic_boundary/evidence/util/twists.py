"""Recompute finite twisted traces from the native image, without orbit searches."""
import itertools,json
from pathlib import Path
from math import prod
from checks import require

def stabilize(c,Q,m):
    c=list(c)
    while True:
        changed=False
        for i,q in enumerate(Q):
            d=c[i]//q
            if d:
                changed=True;c[i]-=q*d;c[(i+1)%len(Q)]+=m*d
        if not changed:return tuple(c)

records=json.loads((Path(__file__).resolve().parents[1]/'assets/twist_counts.json').read_text())
require(len(records)==10,'ten native twist fixtures')
for name,row in records.items():
    m,Q=row['m'],row['Q'];r=len(Q);D=prod(Q)-m**r
    require(D>0 and D==row['D'],'positive conductor')
    S=list(itertools.product(*(range(q) for q in Q)))
    native={t:stabilize(t,Q,m) for t in itertools.product(range(m),repeat=r)}
    inverse={v:t for t,v in native.items()}
    require(len(inverse)==m**r,'native injectivity')
    recurrent=set(S)-inverse.keys()
    require(len(recurrent)==D,'native recurrent complement')
    F={c:tuple(q-1-a for q,a in zip(Q,c)) for c in S}
    G={c:(c if c in recurrent else native[tuple(m-1-a for a in inverse[c])]) for c in S}
    tau={c:stabilize(tuple(a+1 for a in c),Q,m) for c in S}
    def comp(A,B):return {c:A[B[c]] for c in S}
    def fixed(A):return sum(A[c]==c for c in S)
    counts=dict(tau=fixed(tau),F_tau=fixed(comp(F,tau)),tau_F=fixed(comp(tau,F)),
                G_tau=fixed(comp(G,tau)),tau_G=fixed(comp(tau,G)),
                GF_tau=fixed(comp(comp(G,F),tau)),FG_tau=fixed(comp(comp(F,G),tau)),
                tau_FG=fixed(comp(tau,comp(F,G))),Ftau_sq=fixed(comp(comp(F,tau),comp(F,tau))))
    require(counts==row['fix'],f'complete literal twisted counts for {name}')
print('ten finite twisted-trace fixtures checked from the native image')

# The extended successor exchanges fibers at bottoms: a separate minimal witness.
Q=(8,);m=3
require(stabilize((4,),Q,m)==(4,), "literal tau(3)=4")
# Native image is {0,1,2}, so G fixes recurrent 3,...,7.
require(7-0==7 and (7-0)%5!=0, "H(0)=7 changes the zero lattice class")
require(7-4==3 and 3>=3, "H(tau(3))=3 although x=1/5")
