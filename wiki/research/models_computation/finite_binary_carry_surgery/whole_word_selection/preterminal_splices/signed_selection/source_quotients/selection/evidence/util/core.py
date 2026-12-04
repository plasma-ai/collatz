"""Exact affine, native-phase and canonical prefix-cost arithmetic."""
from fractions import Fraction

def need(ok, what):
    if not ok:
        raise RuntimeError(what)


def affine(w, m=3):
    a, s, q = 1, 0, 1
    for c in w:
        if c == '1':
            a, s = m*a, m*s+q
        q *= 2
    return a, s, q


def orbit(w, d=1, m=3):
    a, s, q = affine(w, m)
    x = Fraction(d*s, q-a)
    xs = []
    for c in w:
        xs.append(x)
        x = (m*x+d)/2 if c == '1' else x/2
    need(x == xs[0], ('closure', w))
    return xs



def phases(w, m=3, d=1):
    return orbit(w, d, m)


def native(w, m=3, d=1):
    xs = phases(w, m, d)
    return all(x > 0 and x.denominator == 1 and int(x) % 2 == int(e)
               for x, e in zip(xs, w))


def seed_cost(U,d):
    A,S,Q = affine(U)
    k = U.count('1')
    period = 2*3**(k-1)
    residue = (d*S)%A
    e = next(i for i in range(period) if pow(2,i,A)==residue)
    while e<len(U) or 2**e<=A+d*S:
        e += period
    y=(2**e-d*S)//A
    need(y>1 and A*y+d*S==2**e,'seed integrality')
    x=y
    candidates=[]
    for j in range(len(U)+1):
        a,s,q=affine(U[:j])
        candidates.append((x,j,a,d*(A*s-a*S),A*q))
        if j<len(U):
            need(x%2==int(U[j]),('seed native parity',d,j))
            x=(3*x+d)//2 if U[j]=='1' else x//2
    need(x==2**(e-len(U)),'power endpoint')
    _,j,coef,const,den=max(candidates)
    return dict(offset=d,e=e,word_length=len(U),A=A,dS=d*S,
                endpoint_exponent=e-len(U),max_prefix=j,
                maximum=dict(power_coefficient=coef,power_exponent=e,
                             constant=const,denominator=den))


def symbolic_seed(U,d):
    A,S,Q=affine(U)
    k=U.count('1')
    need(k>0 and U[0]=='1' and d>0 and d%3,'seed prerequisites')
    modulus,order=3,2
    e=next(j for j in range(2) if pow(2,j,3)==d*S%3)
    lifts=[e]
    for _ in range(1,k):
        modulus*=3
        possible=[e+j*order for j in range(3)
                  if pow(2,e+j*order,modulus)==d*S%modulus]
        need(len(possible)==1,'unique canonical logarithm lift')
        e=possible[0]
        order*=3
        lifts.append(e)
    floor=max(len(U),(A+d*S).bit_length())
    e+=max(0,(floor-e+order-1)//order)*order
    need(e>=floor and pow(2,e,A)==d*S%A,'least feasible seed exponent')
    need(e-order<floor,'minimal feasible representative')
    # Check the entire parity cylinder without constructing 2**e.
    z=(-d*S*pow(A,-1,Q))%Q
    for c in U:
        need(z%2==int(c),'symbolic seed native parity')
        z=(3*z+d)//2 if c=='1' else z//2
    forms=[]
    for j in range(len(U)+1):
        a,s,q=affine(U[:j])
        forms.append((a,d*(A*s-a*S),A*q,j))
    best=forms[0]
    for f in forms[1:]:
        lead=f[0]*best[2]-best[0]*f[2]
        const=f[1]*best[2]-best[1]*f[2]
        if lead:
            if e<=4096:
                positive=lead*(2**e)+const>0
            else:
                need(e>abs(const).bit_length(),'exact symbolic dominance')
                positive=lead>0
        else: positive=const>0
        if positive:best=f
    return dict(e=e,period=order,A=A,S=S,d=d,Q=Q,
                endpoint_exponent=e-len(U),log_lifts=lifts,
                peak=dict(a=best[0],b=best[1],denominator=best[2],prefix=best[3]))


def splice_cost(w,d,cycle):
    M=int(max(phases(w,3,d)))
    Z=min(cycle)
    j=cycle.index(Z)
    target=cycle[j:]+cycle[:j]
    word=''.join(str(x%2) for x in target)
    need(word[0]=='1' and word[-1]=='0','minimum odd cut and retained even arc')
    need(len(set(cycle))==len(cycle),'least orbit period')
    need(M%2==0 and M//2 in phases(w,3,d),'actual source arc 0')
    U=word[:-1]
    A,S,Q=affine(U)
    Delta=2*Q-A
    J=Q*M-A*(M//2)-d*S
    h=Fraction(J,Delta)
    need(h==M//2-Z and h.denominator==1,'full splice divisor')
    pairs=[(Fraction(M),Fraction(2))]
    for j in range(len(U)+1):
        a,s,q=affine(U[:j])
        pairs.append((Fraction(a*(M//2)+d*s,q),Fraction(a,q)))
    lower=max((c-M)/b for c,b in pairs)
    upper=min(c/b for c,b in pairs)
    need(lower<h<upper,'all splice phase caps')
    need(all(0<c-b*h<M and (c-b*h).denominator==1 for c,b in pairs),
         'every positive integral output phase')
    native_seed=symbolic_seed(U,d)
    unit_seed=symbolic_seed(U,1)
    e=native_seed['e']
    shift_constant=A*Z+d*S
    shift_denominator=A*Q
    need(pow(2,e,shift_denominator)==shift_constant%shift_denominator,
         'signed native seed shift is integral')
    if e>shift_constant.bit_length():shift_sign=-1
    else:
        shift_num=shift_constant-2**e
        shift_sign=(shift_num>0)-(shift_num<0)
    shift=dict(power_coefficient=-1,e=e,constant=shift_constant,
               denominator=shift_denominator,sign=shift_sign)
    return dict(source=w,d=d,M=M,Z=Z,target=word,p=len(word),k=word.count('1'),
                target_max=max(cycle),minimum=Z,phases=target,
                U=U,Delta=Delta,J=J,h=str(h),interval=[str(lower),str(upper)],
                seed_native=native_seed,seed_unit=unit_seed,native_seed_shift=shift)



def foundations():
    # The proof uses the first divisor and monotonicity for all r>=1.
    fixtures = [
        ('minus5', 8, 9, 2, 3, -4),
        ('minus17', 2048, 2187, 2, 3, -2224),
        ('five13', 128, 125, 32, 25, 36),
        ('five17', 128, 125, 32, 25, 48),
        ('rational19/5', 32, 27, 4, 3, 14),
        ('rational5/7', 16, 9, 4, 3, -2),
    ]
    for name, Q, A, q, a, num in fixtures:
        need(abs(q*Q-a*A) > abs(num), ('all-r first divisor', name))
        need((q>a and Q>A) or (a>q and A>Q), ('all-r monotonicity', name))
    need(native('10') and native('1010'), 'terminal and its power stay native')
    need(not native('11100') and not native('1100'), 'rational controls are not ordinary')
    cost = seed_cost('11011010', 1)
    need(cost['e'] == 158 and cost['endpoint_exponent'] == 150,
         'retained ordinary seed cost')
