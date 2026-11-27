"""First acquisition test: ordinary exits from the 47-state repaired atlas."""
from fractions import Fraction as F
from collections import deque
from math import gcd,lcm
from pathlib import Path
import sys
import json
R=Path(sys.argv[1])
raw=json.loads((R/'atlas.json').read_text());states={tuple(map(F,s)) for s in raw['states_exact']};G=(F(17,36),F(-95,36));A='1110110'
def edge(s):
    a,b=s;D=lcm(a.denominator,b.denominator);AA=int(a*D);B=int(b*D)
    for i in (0,1):
        for j in (0,1):
            if (j*D-AA*i-B)%gcd(2*AA,2*D):continue
            aa=a*F(3**j,3**i);bb=(3**j*b+j-aa*i)/2
            yield (aa,bb),str(i),str(j)
def need(c,m):
    if not c:raise ValueError(m)
def T(n):return (3*n+1)//2 if n%2 else n//2
def d(n):return ((n+1)&-(n+1)).bit_length()-1
def J(n):return (1<<d(n))*((n+1)>>d(n))**9
def fullD(n):
    xx=n;ans=0
    for t in range(15*(n+1).bit_length()+1):ans=max(ans,3*d(xx)-2*t);xx=T(xx)
    return ans
paths={G:('','')};todo=deque([G]);exits=[]
while todo:
    s=todo.popleft();wx,wy=paths[s]
    for nxt,i,j in edge(s):
        if nxt not in states:exits.append((wx+i,wy+j,nxt))
        elif nxt not in paths:paths[nxt]=(wx+i,wy+j);todo.append(nxt)
rows=[]
for wx,wy,nxt in sorted(exits,key=lambda r:len(r[0])):
    pad=12;w=A*(2+pad)+wx;P,C=1,0
    for t,b in enumerate(w):
        if b=='1':P*=3;C=3*C+(1<<t)
    M=1<<len(w);res=(-C*pow(P,-1,M))%M
    found=None
    for high in range(4,2052):
        n=res+high*M;Z=n+1
        if n%3!=0:continue
        if (459*Z-312)%1024:continue
        m=(459*Z-312)//1024-1;xs=[n];ys=[m]
        for _ in range(14+7*pad):xs.append(T(xs[-1]))
        for _ in range(6+7*pad):ys.append(T(ys[-1]))
        x,y=xs[-1],ys[-1];ok=True
        for i,j in zip(wx,wy):
            if x%2!=int(i) or y%2!=int(j):ok=False;break
            x=T(x);y=T(y);xs.append(x);ys.append(y)
        if not ok:continue
        need(y==nxt[0]*x+nxt[1],'actual exit state')
        if m<=0 or J(m)>=J(n):continue
        if fullD(n)!=9:continue
        floor=all(J(z)>=J(n) for z in xs)
        if not floor:continue
        def ancestor(z):
            zz=z+1;k=0
            while zz%3==0:zz//=3;k+=1
            return (zz<<k)-1
        if not all(J(ancestor(z))>=J(n) for z in xs):continue
        found=dict(n=str(n),m=str(m),input_path=wx,source_path=wy,input_clock=len(xs)-1,source_clock=len(ys)-1,
                   exit_state=list(map(str,nxt)),D_n=9,D_m=fullD(m),floor_through_exit=True,entire_odd_ancestor_floor=True,three_divisible=True)
        break
    if found:rows.append(found)
    if len(rows)>=6:break
result=dict(total_states=len(states),reachable=len(paths),outgoing_exit_edges=len(exits),fixtures=rows)
(R/'boundary.json').write_text(json.dumps(result,indent=2)+'\n')
need(rows,'an ordinary pd finite-floor exit was found')
print(json.dumps(result,indent=2))
