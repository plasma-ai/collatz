"""Exact replay of whole-language forcing graphs, original prices, and controls.
Finite realizers calibrate the algebra; only whole-language hypotheses transfer full D.
"""
from fractions import Fraction as F
from pathlib import Path
import sys
import random,json
OUT=Path(sys.argv[1])
def need(c,msg):
    if not c: raise ValueError(msg)
def step(n,q=3,c=1): return (q*n+c)//2 if n%2 else n//2
def iterate(n,t):
    for _ in range(t): n=step(n)
    return n
def depth(n): return ((n+1)&-(n+1)).bit_length()-1
def J(n):
    d=depth(n); return (1<<d)*((n+1)>>d)**9
def branch(w,q=3,c=1):
    # Native x coordinates, with native odd map (q*x+c)/2.
    P,C,Q=1,0,1
    for b in w:
        if b=='1': P,C=q*P,q*C+c*Q
        Q*=2
    return F(P,Q),F(C,Q)
def shifted(w):
    a,b=branch(w);return a,b+1-a
def compose(f,g): return f[0]*g[0],f[0]*g[1]+f[1]
def realize(w,high=1):
    a,b=branch(w); L=len(w); Q=1<<L; P=int(a*Q); C=int(b*Q)
    return (-C*pow(P,-1,Q))%Q+high*Q
def trace(n,w):
    for b in w:
        need(n>0 and n%2==int(b),'literal guard')
        n=step(n)
    return n
def full_D(n):
    # The universal cutoff follows from 243<256 as proved with the depth witnesses.
    ans=0;x=n
    for t in range(15*(n+1).bit_length()+1):
        ans=max(ans,3*depth(x)-2*t);x=step(x)
    return ans

rng=random.Random(37149)
A,B='1110110','1101110'
G=(F(17,36),F(-19,9));H=(F(91,36),F(10,9))
outG={A:'0111110',B:'1100111'};outH={A:'1110011',B:'0111110'}
for g,out in [(G,outG),(H,outH)]:
    for w in [A,B]: need(compose(g,shifted(w))==compose(shifted(out[w]),g),'GE formal identity')
rows=[]
for first in [A,B]:
    for second in [A,B]:
        for trial in range(4):
            labels=[first,second]+[rng.choice([A,B]) for _ in range(120)]
            w=''.join(labels);n=realize(w,rng.getrandbits(20)+1);Z=n+1
            g,out=(H,outH) if (first,second)==(A,B) else (G,outG)
            X=iterate(n,7)+1; Y=g[0]*X+g[1]
            need(Y.denominator==1 and Y>1,'GE output positive integral')
            raw=int(Y)-1
            skip=1 if out[second][0]=='0' else 0
            m=iterate(raw,skip);expected=''.join(out[v] for v in labels[1:-1])[skip:]
            trace(m,expected)
            need(J(m)<J(n),'GE original price')
            need(depth(m)==(2 if (first,second)==(B,B) else 5),'GE source depth')
            numer={(A,A):(459,-312,1024),(B,A):(459,-244,1024),
                   (A,B):(2457,2456,1024),(B,B):(459,-756,512)}[(first,second)]
            aa,bb,dd=numer;need(dd*(m+1)==aa*Z+bb,'original GE formula')
            rows.append(dict(first=first,second=second,n=str(n),m=str(m),source_depth=depth(m),
                             price=str(F(J(m),J(n))),native_checked=len(expected),
                             D_n=full_D(n) if trial==0 else None,D_m=full_D(m) if trial==0 else None))
# All four pair guards give the paid formulas at their smallest positive native realizers too.
small=[]
for first in [A,B]:
    for second in [A,B]:
        n=realize(first+second,0);Z=n+1
        aa,bb,dd={(A,A):(459,-312,1024),(B,A):(459,-244,1024),
                 (A,B):(2457,2456,1024),(B,B):(459,-756,512)}[(first,second)]
        need((aa*Z+bb)%dd==0,'small source integrality');m=(aa*Z+bb)//dd-1
        need(m>0 and J(m)<J(n),'small original price')
        small.append(dict(first=first,second=second,n=n,m=m,depth_n=depth(n),depth_m=depth(m),price=str(F(J(m),J(n)))))
