"""Exact native loop, its eight first exits, and unchanged-source departure."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
from core import need,T,val
from runtime import step,RETURN_WORD,word_map
from runtime import OUT
loop='00000011';start=(-4,1)
def pair_word(word):
    st=start;other=''
    for ch in word:
        p=int(ch);other+=str(p^(st[1]&1));st=step(st,p)
    return st,other
end,other=pair_word(loop)
a,b,h=word_map(map(int,loop));aa,bb,hh=word_map(map(int,other))
need(end==start and (a,b,h)==(9,320,256),'exact source return')
need((aa,bb,hh)==(9,7,256),'exact companion return')
need((h-a)*F(320,247)==b and (hh-aa)*F(7,247)==bb,
     'positive rational centers')
# Each fixed point follows its asserted native rational word.
for x,w in ((F(320,247),loop),(F(7,247),other)):
    initial=x
    for ch in w:
        need(x.numerator&1==int(ch),'native rational center parity')
        x=(3*x+1)/2 if int(ch) else x/2
    need(x==initial,'rational center cycle')
exits=[]
for i,ch in enumerate(loop):
    word=loop[:i]+str(1-int(ch));st,ow=pair_word(word)
    # The first-branch guard has exactly one source residue modulo 2^len(word).
    residues=[]
    for r in range(1<<len(word)):
        x=r;got=''
        for _ in word:got+=str(x&1);x=T(x)
        if got==word:residues.append(r)
    need(len(residues)==1,'one native dyadic exit cylinder')
    # Construct an actual positive integer pair satisfying both its 81 relation
    # and the binary exit cylinder; no selected lift replaces the fixed original.
    mod=1<<len(word);r=residues[0]
    x=r+mod*((-1-r)*pow(mod,-1,81)%81)+81*mod
    z=(x+1)//81;xx,zz=x,z
    for p,q in zip(word,ow):
        need(xx&1==int(p) and zz&1==int(q),'native paired exit witness')
        xx,zz=T(xx),T(zz)
    e,c=st;u,v=3**max(-e,0),3**max(e,0)
    need(u*zz==v*xx+c,'literal exit relation')
    exits.append(dict(word=word,state=st,companion_word=ow,residue=r,
                      modulus=mod,witness=[x,z],endpoint=[xx,zz]))
row=next(r for r in json.loads((OUT/'exit_panel.json').read_text()) if r['exit']=='010')
bits=RETURN_WORD+row['bits'];A=row['A'];L=len(bits)
need(A>L+4,'both actual trajectories remain preterminal throughout window')
mod=1<<(L+64);x=(pow(3,A,mod)-10)%mod
for t in range(1192):
    need(x&1==int(bits[t]),'unchanged source replay');x=T(x)
r=val(abs(247*x-320),2)
need(r<L+64-1192,'exact center valuation')
need(r==10 and bits[1192:1203]==loop+'001','one return followed by EEO exit')
need(pair_word('001')[0]==(-4,10),'return to negative-ten chart')
out=dict(loop=loop,companion_word=other,source_map=[a,b,h],companion_map=[aa,bb,hh],
         centers=[[320,247],[7,247]],exits=exits,
         actual=dict(j=row['j'],clock=1192,valuation=r,loops=r//8,
                     exit='001',exit_clock=1203,state=[-4,10]))
(OUT/'positive_loop.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
