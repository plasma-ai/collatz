"""Exact checks for complete periodic content and fixed H1 calibrations.

Integer/rational arithmetic; logs describe output only. Uses repository tools
and SymPy. Default runtime: seconds; finite coverage, not a universal H1 test.
This is the shared helper for the two parent evidence entry points.
"""
from pathlib import Path
import sys
HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p/'pyproject.toml').is_file())
sys.path.insert(0,str(ROOT))
from tools import Checker
CHECKER = Checker(quiet=True)
def require(condition, message):
    if not CHECKER.check(message, bool(condition)):
        raise ArithmeticError(message)

from fractions import Fraction as F
from math import gcd, log2
import json
import random

def lg_int(x):
    return log2(x)

def v2(x):
    if not x:
        return None
    return (abs(x) & -abs(x)).bit_length() - 1

def blocks(count, kind):
    rng = random.Random(305)
    out = []
    for j in range(1, count + 1):
        d = 8 + j.bit_length() - 1
        if kind == 'paired':
            g = 2
        elif kind == 'alternating':
            g = 2 + (j % 2 == 0)
        elif kind == 'thue_morse':
            g = 2 + (j - 1).bit_count() % 2
        elif kind == 'random':
            g = rng.choice([2, 3, 4])
        else:
            raise ValueError(kind)
        out.append((d, g))
    return out

def prefixes(bb, a=3, eta=1):
    ts, ms, As = ([0], [0], [0])
    for d, g in bb:
        r, ell = (d + 1, d + g + 2)
        B = eta * (a + 4 * ((1 << g) - 1)) * (1 << d)
        As.append(a ** r * As[-1] + (1 << ts[-1]) * B)
        ts.append(ts[-1] + ell)
        ms.append(ms[-1] + r)
    return (ts, ms, As)

