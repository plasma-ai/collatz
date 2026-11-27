"""Complete small height boxes, canonical projection and narrow-word checks."""

from fractions import Fraction
from math import gcd
from .common import carry, canon, literal, rank, need, comps, primitive
from .controls import controls


def height_caps(xs):
    M = max(xs)
    return [int(M // x).bit_length() - 1 for x in xs]


def examine(e, m, b, r, xs=None):
    e = tuple(e)
    if xs is None:
        xs = literal(e, m, b)
    K = len(e)
    D = (1 << sum(e)) - m**K
    E = abs(D) // gcd(abs(D), abs(b))
    v = tuple(e[i] + r[i] - r[(i+1) % K] for i in range(K))
    if min(v) < 1:
        return None
    need(sum(v) == sum(e), 'same cell')
    ys = [Fraction(b * carry(v[i:] + v[:i], m), D) for i in range(K)]
    for i in range(K):
        need(m * ys[i] + b == (1 << v[i]) * ys[(i+1) % K], 'rational rows')
    total = sum((1 << sum(e[:i])) * m**(K-1-i) * pow(pow(2,r[i],E),-1,E)
                for i in range(K)) % E if E > 1 else 0
    integral = all(y.denominator == 1 for y in ys)
    need(integral == (total == 0), 'whole-modulus height identity')
    nonconstant = len(set(r)) > 1
    certified = nonconstant and all((1 << t) * x <= max(xs) for t, x in zip(r,xs))
    if certified:
        need(max(ys) < max(xs), 'strict multilevel rank bound')
    if integral:
        need(literal(v,m,b) == ys, 'all integer literal rows')
        if certified:
            need(rank(v,ys) < rank(e,xs), 'original primitive rank decrease')
    return dict(r=r, target=v, integral=integral, residue=total,
                max=str(max(ys)), rank_certificate=certified,
                denominator=ys[0].denominator)


def narrow_check(e, m, b, xs):
    K = len(e)
    if m != 3 or b <= 0 or sum(e) >= 2*K or max(xs) > 2*min(xs):
        return False
    need(b < max(xs) <= 2*min(xs), 'forcing bound from product')
    need(set(e) <= {1,2}, 'narrow letters')
    t = sum(x == 2 for x in e)
    ordered = sorted(xs)
    ranks = [ordered.index(x) for x in xs]
    need(len(ordered) == len(set(ordered)), 'primitive source states')
    need(all(ranks[(i+1)%K] == (ranks[i]+t)%K for i in range(K)), 'rank rotation')
    need(gcd(K,t) == 1, 'transitive rotation')
    D = (1 << sum(e)) - 3**K
    need(all(gcd(carry(e[i:]+e[:i],3),D) == 1 for i in range(K)), 'balanced carry coprimality')
    need(b % D == 0, 'entire determinant absorbed by forcing')
    return True


def control_tests():
    out=[]
    for c in controls():
        e=tuple(c['source']); xs=c['source_values']; m=c['m']; b=c['b']
        caps=height_caps(xs)
        row=dict(m=m,b=b,source=e,source_values=xs,caps=caps,
                 canonical=examine(e,m,b,caps,xs))
        # Exact enumeration is deliberately bounded by the raw box count.
        box=1
        for h in caps: box*=h+1
        row['box_size']=box
        if box <= 2_000_000:
            counts=dict(valid=0,nonconstant=0,integral_descents=0)
            hits=[]
            r=[0]*len(e)
            def visit(i):
                if i==len(e):
                    if r[0] > e[-1]+r[-1]-1: return
                    counts['valid']+=1
                    if not any(r): return
                    counts['nonconstant']+=1
                    z=examine(e,m,b,list(r),xs)
                    need(z is not None and z['rank_certificate'],'local height constraints')
                    if z['integral']:
                        counts['integral_descents']+=1
                        if len(hits)<8: hits.append(z)
                    return
                top=caps[i] if i==0 else min(caps[i], e[i-1]+r[i-1]-1)
                for h in range(top+1):
                    r[i]=h; visit(i+1)
            visit(0)
            row.update(counts=counts,hits=hits)
        else:
            row['enumeration']='raw box exceeds cap; canonical vector tested only'
        out.append(row)
        print('control',m,b,'box',box,'counts',row.get('counts'),
              'canonical',row['canonical'],flush=True)
    return out


def census():
    counts=dict(sources=0,narrow=0,canonical_valid=0,canonical_rank=0,
                canonical_integral_rank=0,highE_rank=0,highE_integral_rank=0)
    narrow=[]
    for K in range(2,10):
        for A in range(K+1,2*K):
            D=(1<<A)-3**K
            if D<=0: continue
            for e in comps(A,K):
                if not primitive(e) or canon(e)!=e: continue
                b=D//gcd(D,carry(e,3)); xs=literal(e,3,b)
                counts['sources']+=1
                if narrow_check(e,3,b,xs):
                    counts['narrow']+=1
                    narrow.append(dict(e=e,b=b,min=min(xs),max=max(xs),D=D))
                z=examine(e,3,b,height_caps(xs),xs)
                if z is None: continue
                counts['canonical_valid']+=1
                if z['rank_certificate']:
                    counts['canonical_rank']+=1
                    counts['canonical_integral_rank']+=z['integral']
                    E=D//gcd(D,b)
                    if E>7:
                        counts['highE_rank']+=1
                        counts['highE_integral_rank']+=z['integral']
        print('census K',K,counts,flush=True)
    return dict(counts=counts,narrow=narrow)


def balanced_tests():
    n=0
    for K in range(2,121):
        for t in range(1,K):
            if gcd(K,t)>1: continue
            # Two adjacent intercepts, chosen so the one swap is at 0,1.
            r=K-t-1
            e=tuple(1+int((r+i*t)%K >= K-t) for i in range(K))
            f=tuple(1+int((r+1+i*t)%K >= K-t) for i in range(K))
            need(e[:2]==(1,2) and f[:2]==(2,1) and e[2:]==f[2:], 'adjacent intercept swap')
            D=(1<<(K+t))-3**K
            need(carry(f,3)-carry(e,3)==2*3**(K-2),'smooth carry difference')
            need(canon(e)==canon(f),'same rotation class')
            need(gcd(carry(e,3),abs(D))==1,'balanced full gcd')
            n+=1
    # Sign and multiplier controls for the integer-consequence endgame.
    need(literal((1,2),3,-1)==[5,7],'negative forcing control')
    need(literal((1,1,5),5,1)==[13,33,83],'multiplier control through 13')
    need(literal((1,3,3),5,1)==[17,43,27],'multiplier control through 17')
    return dict(coprime_cells=n,max_K=120,twin=[5,7],
                multiplier5=[[13,33,83],[17,43,27]])
