"""Exact first tests of single-vector lifting and residual composition.

Exploratory searches are labelled as partial; all claimed identities are exact.
Run from the repository root under the memory wrapper.
"""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm, log

from flint import fmpz_mat, fmpz_poly

from hankel_paid import hankel, need, original, replay, words
from window_prices import actual_target_trials

p, q = 9, 8
rho, beta = F(p, q), F(q, p)


def kernel(rows):
    """Complete integral kernel, certified using a unimodular HNF transform."""
    A = fmpz_mat(rows)
    H, U = A.transpose().hnf(transform=True)
    rank = H.rank()
    K = [[int(U[i, j]) for j in range(U.ncols())]
         for i in range(rank, U.nrows())]
    need(len(K) == A.ncols() - rank, 'complete kernel dimension')
    if not K:
        return []
    K = fmpz_mat(K).lll()
    need(A * K.transpose() == fmpz_mat(A.nrows(), K.nrows()), 'kernel equation')
    need(K.rank() == K.nrows(), 'kernel independence')
    return [[int(K[i, j]) for j in range(K.ncols())] for i in range(K.nrows())]


def R(c, tape, i):
    return sum(x*tape[i+j] for j, x in enumerate(c))


def delta(c):
    return max(sum(x for x in c if x > 0), -sum(x for x in c if x < 0))


def val(c):
    return sum(x*rho**j for j, x in enumerate(c))


def candidates(K):
    yield from K
    for a, b in combinations(K, 2):
        yield [x+y for x, y in zip(a, b)]
        yield [x-y for x, y in zip(a, b)]


