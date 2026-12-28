"""Small linear algebra certificate for four-row rank-two stretches."""
from itertools import combinations,combinations_with_replacement,product
from fractions import Fraction as Q
from math import gcd,lcm
from collections import Counter
q=Q(8,9)
def patterns():
    for w in combinations_with_replacement(range(8),4):
        r=[((x>>1&1)-(x>>2),(x&1)-(x>>1&1)) for x in w]
        if any(max(Counter(L).values())>2 for L in
            ([x for x,y in r],[y for x,y in r],[x+y for x,y in r])):continue
        yield ''.join(map(str,w)),[(q**x,q**y) for x,y in r]

def affine(pairs):
    # b0..3 E 1
    R=[]
    for i,j in combinations(range(4),2):
        for a in (0,1):
            if pairs[i][a]!=pairs[j][a]:continue
            z=[Q(0)]*6
            z[i]=z[j]=Q(1)
            if a:z[4]=-1/pairs[i][1]
            else:z[5]=-1
            R.append(z)
    piv=[]
    mult=1
    for j in range(5):
        t=len(piv)
        l=next((l for l in range(t,len(R)) if R[l][j]),None)
        if l is None:continue
        R[l],R[t]=R[t],R[l]
        mult*=abs(R[t][j].numerator)
        R[t]=[v/R[t][j] for v in R[t]]
        for i in range(len(R)):
            if i!=t:R[i]=[v-R[i][j]*u for u,v in zip(R[t],R[i])]
        piv.append(j)
    for row in R[len(piv):]:
        if row[-1]:return None,mult*abs(row[-1].numerator)
    free=[i for i in range(5) if i not in piv]+[5]
    forms=[]
    for i in range(6):
        if i in piv:forms.append([-R[piv.index(i)][j] for j in free])
        else:forms.append([Q(i==j) for j in free])
    assert all(x.denominator<2**50 for row in forms for x in row)
    return forms,mult
def matrix(pairs,deg,extra=False):
    forms,mult=affine(pairs)
    if forms is None:return None,mult,None
    n=len(forms[0])-1
    def lin(f):
        return {(() if j==n else (j,)):x for j,x in enumerate(f) if x}
    def mul(a,b):
        c=Counter()
        for i,x in a.items():
            for j,y in b.items():c[tuple(sorted(i+j))]+=x*y
        return c
    def sub(a,b,c=1):
        d=Counter(a)
        for j,y in b.items():d[j]-=c*y
        return d
    B=list(map(lin,forms[:4]))
    E=lin(forms[4])
    D=[];F=[]
    for b,(r,s) in zip(B,pairs):
        D.append({i:x/r for i,x in sub(mul(b,b),b).items()})
        F.append(sub(mul(b,E),mul(b,b),s))
    polys=[sub(v[0],w) for v in (D,F) for w in v[1:]]
    if extra:
        assert pairs==[(1,q),(q,1),(1/q,1),(1,1/q)]
        C=[{j:x*s for j,x in b.items()} for b,(_,s) in zip(B,pairs)]
        a=sub(C[0],C[3],-1)
        H=[mul(c,sub({j:x/r for j,x in c.items()},a)) for c,(r,s) in zip(C,pairs)]
        polys.extend(sub(H[0],v) for v in H[1:])
    mons=[x for d in range(deg+1) for x in combinations_with_replacement(range(n),d)]
    col={x:j for j,x in enumerate(mons)}
    def vec(g,u=()):
        z=[0]*len(mons)
        den=lcm(*(x.denominator for x in g.values()))
        assert den<2**50
        for i,x in g.items():
            if x:z[col[tuple(sorted(i+u))]]=int(den*x)
        return z
    M=[vec(g,u) for g in polys for u in mons if len(u)<=deg-2 and any(g.values())]
    targets=[{():1},D[0],F[0],E]+B+[sub(x,y) for x,y in combinations(B,2)]
    return M,mult,list(map(vec,targets))

def solve(M,targets):
    basis={}
    def reduce_vec(row):
        row=row[:]
        while any(row):
            c=next(i for i in range(len(row)-1,-1,-1) if row[i])
            if c not in basis:return c,row
            b=basis[c]
            row=[b[c]*x-row[c]*y for x,y in zip(row,b)]
            g=gcd(*row)
            if g:row=[x//g for x in row]
        return None,row
    for row in M:
        c,a=reduce_vec(row)
        if c is not None:basis[c]=a
    for t,T in enumerate(targets):
        if reduce_vec(T)[0] is None:return t
    return -1
def run():
    hist=Counter()
    residual=set()
    for w,r in patterns():
        M,x,T=matrix(r,4)
        assert 0<x<2**50
        if M is None:
            hist['linear inconsistency']+=1
            continue
        assert len(T[0])<=35 and max(abs(z) for row in M+T for z in row)<2**15
        j=solve(M,T)
        if j<0:residual.add(w)
        else:
            assert j in (0,1)
            hist[('constant','D')[j]]+=1
    print('four columns',dict(hist),sorted(residual))
    assert residual=={'1235','1346','2456'}
    extensions=[]
    for w in sorted(residual):
        for last in product((0,1),repeat=4):
            tail=''.join(sorted(str((2*int(x)+y)%8) for x,y in zip(w,last)))
            if tail in residual:extensions.append((w,tail,last))
    assert extensions==[('1346','1346',(1,0,1,0))]
    M,x,T=matrix(dict(patterns())['1346'],4,True)
    assert 0<x<2**50 and len(T[0])<=35 and max(abs(z) for row in M+T for z in row)<2**15
    assert solve(M,T)==0
    print('five columns',extensions,'constant in span')
    assert 35**35*2**(15*35)<2**750
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    run()
