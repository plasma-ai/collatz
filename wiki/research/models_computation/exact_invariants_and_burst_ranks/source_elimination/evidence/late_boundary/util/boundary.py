"""Whole integer arithmetic and retained literal source inputs."""
from fractions import Fraction
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent.parent
ASSETS=HERE.parent/'late_donors/assets'
DATA=json.loads((HERE/'assets/fixed_source.json').read_text())
N0,P,D,C0=(DATA[k] for k in ('N0','P','D','C0'))
FIXED_J=DATA['j']

def fixed_case():
    return {'j':FIXED_J}

def need(x,msg):
    if not x: raise ArithmeticError(msg)

def valuation(x,p=3):
    need(x!=0,'nonzero valuation')
    v=0
    while x%p==0: v+=1; x//=p
    return v

def physical(x,w,a=3,c=1):
    for z in w:
        need(x%2==(z=='O'),'native forward letter')
        x=(a*x+c)//2 if z=='O' else x//2
    return x

def affine(w,initial=0):
    c=initial;o=0
    for i,z in enumerate(w):
        if z=='O': c=3*c+2**i;o+=1
    return len(w),o,c

def inv_coeff(w):
    u,b,d=1,0,1
    for z in w:
        if z=='E':u,b=2*u,2*b+d
        else:u,b,d=2*u,2*b,3*d
    return u,b,d

def source_path(A,h,initial=-10):
    x=(pow(3,A,2**h)+initial)%(2**h)
    c=initial;o=0;w='';rows=[]
    for t in range(h):
        z='O' if x%2 else 'E';w+=z
        if z=='O':c=3*c+2**t;o+=1;x=(3*x+1)//2
        else:x//=2
        rows.append((o,c,w))
    return rows

def calibrate():
    data=json.loads((ASSETS/'long_words.json').read_text())
    # Keys are inspected rather than inferred from an output cache.
    sw=data['source_word'];dw=data['donor_word']
    need(affine(sw,-10)==(61,32,399312570031966951),'source triple')
    need(affine(dw,-10)==(61,36,399312570031966951),'donor triple')
    mod=2**61; y0=2022413263164742297;rows=[]
    for N in [6,9,12,15,18,24,30,60,120,300]:
        A=2*N//3+2;E=A+32
        ub=y0*pow(pow(3,A,mod),-1,mod)%mod
        mod3=3**24;u3=C0*pow(pow(2,N+36,mod3),-1,mod3)%mod3
        u=ub+mod*((u3-ub)*pow(mod,-1,mod3)%mod3)
        n=(2**(N+36)*u-C0)//D;R=n+1
        need(D*n==2**(N+36)*u-C0 and n>0 and n%3==0,'whole original')
        M=2**(N-4)*u-4;Q=4*M//9
        need(valuation(M)==2 and 0<Q<R and Q%2==0 and Q%3,'original price')
        w='OO'+'OOE'*((N-6)//3)+'OO'+dw
        lhs=physical(n,'OOE'*10+'EOOO'+'OOE'*(N//3)+'OO'+sw)
        need(lhs==physical(Q-1,w),'literal merger')
        H=lhs+1;ih=H;io=0;first=None;state_at_reserve=None
        U,b,den=1,0,1
        for k,z in enumerate(w[::-1],1):
            if z=='O':
                need(ih%3==0,'inverse whole divisor');ih=2*ih//3;io+=1
                U,b,den=2*U,2*b,3*den
            else:ih=2*ih-1;U,b=2*U,2*b+den
            need(den*ih==U*H-b,'inverse state')
            J=U*(399312570031966951+2**61)-2**61*b
            if io<=E: need(J%(3**io)==0,'pre-boundary 3-integrality')
            if io==E and state_at_reserve is None:state_at_reserve=(k,ih,z)
            if io==E+1 and first is None:
                first=(k,ih,z);need(J%(3**E)==0 and J%(3**(E+1))!=0,'first fractional shadow')
        need(ih==Q and len(w)==N+59 and io==A+34,'full donor counts')
        need(state_at_reserve==(N+57,M,'O'),'exact boundary state')
        need(first==(N+58,2*M//3,'O'),'first crossing')
        J=U*(399312570031966951+2**61)-2**61*b
        need(J==-(2**65)*3**E,'full symbolic carry specialization')
        need(U*u+J//3**E==Q*(2**61)*9,'exact signed price numerator')
        rows.append(dict(N=N,u=u,ell=len(w),odd_count=io,reserve=E,first_cross=N+58,Q=Q,R=R))
    cycles=[]
    for a,c,n in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17)]:
        x=n;word='';seen=set()
        while x not in seen:
            seen.add(x);z='O' if x%2 else 'E';word+=z;x=(a*x+c)//2 if z=='O' else x//2
        need(x==n,'complete control cycle');cycles.append(dict(a=a,c=c,n=n,word=word))
    return dict(cases=rows,cycles=cycles)

def unpriced(j,h,span=None):
    N=N0+P*j;A=2*N//3+2;src=source_path(A,h)
    hits=[];span=h if span is None else span
    need(A-span>=h+10,'different homogeneous powers dominate both constants')
    for d in range(-span,span+1):
        B=A+d
        for center in [1,5,7,10,17,25,37,55,41,61,91]:
            dst=source_path(B,h,-center)
            for t,((o,cs,ws),(p,cd,wd)) in enumerate(zip(src,dst),1):
                if o==d+p and cs==cd:
                    hits.append(dict(t=t,d=d,center=center,source_word=ws,donor_word=wd,C=cs))
                    break
    summaries=[]
    for s in [1,4,11,18,32,61,128,256,512,1024]:
        if s<=h:
            o,c,w=src[s-1];summaries.append(dict(s=s,odds=o,C=c,shadow=str(Fraction(c,2**s)),negative_shifted=(c+2**s<0)))
    return dict(j=j,h=h,span=span,hits=sorted(hits,key=lambda x:(x['t'],x['d'],x['center'])),source=summaries)
