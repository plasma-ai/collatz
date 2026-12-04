from itertools import product
def require(value,message):
    if not value:
        raise ValueError(message)
p,q=243,128
for B in (12,13):
    records=[]; P=p**B; Q=q**B; inv=pow(P,-1,Q)
    for w in product((0,1),repeat=B):
        C=sum(115*r*p**(B-1-j)*q**j for j,r in enumerate(w))
        rho=C*inv%Q
        lo=rho if rho>1 else rho+Q
        # At these depths Q>=X, so at most one representative can occur.
        if 1<lo<2**84 and lo%115==107:
            mk=(P*lo-C)//Q
            records.append((lo,mk,w))
    require(len(records)==(24 if B==12 else 0),'declared finite cylinder count')
    if B==12:
        require(min(records)[0]==335884062876954230381952,'least depth-12 native start')
    print('depth',B,'count',len(records),'least',min(records) if records else None)
# A rho-only root census misses even this one-edge native root.
t0,t1=19,36
require(243*t0-128*t1==9,'native omitted-root edge')
require(all((128*t0+d)%243 for d in (8,9)),'intrinsic incoming root')
print('omitted least-root witness',t0,t1,'R', (t1**100).bit_length()-200,
      'm0',115*t0-8,'mod128',(115*t0-8)%128)
