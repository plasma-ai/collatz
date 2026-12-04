"""Literal first test for a linear natural series with a terminal gate."""
from pathlib import Path
import json

D=Path(__file__).resolve().parents[1] / 'output'
D.mkdir(exist_ok=True)

def require(c,msg):
    if not c:raise ValueError(msg)

def S(n):
    z=3*n+1
    return z//(z & -z)

def f(n):
    if n==1:return 0
    w=bin(n)[2:]
    return 1+(len(w) if w.count('1')%2==0 else 0)

out=[]
for t in range(1,11):
    count=0;lo=0;hi=None;witness=None
    for mask in range(2**t):
        word='101'+''.join('1001' if (mask>>j)&1 else '0110' for j in range(t))+'11'
        y=int(word[::-1],2)
        require(y%2 and y%3 and f(y)==len(word)+1,'target gates')
        if y%27!=26:continue
        n=(4*y-5)//9
        require(n>1 and n%2 and n%3 and S(S(n))==y,'literal two-unit path')
        require(n.bit_length()<y.bit_length(),'strict shortening')
        delta=f(n)-f(y)
        require(delta<0,'terminal-gated linear failure')
        count+=1;lo=min(lo,delta);hi=delta if hi is None else max(hi,delta)
        if witness is None:
            witness={'source':str(n),'middle':str(S(n)),'target':str(y),
                     'readouts':[f(n),f(S(n)),f(y)]}
    if count:out.append({'t':t,'count':count,'min_drop':lo,'max_drop':hi,'witness':witness})
require(out,'nonempty family')
(D/'linear_gate_lift.json').write_text(json.dumps(out,indent=2)+'\n')
print(out[:3],flush=True)
