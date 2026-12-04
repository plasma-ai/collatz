"""Compressed complete-cycle test of every height-scale CRT floor at its minimum.

The literal alphabet is e=1 mod 2. The trial recurrence is
2^e V_next=3 V+(2^(e-1)-1)/3. All assertions use rational bounds.
"""
from fractions import Fraction as F
import json
from tools import Checker

CHECKER=Checker(quiet=True)


def need(condition,label):
    if not CHECKER.check(label,bool(condition)):
        raise ValueError(label)


def affine(word):
    a,b=F(1),F(0)
    for e in word:
        a,b=3*a/(1<<e),(3*b+((1<<(e-1))-1)//3)/(1<<e)
    return a,b


def ln_bounds(z,n=160):
    """Natural logarithm of (1+z)/(1-z), positive rational z<1."""
    total=2*sum((z**(2*j+1)/F(2*j+1) for j in range(n)),F(0))
    error=2*z**(2*n+1)/(F(2*n+1)*(1-z*z))
    return total,total+error


def residue2(word,p):
    a,b=affine(word)
    # Clear the exact dyadic affine denominator before inverting its odd slope.
    q=1<<sum(word)
    aa,bb=a*q,b*q
    need(aa.denominator==bb.denominator==1,'future affine integer clearing')
    need(sum(word)>=p,'future precision')
    return -int(bb)*pow(int(aa),-1,1<<p)%(1<<p)


def residue3(word,p):
    a,b=affine(word)
    need(len(word)>=p,'past precision')
    return b.numerator*pow(b.denominator,-1,3**p)%(3**p)


def main():
    v0=7*(1<<23)
    future=[1]*23+[3,3]
    f,hf=affine(future)
    y=f*v0+hf
    need(y.denominator==1 and y>100*v0,'ordinary rising future endpoint')
    u=F(v0)
    for i,e in enumerate(future):
        if i:
            need(u>v0,'future has a strict initial minimum')
        u=(3*u+((1<<(e-1))-1)//3)/(1<<e)
        need(u.denominator==1,'every future row is ordinary')
    need(u==y,'future closure to the stated endpoint')

    backward=[]
    x=v0
    for j in range(18):
        k=(2*x)%3
        if not k:
            k=3
        e=1+2*k
        raw=(1<<e)*x-((1<<(e-1))-1)//3
        need(raw%3==0,'inverse row is ordinary')
        prev=raw//3
        need(prev>x,'past increases strictly backwards')
        backward.append(e)
        x=prev
    past=backward[::-1]
    p,hp=affine(past)
    need(p*x+hp==v0,'all past rows close to the same ordinary input')
    need(residue2(future,29)==v0,'complete future residue is v0 modulo 2^29')
    need(residue3(past,18)==v0,'complete past residue is v0 modulo 3^18')

    # Word: future, r coasts of length 4, s coasts of length 3, past.
    # Their affine maps are beta*v+1/8 and alpha*v+1/8, with
    # beta=81/64>1, alpha=27/32<1. Write c4=8/17 and c3=4/5.
    # The bridge is gamma*(v+c4)-alpha^s*(c4+c3)+c3.
    # Full multiplier lambda=p*f*gamma and fixed point
    # [lambda*h+j-p*alpha^s*(c4+c3)]/[1-lambda].
    c4,c3=F(8,17),F(4,5)
    h,jj=(hf+c4)/f,p*c3+hp
    l2,u2=ln_bounds(F(1,3))
    l3,u3=ln_bounds(F(1,2))
    ec,kc,multiple=683381996816440,431166034846567,2394090
    dl,du=ec*l2-kc*u3,ec*u2-kc*l3
    need(0<dl<=du,'retained positive logarithm approximant')
    K,E=kc*multiple,ec*multiple
    dk,de=K-len(future)-len(past),E-sum(future)-sum(past)
    r,s=(5*dk-3*de)//2,2*de-3*dk
    need(r>1 and s>5000,'both bridge run counts are positive')
    need(E==sum(future)+6*r+5*s+sum(past),'full exponent count')
    need(K==len(future)+4*r+3*s+len(past),'full odd-step count')
    need(all(e in (3,5,7) for e in past),'past has no one-letters')
    need(len(future[:23])==23 and set(future[:23])=={1}
         and future[23:]==[3,3], 'unique coast of length 24 proves primitivity')
    need(all((e-1)%2==0 for e in past+future) and 3 in future,
         'exact H equals two')
    need(F(27,32)**5<F(1,2),'contracting power is below 2^-1000 for s>5000')
    dlow,dhigh=multiple*dl,multiple*du
    need(0<dlow<=dhigh<F(1,10**6),'strict positive closing logarithm')
    # Alternating exponential series, with monotonicity in delta.
    lamlo=1-dhigh+dhigh*dhigh/2-dhigh**3/6
    lamhi=1-dlow+dlow*dlow/2
    need(0<lamlo<=lamhi<1,'complete positive closing multiplier')
    vl=(lamlo*h+jj-p*(c4+c3)/F(1<<1000))/(1-lamlo)
    vh=(lamhi*h+jj)/(1-lamhi)
    need(v0<vl<=vh<F(101,100)*v0,'closed minimum is just above v0')
    need(F(5901387078,100)<vl<=vh<F(5901387079,100),
         'minimum has a short exact decimal enclosure')
    need(vl.numerator//vl.denominator==vh.numerator//vh.denominator,
         'fixed point has one certified integer floor')
    ff=vl.numerator//vl.denominator
    need(ff<vl<=vh<ff+1,'closed trial cycle is nonordinary')

    # Every other phase exceeds the fixed point. Future ones expand;
    # its two big rows stay far above it. Length-four coasts expand;
    # length-three coasts contract above 4/5 to X=(V-hp)/p>V.
    # Every past row decreases above 1/5.
    ul,uh=vl,vh
    for i,e in enumerate(future):
        if i:
            need(ul>vh,'future phases exceed the exact minimum')
        ul,uh=(3*ul+((1<<(e-1))-1)//3)/(1<<e), (3*uh+((1<<(e-1))-1)//3)/(1<<e)
    need(ul>vh,'bridge starts above minimum')
    need((vl-hp)/p>vh,'bridge ends above minimum')
    for e in past:
        tt=F(((1<<(e-1))-1)//3,(1<<e)-3)
        need(tt<=F(1,5)<vl,'each past row contracts monotonically above its fixed point')
    need(9*vh<(1<<29) and 9*vh<3**19,'height-scale moduli fit the verified contexts')
    need(vl/F(1<<23)>7,'long-coast phase floors are above seven')
    need(vl/8>7,'all bridge phase floors are above seven')
    need(vl>7,'all remaining one-letter coasts have phase floors above seven')

    # Find a different phase where the all-phase dyadic criterion rejects.
    local=future+[1,1,1,3]*12
    ul,uh=vl,vh
    rejection=None
    for i,e in enumerate(local[:len(future)+4]):
        tt=((1<<(e-1))-1)//3
        precision=0
        while (1<<precision)<=3*uh+tt:
            precision+=1
        tail=[]
        total=0
        for ee in local[i:]:
            tail.append(ee)
            total+=ee
            if total>=precision:
                break
        need(total>=precision,'local window reaches outgoing precision')
        rr=residue2(tail,precision)
        if rr>uh:
            rejection=dict(phase=i,precision=precision,residue=rr,
                           value_interval=[float(ul),float(uh)])
            need(i==2 and precision==29 and rr==400556032,
                 'stated nonminimum phase witness')
            need(132781209<ul<=uh<132781210,'nonminimum value exact enclosure')
            break
        ul,uh=(3*ul+tt)/(1<<e),(3*uh+tt)/(1<<e)
    need(rejection is not None,'all-phase criterion rejects away from the minimum')

    # Enumerate only the possible exponent pairs, not any long word.
    checked=0
    for aa in range(29):
        for bb in range(19):
            q=(1<<aa)*3**bb
            if q>3*vl and q<=9*vh:
                need(q>v0 and v0<vl,'every candidate CRT floor passes at the minimum')
                checked+=1
    out=dict(v0=v0,future=future,past=past,ordinary_past_input=x,
             approximant=[ec,kc],multiple=multiple,r=r,s=s,K=K,E=E,
             minimum_integer_floor=ff,minimum_decimal=[float(vl),float(vh)],
             tested_smooth_moduli=checked,adaptive_rejection=rejection,
             standing='high nonordinary primitive closed rational countermodel')
    print(json.dumps(out,indent=2))
    return CHECKER.finish()


if __name__=='__main__':
    raise SystemExit(main())
