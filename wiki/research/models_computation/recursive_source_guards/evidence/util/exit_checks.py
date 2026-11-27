"""Exact exit checks: finite phase compression, rational exclusions, nested exits.

No giant 3**A is constructed. All assertions are active under python -O.
The original j guards are exact, with remaining finite parameter exclusions
stated by N > 70*(f+1). This check is author evidence, not independent review.
"""
import json
import sys
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from window import native, A0, DA, N0, DN

OUT = (WORK / 'checks.json')
count = 0

def need(b, s):
    global count
    count += 1
    if not b:
        raise RuntimeError(s)

def step(x):
    need(x.denominator % 2, 'odd rational denominator')
    return (3*x+1)/2 if x.numerator%2 else x/2

def v2(x):
    need(x != 0, 'nonzero valuation')
    return (x&-x).bit_length()-1

def v3(x):
    if isinstance(x, F):
        return v3(x.numerator)-v3(x.denominator)
    need(x != 0, 'nonzero ternary valuation')
    a=0
    while x%3==0:
        x//=3;a+=1
    return a

def dlog(y, m):
    need(y%8==1, 'even exponent image')
    a=0
    for k in range(4,m+1):
        if pow(3,a,1<<k) != y%(1<<k):
            a += 1<<(k-3)
        need(pow(3,a,1<<k)==y%(1<<k), 'lifted discrete logarithm')
    return a

