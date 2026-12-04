"""Exact guards, finite-prefix accounting, enlarged-band base, and atom tests.

Integer/rational checks are distinguished from diagnostic Green decimals.
No all-source coarsening claim is tested or assumed.
"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent.parent/'output'
HERE.mkdir(exist_ok=True)
S = 1 << 100

def check(v, msg):
    if not v:
        raise ArithmeticError(msg)

def T(x):
    return (3*x+1)//2 if x&1 else x//2

def run(x):
    return ((x+1)&-(x+1)).bit_length()-1

def kind(x):
    if not x&1:
        return 'E2' if x%4 else 'E0'
    M=run(x)
    return 'R' if 3**M*((x+1)>>M)%4==3 else 'C'

def counts(x,n):
    p=[];o=0
    for t in range(n):
        p.append((o,t));o+=x&1;x=T(x)
    return p,x,o

@lru_cache(None)
def root(o,t):
    z=isqrt(isqrt(3**o*S**4//2**t))
    check(z**4*2**t<=3**o*S**4<(z+1)**4*2**t,'fourth root enclosure')
    return F(z,S),F(z+1,S)

alo,ahi=root(0,1);blo,bhi=root(1,1);clo,chi=root(1,2)
g1hi=(1+bhi)/(1-chi)
base_max=F(0);arg=0;hitmax=0
for x in range(1,1025):
    y=x;t=o=0;value=F(0)
    while y!=1:
        check(t<1000,'base stopping bound')
        value+=root(o,t)[1];o+=y&1;y=T(y);t+=1
    value+=root(o,t)[1]*g1hi
    if value>base_max:base_max=value;arg=x
    hitmax=max(hitmax,t)
check(base_max<256,'complete individual base upper 256')

# Exact symbolic R renewal at every clock, including cuts inside the block.
checked=0
atoms=[13,20,27,31,81809,63728127,319804831]
sources=atoms+[2**M*v-1 for M in range(1,41) for v in range(1,16,2)]
for x in sources:
    if kind(x)!='R':continue
    M=run(x);v=(x+1)>>M;y=(3**M*v-1)//2
    check(y%2==1 and (2*y+1)%3**M==0,'residual image guards')
    for n in sorted({0,1,M,M+1,M+2,M+10,80}):
        rhs=[(j,j) for j in range(min(n,M+1))]
        rhs += [(M+o,M+1+t) for o,t in counts(y,max(n-M-1,0))[0]]
        check(Counter(counts(x,n)[0])==Counter(rhs),'symbolic finite R identity')
        checked+=1

# A right-closed image convention would lose an actual endpoint.
x=27;M=2;start=27;y=31
lower=(F(3,2)**M*(start+1)-1)/2
upper=(F(3,2)**M*(2*start+1)-1)/2
check(lower==y and start<=x<2*start,'endpoint witness actual source')
check(not lower<y<=upper,'right-closed image interval excludes its source')

# General real enlarged intervals J_N=[N-1,2N-1), N>=1.
# Pointwise inclusions leave the full future of every endpoint atom in place.
interval_checks=0
for N in [F(v,4) for v in range(8,129)]+[F(1025,2),F(2049,4)]:
    xs=[x for x in range(max(1,int(N)-2),int(2*N)+2) if N-1<=x<2*N-1]
    for x in xs:
        typ=kind(x)
        if typ in ('E0','E2'):
            z=x//2;P=(N+1)/2
            check(P-1<=z<2*P-1,'even enclosing interval')
        elif typ=='C':
            z=(x-1)//2;P=N/2
            check(P-1<=z<2*P-1,'C exact parent interval')
        else:
            M=run(x);c=F(3,2)**M;y=(3**M*((x+1)>>M)-1)//2
            P=(c*N+1)/2
            check(P-1<=y<c*N-F(1,2),'exact R image interval')
            check(P-1<=y<2*P-1,'R enclosing interval')
        interval_checks+=1

# The actual E/C ancestry has d+1 branches, not all 2^d binary words.
ancestry=[]
for z in (1,27,31,63728127):
    check(kind(z)=='R','residual root')
    level=[z]
    for d in range(1,17):
        level=[w for v in level for w in (2*v,2*v+1) if kind(w)!='R']
        kc=Counter(map(kind,level))
        check(kc['E0']==d-1 and kc['E2']==kc['C']==1,'exact E/C ancestor counts')
        check(len(level)==d+1,'linear rather than binary branching')
    ancestry.append({'root':z,'depth':16,'count':len(level)})

projection_bands=[]
for K in range(2,13):
    fibers=Counter()
    for x in range(2**K,2**(K+1)):
        y=x;d=0
        while kind(y)!='R': y//=2;d+=1
        check(y.bit_length()-1==K-d,'projection keeps exact birth band')
        fibers[y,d]+=1
    check(all(count==d+1 for (y,d),count in fibers.items()),'complete band projection multiplicities')
    projection_bands.append({'K':K,'sources':2**K,'residual_roots':len(fibers)})
check(F(3,2)/(1-F(27,64))**2<5,'uniform deletion-charge bound')

level=[27]
for d in range(20):
    level=[w for v in level for w in (2*v,2*v+1) if kind(w)!='R']
support=len({v%3**6 for v in level})
mixing={'root':27,'depth':20,'modulus':3**6,'branches':len(level),
        'residue_support':support,'TV_lower':str(1-F(support,3**6)),
        'full_binary_walk_TV_upper':str(F(3**6,2**20))}
check(1-F(support,3**6)>F(9,10),'masked ancestry is not a full binary walk')

# Odd backward references retain exact earlier source but use a later clock.
# Following their complete odd run cancels them back to the original R block.
backward=[]
for x in [27,31,63728127,319804831,81809,11,47,71,431]:
    if kind(x)!='R':continue
    j=0;v=x+1
    while v%3==0:j+=1;v//=3
    if not j:continue
    z=2**j*v-1;M=run(x)
    check(z<x and kind(z)=='R' and run(z)==M+j,'backward odd root')
    check(counts(z,j)[1]==x,'guarded odd predecessor chain')
    check(counts(z,M+j+1)[1:]==(counts(x,M+1)[1],M+j),'same R endpoint with j more odd steps')
    for n in (0,1,8,40):
        lhs=Counter(counts(z,n+j)[0])
        rhs=Counter([(t,t) for t in range(j)]+[(j+o,j+t) for o,t in counts(x,n)[0]])
        check(lhs==rhs,'exact backward finite prefix identity')
    backward.append({'x':x,'backward_steps':j,'root':z,'run':M,'root_run':M+j})

# A conservative uniform charge bound for J_N, N>=512.
# b^M <= (9/8)^M, M<=floor(log2(2N)), and log2(9/8)<1/4.
# Sum of counting errors: N^-1 sum_M b^M < (45/4)*2^(1/4)*N^-3/4.
# At N=512, 2^(1/4)*N^-3/4 < 1/64; hence <45/256.
check(F(9,8)**4<2,'quarter-power bound')
check(2*64**4<512**3,'charge error comparison')
# Prefix P_M <= (45/4)b^M and D_M <4 b^M.
# Mean c_R <1, mean c_C <18/35; whole charges below 4 and 2.
check(F(45,4)*F(45,256)+1<4,'R uniform finite prefix charge')
check(4*F(45,256)+F(18,35)<2,'C uniform finite charge')
check(F(1,4)+F(1,512)<1,'even source-count charge')

# Stable explicit conditional budgets for corrected CS <= 27/20.
# a<27/32 gives d=(a/2)(513/512) < 13851/32768.
d=F(27,64)*F(513,512)
budgets={'E0':1100,'E2':1475,'C':1475,'R':2000}
check(1+d*(1100+1475)<1100,'E0 conditional budget')
check(1+d*(1475+2000)<1475,'E2 conditional budget')
check(2+d*(1475+2000)<1475,'C conditional budget')
check(4+d*F(27,20)*(1475+2000)<2000,'R conditional budget')

# Arbitrary precision integer macro orbits; decimal Green values are diagnostics.
a=2**(-.25);b=1.5**.25;g1=(1+b)/(1-a*b)
def D(M):
    return (1-a)*(b**(M-1)-1)/(b-1)+(1-a-a*a+(1+a)*b)*b**(M-1)
def green(x):
    p=0.;w=1.;t=0;mx=x
    while x!=1:
        check(t<100000,'atom full actual future')
        p+=w;w*=b if x&1 else a;x=T(x);t+=1;mx=max(mx,x)
    return p+w*g1,t,mx

macros=[]
for x in atoms+[2**(K+1)-1 for K in range(4,41,2)]:
    y=x;w=1.;p=0.;peak=x;steps=bits=maxd=0;wmax=1.;clock=0
    while y!=1:
        check(steps<100000,'atom macro termination')
        steps+=1;dd=0
        while kind(y)!='R':
            p+=w*(D(run(y)) if y&1 else 1)
            w*=a;y//=2;bits+=1;dd+=1;clock+=1
        maxd=max(maxd,dd)
        if y==1:break
        M=run(y)
        for j in range(M+1):
            p+=w;w*=b if y&1 else a;y=T(y);clock+=1
            peak=max(peak,y);wmax=max(wmax,w)
    val,age,actual_peak=green(x)
    check(abs(val-p-w*g1)<1e-9*val,'full macro identity diagnostic')
    macros.append({'x':x,'green':val,'actual_age':age,'actual_peak':actual_peak,
                   'macro_steps':steps,'macro_clock':clock,'macro_peak':peak,
                   'weight_max':wmax,'deleted_bits':bits,'max_deletion':maxd})

result={'symbolic_R_checks':checked,'interval_checks':interval_checks,
        'complete_base':{'last_source':1024,'max_green_upper':str(base_max),
                         'max_green_upper_decimal':float(base_max),'argmax':arg,
                         'max_hit_one':hitmax,'individual_upper':256},
        'endpoint_counterexample':{'start':27,'source':27,'M':2,'image':31},
        'ancestry':ancestry,'projection_bands':projection_bands,
        'masked_mixing':mixing,'backward':backward,
        'conditional_budgets':budgets,
        'macros':macros}
(HERE/'ancestry_probe.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='macros'},indent=2))
print('Macro diagnostics:')
for row in macros:print(row)
