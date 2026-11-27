"""Prove an infinite bridge by two independent 4^n and 3^n coefficients.
A recovered fixed prefix/suffix and a growing 2-run is a symbolic certificate,
not an inference from passing large n.
"""
from .literal import N,D,F,decode,coset,require

def shifts(ratio):
    if ratio<=0: return None
    ratio=F(ratio); num,den=ratio.numerator,ratio.denominator; e2=e3=0
    while num%2==0:num//=2;e2+=1
    while den%2==0:den//=2;e2-=1
    while num%3==0:num//=3;e3+=1
    while den%3==0:den//=3;e3-=1
    return (e3,-e2) if num==den==1 else None

def certify(pref,fi,fo,start=1):
    li,mi=map(F,fi);lo,mo=map(F,fo); sh=shifts(lo/li)
    if sh is None:return None
    dk,da=sh; ks,aa=len(pref),sum(pref)
    cn=F(2)**da*lo*(N(pref)-2**aa)-F(3)**(ks+dk)*mi
    cp=F(2)**(aa+da)*(lo+mo)
    def im(n):return decode(cp*4**n+cn*3**n,ks+n+dk,aa+2*n+da)
    n0=30;t=im(n0)
    if t is None:return None
    runs=[];i=0
    while i<len(t):
        if t[i]!=2:i+=1;continue
        j=i
        while j<len(t) and t[j]==2:j+=1
        runs.append((j-i,i,j));i=j
    if not runs:return None
    L,i,j=max(runs);P,Q=t[:i],t[j:];h=n0-L
    # Require exact, symbolic cells and two coefficient equalities.
    if len(P)+len(Q)-h!=ks+dk or sum(P)+sum(Q)-2*h!=aa+da:return None
    cp2=F(2)**sum(P)/F(4)**h*(3**len(Q)+N(Q))
    cn2=F(3)**len(Q)/F(3)**h*(N(P)-2**sum(P))
    if (cp2,cn2)!=(cp,cn):return None
    threshold=max(1,h)
    small={}
    for n in range(start,threshold):
        z=im(n)
        if z is None:small={};start=n+1
        else:small[n]=z
    threshold=start if start<=threshold else threshold
    return dict(dk=dk,da=da,threshold=threshold,prefix=P,suffix=Q,shift=h,small=small,cp=str(cp),cn=str(cn),strict=max(P+Q,default=1)>2)
