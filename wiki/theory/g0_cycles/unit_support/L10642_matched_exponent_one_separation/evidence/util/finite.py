"""All-integer certificate for the finite remainder of matched a=1 separation.

The owning proof excludes g >= 100000. This verifies every
g=5 mod 6 below 100000. It computes its own reduction integers; no floating
point or cached numerical output is an acceptance condition.
"""
from math import isqrt
from fractions import Fraction as F

BITS = 256
SCALE = 1 << BITS
TERMS = 100
M = 10**22


def check(ok, what):
    if not ok:
        raise ArithmeticError(what)


def ceildiv(a,b):
    return -((-a)//b)


def log_between_one_two(n,d):
    check(d<=n<=2*d, 'range-reduced log')
    lo=(n-d)*SCALE//(n+d)
    hi=ceildiv((n-d)*SCALE,n+d)
    lo2=lo*lo//SCALE
    hi2=ceildiv(hi*hi,SCALE)
    p,q=lo,hi
    lower,upper=0,0
    for k in range(TERMS):
        lower+=p//(2*k+1)
        upper+=ceildiv(q,2*k+1)
        p=p*lo2//SCALE
        q=ceildiv(q*hi2,SCALE)
    # 2*sum_{k>=N} z^(2k+1)/(2k+1), 0 <= z <= 1/3.
    tail=ceildiv(9*SCALE,4*(2*TERMS+1)*3**(2*TERMS+1))
    return 2*lower,2*upper+tail


LOG2=log_between_one_two(2,1)


def log_rational(n,d):
    check(n>0 and d>0,'positive log argument')
    if n<d:
        lo,hi=log_rational(d,n)
        return -hi,-lo
    k=max(0,n.bit_length()-d.bit_length())
    if n<d<<k:
        k-=1
    lo,hi=log_between_one_two(n,d<<k)
    return lo+k*LOG2[0],hi+k*LOG2[1]


def log_unit(x):
    root=isqrt((x*x-1)*SCALE*SCALE)
    lo=log_rational(x*SCALE+root,SCALE)[0]
    hi=log_rational(x*SCALE+root+1,SCALE)[1]
    return lo,hi


def ratio(x,y):
    check(y[0]>0,'positive interval denominator')
    bounds=[(u*SCALE//v,ceildiv(u*SCALE,v)) for u in x for v in y]
    return min(q[0] for q in bounds),max(q[1] for q in bounds)


def distance(lo,hi):
    nearest=(lo+SCALE//2)//SCALE
    center=nearest*SCALE
    check(2*lo>2*center-SCALE and 2*hi<2*center+SCALE,'single nearest integer')
    lower=0 if lo<=center<=hi else min(abs(lo-center),abs(hi-center))
    upper=max(abs(lo-center),abs(hi-center))
    return lower,upper


LR=tuple(-x for x in reversed(log_rational(3,2)))


def reduction(kappa,nu):
    # The midpoint's exact rational continued fraction is a candidate finder.
    # Every accepted q is independently checked against both intervals.
    n,d=kappa[0]+kappa[1],2*SCALE
    p0,p1,q0,q1=0,1,1,0
    attempts=0
    while d:
        a=n//d
        p0,p1=p1,a*p1+p0
        q0,q1=q1,a*q1+q0
        n,d=d,n-a*d
        if q1<=6*M:
            continue
        check(q1<10**34,'reduction precision exhausted')
        attempts+=1
        dk=distance(q1*kappa[0],q1*kappa[1])[1]
        dn=distance(q1*nu[0],q1*nu[1])[0]
        epsilon=dn-M*dk
        if epsilon>SCALE//1000:
            return q1,epsilon,attempts
    raise ArithmeticError('no certified reduction integer')


def certify(g):
    l1,l2=log_unit(6*g+1),log_unit(4*g-1)
    check(3*SCALE<l2[0]<l1[0] and max(l1[1],l2[1])<16*SCALE,
          'Matveev heights and positive log bounds')
    kappa,nu=ratio(l1,l2),ratio(LR,l2)
    q,eps,attempts=reduction(kappa,nu)
    cutoff=1
    power=8*g-3
    while power*eps<=4*q*SCALE:
        cutoff+=1
        power*=8*g-3
    # Every nonbase equality has j<J by W_J(6g+1)>V_J(4g-1).
    # The two exact recurrences enumerate the entire remaining index box.
    incoming={}
    t,s=1,1
    for J in range(1,cutoff,2):
        check(2*g*t*t-(2*g-1)*s*s==1,'incoming recurrence')
        incoming[t]=(J,s)
        t,s=(4*g-1)*t+2*(2*g-1)*s,(4*g-1)*s+4*g*t
    solutions=[]
    r,t=1,1
    for j in range(1,cutoff,2):
        check((3*g+1)*r*r-3*g*t*t==1,'outgoing recurrence')
        if t in incoming:
            J,s=incoming[t]
            solutions.append((j,J,t,r,s))
        r,t=(6*g+1)*r+6*g*t,(6*g+1)*t+2*(3*g+1)*r
    check(solutions==[(1,1,1,1,1)],f'nonbase solution at g={g}')
    return {'g':g,'q':q,'epsilon_lower_thousandths':eps*1000//SCALE,
            'J_strictly_below':cutoff,'candidate_attempts':attempts}


def run():
    # Universal finite-range Matveev bound. In a nonbase match N=J;
    # 3N < log(10/3)+C0(1+log N), and at N=M the reverse holds.
    C0=2**38*16*32*32*8*3
    check(C0<10**18,'Matveev constant')
    check(3*M>2+67*C0 and 3*M>C0,'global bound and monotonicity')
    check(log_rational(3,1)[1]<2*SCALE,'rational height bound')
    count=0
    worst_cutoff=None
    worst_attempts=None
    samples=[]
    for g in range(5,100000,6):
        row=certify(g)
        count+=1
        if worst_cutoff is None or row['J_strictly_below']>worst_cutoff['J_strictly_below']:
            worst_cutoff=row
        if worst_attempts is None or row['candidate_attempts']>worst_attempts['candidate_attempts']:
            worst_attempts=row
        if g in (5,11,53,99995):
            samples.append(row)
    check(count==16666,'complete finite parameter range')
    result={'range':'5 <= g < 100000, g = 5 mod 6','count':count,
            'arithmetic':'directed integer intervals, 256 bits, 100 atanh terms',
            'N_strictly_below':M,'all_solutions':'j=J=t=R=S=1 only',
            'worst_cutoff':worst_cutoff,'worst_attempts':worst_attempts,'samples':samples}
    return result
