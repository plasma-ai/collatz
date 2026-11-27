"""Exact anchor normalization and bipartite sorted minima."""
from fractions import Fraction
from transfer import stripped, require
SWAPS=[(155,147),(149,145),(185,135),(154,183),(184,173)]

def anchors(rs,d):
    out={}
    for i,r in enumerate(rs):
        for eta in (-1,1):
            n=r+eta*d
            c=stripped(n)
            if c:
                out.setdefault(c,(i,eta,n//c))
    return sorted((c,*data) for c,data in out.items())

def closest(left,right,q,p):
    i=j=0;best=where=None
    while i<len(left) and j<len(right):
        n=q*left[i][0]-p*right[j][0]
        if n and (best is None or abs(n)<best):
            best,where=abs(n),(i,j)
        if n<=0:i+=1
        else:j+=1
    return best,where

def search(rs,d):
    anchors=[]
    for i,r in enumerate(rs):
        for eta in (-1,1):
            core=stripped(r+eta*d)
            if not core:
                continue
            smooth=(r+eta*d)//core
            anchors.append((core,i,eta,smooth))
            if core<d:return {'anchor':[i,eta],'norm':str(Fraction(core,d))}
    # Normalizing each anchor by its full smooth part preserves the norm.
    weights=[(0,0)]+[(a,0) for a in range(-16,17) if a]+[(0,b) for b in range(-16,17) if b]
    for a,b in weights:
        p=2**max(a,0)*3**max(b,0);q=2**max(-a,0)*3**max(-b,0)
        for core,i,eta,smooth in anchors:
            for j,r in enumerate(rs):
                for eps in (-1,1):
                    n=q*core-eps*p*r
                    if n and stripped(n)<d:
                        weight=Fraction(smooth*p,q)
                        raw=Fraction(rs[i]+eta*d)-eps*weight*rs[j]
                        require(raw and stripped(raw.numerator)==stripped(n),
                                'smooth normalization preserves exact norm numerator')
                        return {'i':i,'j':j,'eta':eta,'epsilon':eps,
                                'weight':str(weight),'normalized_exponents':[a,b],
                                'norm':str(Fraction(stripped(n),d))}
    return None
