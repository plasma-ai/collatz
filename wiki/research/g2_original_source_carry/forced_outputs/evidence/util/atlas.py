"""Literal deep-run atlas repair with one unchanged paid source per fixture."""
from fractions import Fraction as F
from pathlib import Path
import sys
import json
A,B='1110110','1101110';ga,gb='0111110','1100111'
G=(F(17,36),F(-95,36))
# Source y=a*x+b, input x. Every path starts/ends at G.
odd_out=('110011','101010');odd_back=('1100000000001110111110','0100001111110111000100')
even_out=('111001000','010111101');even_back=('001111110110','111101000010')

def need(c,m):
    if not c:raise ValueError(m)
def T(n):return (3*n+1)//2 if n%2 else n//2
def branch(w):
    p,c=1,0
    for j,b in enumerate(w):
        if b=='1':p*=3;c=3*c+(1<<j)
    return p,c,1<<len(w)
def d(n):return ((n+1)&-(n+1)).bit_length()-1
def J(n):return (1<<d(n))*((n+1)>>d(n))**9
def formal(pair):
    s=G;seen={s}
    for i,j in zip(*pair):
        a,b=s;aa=a*F(3**int(j),3**int(i));bb=(3**int(j)*b+int(j)-aa*int(i))/2
        s=(aa,bb);seen.add(s)
    return s,seen

def circuit(kind,length):
    go,back=(odd_out,odd_back) if kind=='odd' else (even_out,even_back)
    ch='1' if kind=='odd' else '0'
    return (go[0]+ch*length+back[0],go[1]+ch*length+back[1])
Fset={G}
for pair in [(A,ga),(B,gb),circuit('odd',1),circuit('even',1)]:
    end,states=formal(pair);need(end==G,'exact G return');Fset.update(states)
for j,(pair,target) in enumerate([(odd_out,(F(17,108),F(-91,108))),(even_out,(F(17,4),F(0))) ]):
    need(formal(pair)[0]==target,'reset identity')

def realize_pair(sched, pad=0):
    ix,sy='',''
    for kind,length in sched:
        pair=circuit(kind,length);ix+=pair[0];sy+=pair[1]
    # A final guarded GE block gives a known return and two future binary bits.
    ix+=A;sy+=ga
    wp=A*(2+pad)+ix;P,C,Q=branch(wp);res=(-C*pow(P,-1,Q))%Q
    for k in range(4,8):
        n=res+k*Q;Z=n+1;num=459*Z-312
        need(num%1024==0,'original price formula integral')
        m=num//1024-1;x=n;y=m
        for _ in range(14+7*pad):x=T(x)
        for _ in range(6+7*pad):y=T(y)
        states=set();s=G;okay=True
        for i,j in zip(ix,sy):
            if x%2!=int(i) or y%2!=int(j):okay=False;break
            need(y==s[0]*x+s[1],'actual full affine coordinates')
            need(s in Fset,'whole programmed finite state set')
            states.add(s);a,b=s;aa=a*F(3**int(j),3**int(i));s=(aa,(3**int(j)*b+int(j)-aa*int(i))/2)
            x=T(x);y=T(y)
        if okay:
            need(J(m)<J(n),'entire original payment')

            def full_D(v):
                ans=0;xx=v
                for t in range(15*(v+1).bit_length()+1):ans=max(ans,3*d(xx)-2*t);xx=T(xx)
                return ans
            xx=n;floor=True;first_drop=None
            for t in range(len(wp)+1):
                if J(xx)<J(n):floor=False;first_drop=t;break
                xx=T(xx)
            return dict(schedule=sched,pad=pad,n=str(n),m=str(m),input_end=14+7*pad+len(ix),source_end=6+7*pad+len(sy),
                        D_n=full_D(n),D_m=full_D(m),forward_floor=floor,first_drop=first_drop,
                        source_depth=d(m),input_depth=d(n),states=len(states),end_input=str(x),end_source=str(y))
    raise ValueError('no positive simultaneous original')
rows=[]
for ell in [0,1,2,5,20,64]:
    rows.append(realize_pair([('odd',ell),('even',ell)]))
rows.append(realize_pair([('odd',64),('even',33),('odd',17),('even',80),('odd',5)]))
buffered=[realize_pair([('odd',ell),('even',ell)],ell+8) for ell in [5,20,64,128]]
ans=dict(buffered=buffered,states=len(Fset),D_loss=5*len(Fset),rows=rows,states_exact=[list(map(str,s)) for s in sorted(Fset)])
(Path(sys.argv[1])/'atlas.json').write_text(json.dumps(ans,indent=2)+'\n')
print('buffered',json.dumps([{k:r[k] for k in ['pad','D_n','D_m','forward_floor','first_drop','input_end','source_end']} for r in buffered],indent=2))
print(json.dumps(dict(states=len(Fset),D_loss=5*len(Fset),fixtures=len(rows),bits=[int(r['n']).bit_length() for r in rows],
                     clocks=[(r['input_end'],r['source_end']) for r in rows]),indent=2))
