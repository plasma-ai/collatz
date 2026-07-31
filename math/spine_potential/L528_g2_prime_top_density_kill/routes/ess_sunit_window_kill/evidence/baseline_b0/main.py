import sys
def cmp_alpha(p,q):
    a=3**q; b=2**p
    return (a>b)-(a<b)
pl,ql,pr,qr=1,1,2,1
spine=[]
while True:
    p,q=pl+pr,ql+qr
    if q>200000: break
    spine.append((p,q))
    if cmp_alpha(p,q)>0: pl,ql=p,q
    else: pr,qr=p,q
prev=None
for (A,K) in spine:
    D=abs(2**A-3**K)
    if prev is None: prev=(A,K,D); continue
    A0,K0,D0=prev
    if D0>1:
        inv=pow(D0,-1,D)
        W=D.bit_length()+16
        m=None; x=inv%D
        for t in range(W+1):
            for y in (x, D-x):
                if m is None or y<m: m=y; arg=(t, 1 if y==x else -1)
            x=(x<<1)%D
        print(A,K,D.bit_length(),m.bit_length(),arg)
    prev=(A,K,D)
