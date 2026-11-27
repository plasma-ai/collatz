"""First tests of a source clock and the exact coefficient-overlap obstruction."""

from fractions import Fraction as F
import json

from burst_native import check, orbit



def body(p,cap=10000):
    n,T,k=p,0,0
    while T<cap:
        ell=((n+1)&-(n+1)).bit_length()-1
        q=n
        A=0
        for _ in range(ell):
            raw=3*q+1
            a=(raw&-raw).bit_length()-1
            q=raw>>a
            A+=a
        if 2**A >=3**ell:
            return T,k,n
        check(q>n,'native expanding burst')
        n=q
        T+=ell
        k+=1
    raise RuntimeError('body test reached cap')


def clock_and_overlap(bits=26):
    cutoff=2**bits
    failures=[]
    maxT=(0,None)
    min_integer_exponent=0
    exp_witness=None
    for p in range(3,cutoff,2):
        T,k,n=body(p)
        if 2**T>(p+1)**3:
            failures.append([p,T,k,n])
        if T>maxT[0]:
            maxT=(T,p)
        e=0
        while (p+1)**e < 2**T:
            e+=1
        if e>min_integer_exponent:
            min_integer_exponent=e
            exp_witness=[p,T,k]
    fixtures=[27,41]+[(2**(6*k+2)-13)//9 for k in range(1,25)]
    fixtures += [(-19*pow(11,-1,2**d))%2**d for d in (8,16,32,64)]
    frows=[]
    for p in fixtures:
        T,k,n=body(p)
        check(2**T <= (p+1)**3,'fixture source clock')
        frows.append([str(p),T,k])

    t63,k63,_=body(63)
    check((t63,k63)==(15,4), 'fresh-clock counterexample changed')
    check(2**(4*t63) > 64**9, 'coefficient 9/4 clock is not refuted')
    rows63=orbit(63)
    _,q63,_,c63,b63,_=rows63[-1]
    check(q63==61 and c63>2*b63, 'stronger carry bound counterexample')
    rows=orbit(27)
    def x(t):
        return F(2**rows[t][2],rows[t][4])
    check([r[-1] for r in rows[1:11]]==[1,2,1,1,1,1,2,2,1,2],
          'native overlap fixture changed')
    check(x(7)<x(10)<x(8)<1,'coefficient interval not reused')
    vp=sum((max(F(0),x(t)-x(t-1)) for t in range(1,len(rows))),F(0))
    vm=sum((max(F(0),x(t-1)-x(t)) for t in range(1,len(rows))),F(0))
    E=F(rows[-1][3],rows[-1][4])
    check(vm ==1-x(len(rows)-1)+vp,'variation identity')
    check(E<=vm+vp,'coefficient variation bound')
    controls=[]
    for p,period in [(5,2),(17,7)]:
        rr=orbit(p,3,-1,cap=4*period,stop_descent=False)
        t,q,A,C,alpha,a=rr[-1]
        check(q==p and F(C,alpha)==p*(1-F(2**A,alpha)),
              'control bounded carry identity')
        controls.append([p,t,str(F(C,alpha)),str(F(2**A,alpha))])
    check(2**8 > 6**3,'minus-five source clock failure')
    out={'general_body_clock':{'cutoff':cutoff,'sources':cutoff//2-1,
                              'failures':failures,'max_body_time':maxT,
                              'least_integer_exponent_needed':min_integer_exponent,
                              'first_exponent_witness':exp_witness,
                              'fixture_count':len(frows),'fixtures':frows},
         'overlap':{'p':27,'x7':str(x(7)),'x8':str(x(8)),'x10':str(x(10)),
                    'carry':str(E),'positive_variation':str(vp),
                    'negative_variation':str(vm)},
         'bounded_carry_controls':controls}
    check(not failures, 'general expanding-body clock counterexample')
    return out
