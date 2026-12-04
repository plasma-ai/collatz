"""Exact adversarial tests; no LLL failure is treated as nonexistence."""
import itertools
import json
import math
import random
import sys
from fractions import Fraction as Q
from pathlib import Path

import flint

HERE = Path(__file__).resolve().parents[1]
OUT = HERE / 'output'
UTIL = Path(__file__).resolve().parents[3] / 'evidence/util'
sys.path.insert(0, str(UTIL))
from width_tools import kernel, matrix, useful, value


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def chain(b0, n, p=4, q=3):
    b, eps = [b0], []
    for _ in range(n):
        e = (-p * b[-1]) % q
        eps.append(e)
        b.append((p * b[-1] + e) // q)
    return b, eps, [b[i] + eps[i] for i in range(n)]


def primitive(v):
    g = math.gcd(*v)
    return [x // g for x in v]


def coeff(f):
    return [Q(str(x)) for x in f.coeffs()]


def evaluate(f, w, j=0):
    return sum(Q(str(x)) * w[i+j] for i, x in enumerate(f))


def bezout(f, g):
    f, g = flint.fmpq_poly(f), flint.fmpq_poly(g)
    h, A, B = f.xgcd(g)
    require(h == 1 and A*f + B*g == 1, 'coprime identity')
    c = math.lcm(*(x.denominator for x in coeff(A)+coeff(B)))
    a = [int(c*x) for x in coeff(A)]
    b = [int(c*x) for x in coeff(B)]
    require(flint.fmpq_poly(a)*f+flint.fmpq_poly(b)*g == c, 'integer identity')
    return c, a, b


def bn(f, g, w, eps, J, q=3):
    require(len(f) == len(g) == J+2, 'equal degrees')
    for h in (f, g):
        require(all(evaluate(h, w, j) == 0 for j in range(J)), 'zero shifts')
    c, a, b = bezout(f, g)
    e = math.gcd(f[-1], g[-1])
    fs, gs = f[-1]//e, g[-1]//e
    phi = [gs*x-fs*y for x,y in zip(f,g)]
    require(phi.pop() == 0 and any(phi), 'leading cancellation')
    t = Q(a[J], gs)
    require(t.denominator == 1 and b[J] == -t*fs, 'integer t')
    FJ = evaluate(phi, w, J)
    discrepancy = sum(phi[i]*(eps[i+J]-eps[i]) for i in range(J+1))
    require(c*w[0] == t*FJ, 'correct boundary identity')
    require(FJ == discrepancy and FJ % q == 0, 'discrepancy and q divisibility')
    require(matrix(eps,J,J)*flint.fmpz_mat([[x] for x in phi]) == flint.fmpz_mat(J-1,1), 'narrow membership')
    # Unequal seed degrees: phi has degree J and g has degree J+1.
    if phi[-1] != 0:
        c1, a1, b1 = bezout(phi,g)
        require(c1*w[0] == a1[J]*FJ, 'one-sided unequal boundary')
    return {'J':J, 'e':e, 'c':c, 't':str(t), 'Phi_J':str(FJ),
            'w0':w[0], 'unequal_degrees_checked':phi[-1]!=0}


def boundary():
    rows=[]
    for row in json.loads((UTIL.parent/'assets/shift_pairs.json').read_text()):
        J=row['m']+row['shift_budget']
        _,eps,w=chain(row['b0'],2*J+6)
        rows.append(dict(b0=row['b0'], **bn(*row['pair'],w,eps,J)))
    for row in json.loads((HERE/'assets/boundary_pairs.json').read_text()):
        b0,J = row['b0'],row['J']
        _,eps,w = chain(b0,2*J+6)
        rows.append(dict(b0=b0, **bn(*row['pair'],w,eps,J)))
    return rows


def extended_tt():
    rows=[]
    for row in json.loads((HERE/'assets/gcd_pairs.json').read_text()):
        b0,m,f,g = (row[k] for k in ('b0','m','f','g'))
        _,eps,w = chain(b0,80)
        require(all(evaluate(h,w,j)==0 for h in (f,g) for j in range(m)), 'retained zero shifts')
        ff,gg=flint.fmpq_poly(f),flint.fmpq_poly(g)
        require(flint.fmpq_mat([f,g]).rank()==2,'nonproportional retained pair')
        h=ff.gcd(gg)
        e=h.degree()
        d=max(ff.degree(),gg.degree())
        L=m+d-e
        require(d<=m and all(evaluate(coeff(h),w,j)==0 for j in range(L)), 'extended gcd propagation')
        rows.append({'b0':b0,'m':m,'d':d,'e':e,'L':L,'h':[str(x) for x in coeff(h)]})
    _,eps,w=chain(1,30)
    h=[-1,-1,0,1]
    require(all(evaluate(h,w,j)==0 for j in range(9)) and evaluate(h,w,9)==3,
            'plastic recurrence and exact first failure')
    return rows


def hankel(w,r):
    return flint.fmpq_mat([[flint.fmpq(str(w[i+j])) for j in range(r)] for i in range(r)])


def first_defect():
    rng=random.Random(9261)
    rows=[]
    for r in range(1,6):
        for t in (r,r+1,2*r+3):
            for attempt in range(100):
                w=[rng.randrange(-5,6) for _ in range(2*r)]
                H=hankel(w,r)
                if H.det(): break
            sol=H.solve(flint.fmpq_mat([[-w[r+i]] for i in range(r)]))
            f=[Q(str(sol[i,0])) for i in range(r)]+[Q(1)]
            # Force residuals to vanish until t, then inject discrepancy 7.
            for k in range(2*r,2*t+1):
                s=k-r
                w.append(-sum(f[i]*w[s+i] for i in range(r))+(7 if s==t else 0))
            a=evaluate(f,w,t)
            require(a==7 and all(evaluate(f,w,j)==0 for j in range(t)), 'first discrepancy')
            lhs=Q(str(hankel(w,t+1).det()))
            ell=t-r+1
            rhs=(-1)**(ell*(ell-1)//2)*Q(str(H.det()))*a**ell
            require(lhs==rhs,'exact first-discrepancy Hankel determinant')
            rows.append({'r':r,'t':t,'det_initial':str(H.det()),'det_later':str(lhs)})
    return rows


def native_controls():
    rows=[]
    for a,c,x,word in ((3,-1,5,'110'),(3,-1,7,'101'),(3,-1,17,'11110111000'),(5,1,13,'1110000')):
        y=x
        p,q,C=1,1,0
        for bit in word:
            require(y%2==int(bit),'native parity guard')
            if bit=='1':
                y=(a*y+c)//2
                p,C=a*p,a*C+c*q
            else: y//=2
            q*=2
        require(y==x and p*x+C==q*x,'native cycle')
        # Center the one-block recurrence at its actual fixed point.
        v=Q(x)+Q(C,p-q)
        require(v==0,'centered cycle has zero leading constant')
        rows.append({'a':a,'c':c,'x':x,'word':word,'p':p,'q':q,'C':C,'centered_source':str(v)})
    return rows


def polynomial_test():
    h=flint.fmpq_poly([-112,59])
    rows=[]
    for e in (1,2,4,8,16,32):
        f=h**e
        require(Q(str(f(flint.fmpq(243,128))))==Q(1,128**e),'sharp rational evaluation')
        require(sum(abs(x) for x in coeff(f))==171**e,'height')
        require(all(int(f[i])%59==0 for i in range(1,e+1)) and int(f[0])%59!=0,'mod59 constant polynomial')
        rows.append({'degree':e,'norm':171**e,'value_denominator':128**e,'root_distance':'1/7552'})
    # Test the finite bounded-alphabet repair: reduction mod59 forces constant.
    count=0
    for e in range(1,5):
        f=coeff((flint.fmpq_poly([-1,1]))*(h**e))
        n=2*e+3
        for eps in itertools.product((0,1),repeat=n):
            if all(evaluate(f,eps,s)==0 for s in range(n-len(f)+1)):
                require(len(set(eps))==1,'only constant binary strings survive')
                count+=1
    return {'sharp_evaluation':rows,'constant_binary_survivors':count}


def dichotomy(coherent=False):
    rng=random.Random(92836)
    rows=[]
    # This test reports affordable vectors found, not certified absence.
    period=80
    fixed_a=[rng.randrange(2) for _ in range(period)]
    fixed_random=[rng.randrange(2) for _ in range(4*period+4)]
    for m in (range(64,73) if coherent else (24,40,64,80)):
        length=4*(period if coherent else m)+4
        a=fixed_a if coherent else [rng.randrange(2) for _ in range(m)]
        per=len(a)
        sturm_floor=lambda i:math.isqrt(2*i*i)-i
        family={
            'terminal_defect':[a[i%per] for i in range(length)],
            'two_markers':[a[i%per] for i in range(length)],
            'sturmian':[sturm_floor(i+1)-sturm_floor(i) for i in range(length)],
            'random':fixed_random if coherent else [rng.randrange(2) for _ in range(length)],
        }
        family['terminal_defect'][3*per]^=1
        family['two_markers'][per]^=1
        family['two_markers'][2*per+per//2]^=1
        for name,eps in family.items():
            M,K=kernel(eps,m,m)
            T=Q(128**m)/(10**102*Q(243,128)**m+1)
            short=[g for g in K if sum(map(abs,g))<T]
            gcddeg=None
            if len(short)>=2:
                h=flint.fmpq_poly(short[0])
                for g in short[1:]: h=h.gcd(flint.fmpq_poly(g))
                gcddeg=h.degree()
            _,KW=kernel(eps,m,2*m+1)
            good=[g for g in KW if useful(g,m)]
            require(good,'finite useful selector found')
            g=min(good,key=lambda g:sum(map(abs,g)))
            H=sum(map(abs,g))
            G=abs(value(g))
            lower=Q(128**m-H*Q(128,243)**m)/(115*G)
            row={'m':m,'name':name,'coherent_tape':coherent,'tape':''.join(map(str,eps)),
                 'narrow_rank':len(K),'narrow_short_found':len(short),'gcd_degree':gcddeg,
                 'wide_selector_norm':H,'wide_source_lower_log10':math.log10(lower),'selector':g}
            rows.append(row)
            print({k:v for k,v in row.items() if k not in ('selector','tape')},flush=True)
    return rows


def floor_test():
    """First test of the finite-floor suggestion, using the uniform Cramer bound."""
    rows=[]
    p,q=243,128
    for exponent in (100,200,300,360):
        K=115*10**exponent
        logK=math.log(K)
        ok=[]
        for m in range(2,25001):
            logB=(m/2+1)*math.log(m)-(m-1)*math.log(2)
            z=logK+m*math.log(p/q)
            gap=m*math.log(q)-logB-z-math.log1p(math.exp(-z))
            if gap>0: ok.append(m)
        a,b=min(ok),max(ok)
        endpoints=[]
        for m in (a,b):
            left=m**(m+2)*(K*p**m+q**m)**2
            right=2**(2*m-2)*q**(4*m)
            require(left<right,'narrow exact endpoint inequality')
            endpoints.append({'m':m,'strict':True})
        # Last nonzero initial Hankel order r<a yields an eps recurrence
        # of order at most r+1<=a on a prefix of length b+r>=b+1.
        # Even the maximal possible b+a-1 is too short if this fails.
        dimension=a*(a+3)//2
        rows.append({'V_exponent':exponent,'a':a,'b':b,'eps_prefix_upper':b+a-1,
                     'quadratic_dimension_upper':dimension,
                     'worst_case_completion_length_sufficient':b>=dimension,
                     'endpoints':endpoints})
    return rows