def original_for(y,m):
    a=dlog(y,m)
    need((a-A0)%4==0, 'original exponent progression')
    mod=1<<(m-4)
    j=((a-A0)//4)*pow(DA//4,-1,mod)%mod
    need(pow(3,A0+DA*j,1<<m)==y, 'original guard pullback')
    return j,m-4

P=[F(n,35) for n in [13,37,73,127,208,104,52,26]]
need(all(step(P[r])==P[(r+1)%8] for r in range(8)), 'source cycle')
shadow={}; phase={r:[] for r in range(8)}
for d in range(-12,41):
    x=P[0];y=F(363,35)*F(3)**d-1;e=d
    seen={};t=0
    while (y,t%8) not in seen:
        need(t<20000, 'shadow recurrence terminates within declared cap')
        need(not(e==0 and y==x), 'no formal rational-shadow absorption')
        seen[(y,t%8)]=(t,e)
        e += (y.numerator%2)-(x.numerator%2)
        x,y=step(x),step(y);t+=1
    enter,e0=seen[(y,t%8)]
    need(t-enter==8 and e==e0, 'eight-step balanced shadow return')
    shadow[d]={'enter':enter, 'period':8}
    # Recompute two full stabilized circuits, compare every exact state.
    x=P[0];y=F(363,35)*F(3)**d-1;e=d
    states={}
    for t in range(336):
        if t>=320:
            r=t%8
            state=(y,e,y-F(3)**e*x)
            if t<328:
                states[r]=state
                phase[r].append((d,*state))
            else:
                need(state==states[r], 'phase state independent of block count')
            need(x==P[r], 'source phase')
        e += (y.numerator%2)-(x.numerator%2)
        x,y=step(x),step(y)
need(max(s['enter'] for s in shadow.values())==317, 'finite palette maximal entry')

# Exact all-time rational witnesses against finite-palette phase-tree closure.
# In phases 0..3 take source x=0.  Its coefficient exponent can match only
# initial e<=0; each such companion is positive and never reaches 0.
# In phases 4..7 take x=-1.  A companion exponent can match only e>=0.
# For e>0 initial y<-2**e; until e companion even letters it stays below -1.
# Once more than e evens occur the exponent is negative forever.
witnesses=[]
for r, rows in phase.items():
    target=F(0 if r<4 else -1)
    sigma=target-P[r]
    need(sigma.numerator%2==1, 'exit witness is an odd 2-adic unit')
    for d,q,e,D in rows:
        y=q+F(3)**e*sigma
        need((e,D)!=(0,0), 'not initially symbolically absorbed')
        if r<4 and e<=0:
            need(y>0, 'nonpositive exponent companion stays positive')
        if r>=4 and e>0:
            need(y < -2**e, 'positive defect cannot reach -1 at its exponent crossing')
        if r>=4 and e==0:
            need(y != -1, 'zero exponent starts unequal')
    witnesses.append({'r':r,'source':str(target),'sigma':str(sigma)})

# Actual original lifts of every witness for finite parity precision.
# The source and all companions remain finite-palette unpaid for L letters.
lifts=[]
for r in range(8):
    v=320+r; o=4*(v//8)+min(r,4); L=32; M=v+L
    target=F(0 if r<4 else -1)
    sigma=target-P[r]
    sigmod=sigma.numerator*pow(sigma.denominator,-1,1<<L)%(1<<L)
    y=((363+(1<<v)*35*pow(3,-o,1<<M)*sigmod)*pow(35,-1,1<<M))%(1<<M)
    j,jbits=original_for(y,M)
    A=A0+DA*j;N=N0+DN*j
    need(v2((35*y-363)%(1<<M))==v, 'lift exact initial exit')
    source,sbits=native(y,-10,v+L)
    for d in range(-12,41):
        companion,cbits=native(y,-1,v+L,d)
        for t,((a,c),(b,k)) in enumerate(zip(source,companion)):
            need(not (a==d+b and c==k), 'positive lift finite-palette exclusion')
    need(2*(v+L)+1<=N//35,'positive lift clocks inside window')
    # The actual source exit has exact ternary distance o+1 from its center.
    mod3=3**(o+3)
    dif=3**o*(35*pow(3,A,mod3)-363)*pow(2,-v,mod3)%mod3
    need(v3(dif)==o+1, 'retained original ternary valuation')
    lifts.append({'r':r,'v':v,'L':L,'j':j,'jbits':jbits,'v3_sigma':o+1})

# The new phase-six nested odd-run merger. At v=46 mod 8, stabilized d=1
# gives y_v=x_v-1. h=v2(x_v+1); Z=3**(h-1)*(x_v+1)/2**h.
# If Z=7 mod 8, O**h EE and E O**(h-1) EO merge at an odd endpoint.
def make_exit(v,h,z_res,zbits):
    need(v>=46 and v%8==6 and h>=1, 'nested exit parameters')
    o=4*(v//8)+4; M=v+h+zbits; mod=1<<M
    Xres=-1+(1<<h)*z_res
    y=((363+(1<<v)*pow(3,-o,mod)*(35*Xres-52))*pow(35,-1,mod))%mod
    j,jbits=original_for(y,M)
    A=A0+DA*j;N=N0+DN*j
    need(v2((35*y-363)%mod)==v, 'nested exact exit')
    return j,jbits,A,N,y,M,o

nested=[]
for v,h in [(46,1),(46,2),(46,17),(54,5),(70,64),(326,129),(46,512)]:
    zres=7*pow(3,1-h,8)%8
    j,jbits,A,N,y,M,o=make_exit(v,h,zres,3)
    f=v+h+2
    S,sb=native(y,-10,f+1); C,cb=native(y,-1,f+1,1)
    need(''.join('O' if b else 'E' for b in sb[:v]) == ('OOOOEEEE'*(v//8+1))[:v], 'source periodic prefix')
    need(S[v][0]==o, 'source odd count at exit')
    need(C[v][0]+1==S[v][0] and C[v][1]-S[v][1]==-(1<<v), 'phase-six x minus one companion')
    need(sb[v:f]==[1]*h+[0,0], 'nested native source word')
    need(cb[v:f]==[0]+[1]*(h-1)+[0,1], 'nested native companion word')
    need(S[f][0]==C[f][0]+1 and S[f][1]==C[f][1], 'nested affine merger')
    need(sb[f]==1 and cb[f]==1, 'meeting is odd')
    need(N>70*(f+1), 'original-window and no-earlier-rank condition')
    need(A+1<N-3, 'original b1 rank eligibility')
    # Test native word stability on two full original guard lifts.
    for lift in [1,3]:
        yy=pow(3,A+DA*(1<<jbits)*lift,1<<(f+6))
        need(native(yy,-10,f+1)[1]==sb,'nested guard source lift')
        need(native(yy,-1,f+1,1)[1]==cb,'nested guard companion lift')
    nested.append({'v':v,'h':h,'j':j,'jbits':jbits,'terminal_t':f,'companion_original_q':f+1,'N':N})

# Complement (Z=1 mod 4) returns to the same reusable pair with U'<U.
# Strengthened U=6926 mod8192 makes the final source odd.
returns=[]
for v,h in [(46,1),(46,17),(54,64),(326,5)]:
    Ures=6926
    zres=(4*Ures+1)*pow(3,1-h,1<<15)%(1<<15)
    j,jbits,A,N,y,M,o=make_exit(v,h,zres,15)
    f=v+h+14
    S,sb=native(y,-10,f+1); C,cb=native(y,-1,f+1,1)
    need(sb[v:v+h+2]==[1]*h+[0,1], 'complement source transition')
    need(cb[v:v+h+2]==[0]+[1]*(h-1)+[0,0], 'complement companion transition')
    need(''.join('O' if b else 'E' for b in sb[v+h+2:f])=='EEEEEEEOOOEO', 'return source word')
    need(''.join('O' if b else 'E' for b in cb[v+h+2:f])=='EOOOEOEEEEEE', 'return companion word')
    # Equality x=9y+2 represented against the original Y.
    need(S[f][0]==C[f][0]+3, 'pair return coefficient ratio')
    need(S[f][1]==9*C[f][1]+2*(1<<f), 'pair return constant')
    need(sb[f]==1, 'return source odd checkpoint')
    need(N>70*(f+1), 'return within original window')
    returns.append({'v':v,'h':h,'j':j,'jbits':jbits,'terminal_t':f})
for U in [2830,6926,2830+4096*11]:
    x,y=9*U+2,U
    wx=[];wy=[]
    for _ in range(12):
        wx.append('O' if x%2 else 'E');wy.append('O' if y%2 else 'E')
        x=(3*x+1)//2 if x%2 else x//2
        y=(3*y+1)//2 if y%2 else y//2
    up=(81*U+146)//4096
    need((81*U+146)%4096==0 and x==9*up+2 and y==up, 'literal return calibration')
    need(1<=up<U, 'strict integer return parameter descent')
    need(''.join(wx)=='EEEEEEEOOOEO' and ''.join(wy)=='EOOOEOEEEEEE', 'return word calibration')
# The invariant U=2 mod3 and h=v3(4U+1)>=1 survives the return with new h=2.
for U in [2830+4096*t for t in range(1,100,3)]:
    # Select the correct CRT coset rather than assuming a binary representative.
    if U%3 != 2:
        continue
    up=(81*U+146)//4096
    need(up%3==2 and v3(4*up+1)==2, 'return ternary state')

# Native control cycles. Their full components are preserved, not absorbed.
cycles=[(3,-1,[5,7,10]),(3,-1,[17,25,37,55,82,41,61,91,136,68,34]),
        (5,1,[13,33,83,208,104,52,26]),(5,1,[17,43,108,54,27,68,34])]
for a,b,cycle in cycles:
    need(all(((a*x+b)//2 if x%2 else x//2)==cycle[(i+1)%len(cycle)] for i,x in enumerate(cycle)), 'complete native control cycle')
    need(1 not in cycle, 'positive surviving control component')
need((3*3+1)//2%2==1 and (3*3-1)//2%2==0 and (5*3+1)//2%2==0, 'literal original OO discriminator')
OUT.write_text(json.dumps({'checks':count,'shadow_max_entry':317,'witnesses':witnesses,'positive_lifts':lifts,'nested_mergers':nested,'contracting_returns':returns},indent=2)+'\n')
print(json.dumps({'checks':count,'shadow_max_entry':317,'rational_witnesses':len(witnesses),'positive_lifts':len(lifts),'nested_mergers':len(nested),'contracting_returns':len(returns)}))
