"""Exact adjacent-window transport and source-paid periodic alternatives."""
from fractions import Fraction as F
from itertools import product
from math import gcd, prod

from flint import fmpz_mat, fmpz_poly
from slab_checks import (kernel, R, delta, convolution, words, original,
                       replay, need)
from hankel_paid import native


def value(c,p,q):
    return sum(F(a)*F(p,q)**j for j,a in enumerate(c) if a)


def fast_original(e,p,q,r):
    """Same exact residue sum, with one modular inverse and running weights."""
    modulus=q**len(e)
    invp=pow(p,-1,modulus)
    step=q*invp%modulus
    weight=invp
    v=0
    for bit in e:
        v=(v-(r+bit)*weight)%modulus
        weight=weight*step%modulus
    return v or modulus


def image_index(K,Z,h,p,q):
    J=len(K[0])
    E=[p**j*q**(J-1-j) for j in range(J)]
    rows=[]
    for c in K:
        S=sum(a*z for a,z in zip(c,Z))
        need(S%q**h==0,'integral quotient coordinate')
        rows.append([sum(a*b for a,b in zip(c,E)),S//q**h])
    I=fmpz_mat(rows)
    if I.rank()!=2:
        return None
    H=I.hnf()
    return abs(int(fmpz_mat([[H[i,j] for j in range(2)] for i in range(2)]).det()))


def extended_gcd(a,b):
    oldr,r=abs(a),abs(b)
    olds,s,oldt,t=1,0,0,1
    while r:
        k=oldr//r
        oldr,r=r,oldr-k*r
        olds,s=s,olds-k*s
        oldt,t=t,oldt-k*t
    return oldr,olds*(1 if a>=0 else -1),oldt*(1 if b>=0 else -1)


def bezout(values):
    g=0
    coeff=[]
    for v in values:
        ng,a,b=extended_gcd(g,v)
        coeff=[a*x for x in coeff]+[b]
        g=ng
    need(sum(a*b for a,b in zip(coeff,values))==g,'exact Bezout residue')
    return g,coeff


def transitions():
    p,q=9,8
    tapes=words(90)
    result=[]
    transports=[]
    for name in ('thue_morse','sqrt_two_fractional_bits','lcg_high_bit'):
        e=tapes[name]
        source=original(e,p,q,0)
        Z=replay(source,e,p,q,0)
        J=28
        for h in range(1,12):
            L=kernel([[e[i+j] for j in range(J)] for i in range(h)])
            P=kernel([[e[i+j] for j in range(J-1)] for i in range(h+1)])
            vals=[R(c,e,h+1) for c in P]
            gp,bc=bezout(vals)
            if not gp:
                continue
            g0=gcd(*(R(c,e,h) for c in L))
            need(g0>0 and (q*gp)%g0==0,'vertical image subgroup index')
            nxt=kernel([[e[i+j] for j in range(J)] for i in range(h+1)])
            i0=image_index(L,Z,h,p,q)
            i1=image_index(nxt,Z,h+1,p,q)
            need(i0 is not None and i1 is not None,'rank-two transition domain')
            need(i1*g0==i0*gp,'quotient index recurrence')
            b=[sum(bc[k]*P[k][j] for k in range(len(P))) for j in range(J-1)]
            t=convolution([-p,q],b)
            need(R(t,e,h)==q*gp,'actual correcting vector')
            need(sum(a*z for a,z in zip(t,Z))==0 and value(t,p,q)==0,'correction costs no hidden coordinate')
            c=L[0]
            residue=R(c,e,h)
            C=(q*gp)//gcd(q*gp,residue)
            k=C*residue//(q*gp)
            out=[C*x-k*y for x,y in zip(c,t)]
            need(all(R(out,e,i)==0 for i in range(h+1)),'complete extended prefix')
            need(value(out,p,q)==C*value(c,p,q),'unchanged quotient slope')
            need(sum(a*z for a,z in zip(out,Z))==C*sum(a*z for a,z in zip(c,Z)),'original state scaling')
            need(delta(out)<=C*delta(c)+abs(k)*delta(t),'complete correcting-vector price')
            result.append(dict(tape=name,h=h,J=J,g0=g0,gp=gp,
                               index0=i0,index1=i1,clearing=C,residue=residue,
                               correction_delta=delta(t),old_delta=delta(c),new_delta=delta(out)))
        for kind in ('positive_seed','zero_rho_seed'):
            c=[0]*J
            if kind=='positive_seed':
                c[0]=1
            else:
                first=e.index(1)
                c[first],c[first+1]=-p,q
            scale=1
            steps=[]
            for h in range(0,10):
                P=kernel([[e[i+j] for j in range(J-1)] for i in range(h+1)])
                gp,bc=bezout([R(b,e,h+1) for b in P])
                if gp==0:
                    break
                b=[sum(bc[k]*P[k][j] for k in range(len(P))) for j in range(J-1)]
                t=convolution([-p,q],b)
                residue=R(c,e,h)
                C=(q*gp)//gcd(q*gp,residue)
                a=C*residue//(q*gp)
                c=[C*x-a*y for x,y in zip(c,t)]
                scale*=C
                need(all(R(c,e,i)==0 for i in range(h+1)),'transport retains all rows')
                S=sum(a*z for a,z in zip(c,Z))
                need(S and S%q**(h+1)==0,'nonzero transported state sum')
                if kind=='positive_seed':
                    need(S==scale*source and value(c,p,q)==scale,'seed quotient invariant')
                    need(F(source+1)*abs(value(c,p,q))>=abs(S),'positive-seed real term already pays lower value')
                else:
                    need(S==scale and value(c,p,q)==0,'zero-rho seed invariant')
                    need(delta(c)*q**(h+1)>=abs(S)*p**(h+1),'zero-rho tail term already pays lower value')
                steps.append(dict(h=h+1,clearing=C,scale=scale,delta=delta(c),state_quotient=S//q**(h+1)))
            transports.append(dict(tape=name,kind=kind,steps=steps))
    return dict(transitions=result,scalar_transports=transports)


def product_word(periods,ell,length):
    t=len(periods)
    chi=[0]+[1 if pow(i,(ell-1)//2,ell)==1 else -1 for i in range(1,ell)]
    a=next(i for i in range(1,ell) if chi[i]==-1)
    aa=[(1+chi[i]+int(i==0)+2*int(i==a))//2 for i in range(ell)]
    e=[aa[n%ell]*int((n//t)%periods[n%t]==0) for n in range(length)]
    g=fmpz_poly([1,-1])
    for P in periods:
        g*=fmpz_poly([1]*P)
    step=t*ell
    Q=[0]*(g.degree()*step+1)
    for i,a in enumerate(g):
        Q[i*step]=int(a)
    return e,list(reversed(Q))


def periodic_certificates():
    out=[]
    for periods,ell in (([3],13),([7,11,13],17)):
        D=len(periods)*(1+sum(P-1 for P in periods))*ell
        h=D-1
        N=h+D
        e,c=product_word(periods,ell,N)
        need(len(c)==D+1 and c[-1]==1,'monic periodic recurrence')
        need(all(R(c,e,i)==0 for i in range(h)),'full periodic window')
        for p,q,r in ((9,8,0),(2187,2048,0),(243,128,106),(25,8,12)):
            v=fast_original(e,p,q,r)
            Z=[(p-q)*x+r for x in replay(v,e,p,q,r)]
            native(v,e,p,q,r)
            S=sum(c[j]*Z[j] for j in range(D+1))
            phi=value(c,p,q)
            need(S>0 and S%q**h==0 and phi>0,'positive periodic certificate')
            need(0<S-F(Z[0])*phi<phi,'positive real periodic envelope')
            need(phi<=F(p+q,q)**D,'root-unit evaluation bound')
            need(q**N <= (Z[0]+1)*(p+q)**D,'source-paid periodic degree floor')
            need(sum(abs(a) for a in c)<=2**D,'unit-root coefficient bound')
            assumed_original_excluded=2*(p+q)**D < q**N
            out.append(dict(periods=periods,ell=ell,D=D,h=h,N=N,params=[p,q,r],
                            source_bits=v.bit_length(),delta=delta(c),
                            capped_original_2_excluded=assumed_original_excluded,
                            state_sum_bits=S.bit_length()))
    # Preserve the actual changed cyclic target; use a different earlier certificate.
    departures=[]
    for D0 in (64,128,256,512):
        st=987654321
        a=[]
        for _ in range(D0):
            st=(1664525*st+1013904223)%(2**32)
            a.append((st>>31)&1)
        e=[0]+a*3
        e[3*D0]=1-e[3*D0]
        c=[0]*(D0+2)
        c[1],c[D0+1]=-1,1
        h=2*D0-1
        need(all(R(c,e,i)==0 for i in range(h)),'earlier complete repeated prefix')
        need(R(c,e,h)!=0,'actual departure retained')
        v=fast_original(e,9,8,0)
        Z=replay(v,e,9,8,0)
        native(v,e,9,8,0)
        S=sum(a*b for a,b in zip(c,Z))
        need(S>0 and S%8**h==0,'positive difference, paid at the same original')
        need(S<(v+1)*F(9,8)**(D0+1),'complete earlier source price')
        need(F(2)*F(9,8)**(D0+1)<8**h,'capped original would be excluded')
        departures.append(dict(period=D0,rows=h,degree=D0+1,source_bits=v.bit_length(),
                               delta=1,state_sum_bits=S.bit_length()))
    return dict(products=out,cyclic_departures=departures)


def onto(A):
    H=A.transpose().hnf()
    if H.rank()!=A.nrows():
        return False
    B=fmpz_mat([[H[i,j] for j in range(A.nrows())] for i in range(A.nrows())])
    return abs(int(B.det()))==1


def modular_rank_tests():
    p,q=9,8
    rows=[]
    checked=0
    for N in range(7,14):
        modulus=q**N
        weights=[-q**j*pow(p,-j-1,modulus)%modulus for j in range(N)]
        for bits in product((0,1),repeat=N):
            v=sum(b*w for b,w in zip(bits,weights))%modulus or modulus
            for h in (1,2,3):
                K=N-h+1
                if q**K <= (v+1)*p**(2**(h-1)):
                    continue
                replay(v,bits,p,q,0)
                A=fmpz_mat([[bits[i+j] for j in range(K)] for i in range(h)])
                need(onto(A),'source-paid binary modular rank theorem')
                checked+=1
                if h>=2:
                    rows.append(dict(N=N,h=h,K=K,source=v,word=''.join(map(str,bits))))
    # Loss of injectivity modulo 2 refutes a full-alphabet extension.
    w=1
    digits=[]
    states=[2]
    for _ in range(30):
        a=(-9*w)%8
        digits.append(2*a)
        w=(9*w+a)//8
        states.append(2*w)
    need(all(8*states[i+1]==9*states[i]+digits[i] for i in range(30)),'full alphabet fixed-source control')
    need(all(a%2==0 for a in digits),'full alphabet rank zero modulo 2')
    need(8**30>(2+14)*9,'same geometric precision, nonbinary control')
    return dict(checked=checked,nontrivial_rows=rows,
                full_alphabet=dict(source=2,alphabet_max=14,digits=digits,states=states))
