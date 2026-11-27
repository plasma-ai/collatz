"""First-failure repair over the full scalar ring with denominators prime to D."""
from checks import *
from math import lcm


def first_failure(w):
    k,a=len(w),sum(w);d=2**a-3**k;g=gcd(numerator(w),d)
    bw=wordpoly(w);mat=matrix(bw,2**a)
    cols=[]
    for j in range(k):
        rhs=[0]*k;rhs[j]=1
        x,r=solve(mat,rhs)
        require(x is not None and r==k,'first fixture invertible')
        cols.append(x)
    q=lcm(*(x.denominator for col in cols for x in col))
    bad=1;rest=q
    while (h:=gcd(rest,d))>1:
        bad*=h;rest//=h
    inv=[[int(cols[j][i]*q) for j in range(k)] for i in range(k)]
    accepted=[];gaccepted=0
    for t in compositions(a,k):
        if t!=min(rots(t)):continue
        gt=gcd(numerator(t),d)
        if gt%g==0 and rank(t,g)<rank(w,g):gaccepted+=1
        b=wordpoly(t)
        vals=[sum(x*y for x,y in zip(row,b)) for row in inv]
        if any(x%bad for x in vals):continue
        u=[F(x,q) for x in vals]
        require(all(gcd(x.denominator,d)==1 for x in u),'localized quotient')
        require(mul(u,bw,2**a)==b,'exact multiplier')
        if rank(t,g)<rank(w,g):
            accepted.append({'target':t,'Gt':gt,'rank':rank(t,g),'u':list(map(str,u))})
    return {'source':w,'K':k,'A':a,'D':d,'G':g,'inverse_denominator':q,
            'D_supported_denominator':bad,'all_admitted_strict':gaccepted,
            'module_strict_count':len(accepted),'first_repairs':accepted[:5]}


if __name__=='__main__':
    rows=[first_failure(tuple(map(int,w))) for w in ('1111222222','1112222222','1122222')]
    (HERE/'module_repair.json').write_text(json.dumps(rows,indent=2)+'\n')
    for r in rows:print(json.dumps(r),flush=True)
