"""Exact elliptic, diagonal-pencil, approximation and local-divisibility tests."""
from fractions import Fraction as F
from math import isqrt, gcd, lcm

from .rows import primitive_trace


def check(ok, message):
    if not ok:
        raise ArithmeticError(message)


def square_root(q):
    q = F(q)
    if q < 0:
        return None
    n, d = isqrt(q.numerator), isqrt(q.denominator)
    return F(n, d) if n*n == q.numerator and d*d == q.denominator else None


def add(P, Q, a, b):
    # y^2 = x(x+b)(x-a) = x^3+(b-a)x^2-abx.
    if P is None:
        return Q
    if Q is None:
        return P
    x, y = P
    u, v = Q
    if x == u and y == -v:
        return None
    slope = (3*x*x+2*(b-a)*x-a*b)/(2*y) if P == Q else (v-y)/(u-x)
    nx = slope*slope-(b-a)-x-u
    return nx, -y+slope*(x-nx)


def multiply(n, P, a, b):
    Q = None
    while n:
        if n & 1:
            Q = add(P, Q, a, b)
        P = add(P, P, a, b)
        n //= 2
    return Q


def inverse_guards(P, A, B, C, D):
    if P is None:
        return None
    X, Y = P
    H = C*D
    guards = (X/(A*B*H), (X+B*H)/(B*H*C), (X-A*H)/(A*H*D))
    return [square_root(q) for q in guards]


def kernel_one(rows):
    rows = [list(map(F, row)) for row in rows]
    nr, nc = len(rows), len(rows[0])
    pivots = []
    k = 0
    for j in range(nc):
        i = next((i for i in range(k, nr) if rows[i][j]), None)
        if i is None:
            continue
        rows[k], rows[i] = rows[i], rows[k]
        scale = rows[k][j]
        rows[k] = [x/scale for x in rows[k]]
        for i in range(nr):
            if i != k and rows[i][j]:
                scale = rows[i][j]
                rows[i] = [x-scale*y for x, y in zip(rows[i], rows[k])]
        pivots.append(j)
        k += 1
        if k == nr:
            break
    free = [j for j in range(nc) if j not in pivots]
    check(len(free) == 1, 'normal Pade index in this finite test')
    vector = [F(0)]*nc
    vector[free[0]] = 1
    for i, j in enumerate(pivots):
        vector[j] = -sum(rows[i][l]*vector[l] for l in free)
    return vector


def series(base, n):
    # (1+base*z)^(-1/2).
    out = [F(1)]
    for k in range(1, n+1):
        out.append(out[-1]*F(-(2*k-1), 2*k)*base)
    return out


