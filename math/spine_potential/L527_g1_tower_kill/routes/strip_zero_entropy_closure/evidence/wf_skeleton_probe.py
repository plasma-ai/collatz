#!/usr/bin/env python3
from decimal import Decimal,getcontext
from pathlib import Path
getcontext().prec=80
L=Decimal(3).ln()/Decimal(2).ln()

def bitstream(i):return i.bit_count()&1

def choose_g(j):
 x=(Decimal(j)-4)/(Decimal(3)-L)
 c=max(0,int(x))
 return min(range(max(0,c-2),c+4),key=lambda z:abs(Decimal(z)-x))

def build(J,coded):
 word=bytearray([1]);stage=[0]; T3=3;T2=2;stream_i=0
 ends={}; rec=[]; margins=[]
 for j in range(4,J+1):
  gj=choose_g(j)
  for cyc in range(j):
   gap=[0,0]
   for _ in range(gj):
    b=bitstream(stream_i) if coded else 0;stream_i+=1
    gap.extend((1,0,0) if b==0 else (0,1,0))
   gap.extend((0,0))
   for b in gap:
    word.append(b);stage.append(j)
    if b:T3*=3
    T2*=2
   d=0
   while T3<T2:
    word.append(1);stage.append(j);T3*=3;T2*=2;d+=1
   assert d>=1 and T3>=T2 and 2*T3<3*T2
   rec.append((j,cyc,gj,d,len(word),T3,T2))
  ends[j]=len(word)
 return bytes(word),stage,ends,rec

def cmpform(x,y):
 # compare a*lambda-b for x=(a,b), y=(c,d) by 3^(a-c) ? 2^(b-d)
 a,b=x;c,d=y; A=a-c;B=b-d
 left=pow(3,max(A,0))*pow(2,max(-B,0));right=pow(3,max(-A,0))*pow(2,max(B,0))
 return (left>right)-(left<right)
def excess_prefix(word):
 O=0;minf=(0,0);best=(0,0);out=[]
 for n,b in enumerate(word,1):
  O+=b;cur=(O,n);cand=(cur[0]-minf[0],cur[1]-minf[1])
  if cmpform(cand,best)>0:best=cand
  if cmpform(cur,minf)<0:minf=cur
  out.append(best)
 return out

def pd_stats(word,stages,ends):
 N=len(word);a=[0]*N
 for k in range(N-1,-1,-1):a[k]=(a[k+1] if k+1<N else 0)+1 if word[k] else 0
 B=[3*a[k]-2*k for k in range(N)];suf=[0]*N;m=-10**30
 for k in range(N-1,-1,-1):m=max(m,B[k]);suf[k]=m
 pd=[k for k in range(N-1) if B[k]>=suf[k+1]]
 by={}
 for k in pd:by.setdefault(stages[k],[]).append(a[k])
 return a,pd,{j:min(v) for j,v in by.items() if j}

w,st,ends,rec=build(20,True);w0,st0,ends0,rec0=build(20,False)
assert ends==ends0
assert [(x[0],x[1],x[2],x[3],x[4]) for x in rec]==[(x[0],x[1],x[2],x[3],x[4]) for x in rec0]
ex=excess_prefix(w); a,pd,mind=pd_stats(w,st,ends)
rows=[]
for j in range(4,21):
 A,B=ex[ends[j]-1]
 ok=cmpform((A,B),(0,-(j-3)))>=0
 dec=Decimal(A)*L-Decimal(B)
 rows.append((j,choose_g(j),ends[j],A,B,str(dec),int(ok),mind.get(j)))
assert all(r[6] for r in rows)
assert all(a[k]>2 for k in pd if st[k]>=9 and k<ends[18])
mins=[mind[j] for j in sorted(mind) if 8<=j<=18]
assert mins[-1]>mins[0]
# finite height shadow (explicitly nondecisive): recurrence in Decimal.
P=Decimal(1);S=Decimal(0); stage_min={};
for k,b in enumerate(w):
 if b:
  S += Decimal(1)/(Decimal(3)*P)
  P *= Decimal(3)/2
 else:P/=2
 H=P*(1+S);j=st[k]
 if j:stage_min[j]=min(stage_min.get(j,H),H)
# pump factor counts against constant control
factors={}
for K in (24,36):
 factors[K]=(len({w[i:i+K] for i in range(len(w)-K+1)}),len({w0[i:i+K] for i in range(len(w0)-K+1)}))
Path(__file__).with_name('rows.tsv').write_text('stage\tg\tendN\tE_ones\tE_len\tE_decimal\tE_ge_j_minus3\tmin_pd_depth\n'+''.join('\t'.join(map(str,r))+'\n' for r in rows))
print('J=20 N=',len(w),'equal_geometry=',len(rec),'recoveries; factors coded/constant=',factors)
print('stage rows=',rows)
print('pd count=',len(pd),'min-pd 8..18=',[(j,mind.get(j)) for j in range(8,19)])
print('height stage minima 8,12,16,20=',[(j,str(stage_min[j])) for j in (8,12,16,20)])
print('RESULT FINITE_WF_OBLIGATIONS_I_IV_SURVIVE')
