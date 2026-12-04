"""Exact residue counts on 25 explicit words; no independence assumption."""
from collections import Counter, defaultdict
from fractions import Fraction
from math import gcd
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE.parent.parent / 'evidence'))
from util.model import profile


def need(condition, message):
    if not condition:
        raise ValueError(message)


rows=json.loads((HERE/'assets/count_inputs.json').read_text())
groups=defaultdict(lambda: [0,0,Fraction()])
details=[]
for row in rows:
    p=profile(row['word']); f=row['f']; H=p['H'][:p['t']]; al=p['alpha']; c=p['c']
    G=p['D']//gcd(f,p['D'])
    need(1<G<=20000, 'declared exact gate window')
    hist=Counter()
    for q0 in range(H[0]+1):
        states={(q0,(c[0]<<q0)%G):1}
        for i in range(1,len(H)):
            new=Counter()
            for (q,r),n in states.items():
                for qn in range(max(0,q+1-al[i-1]),H[i]+1):
                    new[qn,(r+(c[i]<<qn))%G]+=n
            states=new
        for (q,r),n in states.items():
            if al[-1]+q0-q>=1:
                hist[r]+=n
    n,hits=sum(hist.values()),hist[0]
    E=Fraction(n,G)
    g=groups[f,p['t'],G]
    g[0]+=1; g[1]+=hits; g[2]+=E
    details.append(dict(f=f,t=p['t'],G=G,legal=n,targets=hits,quotient=str(E)))
need(len(rows)==25 and len(groups)==7, 'twenty-five strips use seven forcing/half-length cells')
need(sum(r['targets'] for r in details)==1345, 'exact total target count')
need(sum((Fraction(r['quotient']) for r in details),Fraction())==Fraction(4984564822530311,3541841167865), 'exact sum of count/gate quotients')
need(min(r['targets'] for r in details)==6, 'all exact strips are occupied')
out=dict(rows=details,groups=[dict(f=f,t=t,G=G,strips=v[0],targets=v[1],quotient=str(v[2])) for (f,t,G),v in sorted(groups.items())])
(HERE/'output/counts.json').write_text(json.dumps(out,indent=2)+'\n')
print('Twenty-five exact residue counts passed; no probability law is asserted.')
