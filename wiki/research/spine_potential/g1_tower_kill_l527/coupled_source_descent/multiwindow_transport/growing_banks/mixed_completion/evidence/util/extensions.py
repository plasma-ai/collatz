"""Transported banks and fully guarded finite extensions; never H1 supply."""
import json
from fractions import Fraction as Q
from itertools import product
from .common import need, row, valuation, step, trace

def transport(prefix, E=3, F=4):
    """Look ahead to the next original odd; retain the full head word."""
    j,b=3,-2
    head='100'+'1'*E+'00'+'1'*(F-1)+'0'
    for pos in range(len(prefix)-1,-1,-1):
        if prefix[pos]=='0':
            need(j>=1,'PE stays integral')
            j,b=j-1,b+2**(j-1)
            need(b>=2,'positive bank after each earlier even')
        else:
            r=0
            z=pos-1
            while z>=0 and prefix[z]=='0':
                r+=1; z-=1
            need(r<=1,'declared single-even gap grammar')
            found=None
            for a in range(6):
                num=2**(a+1)*(b-1)+2
                if num%3:
                    continue
                jp,bp=j+a,num//3
                if jp<r+1 or bp<2:
                    continue
                look=bp+(2**jp-2**(jp-r))
                if z>=0 and look%3==1:
                    continue
                found=(a,jp,bp)
                break
            need(found is not None,'one of three same-parity paddings survives')
            a,j,b=found
            head='1'+'0'*a+head
    w=prefix+'1'*E+'0'+'1'*F+'0'
    s,c=row(w); sh,ch=row(head)
    need(s==sh and len(head)-len(w)==j,'all matched odds and clocks')
    need(2**j*c-ch==b*3**s,'exact whole-prefix bank identity')
    return j,b,head

def log2_3adic(unit,N):
    """2 generates the units modulo 3^N; lift one ternary digit at a time."""
    e=0 if unit%3==1 else 1
    modulus=3; period=2
    for _ in range(1,N):
        modulus*=3
        trials=[e+period*k for k in range(3)]
        hits=[a for a in trials if pow(2,a,modulus)==unit%modulus]
        need(len(hits)==1,'unique elementary ternary exponent lift')
        e=hits[0]; period*=3
    return e,period

