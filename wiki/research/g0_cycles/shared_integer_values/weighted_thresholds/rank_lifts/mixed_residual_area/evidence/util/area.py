"""Exact full-vector Gram area, cut interactions, and control transitions."""

from fractions import Fraction as F
from .ledger import ROWS, need, prefix, rho



def area(x,y):
    # Integer Gram determinant; independently equal to the sum of squared minors.
    value=sum(z*z for z in x)*sum(z*z for z in y)-sum(a*b for a,b in zip(x,y))**2
    minors=sum((x[i]*y[j]-x[j]*y[i])**2 for i in range(len(x)) for j in range(i))
    need(value==minors and value>=0,'Gram/Lagrange identity')
    return value


def main(data):
    result=[]; checked=0
    for rec in data:
        w=rec['word']; order=rec['order']; m=rec['m']; c=rec['c']
        B=lambda z: ROWS.apply_A(w,prefix(z,order),m)
        aa=list(map(F,rec['a']))
        rows=[]
        for d in sorted(set([z['d'] for z in rec['ledger']]+[3,6,12,24,48,96])):
            b=[(x-rho(x,d))/d for x in aa]
            b2=[(x-rho(x,2))/2 for x in b]
            b3=[(x-rho(x,3))/3 for x in b]
            f2,f3=B(b2),B(b3)
            value=area(f2,f3)
            need(all(x.denominator==1 for x in f2+f3),'integral full forcing vectors')
            survives=all(x>=rho(x,6*d) for x in aa)
            digit12=[rho(x,12) for x in b]
            tail=[(x-n)/12 for x,n in zip(b,digit12)]
            old2=B([6*z+n//2 for z,n in zip(tail,digit12)])
            old3=B([4*z+n//3 for z,n in zip(tail,digit12)])
            new2=B([3*z+n//4 for z,n in zip(tail,digit12)])
            new3=B([2*z+n//6 for z,n in zip(tail,digit12)])
            need((old2,old3)==(f2,f3),'old-pair twelve-digit normal form')
            need(new2==B([(x-rho(x,4))/4 for x in b]) and
                 new3==B([(x-rho(x,6))/6 for x in b]),'new-pair twelve-digit normal form')
            if all(z>=0 for z in tail) and (not any(new2) or not any(new3)):
                need(not any(tail) and rec['q']==1,'zero-vector branch forces integrality')
            if m==3 and c==1 and rec['q']>1 and survives:
                checked+=1
                need(value>0,'tested strict source-conditioned area')
            rows.append({'d':d,'area':value,'all_four_survive':survives,
                         'f2':f2,'f3':f3})
        result.append({'name':rec['name'],'q':rec['q'],'rows':rows})
        initial=next(z for z in rows if z['d']==1)
        loss=next((z for z in rows if z['all_four_survive'] and z['area']==0),None)
        print(rec['name'],'area at d1',initial['area'],'first tested surviving zero',None if loss is None else loss['d'])
    # Both nested cut signs are opposite, so every positive diagonal row metric
    # has a strictly negative interaction on this ordinary unit word.
    cols=[ROWS.apply_A([1,1,3],[int(i>=j) for i in range(3)]) for j in range(3)]
    need(cols==[[-1,-1,5],[2,-1,-3],[0,2,-3]],'literal coarea columns')
    need([x*y for x,y in zip(cols[0],cols[2])]==[0,-2,-15], 'every positive row weighting fails superadditivity')
    need(area([0,1,-1],[0,1,-1])==0,'proportional-vector negative control')
    # A nonconstant-forcing profile shows that bare radix data do not propagate
    # nondegeneracy, even with positive rational rank values and all floors.
    tail=[F(2,5),F(1,5),F(4,5)]; digit12=[2,3,0]
    arbitrary=[12*z+n for z,n in zip(tail,digit12)]
    arbitrary_B=lambda v: ROWS.apply_A([1,1,3],prefix(v,[0,1,2]))
    old2=arbitrary_B([(x-rho(x,2))/2 for x in arbitrary])
    old3=arbitrary_B([(x-rho(x,3))/3 for x in arbitrary])
    new2=arbitrary_B([(x-rho(x,4))/4 for x in arbitrary])
    new3=arbitrary_B([(x-rho(x,6))/6 for x in arbitrary])
    need(all(x>=rho(x,12) for x in arbitrary),'all relevant artificial rank floors')
    need(area(old2,old3)>0 and area(new2,new3)==0,'bare-radix propagation counterexample')
    need(all(x.denominator==1 for x in old2+old3+new2+new3),'artificial forcing vectors are integral')
    yy=[h+2*z for h,z in zip([3,5,7],prefix(arbitrary,[0,1,2]))]
    need(yy==[F(83,5),F(147,5),F(253,5)] and
         ROWS.apply_A([1,1,3],yy)==[9,13,-19],'artificial example is not a unit source')
    by_name={r['name']: {z['d']:z for z in r['rows']} for r in result}
    signs=[]
    for name,d,left,right,expected in (
        ('unit_prefix_573',1,4194927,5195659,78935617),
        ('unit_prefix_899',16,408069,23994,-1583677440),
    ):
        first,last=by_name[name][d],by_name[name][2*d]
        need(first['all_four_survive'] and last['all_four_survive'], 'all six deciding floor systems survive')
        need((first['area'],last['area'])==(left,right),'exact area counterexample')
        change=(2*d)**4*last['area']-d**4*first['area']
        need(change==expected,'opposite normalized-area changes')
        signs.append({'name':name,'d':d,'area_d':left,'area_2d':right,'change':change})
    need(by_name['offset5_187'][32]['area']==15924 and by_name['offset5_187'][64]['area']==0,
         'positive multiplier-three forcing alone does not preserve area')
    need(by_name['offset5_19'][1]['f2']==[0,2,2] and by_name['offset5_19'][1]['f3']==[0,1,1],
         'literal offset-five initial-zero control')
    need(checked == 29, 'twenty-nine surviving retained rational-unit states')
    return result