def candidate(bb, pre, j, p, a=3):
    ts, ms, As = pre
    s, m = (ts[j], ms[j])
    ell, r = (ts[j + p] - s, ms[j + p] - m)
    D = a ** r - (1 << ell)
    B = As[j + p] - a ** r * As[j] >> s
    A, b = (-As[j] * D - (1 << s) * B, a ** m * D)
    content = gcd(A, b)
    A, b = (A // content, b // content)
    if b < 0:
        A, b = (-A, -b)
    end = j + p
    while end < len(bb) and bb[end] == bb[j + (end - j) % p]:
        end += 1
    if end == len(bb):
        return None
    d, g = bb[end]
    dp, gp = bb[j + (end - j) % p]
    common = min(d, dp) if d != dp else d + 2 + min(g, gp)
    E = ts[end] + common
    error = A * a ** ms[-1] + b * As[-1]
    require(v2(error) == E, 'v2(error) == E')
    H = abs(A) + b
    return dict(j=j, p=p, s=s, m=m, period_length=ell, period_odds=r, E=E, height_bits=lg_int(H), excess=E - lg_int(H), content_bits=lg_int(content), A=A, b=b, H=H)

def plateau_test(top=9):
    for a, eta in [(3, 1), (3, -1), (5, 1)]:
        bb = blocks(2 ** (top + 1), 'paired')
        pre = prefixes(bb, a, eta)
        for k in range(1, top + 1):
            j = 2 ** k - 1
            row = candidate(bb, pre, j, 1, a)
            d = k + 8
            require(row['E'] == (2 * k + 22) * 2 ** k + k - 2, "row['E']==(2*k+22)*2**k+k-2")
            require(row['m'] == (k + 7) * 2 ** k - 7, "row['m']==(k+7)*2**k-7")
            if a == 3 and k >= 2:
                den = row['b']
                v = 0
                while den % 3 == 0:
                    den //= 3
                    v += 1
                require(v == row['m'] - d - 1, "v==row['m']-d-1")
            if k >= 2:
                period_D = a**(d+1)-(1 << (d+4))
                content = (3**(d+1) if a == 3
                           else 5**d*gcd(17, period_D))
                require(row['b']*content == a**row['m']*period_D,
                        'complete paired gcd, both controls')
            brief = {key: value for key, value in row.items() if key not in ('A', 'b', 'H', 'denominator_three')}
            brief.update(kind='plateau', a=a, eta=eta, k=k)
            print(json.dumps(brief), flush=True)

def thue_content():
    for a in [3, 5]:
        for d in [8, 12, 24]:
            U, V = (a ** (2 * d + 2), 1 << 2 * d + 9)
            for k in range(1, 8):
                bb = [(d, 2 + j.bit_count() % 2) for j in range(1 << k)]
                ts, ms, As = prefixes(bb, a)
                D = a ** ms[-1] - (1 << ts[-1])
                C = As[-1]
                G = 1 if k < 2 else (U ** (1 << k - 2) - V ** (1 << k - 2)) // (U - V)
                require(D % G == 0 and C % G == 0, 'D%G==0 and C%G==0')
                full = gcd(C, D)
                if k >= 2:
                    u, v = (a ** (d + 1), 1 << d + 4)
                    Sigma = (2 * a + 40) * u + (3 * a + 52) * v
                    Xi = -16 * u + (4 - a) * v
                    h = 1 << k - 2
                    residual = gcd(Sigma, U - V) * gcd(Xi, U ** h + V ** h)
                    require(full == G * residual, 'full==G*residual')
                print(json.dumps(dict(kind='thue_content', a=a, d=d, k=k, period_blocks=1 << k, formal_divisor_bits=log2(G), full_content_bits=log2(full), remaining_denominator_bits=log2(D // full))), flush=True)

def thue_four(top=4):
    for a in [3, 5]:
        count = 4 ** (top + 1)
        bb = [(8 + (j.bit_length() - 1) // 2, 2 + j.bit_count() % 2) for j in range(1, count + 1)]
        pre = prefixes(bb, a)
        for k in range(1, top + 1):
            row = candidate(bb, pre, 4 ** k - 1, 4 ** k, a)
            require(row is not None, 'row is not None')
            p = 4 ** k
            require(row['m'] == ((3 * k + 23) * p - 23) // 3, "row['m']==((3*k+23)*p-23)//3")
            require(row['E'] == ((18 * k + 217) * p + 6 * k + 8) // 6, "row['E']==((18*k+217)*p+6*k+8)//6")
            require(row['b'] % a ** row['m'] == 0, "row['b'] % a**row['m']==0")
            print(json.dumps(dict(kind='thue_four', a=a, k=k, **{key: value for key, value in row.items() if key not in ('A', 'b', 'H')})), flush=True)

def defective_four(top=4):
    bb = [(8, 3), (8, 3), (8, 2)]
    for k in range(1, top + 2):
        p = 4 ** k
        thue = [j.bit_count() % 2 for j in range(p)]
        defective = [1 - x for x in thue]
        defective[0], defective[1] = (defective[1], defective[0])
        bb += [(k + 8, 2 + x) for x in defective + defective + thue]
    for a in [3, 5]:
        pre = prefixes(bb, a)
        for k in range(1, top + 1):
            p = 4 ** k
            row = candidate(bb, pre, p - 1, p, a)
            require(row is not None, 'row is not None')
            require(row['E'] == ((18 * k + 217) * p + 18 * k + 158) // 6, "row['E']==((18*k+217)*p+18*k+158)//6")
            require(row['b'] % a ** row['m'] == 0, "row['b'] % a**row['m']==0")
            print(json.dumps(dict(kind='defective_four', a=a, k=k, **{key: value for key, value in row.items() if key not in ('A', 'b', 'H')})), flush=True)

def abstract_gcd_and_swap():
    rng = random.Random(306)
    cases = 0
    for trial in range(120):
        U, V = (2 * rng.randrange(1, 20) + 1, 2 * rng.randrange(1, 20))
        if gcd(U, V) != 1:
            continue
        C, Cbar = (rng.randrange(-100, 101), rng.randrange(-100, 101))
        Sigma, Delta = (C + Cbar, C - Cbar)
        A, B = (U, V)
        for k in range(2, 9):
            C, Cbar = (A * C + B * Cbar, A * Cbar + B * C)
            A, B = (A * A, B * B)
            h = 1 << k - 2
            G = (U ** h - V ** h) // (U - V)
            exact = G * gcd(Sigma, U - V) * gcd(Delta, U ** h + V ** h)
            require(gcd(C, A - B) == exact, 'gcd(C,A-B)==exact')
            cases += 1
    print(json.dumps(dict(kind='abstract_complete_gcd', cases=cases, passed=True)), flush=True)
    for d in [8, 13, 22]:
        for k in range(3, 7):
            word = [i.bit_count() % 2 for i in range(1 << k)]
            swapped = word[:]
            swapped[0], swapped[1] = (swapped[1], swapped[0])
            u, v = (3 ** (d + 1), 1 << d + 4)
            U, V = (u * u, 2 * v * v)
            G = (U ** (1 << k - 2) - V ** (1 << k - 2)) // (U - V)
            pre = prefixes([(d, 2 + x) for x in swapped])
            D = 3 ** pre[1][-1] - (1 << pre[0][-1])
            full = gcd(pre[2][-1], D)
            require(gcd(full, G) == gcd(v - 16 * u, G), 'gcd(full,G)==gcd(v-16*u,G)')
            print(json.dumps(dict(kind='one_swap', d=d, k=k, formal_G=str(G), full_content=str(full), preserved_G=str(gcd(full, G)))), flush=True)
    for word in [[0, 0, 0, 0, 1, 1, 1, 1], [0, 1, 1, 0, 1, 0, 0, 1]]:
        pre = prefixes([(8, 2 + x) for x in word])
        D = 3 ** pre[1][-1] - (1 << pre[0][-1])
        print(json.dumps(dict(kind='balanced_eight', word=word, content=str(gcd(pre[2][-1], D)))), flush=True)


def prescribed_candidate(bb, pre, j, period, a=3, eta=1):
    ts, ms, sources = pre
    pts, pms, psource = prefixes(period, a, eta)
    ell, r, B = pts[-1], pms[-1], psource[-1]
    D = a**r - (1 << ell)
    rho = F(-sources[j]*D-(1 << ts[j])*B, a**ms[j]*D)
    A, b = rho.numerator, rho.denominator
    end = j
    while end < len(bb) and bb[end] == period[(end-j) % len(period)]:
        end += 1
    require(end < len(bb), 'prescribed completion has finite mismatch')
    d, g = bb[end]
    dp, gp = period[(end-j) % len(period)]
    common = min(d, dp) if d != dp else d+2+min(g, gp)
    E = ts[end]+common
    require(v2(A*a**ms[-1]+b*sources[-1]) == E, 'prescribed exact error')
    return E, A, b, D//gcd(B, D)


def repaired_defects(top=4):
    bb = [(8, 3), (8, 3), (8, 2)]
    for k in range(1, top+2):
        p = 4**k
        thue = [j.bit_count() % 2 for j in range(p)]
        modified = [1-x for x in thue]
        modified[0], modified[1] = modified[1], modified[0]
        bb += [(k+8, 2+x) for x in modified+modified+thue]
    pre = prefixes(bb)
    cases = 0
    for k in range(2, top+1):
        p, d, start = 4**k, k+8, 4**k-1
        thue = [j.bit_count() % 2 for j in range(p)]
        clean = [(d, 3-x) for x in thue]
        ell = sum(x+y+2 for x, y in clean)
        s = pre[0][start]
        trials = [(start+2, clean[2:]+clean[:2], s+ell+d+4),
                  (start+p+2, clean[2:]+clean[:2], s+2*ell+d+4),
                  (start+2*p, [(d, 2+x) for x in thue], s+3*ell+d)]
        for which, (j, period, expected) in enumerate(trials):
            E, A, b, denominator = prescribed_candidate(bb, pre, j, period)
            require(E == expected, 'clean repair first mismatch')
            require(b == 3**pre[1][j]*denominator, 'no prefix three cancellation')
            print(json.dumps(dict(kind='clean_repair', k=k, which=which,
                                  E=E, height_bits=log2(abs(A)+b))))
            cases += 1
    require(cases == 9, 'all clean repair cases ran')


def exact_swap_formula():
    rng = random.Random(307)
    cases = 0
    for _ in range(80):
        U, V = 2*rng.randrange(1, 30)+1, 2*rng.randrange(1, 30)
        if gcd(U, V) != 1:
            continue
        C1, Cb1 = rng.randrange(-100, 101), rng.randrange(-100, 101)
        Sigma, Xi = C1+Cb1, C1-Cb1
        C, Cb = C1, Cb1
        for k in range(2, 8):
            h = 1 << (k-2)
            C, Cb = U**h*C+V**h*Cb, U**h*Cb+V**h*C
            G, L = (U**h-V**h)//(U-V), U**h+V**h
            product = 1
            for i in range(k-2):
                product *= U**(1 << i)-V**(1 << i)
            polynomial = U**(h-1)-product
            D = U**(2*h)-V**(2*h)
            for initial, sign in ((C, 1), (Cb, -1)):
                modified = initial-sign*U**(2*h-1)*Xi
                exact = (gcd(h*Sigma-sign*Xi, U-V)*gcd(Xi, G)
                         *gcd(Xi*polynomial, L))
                require(gcd(modified, D) == exact, 'complete swap gcd')
                cases += 1
    print(json.dumps(dict(kind='exact_swap_formula', cases=cases)))


def specialized_roots():
    cases = 0
    for a in (3, 5):
        for d in range(1, 43):
            u, v = a**(d+1), 1 << (d+4)
            U, V = u*u, 2*v*v
            Sigma, Xi = (2*a+40)*u+(3*a+52)*v, -16*u+(4-a)*v
            Ma = a**(d+1)+(1 if a == 5 else -1)*(1 << d)
            require(511 % gcd(Sigma, U-V) == 0, '511 norm divisor')
            if a == 3:
                for prime, root in [(7, 4), (73, 32)]:
                    require((gcd(Sigma, U-V) % prime == 0)
                            == (u*pow(v, -1, prime) % prime == root),
                            'actual root at specialized prime')
            for k in range(2, 7):
                h = 1 << (k-2)
                require(gcd(Xi, U**h+V**h) == gcd(Ma, (1 << (9*h))+1),
                        'complete residual multiplicity')
                for sign in (1, -1):
                    norm = 511*abs(h*h+sign*6*h+1)
                    require(norm % gcd(h*Sigma-sign*Xi, U-V) == 0,
                            'swap norm divisor')
                cases += 1
    require(gcd(27, (1 << 9)+1) == 27, 'five-map prime-power residual')
    require(gcd(3**6-(1 << 5), (1 << 36)+1) == 17, 'residual seventeen')
    require(gcd(3**7-(1 << 6), (1 << 144)+1) == 193, 'residual 193')
    print(json.dumps(dict(kind='specialized_roots', cases=cases)))


def resultant_checks():
    from math import isqrt
    from sympy import Poly, Symbol, resultant
    x = Symbol('x')
    expected = [1, 9, 881, 27975137, 65107589742916033,
                13726255212690082013242301873715176321]
    cases = 0
    for t, answer in enumerate(expected, 1):
        h = 1 << t
        product = Poly(1, x)
        for i in range(t):
            product *= Poly(x**(1 << i)-1, x)
        polynomial = Poly(x**(h-1), x)-product
        R = abs(int(resultant(polynomial, Poly(x**h+1, x))))
        require(polynomial.degree() == h-2 and R == answer, 'exact resultant')
        ceil_root = isqrt(t)+(isqrt(t)**2 < t)
        require(R <= 1 << (2*h+4*h*ceil_root), 'integer resultant upper bound')
        for U in range(1, 20, 2):
            for V in range(2, 16, 2):
                if gcd(U, V) != 1:
                    continue
                raw = 1
                for i in range(t):
                    raw *= U**(1 << i)-V**(1 << i)
                value = U**(h-1)-raw
                require(R % gcd(value, U**h+V**h) == 0, 'full gcd divides resultant')
                cases += 1
    print(json.dumps(dict(kind='resultant_checks', cases=cases)))


def exact_controls():
    def affine(bits, a, eta):
        m, A = 0, 0
        for t, odd in enumerate(bits):
            if odd:
                A *= a
                m += 1
            else:
                A += eta*(1 << t)
        return len(bits), m, A
    for a, eta, bits, bank in [(3, 1, [1, 0], 2),
                               (3, -1, [1], 0),
                               (5, 1, [1, 1, 0, 0, 0], 4)]:
        ell, r, B = affine(bits, a, eta)
        require(F(-B, a**r-(1 << ell)) == bank, 'actual cycle root')
    x, bits = 7, []
    while x != 1:
        odd = x % 2
        bits.append(odd)
        x = (3*x+1)//2 if odd else x//2
    s, m, A = affine(bits, 3, 1)
    bank = F((1 << s)*2-A, 3**m)
    require(bank == 8, 'actual seed-seven completed root')
    require(3**m*bank+A == (1 << s)*2, 'actual admissible root')
    require(F(9, 4096)*(bank-1-7) == 0 and bank-1 == 7, 'Delta root convention')
    for d in range(8, 25):
        for dn in (d, d+1):
            for g in (2, 3, 4):
                require(3*(dn-d) < 2*(d+g+2), 'anchor scores decrease')
                require(3*dn-2*g-5 > 0, 'next anchor beats shallow run')
    for k in range(2, 11):
        m = (k+7)*(1 << k)-7
        E = (2*k+22)*(1 << k)+k-2
        n = E//2
        require(n-m >= 23 and 3*m-n >= 35, 'paired endpoint margins')
        require(256*max(F(1 << (2*n), 3**m), F(3**m)) < 3**n,
                'paired fully paid supplier bound')
    require(F(3840, 15587) < F(1, 4), 'paired source bound')
    require(F(8192, 19683-8192) < 1, 'two-gap source bound')
    print(json.dumps(dict(kind='actual_controls_and_margins', passed=True)))
