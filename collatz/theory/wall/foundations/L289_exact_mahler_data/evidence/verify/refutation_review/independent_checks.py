#!/usr/bin/env python3
"""Reviewer's independent legs for L289 (fresh-context review of 2026-09-18).

Routes chosen to differ structurally from the author's evidence:
  * Mahler coefficients via a forward DIFFERENCE TABLE (repeated
    first differences), not the alternating binomial sum.
  * Cylinder coefficients via (x-1)^k reduced mod (x^M - 1)
    (coefficient extraction in Z[x]/(x^M-1)), not via math.comb.
  * Generating function verified by MULTIPLYING the series by the
    denominator and comparing with the numerator, not by division.
  * Binomial transforms checked as polynomial identities at
    NEGATIVE and NON-INTEGER rationals with exact Fractions.
Exact arithmetic only.  Exit 0 iff every check passes.
"""
import sys
from fractions import Fraction
from math import comb

FAILS = []


def check(name, ok, detail=''):
    print(f"  [{'ok' if ok else 'FAIL'}] {name}" + (f" -- {detail}" if detail and not ok else ''))
    if not ok:
        FAILS.append(name)
    return ok


def v2(n):
    n = abs(int(n))
    if n == 0:
        raise ValueError('v2(0)')
    return (n & -n).bit_length() - 1


def v2f(q):
    q = Fraction(q)
    return v2(q.numerator) - v2(q.denominator)


def C(n):
    return 3 * n + 1 if n % 2 else n // 2


def gbinom(y, m):
    """Generalized binomial polynomial binom(y, m) for rational y."""
    y = Fraction(y)
    out = Fraction(1)
    for i in range(m):
        out *= (y - i) / (i + 1)
    return out


def diff_table_coeffs(values):
    """Mahler coefficients c_0..c_K from f(0..K) by a forward
    difference table: c_k = top of the k-th difference row."""
    row = list(values)
    out = []
    while row:
        out.append(row[0])
        row = [row[i + 1] - row[i] for i in range(len(row) - 1)]
    return out


def poly_mulmod(p, q, M):
    r = [0] * M
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                r[(i + j) % M] += a * b
    return r


def cylinder_coeffs_cyclotomic(m, K):
    """c_k(1_{r mod M}) for all r at once: row k is (x-1)^k mod x^M-1."""
    M = 2 ** m
    rows = []
    p = [1] + [0] * (M - 1)
    for k in range(K + 1):
        rows.append(list(p))
        p = poly_mulmod(p, [-1, 1] + [0] * (M - 2), M) if M > 2 else poly_mulmod(p, [-1, 1], M)
    return rows  # rows[k][r]


def poly_mul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


