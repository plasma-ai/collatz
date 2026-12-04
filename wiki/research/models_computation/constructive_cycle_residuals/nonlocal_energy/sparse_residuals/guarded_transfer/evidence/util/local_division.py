"""Two-sided source compilation of a smooth division, with exact costs."""

from common import ASSETS, LOCAL_WORD, OUTPUT, require
import json
import os
import random
import sys
from fractions import Fraction
from pathlib import Path

from balanced import add, cost, dot
from guarded_orbit import native_unit, vp
from source import source, norm_num

sys.set_int_max_str_digits(0)
ROOT = OUTPUT


def center_inverse_multiple(t,m,mod):
    r=t*pow(m,-1,mod)%mod
    return r if 2*r<=mod else r-mod


def segment(w,start,length,p=3,c=1):
    E=S=0
    for h in range(length):
        S=p*S+(1<<E)
        E+=w[(start+h)%len(w)]
    return E,c*S


def compile_division(w,anchor,t,C,b,j,p=3,c=1):
    """Compile (t*x_anchor+C)/(2**b*p**j), when 2p-adically integral."""
    D,ns,labels=source(w,p,c)
    A,B=p**j,1<<b
    numerator=t*ns[anchor]+C*D
    require((numerator%(A*B)==0), 'local_division: 35')
    previous=(anchor-j)%len(w)
    E,S=segment(w,previous,j,p,c)
    ell=L=0
    while L<b:
        L+=w[(anchor+ell)%len(w)]
        ell+=1
    following=(anchor+ell)%len(w)
    LL,T=segment(w,anchor,ell,p,c)
    require((LL==L), 'local_division: 44')
    G,H=p**ell,1<<L
    aa=center_inverse_multiple(t,(1<<E)*B,A)
    cc=center_inverse_multiple(t,G*A,B)
    bb,rem=divmod(t-aa*(1<<E)*B-cc*G*A,A*B)
    require((rem==0), 'local_division: 49')
    kk,rem=divmod(C+aa*B*S-cc*A*T,A*B)
    require((rem==0), 'local_division: 51')
    gg=cc*(1<<(L-b))
    u=native_unit(w,p,c)
    v=add((aa,{previous:1}),(bb,{anchor:1}),(gg,{following:1}),(kk,u))
    require((dot(u,ns)==D), 'local_division: 55')
    require((dot(v,ns)==numerator//(A*B)), 'local_division: 56')
    cu=cost(u)
    coefficient_bound=(Fraction(abs(t)+cu['mass']*abs(C),A*B)+
        Fraction(A+(1<<E)+G+H+cu['mass']*(abs(S)+abs(T)),2))
    require((cost(v)['mass']<=coefficient_bound), 'local_division: 60')
    return v,dict(anchor=anchor,backward_length=j,backward_weight=E,
            forward_length=ell,forward_weight=L,b=b,j=j,
            indices=[previous,anchor,following],
            alpha=str(aa),beta=str(bb),gamma=str(gg),constant=str(kk),
            mass_bound=str(coefficient_bound),cost={k:str(z) for k,z in cost(v).items()})


def coordinate_result(w,r,p=3,c=1):
    D,ns,ls=source(w,p,c)
    label=r['label']; anchor=int(label[1:])
    k=0
    if label.startswith('q'):
        require((p==3 and c==1), 'local_division: 73')
        k=1
        while w[(anchor+k-1)%len(w)]==1:k+=1
    t=int(r['t']); scale=int(r['scale']); shift=r['shift']
    C=(1<<k)*(scale-shift*t)+(t if k else 0)
    raw=t*ns[ls.index(label)]+(scale-shift*t)*D
    a,s=vp(raw,2),vp(raw,p)
    v,cert=compile_division(w,anchor,t,C,a+k,s,p,c)
    h=dot(v,ns)
    require((abs(h)==norm_num(raw,p,even=True)<D), 'local_division: 82')
    u=native_unit(w,p,c)
    literal=add((1,u),(-1 if h>0 else 1,v))
    N=dot(literal,ns)
    require((N==D-abs(h) and 0<N<D and sum(literal.values())%2==0), 'local_division: 86')
    cert.update(odd_image=h/D,even_image=N/D,
                odd_terms=[(str(z),ls[i]) for i,z in v.items()],
                literal_terms=[(str(z),ls[i]) for i,z in literal.items()],
                literal_cost={key:str(z) for key,z in cost(literal).items()},
                literal_mass_bits=cost(literal)['mass'].bit_length(),
                original_D=str(D),odd_numerator=str(h),even_numerator=str(N))
    return cert


def checks():
    rng=random.Random(721)
    count=0
    for w,p,c in [([1,2,2],3,1),([1,1,3],3,1),
                   ([1,2],3,-1),([1,1,1,2,1,1,4],3,-1),
                   ([1,1,5],5,1),([1,3,3],5,1),([2],3,1)]:
        D,ns,_=source(w,p,c)
        for z in range(60):
            anchor=rng.randrange(len(w)); b=rng.randrange(12); j=rng.randrange(14)
            M=(1<<b)*p**j; t=rng.randrange(-1000,1001)
            C=-t*ns[anchor]*pow(D,-1,M)%M
            compile_division(w,anchor,t,C,b,j,p,c)
            count+=1
    return count


if __name__=='__main__':
    print('pid',os.getpid(),flush=True)
    tested=checks()
    r=json.loads((ROOT/'guarded_orbit.json').read_text())['near_critical']
    w=json.loads((ASSETS/'near_critical_word.json').read_text())
    result=coordinate_result(w,r)
    result['checks']=tested
    (ROOT/'local_division.json').write_text(json.dumps(result,indent=2))
    print(json.dumps({k:v for k,v in result.items() if k in (
        'indices','backward_length','backward_weight','forward_length','forward_weight',
        'b','j','odd_image','even_image','literal_mass_bits','checks')}),flush=True)
