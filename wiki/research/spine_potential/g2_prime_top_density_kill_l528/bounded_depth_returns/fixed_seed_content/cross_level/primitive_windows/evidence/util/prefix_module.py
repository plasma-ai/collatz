"""Complete initial prefix kernels: digit carries plus expanding relations.

The full raw coefficient lattice is retained. Lattice equality is checked
by an integral completion determinant, and content by both coordinates.
No infinite divergence or global H2 is inferred from these finite histories.
"""
from pathlib import Path
from evidence_paths import output_path
from itertools import combinations, product
from math import gcd
from functools import reduce
from fractions import Fraction
import json
from sympy import Matrix
import digit_roots as dg
import digit_content as dc
al,ad,ker,ar=dg.al,dg.ad,dg.ker,dg.ar


def full_basis(z,history,T,p=3,beta=1):
    y=history[T][0];h=y.bit_length();e=ar.v2(y)
    al.need(e>=1,'positive-depth anchor')
    times=[t for t in range(h) if history[T+t][0]%2]
    al.need(times and times[0]==e,'first contracting time')
    gaps=[b-a for a,b in zip(times,times[1:]+[h])]
    digits=[(y>>v)%2**g for v,g in zip(times,gaps)]
    Ds=[]
    for v in times:
        w=[0]*(h+1);w[v]=-1;w[v+1]=1;Ds.append(w)
    root=[int(t==0)-beta*sum(d*w[t] for d,w in zip(digits,Ds)) for t in range(h+1)]
    carries=[tuple(2**g*a-b for a,b in zip(Ds[i],Ds[i+1])) for i,g in enumerate(gaps[:-1])]
    expands=[]
    for t in range(h):
        if history[T+t][0]%2==0:
            w=[0]*(h+1);w[t]=-p;w[t+1]=1;expands.append(w)
    B=[tuple(root)]+carries+expands
    rows0=[tuple(r[1:3]) for r in history[T:T+h+1]]
    a0=history[T][1]
    al.need(ker.mix(root,rows0)==(a0,-z*a0),'genuine root in original coordinates')
    al.need(all(ker.mix(w,rows0)==(0,0) for w in B[1:]),'all other basis rows are formal zeros')
    al.need(len(B)==h,'expected full initial kernel rank')
    ev0=[ker.val(f,z) for f in rows0];g=reduce(gcd,ev0)
    al.need(g==2**(T+e),'exact gcd of the evaluated prefix dictionary')
    primitive=[v//g for v in ev0];gg,u=dc.bezout(primitive)
    al.need(gg==1 and abs(int(Matrix(B+[tuple(u)]).det()))==1,'full saturated initial kernel')
    return dict(y=y,e=e,h=h,times=times,gaps=gaps,root=root,carry_count=len(carries),
                expanding_count=len(expands),basis=B,root_price=sum(map(abs,root)))


def local_rows(history,T,h,j):
    a0,E0=history[T][1:3]
    rows=[]
    for _,a,E,*rest in history[T+j:T+j+h+1]:
        al.need(a%a0==0 and (E-(a//a0)*E0)%2**T==0,'integral local pullback')
        rows.append((a//a0,(E-(a//a0)*E0)//2**T))
    return rows


def content_check(z,history,T,w,j,p=3):
    h=len(w)-1;raw=[tuple(r[1:3]) for r in history[T+j:T+j+h+1]]
    F=ker.mix(w,raw);L=ker.mix(w,local_rows(history,T,h,j))
    if not F[0]%2:
        return None
    local_g=gcd(*L);A,B=(c//local_g for c in L);y=history[T][0];a0=history[T][1]
    h3=gcd(a0,A*y+B)
    al.need(gcd(*F)==local_g*h3,'exact complete pullback content, not just p-primary surplus')
    primitive=tuple(c//gcd(*F) for c in F)
    al.need(primitive==(a0*A//h3,(history[T][2]*A+2**T*B)//h3),'both primitive coordinates')
    return dict(local_content=local_g,pullback_content=h3,local_primitive=(A,B),
                primitive=primitive,Q=ar.Qfrac(F,z) if ker.val(F,z) else None)


def image_data(B,RR):
    images=[ker.mix(w,RR) for w in B]
    index=0
    for (a,b),(c,d) in combinations(images,2):
        index=gcd(index,a*d-b*c)
    first=reduce(gcd,(v for row in images for v in row),0)
    return dict(rank=int(Matrix(images).rank()),index=abs(index),first_invariant=abs(first),
                nonzero_generator_images=sum(F!=(0,0) for F in images))


def delayed_case(z,history,T,R,cap=4000):
    d=full_basis(z,history,T);h=d['h']
    rr=lambda j:[tuple(row[1:3]) for row in history[T+j:T+j+h+1]]
    C=[[ker.val(F,z) for F in rr(j)] for j in range(R+1)]
    K=ad.saturated(C,h+1);aa=[r[1] for r in history[T:T+h+1]]
    if not K or not any(ad.dot(w,aa)%2 for w in K):
        return dict(z=z,T=T,R=R,h=h,verdict='no_odd_genuine_vector',rank=len(K))
    J=R+1
    while J<R+h+10 and not any(ker.val(ker.mix(w,rr(J)),z) for w in K):
        J+=1
    al.need(J<R+h+10,'finite failure found')
    RR=rr(J);ee=[ker.val(F,z) for F in RR]
    mn=ad.search(K,[1]*(h+1),aa,ee,RR,z,cap=cap)
    zk=ad.saturated(C+[ee],h+1)
    zero=ad.search(zk,[1]*(h+1),aa,cap=cap) if zk else dict(verdict='empty_kernel')
    out=dict(z=z,T=T,R=R,J=J,h=h,rank=len(K),minimum=mn,zero=zero,
             local_image=image_data(K,local_rows(history,T,h,J)))
    if 'weights' in mn:
        out['quality']=ad.search(K,[1]*(h+1),aa,ee,RR,z,budget=2*mn['price'],cap=cap)
    for name in ('minimum','quality'):
        r=out.get(name,{})
        if 'weights' not in r:
            continue
        w=r['weights']
        al.need(ad.dot(w,aa)%2,'genuine odd initial source')
        al.need(all(ker.val(ker.mix(w,rr(j)),z)==0 for j in range(J)),'all earlier shifted zeros')
        al.need(ker.val(ker.mix(w,rr(J)),z)!=0,'actual first failure')
        r['pullback']=content_check(z,history,T,w,J)
    return out


def constant_tail_controls():
    out=[]
    # Each source follows E C^k to the 2,3 cycle and is globally pd at depth 1.
    for k in (5,11,23,47):
        y=2*((2**k+1)//3)
        al.need((2**k+1)%3==0,'positive integral long-C source')
        H=ker.generalized_history(y,k+80,3,1,False);d=full_basis(y,H,0);h=d['h']
        al.need(H[1][0]==2**k+1 and H[k+1][0]==2,'certified convergent family')
        al.need(all(3*ar.v2(v)-2*t<=3 for t,(v,*_) in enumerate(H)),'global pd through cycle')
        first=local_rows(H,0,h,1)
        carried=d['basis'][1:1+d['carry_count']]
        al.need(all(ker.mix(w,first)==(0,0) for w in carried),'arbitrarily many first-shift-null carry directions')
        full_image=image_data(d['basis'],first)
        records=[]
        for R in (1,2,3):
            C=[[2**t*H[j+t][0] for t in range(h+1)] for j in range(R+1)]
            K=ad.saturated(C,h+1);odd=any(sum(w)%2 for w in K)
            records.append(dict(R=R,rank=len(K),odd_genuine=odd))
        out.append(dict(k=k,y=y,h=h,carry_count=d['carry_count'],
                        first_image=full_image,delays=records))
    return out


def main():
    bases=[];checks=0
    for z,T,p,beta in ((28,5,3,1),(28,23,3,1),(704,69,3,1),
                       (63728128,233,3,1),(8,0,3,-1),(40,0,3,-1),(22,0,5,1)):
        H=ker.generalized_history(z,1800,p,beta,False);d=full_basis(z,H,T,p,beta)
        basis=d.pop('basis');root=d['root'];h=d['h']
        d.update(z=z,T=T,p=p,beta=beta,first_image=image_data(basis,local_rows(H,T,h,1)))
        bases.append(d)
        samples=[root]+[tuple(a+sgn*b for a,b in zip(root,w)) for w in basis[1:] for sgn in (-3,-1,1,3)]
        for j in range(5):
            for w in samples:
                if content_check(z,H,T,w,j,p) is not None:
                    checks+=1
    cases=[]
    for z,T in ((28,5),(28,23),(704,69)):
        H=ker.generalized_history(z,1800,3,1,False)
        for R in (0,1,2,4):
            row=delayed_case(z,H,T,R);cases.append(row)
            print(json.dumps({k:v for k,v in row.items() if k not in ('minimum','zero','quality')} |
                             {n:{k:row[n].get(k) for k in ('verdict','price','Q','nodes')}
                              for n in ('minimum','zero','quality') if n in row},default=str),flush=True)
    result=dict(bases=bases,complete_content_checks=checks,cases=cases,controls=constant_tail_controls())
    output_path(Path(__file__).stem + '.json').write_text(json.dumps(result,indent=2,default=str)+'\n')
    print('complete_content_checks',checks,flush=True)
    print(json.dumps(result['controls'],default=str),flush=True)


if __name__=='__main__':
    main()