# Recalibrate the source omitted in a proposed heuristic: L4936's p, not its stripped M.
ij=[]
for k in range(1,19):
    labs=['110']*k+['101','110']+[rng.choice(['110','101']) for _ in range(150)]
    n=realize(''.join(labs),rng.getrandbits(16)+1);Z=n+1
    V=F(5,6)*F(9,8)**k*(Z+4)-1
    need(V.denominator==1,'p integral');p=int(V)-1
    Horig=F(5,2)*Z+6;need(Horig.denominator==1,'H integral')
    need(iterate(p,1)==iterate(int(Horig)-1,3*k+1),'p joins H at stated clock')
    need((J(p)<J(n))==(k<=17),'exact delay wall')
    expected=''.join('110' if w=='110' else '011' for w in labs[:-1])
    trace(int(Horig)-1,expected)
    # p first native step leads to H at clock 3k+1.
    trace(p,'1'+expected[3*k+1:])
    ij.append(dict(k=k,paid=k<=17,source_depth=depth(p),native_checked=len(expected)-3*k,n=str(n),p=str(p)))
# Tiny dyadic graph for the third separately required alphabet.
C,E='11110111000','11110110100';Q=(F(1,64),F(-267,4));outQ={C:'00111101110',E:'01101100111'}
for w in [C,E]: need(compose(Q,shifted(w))==compose(shifted(outQ[w]),Q),'B2187 identity')
big=[]
for first in [C,E]:
    for trial in range(4):
        labs=[first]+[rng.choice([C,E]) for _ in range(80)]
        n=realize(''.join(labs),rng.getrandbits(16)+1);Z=n+1
        Y=Q[0]*Z+Q[1];need(Y.denominator==1 and Y>1,'B2187 graph origin')
        skip=2 if first==C else 1;m=iterate(int(Y)-1,skip)
        trace(m,''.join(outQ[w] for w in labs[:-1])[skip:]);need(J(m)<J(n),'B2187 price')
        formula=F(Z-4080,256) if first==C else F(Z-4208,128)
        need(m+1==formula,'B2187 original formula')
        big.append(dict(first=first,n=str(n),m=str(m),depth_n=depth(n),depth_m=depth(m),
                        D_n=full_D(n) if trial==0 else None,D_m=full_D(m) if trial==0 else None))
small_exits=[]
for n in [1647,2031,3695,4079]:
    x=n; valid=0
    for _ in range(100):
        bits=''
        for j in range(11): bits+=str(x%2);x=step(x)
        if bits not in (C,E):break
        valid+=1
    need(valid<100,'small exception exits')
    small_exits.append(dict(n=n,valid_blocks=valid,first_invalid=bits))
# Six native control cycles, exactly closed, and native graph residuals.
controls=[]
for q,c,seed in [(3,-1,1),(3,-1,5),(3,-1,17),(5,1,1),(5,1,13),(5,1,17)]:
    seen={};x=seed;seq=[]
    while x not in seen:
        seen[x]=len(seq);seq.append(x);x=step(x,q,c)
        need(len(seq)<1000,'cycle cutoff')
    need(x==seed,'control closed from seed')
    controls.append(dict(q=q,c=c,cycle=seq,word=''.join(str(y%2) for y in seq)))
residuals=[]
# Compare unchanged native graph x -> a*x+(a+b-1) against each map's literal word algebra.
for name,g,out,alphabet in [('GE_G',G,outG,[A,B]),('GE_H',H,outH,[A,B]),('B2187',Q,outQ,[C,E])]:
    gx=(g[0],g[0]+g[1]-1)
    for q,c in [(3,1),(3,-1),(5,1)]:
        for w in alphabet:
            lhs=compose(gx,branch(w,q,c));rhs=compose(branch(out[w],q,c),gx)
            diff=(lhs[0]-rhs[0],lhs[1]-rhs[1])
            need((diff==(0,0))==(q==3 and c==1),'native arithmetic distinguishes control')
            residuals.append(dict(graph=name,q=q,c=c,input=w,residual=list(map(str,diff))))
ans=dict(GE=rows,GE_small=small,IJ=ij,B2187=big,B2187_small_exits=small_exits,controls=controls,residuals=residuals)
(OUT/'forced.json').write_text(json.dumps(ans,indent=2)+'\n')
print(json.dumps(dict(GE_fixtures=len(rows),GE_small=small,IJ_paid=17,IJ_unpaid=1,B2187_fixtures=len(big),B2187_small_exits=small_exits,
                     control_lengths=[len(r['cycle']) for r in controls],residuals=residuals),indent=2))
