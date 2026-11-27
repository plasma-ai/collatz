"""Carry-depth, complete-boundary, and quotient first tests for the SV repair."""
import json
from fractions import Fraction as F
from pathlib import Path
from math import gcd, lcm

from flint import fmpz_mat
from slab_checks import (kernel, R, delta, val, candidates, convolution,
                       rho, beta, p, q, words, original, replay, need)


def v2(n):
    n=abs(n)
    need(n!=0,'valuation of zero')
    return (n & -n).bit_length()-1


def deep_carry(lifts):
    tapes=words(320)
    out=[]
    for row in lifts:
        e=tapes[row['tape']]
        h,k,t=row['h'],row['k'],row['k']+row['tau']
        c=[0]*(t+1)
        c[1:k+1]=row['b']
        c[t]+=row['C']
        source=original(e,p,q,0)
        Z=replay(source,e,p,q,0)
        S=sum(cj*Z[j] for j,cj in enumerate(c))
        z=0
        for a in range(len(e)-h-len(c)+1):
            numer=p*z+R(c,e,h+a)
            if numer%q:
                exact=3*(h+a)+v2(numer)
                need(v2(S)==exact,'exact deeper residue valuation')
                break
            z=numer//q
        else:
            raise RuntimeError('nonzero retained sum not certified in paid endpoint')
        xi=source+F(1,p)*sum(b*beta**j for j,b in enumerate(e))
        bound=xi*abs(val(c))+delta(c)*beta**h
        need(bound>=2**exact,'deep lower price')
        out.append(dict(tape=row['tape'],h=h,k=k,tau=row['tau'],carry_delay=a,
                        final_bit=v2(numer),valuation=exact,
                        required_last_digit=h+a+t,covered=h+a+t<len(e),
                        rescues_next_row=row['residue']==0,
                        contradiction=bound<2**exact))
    return out


def more_actual_body():
    path=Path(__file__).resolve().parents[1]/'assets'/'body_sources.json'
    data=json.loads(path.read_text())
    out=[]
    for r in data:
        h,J,v=r['h'],2*r['h'],r['Z0']
        e=[]
        z=v
        for _ in range(3*h):
            b=(-p*z)%q
            need(b in (0,1),'retained source admission')
            e.append(b)
            z=(p*z+b)//q
        Z=replay(v,e,p,q,0)
        A=[[e[i+j] for j in range(J)] for i in range(h)]
        # Exact rational-evaluation-zero directions omitted by a small unweighted search.
        phi=[p**j*q**(J-1-j) for j in range(J)]
        K0=kernel(A+[phi])
        actual_body=[]
        for c in candidates(K0):
            need(val(c)==0,'coboundary quotient')
            if delta(c)*beta**h < q**h:
                need(sum(c[j]*Z[j] for j in range(J))==0,'body is in original hyperplane')
                actual_body.append(c)
        KZ=kernel(A+[Z[:J]])
        escape=[]
        for c in candidates(KZ):
            if val(c)!=0 and delta(c)<F(p**h,2):
                xi=v+F(1,p)*sum(b*beta**j for j,b in enumerate(e))
                need(xi*abs(val(c))+delta(c)*beta**h<q**h,'nontrivial confined vector')
                escape.append(c)
        out.append(dict(h=h,source=v,normal=int(fmpz_mat([[e[i+j] for j in range(h+1)] for i in range(h+1)]).det())!=0,
                        actual_body_found=len(actual_body),first_body=actual_body[0] if actual_body else None,
                        nontrivial_confined_found=len(escape),first_nontrivial=escape[0] if escape else None))
    return out


def boundary_repair():
    h=5
    e=[0]*(h+1)+[1]+words(100)['lcg_high_bit']
    c=[-p,q]
    fullr=[R(c,e,i) for i in range(len(e)-len(c)+1)]
    out=[]
    for h2 in (2,3,4):
        N=h+h2
        for J2 in (2*h2,2*N):
            K=kernel([[fullr[i+j] for j in range(J2)] for i in range(N)])
            small=0
            for b in candidates(K):
                a=convolution(c,b)
                need(all(R(a,e,i)==0 for i in range(N)),'complete boundary and new rows')
                need(val(a)==0,'coboundary remains coboundary')
                if delta(a)<p**N:
                    need(R(b,e,0)==0,'small full-boundary product still zero original')
                    small+=1
            out.append(dict(h2=h2,J2=J2,rank=len(K),small_products=small,
                            total_width=J2+1,rows_paid=N))
    return out


def rational_valuation_controls():
    rows=[]
    for ell in (13,17,29,37,41,53,61,73,89,97):
        chi=[0]+[1 if pow(i,(ell-1)//2,ell)==1 else -1 for i in range(1,ell)]
        a=next(i for i in range(1,ell) if chi[i]==-1)
        aa=[(1+chi[i]+int(i==0)+2*int(i==a))//2 for i in range(ell)]
        C=fmpz_mat([[aa[(i-j)%ell] for j in range(ell)] for i in range(ell)])
        det=int(C.det())
        inv=C.inv()
        Dc=lcm(*(int(inv[i,0].denominator) for i in range(ell)))
        k=(ell+3)//2
        need(v2(Dc)==v2(det)==v2(k),'only constant mode carries the two part')
        rows.append(dict(ell=ell,k=k,coordinate_order=Dc,v2=v2(k),odd_part=Dc//2**v2(k)))
    return rows


def nontrivial_confined():
    """Partial construction search after quotienting out qx-p directions."""
    out=[]
    tapes=words(100)
    for name in ('thue_morse','sqrt_two_fractional_bits','lcg_high_bit'):
        for h in (4,6,8,10,12):
            J=2*h
            e=tapes[name][:3*h+3]
            source=original(e,p,q,0)
            Z=replay(source,e,p,q,0)
            A=[[e[i+j] for j in range(J)] for i in range(h)]
            K=kernel(A+[Z[:J]])
            # No assertion that LLL finds the minimum; retain exact bounds of found vectors.
            choices=[c for c in candidates(K) if val(c)!=0]
            best=min(choices,key=delta) if choices else None
            out.append(dict(tape=name,h=h,source=source,found=best is not None,
                            least_delta_found=delta(best) if best else None,
                            slab_sufficient=delta(best)<F(p**h,2) if best else False,
                            c=best))
    return out
