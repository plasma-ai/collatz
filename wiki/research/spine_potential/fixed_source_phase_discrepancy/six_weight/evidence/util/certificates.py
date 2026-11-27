"""Verify proposed phase profiles and upper prices using exact arithmetic only."""

from bisect import bisect_right
from collections import Counter, defaultdict
from fractions import Fraction as Q
from math import comb
from .phase import word_phases, win
from .primitives import height, multiplicity_cap, prefix, word_hinge, word_child_hinge
from .capacity import prepare


def require(condition, label):
    if not condition:
        raise ValueError(label)


def formal_profile(record):
    n=record['n']; suffix=record['suffix']
    fixed=[(*w,1) for w in word_phases(n) if w[2]>=n-2]
    variable=record['phases']
    require(len({tuple(w[:3]) for w in variable})==len(variable), 'duplicate cells')
    require(all(o<n-2 for r,q,o,c in variable), 'changed a fixed top layer')
    profile=fixed+variable
    histogram=Counter(); keys=[]
    for r,q,o,c in profile:
        require(all(type(v) is int for v in (r,q,o,c)) and c>0, 'integer profile')
        require(q==3**o and 0<=o<=n and 1<=r<=q, 'phase range')
        require(not o or r%3, 'positive odd endpoint')
        bit=max(0,q.bit_length()-n)
        require(2**n*r>=max(1,bit)*q, 'full parent bit bound')
        histogram[o]+=c; keys.extend([2**n*r*3**(n-o)]*c)
        for k in range(1,suffix+1):
            require(o<=n-k+height(k,r), 'suffix maximum')
        if o<n-2:
            for k in range(1,suffix+1):
                require(c<=multiplicity_cap(n,k,o,r), 'suffix multiplicity')
    require(all(histogram[o]==comb(n,o) for o in range(n+1)), 'height histogram')
    require(all(key>=rank*3**n for rank,key in enumerate(sorted(keys),1)),
            'all source cuts')
    for h,j,A,_ in win(n):
        R=Q(A,2**n)
        value=sum((c*word_hinge(r,q,o,R) for r,q,o,c in profile),Q(0))
        require(2*value<R*6**h, 'parent six-weight window')
    h=record['child_h']; j=(3**h).bit_length()-n-1
    R=Q(j*3**h,2**(n+1))
    value=sum((c*word_child_hinge(r,q,o,R) for r,q,o,c in profile),Q(0))
    ratio=value/(R*6**h)
    require(ratio==Q(record['exact_child_ratio']) and ratio>Q(1,2),
            'formal successor violation')
    return ratio


def dual_model(n,suffix):
    fixed=[w for w in word_phases(n) if w[2]>=n-2]
    cells=[]
    for o in range(n-2):
        q=3**o; bit=max(0,q.bit_length()-n)
        for r in range(1,q+1):
            if o and r%3==0:continue
            if 2**n*r<max(1,bit)*q:continue
            if any(o>n-k+height(k,r) for k in range(1,suffix+1)):continue
            cells.append((2**n*r*3**(n-o),r,q,o))
    cells.sort(); keys=[c[0] for c in cells]
    fixedkeys=sorted(2**n*r*3**(n-o) for r,q,o in fixed)
    caps=[sum(comb(n,o) for o in range(n-2))]*len(cells)
    for key in sorted(set(keys+fixedkeys)):
        at=bisect_right(keys,key)-1
        bound=key//3**n-bisect_right(fixedkeys,key)
        if at<0:require(bound>=0,'fixed source cut')
        else:caps[at]=min(caps[at],bound)
    for i in range(len(caps)-2,-1,-1):caps[i]=min(caps[i],caps[i+1])
    require(min(caps)>=0,'nonnegative cumulative caps')
    return fixed,cells,caps


def differences(values):
    return [a-b for a,b in zip(values,values[1:])]+[values[-1]]