def extension(prefix,F,q=13):
    j,b,_=transport(prefix)
    s,c=row(prefix); h=len(prefix)
    K=1
    while 3**K<=2**(j+K):
        K+=1
    N=s+K; M=3**N
    target=(c-3**s*b*pow(2,-j,M))*pow(2,-h,M)%M
    E0,period=log2_3adic(target*pow(q,-1,M)%M,N)
    need(E0%2==1,'odd exponent has the required binary class')
    binary=2**(F+2)
    candidates=[e for e in range(1,2**F,2)
                if (q*pow(3,e,binary)+1)%binary==2**(F+1)]
    need(len(candidates)==1,'unique prescribed next depth')
    EF=candidates[0]
    A=period//2; B=2**(F-1)
    r=(E0-1)//2
    r+=A*((((EF-1)//2-r)*pow(A,-1,B))%B)
    E=2*r+1
    bound=max(3, K+b.bit_length()+2*s+3, c.bit_length()+2)
    joint_period=period*B
    if E<bound:
        E+=((bound-E+joint_period-1)//joint_period)*joint_period
    need((pow(2,E,M)*q-target)%M==0,'entire source-plus-head conductor')
    need((q*pow(3,E,binary)+1)%binary==2**(F+1),'exact next odd depth')
    need(E>=bound,'ordinary positivity and strict-price margin')
    need(q<2*3**s,'next run starts in the zero original cell')
    lam=Q(2**(j+K),3**K)
    need(lam<1,'full original clock price')
    return dict(prefix=prefix,s=s,h=h,j=j,b=b,K=K,E=str(E),F=F,
                price=str(lam),source_formula=f'(2^({h}+E)*13-{c})/3^{s}-1')

def controls():
    # The brief's finite anchors, without a convergence oracle.
    n,u=159,27
    def iterates(x,L):
        out=[x]
        for _ in range(L): out.append(step(out[-1]))
        return out
    need(iterates(n,12)[-1]==iterates(u,46)[-1], '159/27 merger')
    need(iterates(871,11)[-1]==8383,'871 endpoint')
    for u in range(1,871):
        x=u; seen=set()
        while x not in seen:
            need(x!=8383,'complete smaller-source exclusion at 8383')
            seen.add(x); x=step(x)
        need(x in (1,2),'declared complete finite source traces')
    for m,eps,start,L in ((3,-1,5,3),(5,1,1,5)):
        x=start
        z0=x-1 if eps==-1 else 3*x+1
        z=z0
        for _ in range(L):
            bit=x%2
            z=Q(m*z,2) if bit else Q(z+eps,2)
            x=step(x,m,eps)
            need(z==(x-1 if eps==-1 else 3*x+1),'native shifted control')
        need(x==start and z==z0,'signed and quinary cycles remain')
    need(Q(9*(7-7),4096)==0,'seed seven zero preserved')
    # The signed full-bank identity survives with the opposite offset.
    p='1110'; E,F=4,5
    j,b,a=transport(p,E,F)
    w=p+'1'*E+'0'+'1'*F+'0'
    def affine(word,y,m=3,eps=1):
        for bit in word:
            y=Q(m*y,2) if bit=='1' else Q(y+eps,2)
        return y
    for y in (0,1):
        need(affine(a,2**j*y-b,3,-1)==affine(w,y,3,-1),'signed opposite-offset identity')
    need(affine('100',8*Q(4)-2,5,1)!=5*4,'ternary bank does not copy to quinary map')
    print('CONTROLS_PASS',flush=True)

def fixed_source_tests():
    # The guarded extension cannot choose E or q on a fixed original.
    Y=872; j,b,_=transport('1110')
    B=2**j*Y+b
    need((j,b,B,valuation(B,3))==(5,2,27906,1),'871 fixed guard failure')
    need(2**(j+9)<3**9,'nine odds would pay the clock')
    need(B%3**9!=0,'but the whole original guard rejects it')
    # At a positive-offset bank pure initial odds have K<=floor(log2 n).
    for r in range(10):
        jr=j+2*r
        br=(4**(r+1)+2)//3
        bank=2**jr*Y+br
        for K in range(1,(871).bit_length()):
            if bank%3**K==0:
                U=2**K*(bank//3**K)
                need(U>=872,'every potentially smaller pure stem fails')
        if r>=1:
            need(2**(jr+9)>=3**9,'all larger padding r fail before pure K cap')
    # Exact escape: the full excess stem on 159/27 is mixed.
    def word(x,L):
        w=''; xs=[x]
        for _ in range(L):
            w+=str(x%2); x=step(x); xs.append(x)
        return w,xs
    w,xs=word(159,12); v,ys=word(27,46)
    s=w.count('1'); cut=len(v); seen=0
    while seen<s:
        cut-=1; seen+=v[cut]=='1'
    h,a=v[:cut],v[cut:]
    j=len(a)-len(w); bank=ys[cut]+1
    b=Q(bank)-Q(2)**j*160
    need(h.count('1')==23 and '0' in h,'all excess odds retained in mixed stem')
    need(valuation(28)==2<23,'small original initial depth does not cap mixed excess')
    need(xs[-1]==ys[-1],'original finite merger preserved')
    print('FIXED_SOURCE_TESTS',json.dumps(dict(n=159,u=27,w=w,v=v,
        mixed_prefix=h,bank_suffix=a,j=j,b=str(b),bank=bank,
        original_clock=12,donor_clock=46,excess=h.count('1'))),flush=True)
    # Later-endpoint adaptation on the SAME 871, all smaller sources.
    n=871; ns=[n]
    while ns[-1]!=1:
        ns.append(step(ns[-1]))
        need(len(ns)<10000,'finite 871 control terminates')
    loc={x:k for k,x in enumerate(ns)}
    hits=[]
    for u in range(1,n):
        x=u; vs=[]
        while x not in loc:
            vs.append(str(x%2)); x=step(x)
            need(len(vs)<10000,'finite smaller-source trace reaches control orbit')
        hits.append((loc[x],u,''.join(vs)))
    k,u,v=min(hits)
    need((k,u,v,ns[k])==(35,531,'1',797), 'complete later 871 entry')
    w=''.join(str(x%2) for x in ns[:k])
    if v.count('1')<w.count('1'):
        us=trace(u,v)
        need(k>11 and n<2**k and u<n,'same-source later zero-cell repair')
        need(us[-1]==ns[k],'same-source later full merger')
        print('LATER_871',json.dumps(dict(n=n,u=u,w=w,v=v,source_clock=k,
            donor_clock=len(v),odd_difference=v.count('1')-w.count('1'),endpoint=ns[k],
            price=str(Q(2)**(len(v)-len(w))*Q(3)**(w.count('1')-v.count('1'))))),flush=True)
        return
    s=w.count('1'); cut=len(v); seen=0
    while seen<s:
        cut-=1; seen+=v[cut]=='1'
    h,a=v[:cut],v[cut:]
    us=trace(u,v); j=len(a)-len(w)
    b=Q(us[cut]+1)-Q(2)**j*(n+1)
    need(k>11 and n<2**k and u<n,'same-source later zero-cell repair')
    need(us[-1]==ns[k],'same-source later full merger')
    print('LATER_871',json.dumps(dict(n=n,u=u,w=w,v=v,source_clock=k,
        donor_clock=len(v),mixed_prefix=h,bank_suffix=a,j=j,b=str(b),
        excess=h.count('1'),endpoint=ns[k],
        price=str(Q(2)**(len(v)-len(w))*Q(3)**(w.count('1')-v.count('1'))))),flush=True)
