"""Uniform EOO waiting fold, all first exits, and native integer lifts."""
from pathlib import Path
import json,sys
from core import T,need,val
from runtime import step,retained_profile,word_map,residue,RETURN_WORD
from runtime import OUT
late=json.loads((OUT/'actual_late.json').read_text())
prefix=RETURN_WORD+late['bits'][:128]
tail=late['bits'][128:]
need(len(prefix)==767 and len(tail)==135,'compressed split')
base=retained_profile()
for p in late['bits'][:128]:base={d:step(st,int(p)) for d,st in base.items()}
need(base[31]==(3,263),'waiting state')
print('offset3 state at loop base',base[3])
st=(3,263)
for p in '011':st=step(st,int(p))
need(st==(3,263),'EOO exact state return')
exits={}
for w in ('1','00','010'):
    st=(3,263)
    for p in w:st=step(st,int(p))
    exits[w]=st
need(exits=={'1':(2,127),'00':(5,593),'010':(3,92)},'complete first exits')
N0,DN=181549864782,188286357654
A0,DA=2*N0//3+2,2*DN//3

def lift(w):
    r,M=residue(map(int,w));target=(r+10)%M
    cur,g=pow(3,A0,M),pow(3,DA,M);j=0
    need((cur-target)%16==0,'whole source exponent coset')
    for i in range(len(w)-4):
        if ((cur-target)>>(i+4))&1:
            j+=1<<i;cur=cur*g%M
        g=g*g%M
    need(cur==target,'native exponent lift')
    return j

def nativeword(x,L):
    w=''
    for _ in range(L):w+=str(x&1);x=T(x)
    return w

rows=[]
for s in [0,1,2,3,4,8,16,32,128]:
    w=prefix+'011'*s+tail;L=len(w);j=lift(w)
    N=N0+DN*j;A=A0+DA*j;M=1<<L
    need(nativeword((pow(3,A,M)-10)%M,L)==w,'actual source word')
    v=nativeword((pow(3,A+31,M)-1)%M,L)
    a,b,h=word_map(map(int,w));c,e,g=word_map(map(int,v))
    need(a==3**31*c and b-10*a==e-c and h==g,'whole native affine merger')
    need(A+31<=N-2 and N>30,'same original rank price')
    if s==0:need(j==json.loads((OUT/'symbolic_source.json').read_text())['j'],'same rejected original retained')
    rows.append(dict(s=s,length=L,j=j,j_period_exponent=L-4,
                     reserve=75+2*s,source_odds=w.count('1'),donor_odds=v.count('1'),
                     donor_word=v))
out=dict(loop='011',state=(3,263),prefix=prefix,tail=tail,exits=exits,
         certificates=rows)
(OUT/'folded_return.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'exits':exits,'rows':[{k:v for k,v in r.items() if k not in ('j','donor_word')} for r in rows]},indent=2))