def finite_dual(record):
    n=record['n']; suffix=record['suffix']; h=record['child_h']
    fixed,cells,caps=dual_model(n,suffix); count=len(cells)
    scale=record['dual_scale']; require(type(scale) is int and scale>0,'price scale')
    raw=record['inequality_prices']; eqraw=record['equality_prices']
    require(all(type(v) is int and v>=0 for v in raw),'nonnegative inequality prices')
    require(all(type(v) is int for v in eqraw),'integer equality prices')
    require(len(raw)==2*count-1+len(list(win(n))) and len(eqraw)==n-2,'price counts')
    prices=[Q(v,scale) for v in raw]; equality=[Q(v,scale) for v in eqraw]
    linear=[Q(0)]*count; payment=Q(0); cursor=0
    for i in range(count-1):
        linear[i]+=prices[cursor]; linear[i+1]-=prices[cursor]; cursor+=1
    for i,(key,r,q,o) in enumerate(cells):
        price=prices[cursor]; cursor+=1
        linear[i]+=price
        if i:linear[i-1]-=price
        payment+=price*multiplicity_cap(n,suffix,o,r)
    for ph,j,A,_ in win(n):
        R=Q(A,2**n); den=R*6**ph
        base=sum((word_hinge(*w,R) for w in fixed),Q(0))
        coef=differences([word_hinge(r,q,o,R)/den for key,r,q,o in cells])
        price=prices[cursor]; cursor+=1
        for i,v in enumerate(coef):linear[i]+=price*v
        payment+=price*(Q(1,2)-base/den)
    for o,price in enumerate(equality):
        coef=differences([int(c[3]==o) for c in cells])
        for i,v in enumerate(coef):linear[i]+=price*v
        payment+=price*comb(n,o)
    j=(3**h).bit_length()-n-1; R=Q(j*3**h,2**(n+1)); den=R*6**h
    base=sum((word_child_hinge(*w,R) for w in fixed),Q(0))
    obj=differences([word_child_hinge(r,q,o,R)/den for key,r,q,o in cells])
    residual=sum((cap*max(Q(0),a-b) for cap,a,b in zip(caps,obj,linear)),Q(0))
    upper=base/den+payment+residual
    require(upper==Q(record['exact_dual_upper']) and upper<Q(1,2),'paid exact dual')
    return upper


def first_cost(r,o,A,D):
    endpoint=(3*r+1)//2 if r%2 else r//2
    return 6**(o+r%2)*max(0,A-D*endpoint)


def head_certificate(record):
    n=record['n']; h=record['h']; j=record['j']; M=record['M']
    require(j==(3**h).bit_length()-n-1 and M==j**3 and M<=2**n,'head domain')
    A=j*3**h; D=2**(n+1); den=A*6**h
    _,_,_,allcells,_,_=prepare(n)
    cells=[c for c in allcells if first_cost(c[1],c[3],A,D)>0]
    common=3**n; L=2**(n-1); source=defaultdict(list)
    base=0; actual=0; actualcells=Counter()
    lookup={(r,q,o):(key,cap) for key,r,q,o,cap in cells}
    for m in range(1,M+1):
        oldx,oldo=prefix(m,n-1); r,o=prefix(m,n)
        value=first_cost(r,o,A,D); actual+=value
        if o>=n-2:base+=value
        else:
            skey=L*oldx*3**(n-oldo)
            source[oldo].append(skey)
            if value:
                key,cap=lookup[r,3**o,o]; actualcells[r,3**o,o]+=1
                require(o in (oldo,oldo+1),'height-compatible source')
                delta=L*3**(n-oldo-1) if o==oldo+1 else 0
                require(skey+delta<=key,'source carry eligibility')
    for seq in source.values():seq.sort()
    for cell,c in actualcells.items():require(c<=lookup[cell][1],'head suffix capacity')
    rounded=[1<<(first_cost(r,o,A,D)-1).bit_length() for key,r,q,o,cap in cells]
    cuts=record['cuts']
    require([row[0] for row in cuts]==sorted(set(rounded)),'complete benefit layers')
    integral=0; last=0
    for level,claimed_rank,claimed_deficiency,thresholds in cuts:
        require(len(thresholds)==n+2 and all(type(t) is int for t in thresholds),'cut length')
        active=[cell for cell,cost in zip(cells,rounded) if cost>=level]
        total=sum(cell[4] for cell in active)
        left=sum(cap for key,r,q,o,cap in active if key<=thresholds[o])
        right=sum(bisect_right(source[o],max(thresholds[o],thresholds[o+1]-L*3**(n-o-1)))
                  for o in range(n))
        deficiency=left-right; rank_upper=total-deficiency
        require(0<=deficiency<=total and deficiency==claimed_deficiency
                and rank_upper==claimed_rank,'valid Hall upper certificate')
        integral+=(level-last)*rank_upper; last=level
    head=Q(base+integral,den)
    require(actual<=base+integral,'literal head domination')
    tail=Q(record['tail_upper']); root=tail*Q(16,5)
    require(j*root**5>=1,'rational fifth-root upper bound')
    require(head==Q(record['rounded_head_upper']),'head certificate value')
    total=head+tail
    require(total==Q(record['certified_total_upper']) and total<Q(1,2),'head plus tail')
    return total
