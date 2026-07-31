#!/usr/bin/env python3
from pathlib import Path
MAX=1<<17; CHECK=1<<14
# states S,E1,E0,L,G; E1 expects threshold bit 1, E0 expects 0
D={
 'S':{'0':'G','1':'E1'},
 'E1':{'0':'L','1':'E0'},
 'E0':{'0':'E1','1':'G'},
 'L':{'0':'L','1':'L'},
 'G':{'0':'G','1':'G'},
}
OUT={'S':0,'E1':1,'E0':1,'L':1,'G':0}
def dfao(n):
 s='S'
 for b in bin(n)[2:]:s=D[s][b]
 return OUT[s]
def closed(n):
 if n<1:return 0
 m=n.bit_length()-1; r=1<<m; d=(2*r+2)//3
 return int(r<=n<r+d)
w=[dfao(n) for n in range(MAX)]
assert all(w[n]==closed(n) for n in range(MAX))
# future-run depth a[n]
a=[0]*MAX
for n in range(MAX-2,-1,-1):a[n]=a[n+1]+1 if w[n] else 0
B=[3*a[n]-2*n for n in range(MAX)]
suf=[0]*MAX; q=-10**30
for n in range(MAX-1,-1,-1):q=max(q,B[n]);suf[n]=q
pd=[]
for n in range(CHECK):
 future=suf[n+1]
 if B[n]>=future:pd.append(n)
expected=[1,2,3]+[1<<m for m in range(3,20,2) if (1<<m)<CHECK]
assert pd==expected,(pd,expected)
# block and anchor score checks
rows=[]
for m in range(1,16):
 r=1<<m;d=(2*r+2)//3;score=3*d-2*r
 assert score==(2 if m%2 else 1)
 rows.append((m,r,d,score,m%2==1))
# exact endpoint margin grows eventually; O counts w[0:N]
O=0; endpoints=[]
for n,b in enumerate(w):
 O+=b
 if n+1>=4 and (n+1)&n==0:
  endpoints.append((n+1,O))
for (N0,O0),(N1,O1) in zip(endpoints[4:],endpoints[5:]):
 assert 3**(O1-O0)>2**(N1-N0),(N0,N1,O0,O1)
# endpoint P tends upward and every within-block margin min is an endpoint:
# bit order is all 1s then all 0s, and 3/2>1 on ones, 1/2<1 on zeros.
Path(__file__).with_name('rows.tsv').write_text('m\tr\td\tscore\tpd\n'+''.join('\t'.join(map(str,x))+'\n' for x in rows))
print('DFAO states=5 range=',MAX,'all outputs equal closed block formula')
print('pd below',CHECK,'=',pd)
print('pd depths=',[a[n] for n in pd if n])
print('endpoint (N,O) tail=',endpoints[-6:])
print('exact endpoint P ratios strictly grow on checked tail; 2*log2(3)>3 follows from 9>8')
print('RESULT EXPLICIT_2_AUTOMATIC_DIVSTAR_H1_WITNESS')
