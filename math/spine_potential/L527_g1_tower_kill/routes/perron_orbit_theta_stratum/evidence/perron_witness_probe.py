#!/usr/bin/env python3
from pathlib import Path
K=2048;MOD=1<<K
W=[30,35,41,48,56];N=[40,47,55,64,75]
while N[-1]-N[0] < K+500:
 W.append(W[-4]+W[-5]);N.append(N[-4]+N[-5])
assert all(W[k]==W[k-4]+W[k-5] and N[k]==N[k-4]+N[k-5] for k in range(5,len(W)))
d=[W[k+1]-W[k] for k in range(len(W)-1)]
g=[N[k+1]-N[k]-d[k] for k in range(len(N)-1)]
assert min(d)>0 and min(g)>0
word=[]
for dd,gg in zip(d,g):word += [1]*dd+[0]*gg
assert len(word)>=K
O=0;direct=0
for pos,b in enumerate(word[:K]):
 if b:
  O+=1;direct=(direct+(1<<pos)*pow(pow(3,O,MOD),-1,MOD))%MOD
direct=(-direct)%MOD
tel=(-1)%MOD
for j in range(1,len(N)):
 r=N[j]-N[0];A=W[j]-W[0];gg=g[j-1]
 if r-gg>=K:break
 term=((1<<r)-(1<<(r-gg)))*pow(pow(3,A,MOD),-1,MOD)
 tel=(tel-term)%MOD
assert tel==direct,(tel,direct)
L=min(100,len(d)); rr=[N[j]-N[0] for j in range(L)]; S=[3*d[j]-2*rr[j] for j in range(L)]
strict=all(S[j+1]<S[j] for j in range(L-1));assert strict
Q=[3*d[j+1]-2*g[j] for j in range(L-1)]
assert all(q>0 for q in Q)
for j in range(L-1):
 e=rr[j]+d[j]
 directQ=max([0]+[3*d[t]-2*(rr[t]-e) for t in range(j+1,L)])
 assert directQ==Q[j]
assert all(d[j+1]>=d[j] for j in range(L-1))
assert Q[-1]>Q[len(Q)//2]>Q[0]
margin_good=[]
for j in range(1,L):
 A=W[j]-W[0];r=N[j]-N[0]
 margin_good.append(3**A>2**r)
assert all(margin_good)
Path(__file__).with_name('blocks.tsv').write_text('j\tr\tA\td\tg\tS\tQ\n'+''.join(f'{j}\t{rr[j]}\t{W[j]-W[0]}\t{d[j]}\t{g[j]}\t{S[j]}\t{Q[j] if j<len(Q) else ""}\n' for j in range(L)))
print('precision_bits=',K,'blocks_generated=',len(d),'word_length=',len(word),'telescope_equal=',tel==direct)
print('first depths=',d[:12],'first gaps=',g[:12])
print('scores strictly decrease=',strict,'Q first/mid/last=',Q[0],Q[len(Q)//2],Q[-1])
print('all tested anchor P=3^A/2^r >1:',all(margin_good))
print('RESULT PERRON_WITNESS_TELESCOPE_AND_CLEARANCE_SURVIVE')
