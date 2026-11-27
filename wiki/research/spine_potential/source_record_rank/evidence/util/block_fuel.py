"""Exact first tests for repeated affine record blocks and switching fuel."""
from pathlib import Path
import json

def need(ok,why):
 if not ok: raise RuntimeError(why)
def T(n,a=3,c=1):return (a*n+c)//2 if n&1 else n//2
def v2(n):
 need(n!=0,"zero valuation")
 return (abs(n)&-abs(n)).bit_length()-1
def apply(n,w,a=3,c=1):
 x=n;path=[x]
 for b in w:
  need((x&1)==int(b),(n,w,x,b));x=T(x,a,c);path.append(x)
 return x,path
def affine(w):
 A,D,b=1,1,0
 for bit in w:
  if bit=="1":A,b=3*A,3*b+D
  D*=2
 return A,D,b
def record(n,w):
 z,path=apply(n,w)
 need(z>n and max(path[:-1])<=n,(n,w,path))
 return z
# A=1 is every odd first record; B=011 is every input n=6 mod8.
need(affine("1")== (3,2,1),"A matrix")
need(affine("011")== (9,8,10),"B matrix")
for n in range(1,8193,2):record(n,"1")
for n in range(6,8193,8):record(n,"011")
# The actual positive sources support unbounded B-fuel injection after one A edge.
rows=[]
for r in [1,2,3,4,6,10,21,32,64,127]:
 for q in [1,5,9,13,17]:
  n=(1<<(3*r+1))*q-7
  need(n>0 and v2(n+1)==1,"initial A fuel")
  x=record(n,"1")
  need(v2(x+10)==3*r,"new B fuel")
  for j in range(r):
   need(v2(x+10)==3*(r-j),"B fuel depletion")
   x=record(x,"011")
  need(x==3*9**r*q-10,"complete B packet")
  need(v2(x+1)==1,"following A run exact length one")
  z=record(x,"1")
  need(z+10==9*(9**r*q-1)//2,"switch recurrence")
  rows.append(dict(r=r,q=q,n=n,end=z,next_B_fuel=v2(z+10),source_bits=n.bit_length()))
# For q=1 the next B budget is exactly logarithmic in r.
for row in rows:
 if row["q"]==1:
  need(row["next_B_fuel"]==2+v2(row["r"]),"LTE recharge q=1")
# Given any next packet length s, a new original odd unit realizes it exactly.
crt=[]
for r in range(1,13):
 for s in range(1,13):
  mod=1<<(3*s+2)
  # enforce v2(9^r q-1)=3s+1, so following B-fuel=3s.
  q=((1+(1<<(3*s+1)))*pow(pow(9,r,mod),-1,mod))%mod
  need(q>0 and q%4==1,"exact positive q guard")
  n=(1<<(3*r+1))*q-7
  x=record(n,"1")
  for _ in range(r):x=record(x,"011")
  x=record(x,"1")
  need(v2(x+10)==3*s,"prescribed second packet")
  for _ in range(s):x=record(x,"011")
  crt.append(dict(r=r,s=s,q=q,n=n,last=x))
# Complete finite S graph, restricted to the two exact expanding edge types.
# No unbounded endpoint or trajectory is declared completed by a cap.
N=262144
length=[0]*(N+1)
# A/B endpoints increase, so reverse physical order gives complete in-window chain lengths.
for n in range(N,0,-1):
 z=(3*n+1)//2 if n&1 else (9*n+10)//8 if n%8==6 else 0
 length[n]=0 if z==0 else 1+(length[z] if z<=N else 0)
# Above-window tails are separately followed until an actual forbidden A/B input.
# All tested sources complete, or an explicit error occurs.
best=(0,0,0)
for n in range(1,65537):
 x=n; t=0; blocks=0
 while (x&1) or x%8==6:
  if x&1:x=(3*x+1)//2;t+=1
  else:x=(9*x+10)//8;t+=3
  blocks+=1
  if blocks>100000:raise RuntimeError(("unresolved restricted path",n,x))
 if t>best[0]:best=(t,n,x)
# Native controls: B does not even supply the same first-record assertion.
controls=[]
for a,c in [(3,-1),(5,1)]:
 for n in [6,14,62]:
  x=n;path=[x];valid=True
  for b in "011":
   if x%2!=int(b):valid=False;break
   x=T(x,a,c);path.append(x)
  controls.append(dict(a=a,c=c,n=n,valid=valid,path=path,
       record=valid and x>n and max(path[:-1])<=n))
report=dict(infinite_family_tests=rows,prescribed_next_packet_tests=crt,
 completed_two_edge_sources=65536,longest_steps_source_terminal=best,
 controls=controls)
(Path(__file__).resolve().parent.parent / "output" / "block_fuel.json").write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps(dict(lift_cases=len(rows),crt_cases=len(crt),source_count=65536,longest=best,controls=controls),indent=2))
