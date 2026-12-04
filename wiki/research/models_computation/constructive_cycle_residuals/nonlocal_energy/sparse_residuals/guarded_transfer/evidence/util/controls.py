
from common import ASSETS, LOCAL_WORD, OUTPUT, require
import itertools
import json
import math
from pathlib import Path

from source import source, norm_num
from quad import seek

ROOT = OUTPUT
native=[([1,2],3,-1),([1,1,1,2,1,1,4],3,-1),
        ([1,1,5],5,1),([1,3,3],5,1)]
out=[]
for w,p,c in native+[([2]*r,3,1) for r in (1,2,3,5)]:
    D,ns,ls=source(w,p,c)
    require((all(N%D==0 for N in ns)), 'controls: 15')
    pair=[ns[i]+ns[j] for i in range(len(ns)) for j in range(i,len(ns))]
    zeros=0; best=None; literal=None
    for N,M in itertools.combinations(pair,2):
        z=N-M
        if z==0:
            zeros+=1; continue
        require((z%D==0 and (z//D)%2==0 and abs(z)>=2*D), 'controls: 22')
        q=norm_num(z,p=p,even=True)
        require((q>=D), 'controls: 24')
        best=q if best is None else min(best,q)
        literal=abs(z) if literal is None else min(literal,abs(z))
    out.append(dict(p=p,c=c,w=w,zero_quad_pairs=zeros,
                    minimum_quad_norm=None if best is None else best//D,
                    minimum_literal=None if literal is None else literal//D))
for w in ([1,2,2],[1,1,3]):
    r=seek(w,100)
    require((r['exists']), 'controls: 32')
    out.append(dict(w=w,quad=r))
# The dilute family always retains a successful mass-four-or-less test here.
for K in range(2,19):
    A=(3**K).bit_length()
    w=[1]*(K-1)+[A-K+1]
    if A-K+1<2: continue
    r=seek(w,100)
    require((r['exists']), (K,w,r))
    out.append(dict(K=K,oneblock=True,quad=r))
w=json.loads((ASSETS/'near_critical_word.json').read_text())
D,ns,ls=source(w)
require(min(ns[:len(w)]) > 90820 * D, 'rotation height bound')
require(min(ns) > 5676 * D, 'full coordinate height bound')
require(len(ns) == 24646 and len(ns)-len(w) == 9045, 'full list coverage')
L=0
while 2*3**L*D<=max(ns[:len(w)])-min(ns[:len(w)]):L+=1
buf=bytes(w+w)
require((len({buf[i:i+L] for i in range(len(w))})==len(w)), 'controls: 47')
guard=[]
for terms in [[(1,'x161'),(-1,'x159')],[(1,'q181'),(-1,'x167')]]:
    N=sum(c*ns[ls.index(l)] for c,l in terms)
    v2=(abs(N)&-abs(N)).bit_length()-1
    guard.append(v2)
require((guard==[1,2]), 'controls: 53')
require((math.gcd(len(w),sum(w))==1 and 4*sum(w)<7*len(w)), 'controls: 54')
summary=dict(native_and_terminal=out[:8],calibrations=out[8:10],
             oneblock_count=len(out)-10,source_geometry=dict(Lstar=L,
                unique_factors=len(w),guard_v2=guard,
                minimum_rotation_label=ls[min(range(len(w)),key=ns.__getitem__)],
                minimum_coordinate_label=ls[min(range(len(ns)),key=ns.__getitem__)]))
(ROOT/'controls.json').write_text(json.dumps(summary,indent=2))
print(json.dumps(summary))
