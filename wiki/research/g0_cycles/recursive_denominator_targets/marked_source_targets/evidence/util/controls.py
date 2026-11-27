"""Native signed/multiplier controls, including the corrected 17-cycle word."""
from checks import *


def control(w,p,c,expected):
    k,a=len(w),sum(w);d=2**a-p**k
    states=[F(c*numerator(r,p),d) for r in rots(w)]
    require(states==list(map(F,expected)),f'native states {w,p,c}')
    for i,e in enumerate(w):
        require(2**e*states[(i+1)%k]==p*states[i]+c,'native row')
        require(states[i].denominator==1 and states[i].numerator%2,'odd native integer')
    return {'word':w,'p':p,'c':c,'D':d,'states':list(map(int,states))}


def complete_companions(w,p):
    k,a=len(w),sum(w);d=2**a-p**k
    require(gcd(k,a)==1,'coprime control')
    vw,_=alpha(w,True)
    nw=det(matrix([int(x) for x in vw],2))
    found=[];count=0
    for t in compositions(a,k):
        if t!=min(rots(t)):continue
        count+=1
        vt,_=alpha(t,True)
        nt=det(matrix([int(x) for x in vt],2))
        if strip(nw,(2,p))!=strip(nt,(2,p)):continue
        u,r=solve(matrix(vw,2),vt)
        inv,rr=solve(matrix(vt,2),vw)
        if sintegral(u,(2,p)) and sintegral(inv,(2,p)):
            require(gcd(numerator(w,p),d)==gcd(numerator(t,p),d),'control whole gcd')
            found.append(t)
    require(w in found,'focus control was actually visited')
    return {'focus':w,'cell':[k,a],'all_necklaces':count,'companion_necklaces':found}


rows=[control((1,2),3,-1,(5,7)),
      control((1,1,1,2,1,1,4),3,-1,(17,25,37,55,41,61,91)),
      control((1,2),3,1,(-5,-7)),
      control((1,1,1,2,1,1,4),3,1,(-17,-25,-37,-55,-41,-61,-91)),
      control((1,1,5),5,1,(13,33,83)),
      control((1,3,3),5,1,(17,43,27)),
      control((1,),3,1,(-1,)),control((2,),3,1,(1,)),
      control((2,2),3,1,(1,1))]
comp=[complete_companions(w,p) for w,p in [((1,2),3),((1,1,1,2,1,1,4),3),
                                           ((1,1,5),5),((1,3,3),5)]]
ans={'native_controls':rows,'complete_companions':comp}
(HERE/'controls.json').write_text(json.dumps(ans,indent=2)+'\n')
print(json.dumps(ans,indent=2))
