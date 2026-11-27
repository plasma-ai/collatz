"""Complete bounded ellipsoid searches in the full adaptive exit kernel.

Every selected exit remains in the saturated kernel. Full original l1 price,
genuine odd multiplier, next evaluation, and both content-reduced coordinates
are recomputed. An enumeration cap is an explicit incomplete result.
"""
from fractions import Fraction
from itertools import combinations
from math import isqrt, gcd
from pathlib import Path
from evidence_paths import output_path
import json
from sympy import Matrix
import linear_exits as al
lt, ker, ar, lat = al.lt, al.ker, al.ar, al.lat


def saturated(C, n):
    C = lat.independent(C) if C else []
    if not C:
        return [tuple(int(i == j) for j in range(n)) for i in range(n)]
    if len(C) >= n:
        return []
    return ker.kernel_Z(C)[0]


def reduce_basis(K, rho):
    if not K:
        return []
    B = Matrix([[c * r for c, r in zip(w, rho)] for w in K]).lll(delta=Fraction(3, 4))
    return [tuple(int(x) // r for x, r in zip(row, rho)) for row in B.tolist()]


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def gram_ldl(K, rho):
    n = len(K)
    G = [[Fraction(sum(r*r*u*v for r,u,v in zip(rho,K[i],K[j])))
          for j in range(n)] for i in range(n)]
    L = [[Fraction(int(i == j)) for j in range(n)] for i in range(n)]
    D = [Fraction(0)] * n
    for j in range(n):
        D[j] = G[j][j] - sum(L[j][k] ** 2 * D[k] for k in range(j))
        al.need(D[j] > 0, 'independent weighted basis')
        for i in range(j+1,n):
            L[i][j] = (G[i][j] - sum(L[i][k]*L[j][k]*D[k] for k in range(j))) / D[j]
    return L, D


def initial(K, aa, ee, require_nonzero):
    av = [dot(w, aa) for w in K]
    ev = [dot(w, ee) for w in K] if ee is not None else [0] * len(K)
    cand = []
    for i, A in enumerate(av):
        if A % 2:
            cand.append(K[i])
            if require_nonzero:
                for j, e in enumerate(ev):
                    if e:
                        cand.extend(tuple(u+s*v for u,v in zip(K[i],K[j])) for s in (-2,2))
    return [w for w in cand if dot(w,aa)%2 and
            (not require_nonzero or dot(w,ee) != 0)]


def search(K, rho, aa, ee=None, RR=None, z=None, budget=None, cap=120000):
    K = reduce_basis(K, rho)
    cand = initial(K, aa, ee, ee is not None)
    if not cand:
        return dict(verdict='empty_odd_class')
    def record(w):
        pp = lt.weight_price(w,rho)
        F = ker.mix(w,RR) if RR is not None else None
        Q = ar.Qfrac(F,z) if F is not None else Fraction(0)
        return (pp,-Q,w,F)
    best = min(map(record,cand))
    quality = budget is not None
    if quality:
        feasible = [record(w) for w in cand if lt.weight_price(w,rho)<=budget]
        best = min(feasible, key=lambda r:(r[1],r[0])) if feasible else None
    L,D = gram_ldl(K,rho)
    r = len(K)
    x = [0]*r
    av = [dot(w,aa) for w in K]
    ev = [dot(w,ee) for w in K] if ee is not None else [0]*r
    nodes = 0
    leaves = 0
    class Capped(Exception):
        pass
    def recurse(i,used):
        nonlocal nodes,leaves,best
        nodes += 1
        if nodes > cap:
            raise Capped
        bound = budget if quality else best[0]
        left = Fraction(bound*bound)-used
        if left<0:
            return
        if i<0:
            leaves += 1
            if dot(x,av)%2 == 0 or (ee is not None and dot(x,ev)==0):
                return
            w = tuple(sum(xj*vj[k] for xj,vj in zip(x,K)) for k in range(len(rho)))
            if lt.weight_price(w,rho)>bound:
                return
            rec = record(w)
            better = (best is None or (rec[1],rec[0]) < (best[1],best[0])) if quality else rec<best
            if better:
                best = rec
            return
        center = -sum(L[j][i]*x[j] for j in range(i+1,r))
        rad2 = left/D[i]
        den = center.denominator
        num = center.numerator
        radius = isqrt(rad2.numerator*den*den//rad2.denominator)
        lo = -((-(num-radius))//den)
        hi = (num+radius)//den
        # Small deviations first improve the incumbent used for pruning.
        pivot = num//den
        for h in range(max(pivot-lo,hi-pivot)+1):
            values = [pivot] if h==0 else [pivot-h,pivot+h]
            for v in values:
                if lo<=v<=hi:
                    x[i]=v
                    recurse(i-1,used+D[i]*(Fraction(v)-center)**2)
        x[i]=0
    verdict='complete'
    try:
        recurse(r-1,Fraction(0))
    except Capped:
        verdict='capped'
    result=dict(verdict=verdict,rank=r,nodes=nodes,leaves=leaves,budget=budget)
    if best:
        result.update(price=best[0],Q=-best[1],weights=best[2],row=best[3])
        if best[3]:
            result['content']=gcd(*best[3])
            result['precision']=ar.v2(ker.val(best[3],z)//gcd(*best[3]))
    return result


def case(z,H,E,R,N,square=False):
    bank=E[:N]
    if len(bank)<N:
        return dict(z=z,R=R,N=N,verdict='insufficient_exits')
    if square:
        ns=[e['a']*z+e['b'] for e in bank]
        C=[[n*n for n in ns],[e['a']*n for e,n in zip(bank,ns)]]
        rr=lambda j: ker.rows(z,bank,H,j)
        C += [[ker.val(F,z) for F in rr(j)] for j in range(1,R+1)]
        rho=[sum(map(abs,ker.coeff(e,z))) for e in bank]
        aa=[e['a']**2 for e in bank]
    else:
        C=al.constraints(z,bank,H,R)
        rr=lambda j: al.rows(bank,H,j)
        rho=[sum(map(abs,al.coeff(e))) for e in bank]
        aa=[e['a'] for e in bank]
    K=saturated(C,N)
    J=R+1
    while J<R+20:
        RR=rr(J)
        ee=[ker.val(F,z) for F in RR]
        if any(dot(w,ee) for w in K):
            break
        J+=1
    else:
        return dict(z=z,R=R,N=N,verdict='no_failure_in_finite_horizon')
    nonzero=search(K,rho,aa,ee,RR,z)
    zeroK=saturated(C+[ee],N)
    zero=search(zeroK,rho,aa) if zeroK else dict(verdict='empty_kernel')
    q=search(K,rho,aa,ee,RR,z,budget=2*nonzero['price']) if 'price' in nonzero else None
    for rec in (nonzero,q):
        if not rec or 'weights' not in rec:
            continue
        w=rec['weights']
        al.need(dot(w,aa)%2==1,'actual full-kernel odd multiplier')
        for j in range(J):
            al.need(ker.val(ker.mix(w,rr(j)),z)==0,'actual first nonzero shift')
        al.need(ker.val(ker.mix(w,RR),z)!=0,'nonzero evaluation at selected shift')
        al.need(all(dot(w,row)==0 for row in C),'every original constraint')
    return dict(z=z,R=R,N=N,J=J,square=square,times=[e['T'] for e in bank],
                nonzero=nonzero,zero=zero,quality=q)


def main():
    out=[]
    for z in (28,704,63728128):
        H=ker.generalized_history(z,1500,3,1,False)
        seen=set(); end=len(H)
        for t,(y,*_) in enumerate(H):
            if y in seen:
                end=t; break
            seen.add(y)
        E=[e for e in ker.generalized_exits(z,H) if e['T']+40<end]
        for R in (1,2,4):
            for excess in (4,6):
                out.append(case(z,H,E,R,R+excess))
            out.append(case(z,H,E,R,R+6,True))
    dest=output_path(Path(__file__).stem + '.json')
    dest.write_text(json.dumps(out,indent=2,default=str)+'\n')
    for rec in out:
        print(json.dumps({k:rec.get(k) for k in ('z','R','N','J','square','verdict')} |
                         {k:{a:v.get(a) for a in ('verdict','rank','nodes','price','Q')}
                          for k in ('nonzero','zero','quality') if (v:=rec.get(k))},default=str))


if __name__=='__main__':
    main()