def ceil_div(a, b):
    return -((-a) // b)


# --------------------------------------------------------------- (1)
print('(1) parity indicator')
K1 = 120
par = diff_table_coeffs([j % 2 for j in range(K1 + 1)])
check('difference-table c_k(pi_1) == (-1)^(k-1) 2^(k-1), k<=120, c_0=0',
      par[0] == 0 and all(par[k] == (-1) ** (k - 1) * 2 ** (k - 1) for k in range(1, K1 + 1)))
check('sum_{odd j} binom(k,j) == 2^(k-1) for 1<=k<=200',
      all(sum(comb(k, j) for j in range(1, k + 1, 2)) == 2 ** (k - 1) for k in range(1, 201)))
# u^x series terms: |binom(x,k)(u-1)^k| <= 2^-k needs binom(x,k) in Z_2 for x in Z_2;
# check integrality of binom(x,k) at x = 0..2^10 (dense evaluation points) as a sanity anchor
check('binom(x,k) integral at integers 0..300, k<=60 (2-adic size <= 1)',
      all(gbinom(x, k).denominator == 1 for x in range(301) for k in range(61)))

# --------------------------------------------------------------- (2)
print('(2) C-step')
K2 = 120
cst = diff_table_coeffs([C(j) for j in range(K2 + 1)])


def c_closed(k):
    if k == 0:
        return Fraction(0)
    if k == 1:
        return Fraction(4)
    return Fraction((-1) ** (k - 1) * (5 * k + 4), 8) * 2 ** k


check('difference-table c_k(C) == closed form, k<=120', all(Fraction(cst[k]) == c_closed(k) for k in range(K2 + 1)))
check('c_2(C) = -7, c_3(C) = 19 by hand from C(0..3) = 0,4,1,10',
      cst[2] == 1 - 2 * 4 + 0 == -7 and cst[3] == 10 - 3 * 1 + 3 * 4 - 0 == 19)
check('multiplication rule x binom(x,k) = (k+1)binom(x,k+1) + k binom(x,k) at rational x, k<=30',
      all(y * gbinom(y, k) == (k + 1) * gbinom(y, k + 1) + k * gbinom(y, k)
          for y in [Fraction(a, b) for a in range(-9, 10) for b in (1, 2, 3, 7)] for k in range(31)))
check('v_2(c_k(C)) == k-3+v_2(5k+4) for 2<=k<=120', all(v2(cst[k]) == k - 3 + v2(5 * k + 4) for k in range(2, K2 + 1)))
check('v_2(c_k(C)) == k-3 for odd 3<=k<=119', all(v2(cst[k]) == k - 3 for k in range(3, K2 + 1, 2)))
check('EDGE: valuation law is FALSE at k=1 (v_2(4)=2, law gives -2); law scoped k>=2',
      v2(cst[1]) == 2 and 1 - 3 + v2(9) == -2)
big = [k for k in range(2, 3000) if v2(5 * k + 4) >= 6]
check('v_2(5k+4) unbounded along k=(2^j-4)/5 (k=12 gives 64): slope is a RATE, not v_2 = k+O(1)',
      12 in big and v2(5 * 12 + 4) == 6)

# --------------------------------------------------------------- (3)
print('(3) cylinder indicators')
K3 = 200
ATT = {}
ATT_first200 = {}
for m in range(1, 8):
    M = 2 ** m
    rows = cylinder_coeffs_cyclotomic(m, K3)
    ok_fd = ok_gf = ok_bound = ok_int = True
    for r in range(M):
        c = [rows[k][r] for k in range(K3 + 1)]
        # cross-check against the difference table for small m (both are exact)
        if m <= 4:
            fd = diff_table_coeffs([1 if j % M == r else 0 for j in range(K3 + 1)])
            ok_fd = ok_fd and fd == c
        # GF by multiplication: c(T) * D(T) == N(T)  (truncated at K3)
        D = [comb(M, i) for i in range(M)]
        N = poly_mul([0] * r + [1], [comb(M - r - 1, i) for i in range(M - r)])
        prod = poly_mul(c, D)[:K3 + 1]
        Npad = N + [0] * (K3 + 1 - len(N))
        ok_gf = ok_gf and prod == Npad[:K3 + 1]
        for k in range(K3 + 1):
            if c[k] != 0 and v2(c[k]) < ceil_div(k - M + 1, 2 ** (m - 1)):
                ok_bound = False
        if r == 0:
            ATT[m] = sum(1 for k in range(M, K3 + 1) if c[k] != 0 and v2(c[k]) == ceil_div(k - M + 1, 2 ** (m - 1)))
            ATT_first200[m] = sum(1 for k in range(0, 200) if c[k] != 0 and v2(c[k]) == ceil_div(k - M + 1, 2 ** (m - 1)))
    if m <= 4:
        check(f'm={m}: cyclotomic route == difference-table route, all r, k<=200', ok_fd)
    check(f'm={m}: series * denominator == numerator (GF by multiplication), all r, k<=200', ok_gf)
    check(f'm={m}: v_2(c_k) >= ceil((k-2^m+1)/2^(m-1)) for all r, all nonzero c_k, k<=200', ok_bound)
print('   attainment counts k in [M,200]:', ATT, ' | k in [0,200):', ATT_first200)
check('attainment counts (k in [M,200], r=0) == 199,148,145,140 for m=1..4',
      [ATT[m] for m in (1, 2, 3, 4)] == [199, 148, 145, 140])
check('attainment >= 140 for m<=4 under BOTH index conventions',
      all(ATT[m] >= 140 and ATT_first200[m] >= 140 for m in (1, 2, 3, 4)))
# larger k search for bound violations, m <= 6, k <= 600, all r
viol = []
for m in range(1, 7):
    M = 2 ** m
    rows = cylinder_coeffs_cyclotomic(m, 600)
    for r in range(M):
        for k in range(601):
            ck = rows[k][r]
            if ck != 0 and v2(ck) < ceil_div(k - M + 1, 2 ** (m - 1)):
                viol.append((m, r, k))
check('no violation of the valuation bound for m<=6, all r, k<=600', not viol, str(viol[:5]))
# Kummer and the induction's case analysis
check('Kummer: v_2(binom(2^m,i)) == m - v_2(i), 0<i<2^m, m<=12',
      all(v2(comb(2 ** m, i)) == m - v2(i) for m in range(1, 13) for i in range(1, 2 ** m)))
check('induction step inequality m - v_2(i) >= ceil(i/2^(m-1)) for 1<=i<2^m, m<=14',
      all(m - v2(i) >= ceil_div(i, 2 ** (m - 1)) for m in range(1, 15) for i in range(1, 2 ** m)))
check('ceiling subadditivity phi(k)-phi(k-i) <= ceil(i s), m<=8, k<=400',
      all(ceil_div(k - 2 ** m + 1, 2 ** (m - 1)) - ceil_div(k - i - 2 ** m + 1, 2 ** (m - 1)) <= ceil_div(i, 2 ** (m - 1))
          for m in range(1, 9) for k in range(2 ** m, 401) for i in range(1, 2 ** m)))
check('degree of D = 2^m - 1 and D(0)=1; degree of numerator = 2^m - 1 for every r, m<=6',
      all(len([comb(2 ** m, i) for i in range(2 ** m)]) - 1 == 2 ** m - 1
          and r + (2 ** m - r - 1) == 2 ** m - 1 for m in range(1, 7) for r in range(2 ** m)))

# consequence sentence witnesses
print('(3) consequence sentence: "no finite set of Mahler coefficients constrains the level"')
# (a) a finite prefix CAN constrain the level from below: level-1 functions a + b*pi_1 have c_2 = -2 c_1.
lvl1_prefixes = {(0, 1, -2)}  # from pi_1 itself
check('WITNESS: prefix (c_0,c_1,c_2)=(0,1,-1) is realized by a level-2 function and by NO level-1 function',
      diff_table_coeffs([0, 1, 1, 0])[:3] == [0, 1, -1] and all(-2 * c1 != -1 for c1 in (1,)) and
      not any(Fraction(c2) == -2 * Fraction(c1) for (c0, c1, c2) in [(0, 1, -1)]))
# also: the displayed lower bound itself (m=1) is that constraint: v_2(c_2) = 0 < ceil((2-2+1)/1) = 1
check('the m=1 lower bound in contrapositive rejects level 1 for that prefix (v_2(-1)=0 < 1)',
      v2(-1) < ceil_div(2 - 2 + 1, 1))
# (b) no finite prefix DETERMINES / bounds above the level: f + 1_{r + 2^L Z_2} with K < r < 2^L keeps c_0..c_K
K = 5
f0 = [j % 2 for j in range(64)]
base = diff_table_coeffs(f0)[:K + 1]
ok = True
for L in (3, 4, 5, 6):
    r = 2 ** L - 1  # r > K for L >= 3
    g = [f0[j] + (1 if j % (2 ** L) == r else 0) for j in range(64)]
    same_prefix = diff_table_coeffs(g)[:K + 1] == base
    # level exactly L: constant on 2^L classes (by construction) but not on 2^(L-1) classes
    not_const_lower = any(g[j] != g[j + 2 ** (L - 1)] for j in range(64 - 2 ** (L - 1)))
    ok = ok and same_prefix and not_const_lower
check('CONSTRUCTION: for K=5, pi_1 + 1_{2^L-1 mod 2^L} shares c_0..c_5 with pi_1 and has level exactly L, L=3..6', ok)

# --------------------------------------------------------------- (4)
print('(4) composition operator')
KU = 60


def U_col(m, K):
    return diff_table_coeffs([comb(C(j), m) for j in range(K + 1)])


U = {}
for m in range(0, 3 * KU + 41):
    col = U_col(m, KU)
    for k in range(KU + 1):
        U[(k, m)] = col[k]
check('band: U_{k,m} = 0 for 3k+1 < m <= 3k+40, k<=60 (difference-table route)',
      all(U[(k, m)] == 0 for k in range(KU + 1) for m in range(3 * k + 2, 3 * k + 41)))
check('band edge: U_{k,3k+1} = 1 for odd k, 0 for even k, k<=60',
      all(U[(k, 3 * k + 1)] == (1 if k % 2 else 0) for k in range(KU + 1)))
check('EDGE: window K=0 IS U-stable: U_{0,m} = [m=0] (c_0(f o C) = f(C(0)) = f(0) = c_0(f))',
      all(U[(0, m)] == (1 if m == 0 else 0) for m in range(0, 41)))
check('for every 1<=K<=60 some U_{k,m} != 0 with k<=K, m>K (no window K>=1 is U-stable)',
      all(any(U[(k, m)] != 0 for k in range(K + 1) for m in range(K + 1, 3 * K + 2)) for K in range(1, KU + 1)))
check('column m=1 is c_k(C): U_{k,1} == c_k(C) for k<=60', all(U[(k, 1)] == cst[k] for k in range(KU + 1)))
check('column m=0 is the constant 1: U_{k,0} = [k=0]', all(U[(k, 0)] == (1 if k == 0 else 0) for k in range(KU + 1)))
check('columns decay: v_2(U_{k,m}) >= 8 for all nonzero entries with 40<=k<=60, 1<=m<=6',
      all(v2(U[(k, m)]) >= 8 for m in range(1, 7) for k in range(40, 61) if U[(k, m)] != 0))
# composition identity on functions NOT used by the author: level-3 cylinders, binom(x,5), C itself (f o C = C^2), and a Q-valued f
KC = 30


def compose_check(fvals_long, name):
    cf = diff_table_coeffs(fvals_long)  # need indices up to 3*KC+1
    direct = diff_table_coeffs([fvals_long[C(j)] for j in range(KC + 1)])
    via_u = [sum(U[(k, m)] * cf[m] for m in range(3 * k + 2)) for k in range(KC + 1)]
    return check(f'composition identity c(f o C) = U c(f), f = {name}, k<=30', direct == via_u)


NEED = 3 * KC + 2  # values f(0..3KC+1); C(j) <= 3j+1 <= 3KC+1
for r in range(8):
    compose_check([1 if j % 8 == r else 0 for j in range(NEED)], f'1_{{{r} mod 8}}')
compose_check([comb(j, 5) for j in range(NEED)], 'binom(x,5)')
compose_check([C(j) for j in range(NEED)], 'C (so f o C = C^2)')
compose_check([Fraction(1, 3) * (j % 4) + Fraction(j % 2, 7) for j in range(NEED)], 'Q-valued level-2 function')
check('g^n(K) = 3^n K + (3^n-1)/2 by iteration, K<=20, n<=15',
      all((lambda w: w == 3 ** n * K + (3 ** n - 1) // 2)(
          (lambda K, n: [K := 3 * K + 1 for _ in range(n)][-1])(K, n)) for K in range(21) for n in range(1, 16)))
check('"triples the window": 3K+2 vs 3(K+1) -- literal tripling fails by 1 (gloss)', all(3 * K + 2 != 3 * (K + 1) for K in range(5)))

# (4d) transforms as polynomial identities at rational / negative points


def t(j, n):
    p = [1]
    for _ in range(j):
        p = poly_mul(p, [3, 3, 1])
    return p[n] if 0 <= n < len(p) else 0


pts = [Fraction(a, b) for a in range(-7, 8) for b in (1, 2, 3, 5)]
check('binom(2y,m) = sum_{j=ceil(m/2)}^m binom(j,m-j) 2^(2j-m) binom(y,j) at 60 rational y (incl. negative, non-integer), m<=25',
      all(gbinom(2 * y, m) == sum(comb(j, m - j) * 2 ** (2 * j - m) * gbinom(y, j) for j in range(ceil_div(m, 2), m + 1))
          for y in pts for m in range(26)))
check('binom(3y+1,m) = sum_j binom(y,j)(t_j(m-j)+t_j(m-1-j)) at 60 rational y, m<=25',
      all(gbinom(3 * y + 1, m) == sum(gbinom(y, j) * (t(j, m - j) + t(j, m - 1 - j)) for j in range(m + 1))
          for y in pts for m in range(26)))
check('transform ranges: binom(2y,m) terms vanish outside ceil(m/2)<=j<=m; binom(3y+1,m) terms vanish for j<ceil((m-1)/3), m<=25',
      all(comb(j, m - j) == 0 for m in range(26) for j in range(0, ceil_div(m, 2))) and
      all(t(j, m - j) + t(j, m - 1 - j) == 0 for m in range(26) for j in range(0, ceil_div(m - 1, 3))))
# (4d) pointwise identity on 0..500 with f o h read on the even class only
check('pointwise f o C = (1-pi_1)(f o h) + pi_1 (f o g) on 0..500 for f = binom(x,3) (f o h read on evens)',
      all(comb(C(x), 3) == ((1 - x % 2) * (comb(x // 2, 3) if x % 2 == 0 else 0) + (x % 2) * comb(3 * x + 1, 3)) for x in range(501)))

print()
print('FAILURES:' if FAILS else 'ALL REVIEWER CHECKS PASS', FAILS if FAILS else '')
sys.exit(1 if FAILS else 0)
