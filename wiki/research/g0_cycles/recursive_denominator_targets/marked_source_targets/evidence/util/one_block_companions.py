"""Complete K-B first test to one-block targets, without a unit-height cutoff."""
from checks import *


rows=[];tested=0
for k in range(3,15):
    for a in range(k+1,2*k):
        if gcd(a,k)!=1 or 2**a<3**k:continue
        t=(1,)*(k-1)+(a-k+1,)
        vt,_=alpha(t,True)
        nt=strip(det(matrix([int(x) for x in vt],2)))
        count=0;found=[]
        for pos in combinations(range(k),a-k):
            w=[1]*k
            for i in pos:w[i]=2
            w=tuple(w)
            if w!=min(rots(w)):continue
            count+=1;tested+=1
            v,_=alpha(w,True)
            if strip(det(matrix([int(x) for x in v],2)))!=nt:continue
            u,r=solve(matrix(v,2),vt)
            inv,rr=solve(matrix(vt,2),v)
            if sintegral(u) and sintegral(inv):
                require(gcd(numerator(w),2**a-3**k)==gcd(numerator(t),2**a-3**k),'gcd')
                found.append(w)
        rows.append({'K':k,'A':a,'binary_necklaces':count,'one_block_target':t,'sources':found})
ans={'tested_binary_necklaces':tested,'hits':[r for r in rows if r['sources']],'rows':rows}
(HERE/'one_block_companions.json').write_text(json.dumps(ans,indent=2)+'\n')
print(json.dumps({k:v for k,v in ans.items() if k!='rows'},indent=2))
