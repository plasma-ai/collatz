"""Exact drift-aware shadow transfer and original triple-parameter guards."""
import json,sys
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from window import native,first_hit,A0,DA,N0,DN
OUT=(WORK / 'verified.json')
count=0

def need(b,s):
 global count
 count+=1
 if not b:raise RuntimeError(s)

def step(x):
 need(x.denominator%2==1,'odd denominator')
 return (3*x+1)/2 if x.numerator%2 else x/2

def val(x,p):
 need(x!=0,'nonzero valuation');a=0
 while x%p==0:x//=p;a+=1
 return a

def dlog(y,m):
 need(y%8==1,'even exponent image');a=0
 for k in range(4,m+1):
  if pow(3,a,1<<k)!=y%(1<<k):a+=1<<(k-3)
  need(pow(3,a,1<<k)==y%(1<<k),'bit logarithm')
 return a

def original(y,m):
 a=dlog(y,m);need((a-A0)%4==0,'A progression');b=m-4
 j=(a-A0)//4*pow(DA//4,-1,1<<b)%(1<<b)
 need(pow(3,A0+DA*j,1<<m)==y,'positive original guard pullback')
 return j,b

def first_config(d,v=326):
 x=F(13,35);y=F(363,35)*F(3)**d-1;e=d
 for t in range(v):
  e+=(y.numerator%2)-(x.numerator%2);x,y=step(x),step(y)
 return x,y,e

