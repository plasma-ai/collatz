"""Exact positive l1 image minimum after full odd saturation.

The finite optimum is t-log2(H), with H the positive minimum in the
odd-saturated full image. Binary content cancels in this expression.
"""
import tail_image as P
from tail_image import fmpz_mat, check, rows, valuation, math, json, sys, Path, time

def floor_sum(n,m,a,b):
    qa,a=divmod(a,m);qb,b=divmod(b,m)
    ans=qa*n*(n-1)//2+qb*n
    while True:
        if a>=m:
            ans+=(n-1)*n*(a//m)//2;a%=m
        if b>=m:
            ans+=n*(b//m);b%=m
        y=a*n+b
        if y<m:
            return ans
        n=y//m;b=y%m;m,a=a,m

def count(A,B,D,H,K=None):
    if K is None:
        K=H//A
    K=min(K,H//A)
    if K<0:
        return 0
    return floor_sum(K+1,D,-(A+B),H)+floor_sum(K+1,D,B,0)+K+1

def shortest(A,B,D):
    check(A>0 and D>0 and 0<=B<D,'positive row Hermite form')
    lo,hi=1,min(D,A+B)
    while lo<hi:
        md=(lo+hi)//2
        if count(A,B,D,md)>1:
            hi=md
        else:
            lo=md+1
    h=lo
    lo,hi=0,h//A
    while lo<hi:
        md=(lo+hi)//2
        if count(A,B,D,h,md)>1:
            hi=md
        else:
            lo=md+1
    k=lo
    a,b=A*k,(B*k)%D if k else D
    check(a+b==h and count(A,B,D,h-1)==1,'exact positive minimum and exclusion below it')
    return (a,b),h

def odd_image(E):
    hh,uu=E.hnf(transform=True)
    check(uu*E==hh and abs(int(uu.det()))==1,'full original image transform')
    ix=[i for i in range(hh.nrows()) if hh[i,0] or hh[i,1]]
    if len(ix)<2:
        return None
    i,j=ix
    A,B,D=int(hh[i,0]),int(hh[i,1]),int(hh[j,1])
    check(A>0 and D>0 and hh[j,0]==0,'complete rank two Hermite image')
    ea,ed=valuation(A),valuation(D)
    a,d=1<<ea,1<<ed
    b=(B*pow(A>>ea,-1,d))%d if d>1 else 0
    odd_index=(A*D)>>(ea+ed)
    for av,bv in ((a,b),(0,d)):
        check((odd_index*av)%A==0,'odd-saturated first-coordinate lift')
        k=odd_index*av//A
        check((odd_index*bv-k*B)%D==0,'odd-saturated second-coordinate lift')
    # Containment in the other direction, with equal binary index, proves saturation.
    for av,bv in ((A,B),(0,D)):
        check(av%a==0 and (bv-(av//a)*b)%d==0,'original image lies in odd saturation')
    return dict(A=A,B=B,D=D,a=a,b=b,d=d,odd_index=odd_index,hh=hh,uu=uu,indices=ix)

def minimum_at(B,E,Z,n,N,t,cs,m=3):
    image=Z*E
    hh,uu=image.hnf(transform=True)
    check(uu*image==hh and abs(int(uu.det()))==1,'complete rank test and lift')
    ix=[i for i in range(hh.nrows()) if hh[i,0] or hh[i,1]]
    if not ix:
        return None
    if len(ix)==1:
        i=ix[0];orig=[int(hh[i,j]) for j in range(2)]
        if min(orig)<0:
            return None
        g=math.gcd(*orig);odd=g>>valuation(g)
        vec=tuple(v//odd for v in orig);h=sum(vec)
        lift=fmpz_mat([[int(uu[i,j]) for j in range(uu.ncols())]])*Z
        check(rows(lift*E)[0]==orig,'complete rank-one original lift')
        return dict(height=h,vector=vec,original=orig,lift=lift,
                    guaranteed=t-h.bit_length(),raw_t=t,odd_index=odd)
    data=odd_image(image)
    if data is None:
        return None
    vec,h=shortest(data['a'],data['b'],data['d'])
    check(math.gcd(*vec)&(math.gcd(*vec)-1)==0,'shortest image has no odd content')
    d=data['odd_index'];orig=[d*v for v in vec]
    i,j=data['indices'];coords=[0]*E.nrows()
    coords[i]=orig[0]//data['A']
    check(coords[i]*data['A']==orig[0],'exact first original-image coordinate')
    coords[j]=(orig[1]-coords[i]*data['B'])//data['D']
    check(coords[i]*data['B']+coords[j]*data['D']==orig[1],'exact second original-image coordinate')
    lift=fmpz_mat([coords])*data['uu']*Z
    check(rows(lift*E)[0]==orig,'odd-cleared complete image lift')
    return dict(height=h,vector=vec,original=orig,lift=lift,
                guaranteed=t-h.bit_length(),raw_t=t,odd_index=d)

def self_test():
    sums=triangles=0
    for n in range(12):
        for m in range(1,12):
            for a in range(-12,13):
                for b in (-13,-1,0,4,13):
                    check(floor_sum(n,m,a,b)==sum((a*i+b)//m for i in range(n)),'signed floor sum brute check')
                    sums+=1
    for A in range(1,9):
        for D in range(1,25):
            for B in range(D):
                vector,h=shortest(A,B,D)
                brute=min([D]+[A*k+(B*k)%D for k in range(1,D//A+1)])
                check(h==brute,'positive minimum exhaustive rectangle')
                for H in (0,h-1,h,h+1):
                    brute_count=sum(1+(H-A*k-(B*k)%D)//D for k in range(H//A+1) if (B*k)%D<=H-A*k)
                    check(count(A,B,D,H)==brute_count,'triangle lattice count')
                triangles+=1
    print(json.dumps(dict(signed_floor_sum_checks=sums,positive_minimum_checks=triangles)),flush=True)

def run(name,cs,n,N,levels=None):
    start=time.monotonic();B,E,alpha=P.prepare(cs,n,N)
    r=B.nrows();Z=fmpz_mat([[int(i==j) for j in range(r)] for i in range(r)])
    active=[alpha[j] for j in range(n+1) if any(B[i,j] for i in range(r))]
    if levels is None:
        levels=range(min(active),max(active)+1)
    best=None;bestZ=None;table=[]
    for t in levels:
        Z=P.impose(Z,B,alpha,t,n)
        ans=minimum_at(B,E,Z,n,N,t,cs)
        if ans is None:
            continue
        # Compare the exact ratios 2^t / H without floating point.
        if best is None or (best['height']<<t)>(ans['height']<<best['raw_t']):
            best=ans
        table.append([t,ans['guaranteed'],ans['height'].bit_length()])
    check(best is not None,'nonempty rank-two positive-image family')
    co=rows(best['lift']*B)[0];U=P.H.pair(co,n)
    P.H.contact(U,P.fmpq_poly(cs),n,N)
    check(P.original_image(U,n,3)==tuple(best['original']),'full selected polynomial image')
    trueT=min(alpha[j]+valuation(co[j]) for j in range(n+1) if co[j])
    check(trueT>=best['raw_t'],'selected full source tail inequalities')
    g=math.gcd(*best['original']);a,b=[v//g for v in best['original']]
    x=P.residue(cs,P.BITS);vv=valuation((a*x+b)%(1<<P.BITS))
    check(vv<P.BITS and vv>=best['raw_t']-valuation(g),'independent full seed precision')
    check(best['guaranteed']==best['raw_t']-valuation(g)-(a+b).bit_length(),'all binary and odd content paid exactly')
    result=dict(name=name,n=n,N=N,rank=r,levels=len(table),lo=min(active),hi=max(active),
                t=best['raw_t'],guaranteed=best['guaranteed'],image_minimum_height=best['height'],
                content_v2=valuation(g),odd_index=best['odd_index'],value_v2=vv,
                seconds=time.monotonic()-start,table=table)
    print(json.dumps({k:v for k,v in result.items() if k not in ('table','image_minimum_height')}),flush=True)
    return result
