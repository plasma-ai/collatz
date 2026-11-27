"""Complete two-separated-E-block payer test at S_N, at a stated E budget.

All initial reserve lengths and all O counts are represented analytically.
No conclusion is made above the specified E budget.
"""
from fractions import Fraction as F
from functools import lru_cache
from .common import require, write_result

N = 527 + 243 * 2**3940 * (7429 + 2**2048)
CHECKS = 0


def need(x, message):
    global CHECKS
    CHECKS += 1
    require(x, message)


def val3(z):
    need(z != 0, 'nonzero valuation argument')
    v = 0
    while z % 3 == 0:
        z //= 3
        v += 1
    return v


@lru_cache(None)
def powN(k):
    return pow(2, N % (2 * 3**(k-1)), 3**k)


def raw_val(A, B):
    v = 0
    while (A * powN(v+1) + B) % 3**(v+1) == 0:
        v += 1
        need(v < 4096, 'explicit precision cap reached; no result on abort')
    return v


def sign(A, B):
    if not A:
        return (B > 0) - (B < 0)
    if A < 0:
        return -sign(-A, -B)
    if B >= 0:
        return 1
    # Exact dominance for rational coefficients, without expanding 2**N.
    num = (-B / A).numerator
    den = (-B / A).denominator
    cut = max(0, num.bit_length() - den.bit_length() + 2)
    need(N >= cut, 'fixture exponent exceeds the exact dominance threshold')
    return 1


def evaluate(A, B, D):
    need(raw_val(A, B) >= val3(D), 'whole native ternary divisor')
    a, b = F(A, D), F(B, D)
    return a, b


def candidate(kind, r, s, m, u, v, A, B, D):
    need(0 <= m <= N and u >= 1 and v >= 1, 'legal normal form ranges')
    a, b = evaluate(A, B, D)
    need(sign(a, b-2) >= 0, 'positive odd original')
    paid = sign(a-F(512,729), b+F(400,729)) < 0
    # Replay the exact compressed inverse word from shifted S_N=3**N.
    aa, bb, dd = 3**m, 0, 2**m
    for letter, count in [('E',r), ('O',u), ('E',s), ('O',v)]:
        if not count:
            continue
        if letter == 'E':
            aa, bb = 2**count*aa, 2**count*bb-(2**count-1)*dd
        else:
            need(raw_val(aa,bb)-val3(dd) >= count, 'entire inverse O block is native')
            aa, bb, dd = aa*2**count, bb*2**count, dd*3**count
    need(F(aa,dd)==a and F(bb,dd)==b, 'normal form equals full inverse replay')
    return {'regime':kind, 'r':r, 's':s, 'm':m, 'u':u, 'v':v,
            'E':r+s, 'O_excess':u+v-m,
            'q_plus_one':{'A':str(a), 'B':str(b)},
            'leading_ratio_to_original':str(a/F(512,729)), 'paid':paid}


def key(row):
    p = row['q_plus_one']
    return F(p['A']), F(p['B'])


def run(budget):
    rows = []
    single = []
    for r in range(1,budget+1):
        R = 2**r-1
        a = val3(R)
        C = R//3**a
        W = raw_val(2**r, -2**a*C)
        if W:
            A = 2**(r+W)
            B = -2**(a+W)*C
            aa, bb = evaluate(A,B,3**W)
            single.append({'r':r,'m':a,'w':W,'paid':sign(aa-F(512,729),bb+F(400,729))<0,
                           'q_plus_one':{'A':str(aa),'B':str(bb)}})
        for s in range(1,budget-r+1):
            # First O run has not crossed the reserve. All u and m eliminated.
            for u in range(1,a+1):
                shadow = 2**(s+u)*(R//3**u) + 2**s-1
                d = val3(shadow)
                m = u+d
                C2 = shadow//3**d
                w = raw_val(2**(r+s), -2**d*C2)
                if w == 0:
                    continue  # No reserve crossing, hence provably cannot pay.
                v = d+w
                rows.append(candidate('before',r,s,m,u,v,
                    2**(r+s+w),-2**(d+w)*C2,3**w))
            # First O run already crosses; its actual maximal valuation is W.
            for j in range(1,W+1):
                m,u = a,a+j
                A2 = 2**(r+j+s)
                B2 = -2**(s+a+j)*C - 3**j*(2**s-1)
                v = raw_val(A2,B2)-j
                need(v >= 0, 'first native guard persists through second E block')
                if not v:
                    continue  # Ends even; cannot improve over its odd predecessor.
                rows.append(candidate('after',r,s,m,u,v,
                    2**v*A2,2**v*B2,3**(j+v)))
    payers=[r for r in rows if r['paid']]
    best=min(rows,key=key)
    result={'fixture':'t*=7429+2^2048, N=527+243*2^3940*t*',
            'E_budget':budget,'scope':'complete one/two E-block payer test at S_N within total E budget; no O or source-reserve cutoff',
            'single_block_payers':[r for r in single if r['paid']],
            'two_block_payers':payers,'best':best,'candidates':len(rows),
            'checks':CHECKS,'single':single,'rows':rows}
    write_result(f'normal_form_{budget}', result)
    return result
