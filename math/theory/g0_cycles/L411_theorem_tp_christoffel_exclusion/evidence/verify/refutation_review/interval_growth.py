"""Do the family's trapping intervals reach arbitrarily large integers?  Walk the
Stern-Brocot path toward the critical slope sigma = 1/(log2(3) - 1) (D changes sign
there); consecutive path fractions on the SAME side of sigma are Farey-adjacent
same-sign Christoffel pairs in TP's family.  Print |x_u - x_v| and the integer count
of each such interval.  Also list the pairs (p <= 30) whose interval traps -17.
"""
from fractions import Fraction
from math import gcd, floor, ceil, log
def christoffel(p, q):
    n = p + q
    return tuple(((i + 1) * p) // n - (i * p) // n for i in range(n))
def rho_D(w):
    n = len(w); b = sum(w); rho = 0
    for k in range(n):
        if w[k]:
            rho += 3 ** sum(w[k + 1:]) * 2 ** k
    return rho, 2 ** n - 3 ** b
def x_of(p, q):
    r, D = rho_D(christoffel(p, q)); return Fraction(r, D), D
sigma = 1 / (log(3, 2) - 1)
# Stern-Brocot walk: fractions on the path to sigma
lo, hi = (1, 1), (2, 1)      # sigma is in (1, 2)
path = [lo, hi]
for _ in range(60):
    med = (lo[0] + hi[0], lo[1] + hi[1])
    path.append(med)
    if med[0] / med[1] < sigma: lo = med
    else: hi = med
    if med[1] > 3000: break
# same-side consecutive path elements that are Farey-adjacent
print("same-side Farey-adjacent path pairs (p1/q1, p2/q2): |x_u - x_v|, integers inside, |D_u|, |D_v|")
for a in path:
    for b in path:
        if a >= b or abs(a[0] * b[1] - b[0] * a[1]) != 1: continue
        if (a[0] / a[1] < sigma) != (b[0] / b[1] < sigma): continue
        xa, Da = x_of(*a); xb, Db = x_of(*b)
        if Da * Db <= 0 or abs(Da * Db) < 2: continue
        width = abs(xa - xb); cnt = max(0, ceil(max(xa, xb)) - floor(min(xa, xb)) - 1)
        if cnt >= 100:
            print(f"  {a[0]}/{a[1]}, {b[0]}/{b[1]}: width {float(width):.4g}, integers {cnt}, |D| = {abs(Da)}, {abs(Db)}; x range [{float(min(xa,xb)):.4g}, {float(max(xa,xb)):.4g}]")
print()
print("pairs with p <= 30 whose interval traps -17 (mirror of the T_{-1} 17-cycle):")
sl = [(0, 1), (1, 0)] + [(p, q) for p in range(1, 31) for q in range(1, 31) if gcd(p, q) == 1]
for a in sl:
    for b in sl:
        if a >= b or abs(a[0] * b[1] - b[0] * a[1]) != 1: continue
        xa, Da = x_of(*a); xb, Db = x_of(*b)
        if Da * Db <= 0 or abs(Da * Db) < 2: continue
        if min(xa, xb) < -17 < max(xa, xb):
            print(f"  u = {''.join(map(str, christoffel(*a)))} ({a[0]}/{a[1]}, x_u = {float(xa):.4g}), v = {''.join(map(str, christoffel(*b)))} ({b[0]}/{b[1]}, x_v = {float(xb):.4g})")
