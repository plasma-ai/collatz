"""Exact first tests for the all-length suffix proof and entry-height bound.

No floating-point surrogate is used for the logarithmic height inequality:
each all-one run has y+1=3^h*v and z+1=2^h*v with integer v>=1.
The real-power consequence is proved in the report, not certified numerically.
"""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import sys
from entry_states import BLOCKS, states, literal, greedy, H, cross_bounds

fails=[];checks=0
def need(p,msg):
    global checks
    checks+=1
    if not p:fails.append(msg)

def odd_path(n,a=3,c=1):
    path=[n];exps=[]
    while path[-1]!=1:
        v=a*path[-1]+c;e=0
        while v%2==0:v//=2;e+=1
        exps.append(e);path.append(v)
        if len(path)>10000:raise RuntimeError('unresolved test path')
    return path,exps

def inspect_prefix(y,rev):
    x=y;Q=F(1);runs=[];r=0;start=x;h=0
    for b in rev:
        z=(2**b*x-1)//3
        need(2**b*x-1==3*z and z>0 and z%2==1,'ordinary inverse')
        Q*=F(3,2**b)
        need(Q*z<=y,'positive affine price bound')
        if b==1:h+=1
        else:
            need((start+1)%3**h==0,'all-one exact ternary divisibility')
            v=(start+1)//3**h
            need(v>=1 and x+1==2**h*v,'all-one exact height factor')
            runs.append((h,v));r+=1
            need(z>=x,'non-one ternary inverse does not decrease height')
            start=z;h=0
        x=z
    need((start+1)%3**h==0,'final all-one divisibility')
    v=(start+1)//3**h
    need(v>=1 and x+1==2**h*v,'final all-one height factor')
    runs.append((h,v))
    return dict(target=y,source=x,non_one_steps=r,Q=str(Q),runs=runs)

# Replay all 29 strict finite maxima through the new exact suffix factorization.
data=json.loads(Path(sys.argv[1]).read_text())
factored=[]
for row in data['strict_increases']:
    n=row['n'];end=row['x'];source=row['later'][2]
    path=row['competitor_path'];odds=[v for v in path if v%2]
    entry=odds[-6]  # exactly five accelerated odd steps remain
    word=[];x=entry
    while x!=end:
        v=3*x+1;b=0
        while v%2==0:v//=2;b+=1
        word.append(b);x=v
    need(len(word)==5,'five-odd suffix')
    s=sum(word)-7;d=entry-2**s*n
    need(s>=0 and isinstance(d,int) and d>=0,'nonnegative suffix slope and carry')
    need(F(d,2**s)<=H,'head carry window')
    exps=[];x=source
    while x!=entry:
        v=3*x+1;b=0
        while v%2==0:v//=2;b+=1
        exps.append(b);x=v
    need(literal(source,tuple(exps)+tuple(word))==end,'unchanged whole witness')
    Qpref=F(3**len(exps),2**sum(exps))
    need(Qpref/2**s>F(3**row['origin'][0],2**row['origin'][1]),
         'strictly exceeds whole optimal original entry')
    desc=inspect_prefix(entry,tuple(reversed(exps)))
    factored.append(dict(m=row['m'],s=s,d=d,Qpref=str(Qpref),prefix=desc))

# The fully paid 729/512 construction must be recovered, not missed by a cap.
a=BLOCKS[1];st,_=states(a)
need((2,1) in st,'inherited mixed rewrite state retained')
q,z,rev=greedy(4*12379+1)
need(z==5151 and q==F(19683,2048),'mixed witness entire inverse prefix')
need(q/F(4)/F(27,16)==F(729,512),'mixed witness price factored')

# Outside GE the suffix statement is false; the bounded offset premise matters.
path27,a27=odd_path(27)
need(len(a27)==41 and sum(a27)==70,'27 complete odd history')
need(literal(1,(2,)*41)==1 and literal(27,a27)==1,'equal-odd endpoint control')
need(sum(a27)<82,'strictly shorter competitor outside GE')
s=0;cross=None
for i,b in enumerate(reversed(a27)):
    old=s;s+=b-2
    if s<0 and cross is None:
        y=path27[-1-i];d=y-2**old
        cross=dict(reverse_step=i+1,previous_s=old,previous_d=d,b=b,new_s=s)
        need(old==0 and b==1 and d>=4 and d%2==0 and d%3==1,
             'first crossing obstruction is exact')
need(cross is not None,'outside-GE crossing exists')

# Native controls identify exactly which part of the height/price proof changes.
need((3*5-1)//2==7 and (3*7-1)//4==5,'positive signed cycle')
need(F(9,8)*5>5,'positive-affine price bound fails on signed cycle')
need((3*1-1)//2==1,'signed all-one cycle at height y-1=0')
need((5*7+1)//4==9 and F(5,4)*7<=9,'native quinary ancestor and price')
need(7<9,'quinary exponent two decreases height')

print(json.dumps(dict(checks=checks,head_bound=str(H),cross_bounds=[str(x) for x in cross_bounds],
                     strict_maximum_factorizations=factored,outside_GE_crossing=cross,
                     control_prices=dict(signed_cycle='9/8',quinary_ancestor='5/4'),failures=fails),indent=2))
raise SystemExit(bool(fails))