def convolution(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def trial_lifts():
    out = []
    tapes = words(320)
    for row in actual_target_trials():
        e = tapes[row['tape']]
        h, k, t = row['h'], row['k'], row['k']+row['tau']
        c = [0]*(t+1)
        c[1:k+1] = row['b']
        c[t] += row['C']
        need(all(R(c,e,i)==0 for i in range(h)), 'lift annihilation')
        rm = R(c,e,h)
        K = kernel([[e[i+j+1] for j in range(k)] for i in range(h)])
        rg = gcd(q, *(sum(x*e[h+j+1] for j,x in enumerate(l)) for l in K))
        reachable = [(rm+j*rg)%q for j in range(q//rg)]
        W = F(row['W_num'],row['W_den'])
        xi = row['source'] + F(1,p)*sum(a*beta**j for j,a in enumerate(e))
        slab = xi*abs(val(c))+delta(c)*beta**h
        need(abs(F(row['S'])-xi*val(c)) <= delta(c)*beta**h, 'finite-extension slab')
        if rm%q:
            need(row['S']!=0 and slab>=q**h, 'SV consequence')
        out.append(dict(tape=row['tape'],h=h,k=k,tau=row['tau'],C=row['C'],
                        b=row['b'],delta=delta(c),R_h=rm,residue=rm%q,
                        next_residue_gcd=rg,residues_reachable=reachable,
                        dominance=W<row['C'],S_nonzero=row['S']!=0,
                        S_sign=(row['S']>0)-(row['S']<0),
                        slab_ratio_log=log(slab/q**h),
                        raw_slab_pass=slab<q**h,
                        rho_value_zero=val(c)==0))
    return out


def rational_window():
    ell=13
    chi=[0]+[1 if pow(i,(ell-1)//2,ell)==1 else -1 for i in range(1,ell)]
    a=next(i for i in range(1,ell) if chi[i]==-1)
    aa=[(1+chi[i]+int(i==0)+2*int(i==a))//2 for i in range(ell)]
    # The retained smallest product: f_n=1_(3|n), Q=1-z^39.
    D=39
    h=D-1
    e=[aa[i%ell]*int(i%3==0) for i in range(12*D)]
    C=fmpz_mat([[aa[(i-j)%ell] for j in range(ell)] for i in range(ell)])
    inv=C.inv()
    Dc=lcm(*(int(inv[i,0].denominator) for i in range(ell)))
    out=[]
    for J in (2*h,3*h,4*h):
        K=kernel([[e[i+j] for j in range(J)] for i in range(h)])
        lp=kernel([[e[i+j] for j in range(J)] for i in range(h+1)])
        body=esc=non_annihilating=0
        residue_gcd=gcd(q,*(R(c,e,h) for c in K))
        min_escape=None
        for c in candidates(K):
            s=R(c,e,h)
            need(s%Dc==0, 'exact product residual divisibility')
            if s:
                norm=max(map(abs,c))
                min_escape=norm if min_escape is None else min(min_escape,norm)
            if F(2)*abs(val(c))+delta(c)*beta**h < q**h:
                body+=1
                esc+=bool(s%q)
                non_annihilating+=bool(s)
        for c in lp:
            need(all(R(c,e,i)==0 for i in range(3*D)), 'RW global annihilator')
            need(not (fmpz_poly(c)%fmpz_poly([-1]+[0]*(D-1)+[1])), 'RW divisibility')
        out.append(dict(h=h,J=J,Dc=Dc,kernel_dim=len(K),next_kernel_dim=len(lp),
                        body_tested=body,body_nonzero_residue=esc,
                        body_nonzero_R_h=non_annihilating,
                        residue_gcd=residue_gcd,min_escape_sup_found=min_escape))
    return out


def zero_origin_cascade():
    """First test with an actual binary original; no surrogate source reset."""
    h=5
    e=[0]*(h+1)+[1]+words(80)['lcg_high_bit']
    source=original(e,p,q,0)
    Z=replay(source,e,p,q,0)
    c=[-p,q]
    need(val(c)==0 and all(R(c,e,i)==0 for i in range(h)), 'coboundary base')
    need(sum(c[j]*Z[j] for j in range(len(c)))==0, 'zero original state sum')
    r=[R(c,e,h+i) for i in range(len(e)-h-len(c)+1)]
    s=[sum(c[j]*Z[h+i+j] for j in range(len(c))) for i in range(len(r)+1)]
    need(s[0]==0 and s==e[h:h+len(s)], 'bounded residual is binary original tape')
    need(any(r), 'residual is not an annihilator')
    need(all(q*s[i+1]==p*s[i]+r[i] for i in range(len(r))), 'residual recurrence')
    need(delta(c)*beta**h<q**h, 'first vector is strictly inside slab')
    records=[]
    for h2,J2 in ((2,4),(3,6),(4,8)):
        K=kernel([[r[i+j] for j in range(J2)] for i in range(h2)])
        for b in K:
            a=convolution(c,b)
            need(all(R(a,e,h+i)==0 for i in range(h2)), 'shifted product rows')
            lost=[i for i in range(h) if R(a,e,i)!=0]
            need(sum(a[j]*Z[h+j] for j in range(len(a)))==sum(b[j]*s[j] for j in range(len(b))), 'same original shifted sum')
            records.append(dict(h2=h2,J2=J2,b=b,product=a,
                                lost_original_rows=lost,
                                delta_product=delta(a),nonzero_value=val(a)!=0,
                                residual_original=sum(b[j]*s[j] for j in range(len(b)))))
    return dict(h=h,source=source,c=c,residual_digits=r[:20],residual_states=s[:21],products=records)


def generalized_zero_source_controls():
    # Once the residual alphabet contains 0..q, zero initial state permits growth.
    out=[]
    for p,q in ((9,8),(2187,2048),(243,128),(25,8)):
        d=p-q
        v=0
        states=[0]
        digits=[]
        for n in range(60):
            r=q if n==0 else (-p*v)%q
            need((p*v+r)%q==0,'generalized carry')
            v=(p*v+r)//q
            states.append(d*v)
            digits.append(r)
        need(all(q*states[i+1]==p*states[i]+d*digits[i] for i in range(60)), 'same recurrence')
        need(all(0<=r<=q for r in digits),'bounded residual alphabet')
        need(all(states[i+1]>states[i] for i in range(60)),'positive growing control')
        out.append(dict(p=p,q=q,states=states[:20],digits=digits[:20],last=states[-1]))
    return out
