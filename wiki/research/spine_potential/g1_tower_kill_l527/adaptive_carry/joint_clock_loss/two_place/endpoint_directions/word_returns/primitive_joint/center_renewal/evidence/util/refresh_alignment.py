"""Pay both actual endpoint/source centers for the extremal core controls."""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0,str(BASE/'packet_trees/evidence/util'))
sys.path.insert(0,str(BASE/'complete_centers/evidence/util'))
from common import records,hist,lg,out,v
from common import require
from center_grid import canonical
from complete_grid import continuous_penalty
HERE = Path(__file__).resolve().parents[1] / 'output'
data=json.loads((HERE/'primitive_refresh.json').read_text())
wordmap={name:es for name,original,es in records()}
rows=[]
checks=0
for r in data['full']:
    ms,ns,ss=hist(wordmap[r['name']])
    M,m,N,S=ms[0],ms[-1],ns[-1],ss[-1]
    for en in r['envelopes']:
        G=F(en['factor'])
        # Every maximizing pair has capped v2(x)=v2(numerator G).
        # Since k is odd and x-y=+/-k, y has no binary factor when
        # that valuation is positive. Also denominator G is divisible
        # by k. The exact equality for G then fixes y=3^z*(den G/k).
        require(G.numerator & G.numerator - 1 == 0, 'refresh_alignment: G.numerator & G.numerator - 1 == 0')
        require(G.denominator % en['k'] == 0, "refresh_alignment: G.denominator % en['k'] == 0")
        u=v(G.numerator,2)
        t=G.denominator//en['k']
        tied=[]
        for z0 in range(S+1):
            y0=3**z0*t
            for eps in [-1,1]:
                x0=y0+eps*en['k']
                if x0<=0:
                    continue
                from math import gcd
                if gcd(x0,y0)!=1:
                    continue
                actual=F(2**min(v(x0,2),N)*3**min(v(y0,3),S),y0*en['k'])
                if actual==G:
                    require(min(v(x0, 2), N) == u, 'refresh_alignment: min(v(x0, 2), N) == u')
                    tied.append((x0,y0))
        tied=list(dict.fromkeys(tied))
        require((en['winner']['x'], en['winner']['y']) in tied, "refresh_alignment: (en['winner']['x'], en['winner']['y']) in tied")
        candidates=[]
        for x,y in tied:
            R=F(x*3**S,y*(1<<N))
            lower,alpha=continuous_penalty(M,m,R)
            for A in sorted({F(M),F(m)/R,alpha}):
                z=canonical(M,m,N,S,A-M,R*A-m)
                require(z and (not z['zero']) and (z['Q'] == x - y), "refresh_alignment: z and (not z['zero']) and (z['Q'] == x - y)")
                require(F((1 << N) * z['b0'], 3 ** S * z['r0']) == F(x, y), "refresh_alignment: F((1 << N) * z['b0'], 3 ** S * z['r0']) == F(x, y)")
                require(F(1 << N, z['W']) <= G, "refresh_alignment: F(1 << N, z['W']) <= G")
                candidates.append(dict(z,core_x=x,core_y=y,
                                       continuous_alignment_lower=str(lower)))
                checks+=1
        best=min(candidates,key=lambda z:z['W'])
        rows.append(dict(name=r['name'],k=en['k'],N=N,S=S,
                         core_upper=en['margin'],root_upper=r['root_bound'],
                         maximizer_cores=tied,best=best,
                         best_tested_margin=N-lg(best['W']),
                         core=dict(x=best['core_x'],y=best['core_y'])))
        print(r['name'],en['k'],'core bound',round(en['margin'],6),
              'tested paid',round(N-lg(best['W']),6),flush=True)
(HERE/'refresh_alignment.json').write_text(json.dumps(dict(checks=checks,rows=rows),indent=2)+'\n')
print('exact joint-center reconstructions',checks,flush=True)
