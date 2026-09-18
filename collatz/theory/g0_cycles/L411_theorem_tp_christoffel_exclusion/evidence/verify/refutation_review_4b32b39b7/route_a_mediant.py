"""Route A (independent reproduction, different primitive): the weighted-mediant
formula.  With x_u = rho_u/D_u, x_v = rho_v/D_v (exact Fractions),
  P = 2^{m n_u} D(v^n),  Q = 3^{n b_v} D(u^m),
  x(u^m v^n) = (x_u Q + x_v P) / (P + Q),   D(u^m v^n) = P + Q.
TP  <=>  x(u^m v^n) is not an integer (D odd, so gcd <= |D|/2 <=> D ∤ rho).
No rho of the concatenation is ever summed.  Also verifies the sign lemma
(P, Q same sign when D_u, D_v same sign) and that x lies strictly between
x_u and x_v.  Grid far beyond the author's: p <= PMAX, q <= QMAX, m,n <= EMAX,
plus very unbalanced exponents, plus the trivial words 0 (0/1) and 1 (1/0)
which the statement's formula admits and the author's grid omits.
"""
import sys
from fractions import Fraction
from math import gcd

def christoffel(p, q):
    n = p + q
    return tuple(((i + 1) * p) // n - (i * p) // n for i in range(n))

def rho_D(w):
    n = len(w); b = sum(w)
    rho = 0
    for k in range(n):
        if w[k]:
            rho += 3 ** sum(w[k + 1:]) * 2 ** k
    return rho, 2 ** n - 3 ** b

def x_of(w):
    r, D = rho_D(w)
    return Fraction(r, D)

PMAX, QMAX, EMAX = (int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (60, 40, 8)
slopes = [(0, 1), (1, 0)] + [(p, q) for p in range(1, PMAX + 1) for q in range(1, QMAX + 1) if gcd(p, q) == 1]
data = {}
for p, q in slopes:
    w = christoffel(p, q)
    r, D = rho_D(w)
    data[(p, q)] = (w, r, D, Fraction(r, D))

pairs = 0; tested = 0; fails = []; not_between = 0; sign_viol = 0
trivial_pairs = 0; trivial_tested = 0
max_gcd = 1
for (p1, q1) in slopes:
    for (p2, q2) in slopes:
        if (p1, q1) >= (p2, q2):          # unordered pairs suffice: v^n u^m is a rotation of u^m v^n
            continue
        if abs(p1 * q2 - p2 * q1) != 1:
            continue
        u, ru, Du, xu = data[(p1, q1)]
        v, rv, Dv, xv = data[(p2, q2)]
        if Du * Dv <= 0 or abs(Du * Dv) < 2:
            continue
        pairs += 1
        triv = (p1 == 0 or q1 == 0 or p2 == 0 or q2 == 0)
        if triv:
            trivial_pairs += 1
        nu, bu, nv, bv = len(u), sum(u), len(v), sum(v)
        exps = [(m, n) for m in range(1, EMAX + 1) for n in range(1, EMAX + 1)]
        exps += [(1, n) for n in range(EMAX + 1, 41)] + [(m, 1) for m in range(EMAX + 1, 41)]
        exps += [(2, n) for n in range(EMAX + 1, 25)] + [(m, 2) for m in range(EMAX + 1, 25)]
        for m, n in exps:
            A = 2 ** (m * nu); B = 3 ** (m * bu); C = 2 ** (n * nv); E = 3 ** (n * bv)
            P = A * (C - E); Q = E * (A - B)
            if (P > 0) != (Q > 0):
                sign_viol += 1
            Dw = P + Q
            x = (xu * Q + xv * P) / (P + Q)
            lo, hi = min(xu, xv), max(xu, xv)
            if not (lo < x < hi):
                not_between += 1
            tested += 1
            if triv:
                trivial_tested += 1
            if x.denominator == 1:
                fails.append((p1, q1, p2, q2, m, n, x))
            # cross-check gcd form on the smaller cases
            if m <= 3 and n <= 3:
                g = gcd(x.numerator * (Dw // x.denominator) if False else abs(Dw) // x.denominator, 1)  # placeholder
                # the gcd of rho and D equals |D| / denominator(x)
                gg = abs(Dw) // x.denominator
                max_gcd = max(max_gcd, gg)
print(f"grid p<={PMAX} q<={QMAX} m,n<={EMAX} (+ unbalanced up to 40, + trivial words 0 and 1)")
print(f"same-sign Farey-adjacent |DuDv|>=2 unordered pairs: {pairs} (of which involving a trivial word: {trivial_pairs})")
print(f"concatenations tested: {tested} (trivial-word ones: {trivial_tested})")
print(f"sign-lemma violations: {sign_viol};  x not strictly between x_u,x_v: {not_between}")
print(f"integer x(u^m v^n) found (TP counterexamples): {len(fails)}")
for f in fails[:20]:
    print("  COUNTEREXAMPLE", f)
print(f"largest gcd(rho, D) seen among m,n<=3 cases: {max_gcd}")
