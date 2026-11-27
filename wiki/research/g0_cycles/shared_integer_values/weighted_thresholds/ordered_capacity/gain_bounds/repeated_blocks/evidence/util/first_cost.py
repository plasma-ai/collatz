"""Exact local first-cost envelope on the eight retained block types."""
from pathlib import Path
import json
from fractions import Fraction as F

def require(ok,text):
    if not ok:
        raise ValueError(text)

def check():
    base=Path(__file__).resolve().parents[1]/'assets/decorated_blocks.json'
    blocks = json.loads(base.read_text())['blocks']
    source = F(1543209887)
    worst = F(0)
    worst_at = None
    pairs = 0
    reports = []
    for label,w in enumerate(blocks):
        # The common first full run handles every possible block successor.
        require(w[-1]>=2 and w[:3]==[1,1,2], 'common full seam run')
        original_length=len(w)
        w=w+[1,1,2]
        ys = [source]
        for e in w:
            ys.append((3*ys[-1]+1)/2**e)
        local_worst = F(0)
        for i in range(original_length):
            if w[i]!=1 or (i and w[i-1]==1):
                continue
            j=i
            while j<len(w) and w[j]==1:
                j+=1
            if j+1>=len(w) or w[j+1]!=1:
                continue
            a,e = j-i,w[j]
            k=j+1
            while k<len(w) and w[k]==1:
                k+=1
            b=k-j-1
            r=(ys[i]+1)/2**(a+1)
            v=(ys[j+1]+1)/2**(b+1)
            require(3**(a+1)*r+2**(e-1)-1==2**(b+e)*v, 'shared literal row')
            u=2**(3*b)*(3**(b+1)*v+1)**3/(2**(6*a+6)*r**10)
            require(r>0 and v>0 and u>0,'positive shared cofactors')
            require(u<1,'U failure on the claimed lower envelope')
            pairs+=1
            local_worst=max(local_worst,u)
            if u>worst:
                worst,worst_at=u,[label,i,a,b,e]
        reports.append({'block':label,'max_U_approx':float(local_worst)})
    require(pairs==270,'complete full-pair coverage')
    require(worst<F(1,10**34),'exact uniform local cost bound')
    return dict(full_adjacent_pairs=pairs,maximum_U=str(worst),worst_at=worst_at,
                block_summaries=reports)
