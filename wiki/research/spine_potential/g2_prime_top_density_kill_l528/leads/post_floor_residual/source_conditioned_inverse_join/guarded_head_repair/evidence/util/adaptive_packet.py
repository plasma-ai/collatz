"""First fully guarded gain on selected coherent ternary packet lifts.

Finite source induction certifies the pre-gain prefixes without a head
length bound. The inferred parameter cylinders are separately checked.
"""
from fractions import Fraction as F
import json
import subprocess
from util.repair_checks import coeff, need, orbit



def first_gain(n, executable):
    xs=[n]; os=[0]; word=''
    while True:
        b=xs[-1]%2
        word+=str(b);os.append(os[-1]+b)
        xs.append((3*xs[-1]+1)//2 if b else xs[-1]//2)
        if 3**os[-1]<2**(len(xs)-1): break
        need(len(xs)<120,'selected test exceeded explicit original-horizon cap')
    heights=[F(x*2**t,3**os[t]) for t,x in enumerate(xs)]
    upper=max(h.__ceil__()-1 for h in heights)
    run=subprocess.run([str(executable),str(upper),*map(str,sorted(set(xs)))],
                       capture_output=True,text=True,check=True)
    data=json.loads(run.stdout)
    need(data['upper']==upper and data['checked_sources']==upper-1,'complete finite source run')
    for r in data['hits']:
        states,counts,v=orbit(r['n'],r['t'])
        need(states[-1]==r['target'] and counts[-1]==r['o'], 'forward witness')
        need(all(z>=r['n'] for z in states),'literal pre-descent word')
        r['word']=v
    rows=[]
    first=None
    for t,x in enumerate(xs):
        A=F(3**os[t],2**t)
        hits=[r for r in data['hits'] if r['target']==x]
        best=max(hits,key=lambda r:F(3**r['o'],2**r['t']),default=None)
        # Source 1's future is 1,2; these targets all exceed two.
        need(x>2,'source-one base does not hit any target')
        winners=[r for r in hits if F(3**r['o'],2**r['t'])>A or
                 (F(3**r['o'],2**r['t'])==A and r['n']<n)]
        row=dict(t=t,endpoint=x,O=os[t],A=str(A),L=str(heights[t]),
                 hit_count=len(hits),best=best)
        if winners:
            hit=max(winners,key=lambda r:(F(3**r['o'],2**r['t']),-r['n']))
            m,p,c=coeff(hit['word'])
            need(2**m*x-c==3**p*hit['n'],'full conductor at original endpoint')
            row['gain']=dict(gamma=str(F(3**p,2**m)/A),**hit)
            if first is None: first=row
        rows.append(row)
    need(first is not None,'empty head at actual contraction is available')
    return dict(n=n,first_gain=first,original_word_to_contraction=word,
                first_contraction_time=len(word),rows=rows,
                census={k:v for k,v in data.items() if k!='hits'})
