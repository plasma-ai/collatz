"""Literal control calibration for the new first-descent cost."""
from fractions import Fraction

from .common import check, odd_cycle
from .costs import first_cost, energy



def run():
    result=[]
    for m,q,n in ((3,1,1),(3,-1,5),(3,-1,17),(5,1,13),
                  (5,1,17),(3,5,187),(3,59,217)):
        ys,es=odd_cycle(m,q,n)
        k=len(es)
        check(all(m*ys[i]+q==(1 << es[i])*ys[(i+1)%k] for i in range(k)),
              'actual connected control cycle')
        records=[]
        if m==3:
            for i in range(k):
                if es[i]!=1 or es[(i-1)%k]==1:
                    continue
                j=i;a=0
                while es[j%k]==1:
                    a+=1;j+=1
                e=es[j%k];j+=1;b=0;middle=j%k
                while es[j%k]==1:
                    b+=1;j+=1
                if b==0:
                    continue
                f=es[j%k];j+=1;ell=0;tail=j%k
                while es[j%k]==1:
                    ell+=1;j+=1
                if ell==0:
                    continue
                r,rem=divmod(ys[i]+q,1 << (a+1))
                check(rem==0 and r>0 and r%2==1,'actual source cofactor')
                vp,rem=divmod(ys[middle]+q,1 << (b+1))
                check(rem==0 and vp>0 and vp%2==1,'shared intermediate cofactor')
                W,rem=divmod(ys[tail]+q,2)
                check(rem==0 and W>0,'actual terminal cofactor')
                check(3**(a+1)*r+q*((1 << (e-1))-1)==(1 << (b+e))*vp,
                      'first signed-offset row')
                check(3**(b+1)*vp+q*((1 << (f-1))-1)==(1 << f)*W,
                      'second signed-offset row with same intermediate')
                check(W%(1 << ell)==0 and (W >> ell)%2==1,'actual last run')
                row=dict(a=a,b=b,e=e,f=f,r=r,vp=vp,W=W,ell=ell)
                d=b+ell-2*a
                V=Fraction(3,2)**d/Fraction(r*r)
                records.append(dict(vertex=ys[i],parameters=row,
                                    unit_formula_U=str(first_cost(row)),
                                    unit_formula_Q=str(energy(row)),
                                    unit_formula_V=str(V)))
        result.append(dict(m=m,q=q,start=n,K=k,E=sum(es),word=es,records=records,
                           unit_domain=(m==3 and q==1)))
    pass
    pass

    check([len(x['records']) for x in result]==[0,1,2,0,0,2,3],'complete named native triples')

    return result