def pade(M, c):
    # P0+P1*(1+z/3)^(-1/2)+P2*(1-z/c)^(-1/2)
    # vanishes through degree 3M+1; each P has degree <=M.
    limit = 3*M+4
    fs = [series(F(1, 3), limit), series(F(-1, c), limit)]
    rows = []
    for n in range(M+1, 3*M+2):
        rows.append([f[n-k] for f in fs for k in range(M+1)])
    v = kernel_one(rows)
    ps = [v[:M+1], v[M+1:]]
    p0 = [-sum(p[k]*f[n-k] for p, f in zip(ps, fs) for k in range(n+1))
          for n in range(M+1)]
    polys = [p0]+ps
    scale = lcm(*(v.denominator for p in polys for v in p))
    integers = [[int(scale*v) for v in p] for p in polys]
    common = gcd(*(abs(v) for p in integers for v in p))
    integers = [[v//common for v in p] for p in integers]
    if integers[1][0] < 0:
        integers = [[-v for v in p] for p in integers]
    coeff = []
    for n in range(limit+1):
        value = F(integers[0][n]) if n <= M else F(0)
        value += sum(p[k]*f[n-k] for p, f in zip(integers[1:], fs)
                     for k in range(min(n, M)+1))
        coeff.append(value)
    check(not any(coeff[:3*M+2]), 'exact Pade cancellation')
    check(coeff[3*M+2] != 0, 'nonzero first remainder in finite test')
    return integers, coeff[3*M+2]


def det3(rows):
    a,b,c = rows
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
            -a[1]*(b[0]*c[2]-b[2]*c[0])
            +a[2]*(b[0]*c[1]-b[1]*c[0]))


def run():
    out = {}
    # The third diagonal pencil member can pass its square guard even on
    # full-fundamental ordinary cores. It fails Walsh's M parameter instead.
    g,c = 53,2
    A,B,C,D = 3*g,c*g,3*g+1,c*g-1
    check(primitive_trace(6*g+1)[0] and primitive_trace(2*c*g-1)[0],
          'third-pencil fixture has fundamental core traces')
    check(square_root(F(c*C,c+3)) == 8, 'third-pencil leading square')
    check(F(3*D,c+3) == 63, 'third-pencil y^2-7z^2=1, z=3S')
    out['walsh_third_pencil'] = {'g':g, 'a':1, 'A':A, 'B':B, 'C':C, 'D':D,
                                'second_y': '8R', 'second_z':'3S', 'b':7,
                                'required_M_squared':[str(F(3*k,c)) for k in (1,2,4)]}
    for a in range(1,65):
        for k in (1,2,4):
            check(square_root(F(3*k,2**a)) is None, 'Walsh nonsquare M test')

    # Test all nonzero rational two-torsion translations, doubling, and a
    # previously untested odd multiplication on three matched baseline points.
    ec = []
    for g, incoming_a in ((11,1),(7,2),(53,1)):
        c=2**incoming_a
        A,B,C,D=3*g,c*g,3*g+1,c*g-1
        H=C*D; a=A*H; b=B*H
        P=(F(A*B*H), F(A*B*H*H))
        check(P[1]**2==P[0]*(P[0]+b)*(P[0]-a),'baseline cubic point')
        trans=[]
        for T in ((F(0),F(0)),(F(-b),F(0)),(F(a),F(0))):
            Q=add(P,T,a,b)
            roots=inverse_guards(Q,A,B,C,D)
            trans.append({'torsion_x':str(T[0]),'X':str(Q[0]),
                          'guards':[None if z is None else str(z) for z in roots]})
            check(any(z is None for z in roots),'two-torsion misses positive cover')
        Q2=multiply(2,P,a,b)
        check(Q2[0]-a==((P[0]-a)**2-a*(a+b))**2/(4*P[1]**2),
              'literal duplication square formula')
        check(square_root(Q2[0]-a) is not None,'duplication square at positive root')
        check(inverse_guards(Q2,A,B,C,D)[2] is None,'even multiple loses S guard')
        Q5=multiply(5,P,a,b)
        roots5=inverse_guards(Q5,A,B,C,D)
        check(all(z is not None and z>0 for z in roots5),'fivefold point has rational cover')
        check(abs(Q5[1])==A*B*H*H*roots5[0]*roots5[1]*roots5[2],
              'fivefold cover signs are compatible after choosing point sign')
        check(any(z.denominator != 1 for z in roots5),'fivefold is not integral')
        support=2*3*g*C*D
        denominators=[]
        for z in roots5:
            new=z.denominator
            while (h:=gcd(new,support)) > 1:
                new//=h
            denominators.append({'denominator':str(z.denominator),'outside_support_part':str(new)})
        check(any(int(d['outside_support_part'])>1 for d in denominators), 'new denominator primes in fivefold test')
        ec.append({'g':g,'a':incoming_a,'torsion_translations':trans,
                   'fivefold_roots':list(map(str,roots5)),'fivefold_denominators':denominators})
    out['elliptic_first_tests']=ec

    # An unrelated integral control makes the gap substitution concrete. It
    # is not in the multiplier-three dyadic domain.
    A,B,C,D,t,R,S=1,11,2,10,41,29,43
    k,l=t-R,S-t
    d=C*k-D*l
    check(C*R*R-A*t*t==1 and B*t*t-D*S*S==1,'integral gap control')
    check(2*d*t==C*k*k+D*l*l,'exact gap elimination')
    check((C+B-1)==(A+1+B-1),'matched control coefficients')
    out['gap_control']={'A':A,'B':B,'t':t,'R':R,'S':S,'k':k,'l':l,'d':d}

    # First Hermite-Pade test. Finite normality/determinant checks are not a
    # theorem for arbitrary degree, c, or g.
    tests=[]
    for c in (2,4,16):
        data=[]
        for M in range(9):
            polys,rem=pade(M,c)
            data.append(polys)
            tests.append({'c':c,'degree':M,'coefficients':polys,
                          'height':max(abs(v) for p in polys for v in p),
                          'H12':sum(abs(v) for p in polys[1:] for v in p),
                          'first_remainder':str(rem)})
        for g in (5,7,11,53,101,1009):
            rows=[[sum(p[k]*g**(M-k) for k in range(M+1)) for p in polys]
                  for M,polys in enumerate(data)]
            for M in range(7):
                check(det3(rows[M:M+3])!=0,'three consecutive forms independent in finite test')
    out['pade_first_tests']=tests
    out['pade_determinant_samples']=3*6*7
    # A naive 2-adic divisibility improvement of the first gap form fails
    # even with an exact outgoing row and all incoming equations modulo 2^12.
    g,c,t,R=7,16,7481,7309
    modulus=2**12*7
    check((3*g+1)*R*R-3*g*t*t==1,'exact outgoing fifth-index row')
    J=8377
    check(primitive_trace(43)[0] and primitive_trace(223)[0],
          'both local-test cores have full fundamental units')
    T=S=1
    for _ in range((J-1)//2):
        T,S=((2*c*g-1)*T+2*(c*g-1)*S)%modulus,((2*c*g-1)*S+2*c*g*T)%modulus
    check(T==t%modulus and S==4481 and J%3 and J%7,
          'actual proper lift indices match modulo 7 times 4096')
    gap=c*S+3*R-(c+3)*t
    check(gap%c==12,'gap form need not be divisible by c from local guards')
    out['dyadic_gain_local_counterexample']={'g':g,'c':c,'t':t,'R':R,
        'j':5,'J':J,'S_mod':S,'S_mod_4096':S%4096,'gap_mod_c':gap%c,'modulus':modulus,
        'scope':'two actual proper ordinary lifts; joining factors agree only modulo 28672'}
    region=[]
    for c in (2,4,8,16,64,1024):
        d=c+3
        g=(1000*d**5+c-1)//c
        E=F(3*c,4*d*d)*(F(g)-F(1,c))**2
        Q=20*d**3*(g+1)
        check(E>2*Q and Q<g*g and 54*c*c*d*F((g+1)**2,g)<3*Q
              and 288*c*d<g,'general matched region boundary')
        region.append({'c':c,'g_boundary':g})
    out['general_matched_region_boundaries']=region
    return out
