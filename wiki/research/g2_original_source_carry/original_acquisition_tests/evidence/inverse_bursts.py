"""Exact guarded paid acquisition after exhausting the coefficient's 3-content."""
from fractions import Fraction as F

from common import ev, N, P

def v3(x):
    h=0
    while x%3==0:x//=3;h+=1
    return h

def initial(p,k,cutlen=None):
    if cutlen is None:cutlen=len(ev.Q)
    x,w=ev.word_run(N,cutlen)
    a=F(p,2**k)*F(3**w.count('1'),2**cutlen)*P
    b=F(p,2**k)*(x+5)-5
    ev.require(a.denominator==b.denominator==1,'uniform initial guard')
    return int(a),int(b)

def construct(p,k,policy,cutlen=None):
    a,b=initial(p,k,cutlen);ta,tb=a,b;H=v3(a);word='';choices=[]
    ev.require(b%3,'a nondivisible initial endpoint')
    for j in range(H):
        options=[]
        for e in range(6):
            bb=((b<<e)*2-1)
            if bb%3:continue
            aa=(a<<e)*2//3;bb//=3
            if j==H-1 or bb%3:
                options.append((e,aa,bb))
        ev.require(bool(options),'nonabsorbing legal inverse choice')
        pick=1 if j==policy and len(options)>1 else 0
        e,a,b=options[pick]
        word='1'+'0'*e+word
        choices.append(e)
    ev.require(a%3,'coefficient is now a 3-adic unit')
    d0=min(ev.depth(b),(a&-a).bit_length()-1)
    R=max(F(a,P),F(b+1,N+1))**9*F(2)**(8*(4-d0))
    h=1
    while R*F(2,3**9)**h>=1:h+=1
    mod=3**h
    c0=(-(b+1)*pow(a,-1,mod))%mod
    mb=(2**h*(a*c0+b+1)//mod)-1
    ma=2**h*a
    bound=R*F(2,3**9)**h
    sourceword='1'*h+word
    n0=N+P*c0;nstep=P*mod
    proofs=[]
    for lift in (0,1,2,11):
        n=n0+nstep*lift;m=mb+ma*lift
        y,w=ev.word_run(m,len(sourceword))
        target=tb+ta*(c0+mod*lift)
        ev.require((y,w)==(target,sourceword),'actual full inverse word')
        ev.require(m>0 and ev.price(m)<ev.price(n),'unchanged original price')
        ev.require(ev.depth(n)==4,'original binary guard')
        ev.require(ev.depth(m)>=d0+h,'original output depth')
        proofs.append(dict(lift=lift,n=str(n),m=str(m),input_mod3=n%3,
                           n_bits=n.bit_length(),m_bits=m.bit_length(),
                           ratio=str(F(ev.price(m),ev.price(n)))))
    # Every source word and original cut is expressed in the same free lift.
    ev.require(3**sourceword.count('1')*ma==2**len(sourceword)*ta*mod,'full-cylinder slope')
    ev.require(3**sourceword.count('1')*(mb+1)+ev.deposit(sourceword)==
               2**len(sourceword)*(tb+ta*c0+1),'full-cylinder intercept')
    return dict(p=p,k=k,policy=policy,cutlen=cutlen or len(ev.Q),H=H,inverse_word=word,choices=choices,
                inverse_length=len(word),a=str(a),b=str(b),d0=d0,R=str(R),h=h,
                c0=str(c0),modulus=str(mod),bound=str(bound),
                source_word=sourceword,n0=str(n0),nstep=str(nstep),
                m0=str(mb),mstep=str(ma),proofs=proofs)

def run():
    return [construct(p,k,policy)
            for p,k in ((13,4),(15,4),(631,10),(835,10))
            for policy in (-1,0,46,47)]