# Classify finite original palette at the secondary rational shadow.
# Source -7 has three-step word OEO. Record full states, not only signs.
rows=[];configs={}
for d in range(-12,41):
 x,y,e=first_config(d)
 y+=F(3)**e*(F(-7)-x);x=F(-7)
 seen={};states=[]
 for t in range(20000):
  need(not(e==0 and x==y),'no formal secondary absorption')
  if (y,t%3) in seen:
   t0,e0=seen[(y,t%3)];per=t-t0;delta=e-e0
   break
  seen[(y,t%3)]=(t,e);states.append((y,e))
  e+=(y.numerator%2)-(x.numerator%2);x,y=step(x),step(y)
 else:raise RuntimeError('cycle cap reached')
 need(66%per==0,'common period 66')
 delta66=delta*(66//per)
 need(delta66 in [-11,-2,0,22],'exact finite drift values')
 # Reconstruct every phase at the common period and check affine drift.
 x,y,e=first_config(d);y+=F(3)**e*(F(-7)-x);x=F(-7)
 table={}
 for t in range(396):
  if t>=264:
   if t<330:table[t%66]=(y,e)
   else:
    yy,ee=table[t%66]
    need(y==yy and e==ee+delta66,'native common-period drift')
  e+=(y.numerator%2)-(x.numerator%2);x,y=step(x),step(y)
 configs[d]=table
 rows.append({'d':d,'entry':t0,'period':per,'delta_e_66':delta66})

# Selected d=23 balances after 173 letters; d=31 after257.
for d,threshold,defects in [(23,173,[-6,-7,-6]),(31,257,[-9,-10,-9])]:
 for v in ([190,198,326] if d==23 else [318,326]):
  x,y,e=first_config(d,v);y+=F(3)**e*(F(-7)-x);x=F(-7)
  for t in range(600):
   if t>=threshold:
    need(x==[-7,-10,-5][t%3], 'secondary source phase')
    need(y==[-10,-5,-7][t%3] and e==defects[t%3], 'balanced exact state')
   e+=(y.numerator%2)-(x.numerator%2);x,y=step(x),step(y)

# A finite explicit cutoff for unbalanced companions at post-exit horizon B.
# For each phase L=base+66*k, solve |e0+k*delta|<=B by safe finite bounds.
cutoffs={}
for B in [14,32,100]:
 last=263
 for row in rows:
  d,delta=row['d'],row['delta_e_66']
  if delta==0:continue
  for ph,(y,e0) in configs[d].items():
   base=264+(ph-264)%66
   limit=(B+abs(e0))//abs(delta)+1
   for k in range(limit+1):
    if abs(e0+k*delta)<=B:last=max(last,base+66*k)
   need(abs(e0+(limit+1)*delta)>B,'unbalanced exponent leaves horizon permanently')
 cutoffs[B]=last+1

certs=[
 {'r':0,'lag':14,'sigma':15763,'source':'EEOOEEEEEOEEEE','companion':'OEOEOEEEOOOOOO'},
 {'r':1,'lag':17,'sigma':119741,'source':'OOEEOEEEEEOEEEEEE','companion':'EOEOOOOEOEOOEOOEO'},
 {'r':2,'lag':13,'sigma':7277,'source':'EEEOEEOEEEEEE','companion':'EOOOEEEOOEOOO'}]
# Strengthen each source endpoint to odd and compute exact affine tail.
for cert in certs:
 r,t=cert['r'],cert['lag'];sig=cert['sigma'];x=F([-7,-10,-5][r]+sig)
 for bit in cert['source']:
  need(x.numerator%2==int(bit=='O'),'source native word calibration');x=step(x)
 if x.numerator%2==0:sig+=1<<t
 cert['strong_sigma']=sig;cert['bits']=t+1
 x=F([-7,-10,-5][r]+sig);y=F([-10,-5,-7][r])+F(3)**[-6,-7,-6][r]*sig
 a=F(1);c=F([-7,-10,-5][r]);b=F(3)**[-6,-7,-6][r];d=F([-10,-5,-7][r])
 for i in range(t):
  sx=x.numerator%2;sy=y.numerator%2
  need(sx==int(cert['source'][i]=='O') and sy==int(cert['companion'][i]=='O'),'both native post-exit words')
  a,c=(3*a/2,(3*c+1)/2) if sx else (a/2,c/2)
  b,d=(3*b/2,(3*d+1)/2) if sy else (b/2,d/2)
  x,y=step(x),step(y)
 need(a==b and c==d and x==y and x.denominator==1 and x.numerator%2==1,'symbolic merger at odd endpoint')
 cert['endpoint']=[str(a),str(c)]

# Pull the second sigma guard back through both original shadows.
def guard(v,L,sigma,B):
 need(v>=190 and v%8==6 and L>=173,'double shadow hypotheses')
 q=2*(L//3)+int(L%3>=1);o=4*(v//8)+4;M=v+L+B;mod=1<<M
 X=-7+(1<<L)*pow(3,-q,mod)*sigma
 Y=(363+(1<<v)*pow(3,-o,mod)*(35*X-52))*pow(35,-1,mod)%mod
 j,b=original(Y,M);A=A0+DA*j;N=N0+DN*j
 return j,b,A,N,o,q,Y,M

actual=[]
for v,L in [(190,174),(190,175),(190,176),(198,300),(326,500),(190,900)]:
 cert=certs[L%3];t=cert['lag'];j,b,A,N,o,q,Y,M=guard(v,L,cert['strong_sigma'],cert['bits'])
 f=v+L+t;Y=pow(3,A,1<<(f+7))
 S,sb=native(Y,-10,f+1);C,cb=native(Y,-1,f+1,23)
 need(''.join('O' if z else 'E' for z in sb[:v])==('OOOOEEEE'*(v//8+1))[:v],'first periodic prefix')
 need(''.join('O' if z else 'E' for z in sb[v:v+L])==('OEO'*(L//3+1))[:L],'second periodic prefix')
 need(sb[v+L]!=int(L%3!=1),'actual second exit')
 need(''.join('O' if z else 'E' for z in sb[v+L:f])==cert['source'],'source adapter')
 need(''.join('O' if z else 'E' for z in cb[v+L:f])==cert['companion'],'companion adapter')
 need(S[f][0]==C[f][0]+23 and S[f][1]==C[f][1],'literal original b23 merger')
 need(sb[f]==1 and cb[f]==1,'common original endpoint odd')
 need(2*f+1<=N//35 and A+23<N-3,'same original eligibility and window')
 # Exact inherited ternary valuation at secondary sigma; avoid enormous 3**A.
 # The source at first exit X is integral and v3(X+7)=3.
 mod3=3**(o+5)
 X3=(52+3**o*(35*pow(3,A,mod3)-363)*pow(2,-v,mod3))*pow(35,-1,mod3)%mod3
 need(val((X3+7)%mod3,3)==3,'first-exit ternary state')
 for lift in [1,3]:
  YY=pow(3,A+DA*(1<<b)*lift,1<<(f+7))
  need(native(YY,-10,f+1)[1]==sb and native(YY,-1,f+1,23)[1]==cb,'full original guard stability')
 hit=first_hit(Y,f) if v==190 and L in [174,175,176] else None
 actual.append({'v':v,'L':L,'j':j,'jbits':b,'f':f,'companion_q':f+1,'complete_first_hit':hit})

# Exact changed-companion adjacent return, and unbounded height expansion.
returns=[]
for L in [174,300,600]:
 v=326;sig=13655;B=14;j,b,A,N,o,q,Y,M=guard(v,L,sig,B);f=v+L+13
 Y=pow(3,A,1<<(f+7));S,sb=native(Y,-10,f+1);C,cb=native(Y,-1,f+1,23)
 need(''.join('O' if x else 'E' for x in sb[v+L:f])=='EEEEOEEEEEEEE','adjacent return source word')
 need(''.join('O' if x else 'E' for x in cb[v+L:f])=='OEEEOOOOEOEOE','adjacent return companion word')
 need(S[f][0]==C[f][0]+23 and S[f][1]-C[f][1]==1<<f,'exact adjacent return')
 need(sb[f]==1 and cb[f]==0,'adjacent return source odd')
 need(N>70*(f+1),'adjacent return original window')
 g=F(3**(q+1),2**(L+13))
 need((g>1)==(L>=300),'explicit contracting and expanding macros')
 need(val(8187,3)==1 and val(57339,3)==2,'returned ternary valuations')
 returns.append({'v':v,'L':L,'j':j,'jbits':b,'f':f,'multiplier':str(g),'expands':g>1})

OUT.write_text(json.dumps({'checks':count,'secondary_shadow_table':rows,'unbalanced_cutoffs':cutoffs,'adapter_certificates':certs,'actual_mergers':actual,'adjacent_returns':returns},indent=2)+'\n')
print(json.dumps({'checks':count,'drift_histogram':{str(d):sum(x['delta_e_66']==d for x in rows) for d in [-11,-2,0,22]},'cutoffs':cutoffs,'adapters':certs,'first_hits':[None if x['complete_first_hit'] is None else [x['complete_first_hit']['t'],x['complete_first_hit']['d']] for x in actual],'adjacent_returns':[(x['L'],x['expands']) for x in returns]}))
