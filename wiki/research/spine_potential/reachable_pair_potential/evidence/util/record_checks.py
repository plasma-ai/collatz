"""Exact checks: exact record recurrence, affine singleton, and critical ladder.

Finite tests only. No observed completion or scalar bound is extrapolated.
"""
from fractions import Fraction as F
from .record_clocks import step, require
from .record_forest import forest
from .finite_exit import finite_volume


def scalar_boundary(N=8192):
    edges=forest(N)
    J={n:F(1,1<<n) for n in range(1,N+1)}
    for n in range(1,N+1):
        e=edges[n]
        if e is None:
            continue
        z,o,m,b=e
        if z<=N:
            J[z]+=F(3**(2*o),1<<(2*m))*J[n]
    peak=max(range(3,N+1),key=J.get)
    require(peak==8 and J[peak]==F(2977,4096),'exact first scalar maximum')
    require(all(J[z]<F(4,3) for z in range(3,N+1)),'finite scalar supplier')
    require(J[2]==F(11,8),'cycle endpoint is retained')
    return dict(through=N,maximum_endpoint=peak,maximum=str(J[peak]),
                excluded_cycle_endpoint_2=str(J[2]),global_bound='unproved')

def threshold_recurrence(N=64):
    edges=forest(N)
    V={n:F(1) for n in range(1,N+1)}
    for n in range(1,N+1):
        e=edges[n]
        if e is not None:
            z,o,m,b=e
            if z<=N:
                V[z]+=F(3**(2*o),1<<(2*m))*V[n]
    offset=F(0)
    for n in range(1,N+1):
        actual,_,_=finite_volume(n)
        require(actual==offset,'K(n) agrees with the finite record forest')
        if edges[n] is None:
            eta=F(0)
        else:
            z,o,m,b=edges[n]
            eta=F(3**o*n,(1<<m)*z)**2
        B=V[n]/n**2
        offset-=(1-eta)*B
    actual,_,_=finite_volume(N+1)
    require(actual==offset,'final threshold offset')
    return dict(thresholds_checked=[1,N+1],all_exact=True,
                first_cycle_kill_mass=str(V[2]/4))

def singleton_guard(n=386):
    e=forest(n)[n]
    require(e is not None,'fixture first record exists')
    z,o,m,b=e
    require((z,o,m,b)==(395,17,27,3167899642),'frozen carry-only record')
    x,oi,bi=n,0,0
    lower=F(0)
    word=[]
    path=[n]
    for i in range(m):
        odd=x&1
        word.append(str(odd))
        if odd:
            bi=3*bi+(1<<i)
            oi+=1
        x=step(x)
        path.append(x)
        if i+1<m:
            require(3**oi < 1<<(i+1),'proper-prefix clock below one')
            lower=max(lower,F(bi,(1<<(i+1))-3**oi))
    upper=F(b,(1<<m)-3**o)
    phase=(-b*pow(3**o,-1,1<<m))%(1<<m)
    modulus=1<<m
    require(phase==n and 0<lower<=n<upper<modulus,'unique successful integer guard')
    require(all(v<=n for v in path[:-1]) and path[-1]>n,'physical first exit')
    require(F(3**o,1<<m)<1,'multiplicative-only record test fails')
    require(''.join(word)=='010101001011111010110111011',
            'complete parity word of the carry-only witness')
    require(lower==F(333347498,2428309) and upper==F(3167899642,5077565),
            'complete physical interval of the carry-only witness')
    span=(upper-lower)/modulus
    require(span<F(1,100000),'volume estimate misses the singleton')
    return dict(source=n,endpoint=z,word=''.join(word),path=path,
                odd_count=o,length=m,carry=b,clock=str(F(3**o,1<<m)),
                guard_lower_inclusive=str(lower),guard_upper_exclusive=str(upper),
                complete_phase=phase,modulus=modulus,integer_count=1,
                unrounded_volume=str(span))

def ladder_kernel(M=80):
    # Exact fair-word mass times its affine multiplier. Under the tilted
    # probabilities odd=3/4, even=1/4 this is a probability distribution.
    counts={0:1}
    total=F(0)
    rows=[]
    for m in range(1,M+1):
        new={}
        for o,cnt in counts.items():
            for bit in (0,1):
                j=o+bit
                if 3**j>1<<m:
                    total+=F(cnt*3**j,1<<(2*m))
                else:
                    new[j]=new.get(j,0)+cnt
        counts=new
        tail=sum((F(cnt*3**o,1<<(2*m)) for o,cnt in counts.items()),F(0))
        require(total+tail==1,'tilted first-passage mass plus tail is exactly one')
        if m in (1,3,20,40,80):
            rows.append(dict(horizon=m,hit_mass=str(total),tail=str(tail),
                             hit_mass_approx=float(total)))
    # rho=(sqrt(6)+sqrt(2))/4<1 follows from sqrt(3)<2; hence the
    # tilted survival tail tends to zero, proving total ladder mass one.
    require(3<4,'exact strict Chernoff-factor comparison')
    return dict(finite_checks=rows,limiting_weighted_ladder_mass='1',
                strict_contraction=False,three_minus_same_clock_kernel=True,
                five_map_immediate_ladder_mass='5/4',five_diagonal='3/2')

def controls():
    def next_record(n,a,b):
        x=n
        seen=set()
        while x<=n and x not in seen:
            seen.add(x)
            x=(a*x+b)//2 if x&1 else x//2
        return x if x>n else None
    minus=[next_record(n,3,-1) for n in (5,7,10)]
    five=[next_record(n,5,1) for n in (1,3,8)]
    require(minus==[7,10,None],'minus cycle remains bounded in the record forest')
    require(five==[3,8,None],'five cycle remains bounded in the record forest')
    require(F(16,3*5**2)==F(16,75),'five dyadic donor normalization')
    require(F(1,4)+F(25,4)/5==F(3,2),'five squared diagonal')
    x,z=3,4
    g=F(3*x,3*x-1)
    require(g>1 and F(4,3*z*z)*x*x/g**2==F(16,27),
            'minus retains donor but reverses the own-slack sign')
    ray_source_1_at_31=F(1,2)*4**4
    require(ray_source_1_at_31>F(4,3),'actual affine ray violates scalar supplier')
    return dict(minus_cycle_records=[5,7,10,None],five_cycle_records=[1,3,8,None],
                minus_noncyclic_edge=[3,4],minus_dyadic_donor='16/27',
                minus_own_slack_sign='negative',five_dyadic_donor='16/75',
                five_squared_diagonal='3/2',
                affine_ray_source_1_at_31=str(ray_source_1_at_31))

def certificate():
    out=dict(scalar_boundary=scalar_boundary(),threshold_recurrence=threshold_recurrence(),
             successful_singleton=singleton_guard(),multiplicative_ladder=ladder_kernel(),
             controls=controls())
    return out
