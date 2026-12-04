"""Exact first tests of paired-residue collapse and alternating-run repair.
Author tests, not a global certificate or an independent verification.
"""
from fractions import Fraction as F
from itertools import product

p,q=243,128

def require(v,msg):
    if not v:
        raise AssertionError(msg)

def source(word):
    # t_B=(p^B t_0-D)/q^B. Enumerate exactly the least positive
    # forward-compatible root, rather than unrelated endpoints.
    P=Q=1; D=0
    for r in word:
        D=p*D+(8+r)*Q
        P*=p; Q*=q
    rho=(D*pow(P,-1,Q))%Q
    t=rho or Q
    while any((128*t+d)%243==0 for d in (8,9)):
        t+=Q
    return t

def path(word):
    t0=source(word); ts=[t0]
    for r in word:
        v=p*ts[-1]-8-r
        require(v%q==0,'forward quotient')
        ts.append(v//q)
    return ts

def check(word):
    ts=path(word); ms=[115*t-8 for t in ts]
    B=len(word); r=sum(a!=b for a,b in zip(word,word[1:])); s=B-r
    R=(ts[-1]**100).bit_length()-200*B+105*r
    # The tail lower bound gives a bounded deficit for every word,
    # without using any independent backward estimate.
    require(q**B*ms[-1]<=p**B*ms[0], 'upper size')
    require(q**B*ms[-1]>=p**B*(ms[0]-1)+q**B,'lower size')
    D=sum(word[j]*p**(B-1-j)*q**j for j in range(B))
    require(q**B*ms[-1]==p**B*ms[0]-115*D,'identity')
    require(ms[-1]%p**B==(-115*D*pow(q**B,-1,p**B))%p**B,'paired residue')
    # Exact divisibility on each maximal alternating run.
    start=0
    for end in range(1,B+1):
        if end==B or word[end]==word[end-1]:
            c=q if word[start]==0 else p
            require(((p+q)*ms[start]-c)%q**(end-start)==0,'alternating divisibility')
            start=end
    if s<=29:
        require(R>=-4608,'proved sparse-defect floor')
    return (R,ts[0],B,r,s)

minimum=None
count=0
for B in range(1,13):
    for w in product((0,1),repeat=B):
        v=check(w); count+=1
        minimum=min(minimum,v) if minimum else v
require(count==8190 and minimum==(317,19,1,0,1),'declared word domain and minimum')
print('all words through length12',count,'least-root minimum',minimum)
for B in [29,64,128,512]:
    w=tuple(j%2 for j in range(B))
    v=check(w); print('unbounded-switch alternating family', 'R',v[0],'root bits',v[1].bit_length(),'B,r,s',v[2:])
    w=list(w)
    # 28 phase resets: exactly 28 equal adjacent pairs, s=29.
    if B>=64:
        for cut in range(2,58,2):
            w[cut:]=[1-r for r in w[cut:]]
        v=check(tuple(w)); require(v[-1]==29,'28 defects');
        print('28-defect family','R',v[0],'root bits',v[1].bit_length(),'B,r,s',v[2:])

alpha=F(9249,10000)
C=((1+alpha/7)**29-1)/alpha
require(243**10000>2**79248 and 243**10000<2**79249,'log bracket')
require(C<F(7689,200),'displayed C29 rational bound')
C30=((1+alpha/7)**30-1)/alpha
require(F(63,25)*C30>F(2751,25),'displayed loss of the coefficient at s30')
require(F(63,25)*C<100,'positive root-height coefficient')
require(F(1008,25)*C+105*29+12<4608,'floor constant')
require(F(106,115)**100>F(1,2**12),'affine tail loss')
print('exact symbolic inequalities passed; C29 approx',float(C))
for seq in ([12888,24467,46449],[386520,733784,1393043,2644605]):
    digits=[]
    for a,b in zip(seq,seq[1:]):
        d=p*a-q*b; require(d in (8,9),'retained edge'); digits.append(d-8)
        ma,mb=115*a-8,115*b-8
        require(ma%q==d-8 and ma//q*p+(d-8)==mb,'DN witness')
    print('native witnesses',seq,'digits',digits)

# A real-window pair with a nonbinary affine forcing.
u=(-105*pow(243,-1,128))%128
f=F(106,115); x=u+f; xp=F(243,128)*x
up=xp.numerator//xp.denominator; fp=xp-up
require(F(106,115)<=fp<=F(107,115),'real window')
require(128*up-243*u==105,'forbidden local forcing')
print('GE real-window pair',str(x),str(xp),'floors',u,up,'forcing',105)

# Literal cycle controls, map halted at 1.
for a,b,start in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17)]:
    x=start; seq=[]
    while x not in seq:
        require(x!=1,'unexpected halt'); seq.append(x)
        x=x//2 if x%2==0 else (a*x+b)//2
    require(x==start,'cycle start')
    print('control',a,b,seq,'cost',len(seq))

# Hardest full-C interface: candidate using root height and all three
# supplied valuations has an exact equal-feature collision.
def v2(n):
    return (n & -n).bit_length()-1

def native(n):
    return n//2 if n%2==0 else (3*n+1)//2

def features(n):
    return (n.bit_length(),*(v2(n+a) for a in (0,1,10)))
require(features(187)==features(211)==(8,0,2,0),'root feature collision')
require([native(x) for x in (422,211,317)]==[211,317,476],'root transition')
print('full-C restricted root-profile failure',187,211,features(187),'weight',3)
for N,y in [(7,13),(487,823)]:
    for a in range(1,N):
        if a%3==0:
            continue
        x=a
        for k in range(10000):
            require(x!=y,'claimed endpoint has a smaller owner')
            if x==1:
                break
            x=native(x)
        else:
            raise AssertionError('uncompleted finite owner replay')
    x=N; trace=[x]
    while x>=N:
        x=native(x); trace.append(x)
    print('fixed-endpoint failure and later descent',N,y,'time',len(trace)-1,'endpoint',x)
