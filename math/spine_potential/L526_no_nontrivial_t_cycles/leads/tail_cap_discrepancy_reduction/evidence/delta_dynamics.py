"""R3 addendum 2: the exact dynamical reading of the discrepancy delta_n."""
import itertools
from fractions import Fraction

def carry(w):
    k = len(w)
    return sum(3**(k-1-i) * 2**q for i, q in enumerate(w))

def step(y, c):
    return (3*y + c)//2 if y & 1 else y//2

print("=" * 76)
print("EXACT IDENTITY   2^{delta_n} = x_0/x_n + c*S(P)/(3^f x_n)")
print("=" * 76)
print("""  The prefix relation for the two-branch 3n+c map is
        x_n * 2^n = 3^f x_0 + c * S(P)
  (the affine constant rides the carry; at the corner c = 1).  Divide by
  3^f x_n:
        2^n / 3^f  =  x_0/x_n  +  c * S(P)/(3^f x_n).
  The left side is 2^{delta_n} with delta_n = n - f log2(3).  So the R3
  discrepancy is EXACTLY the log of the orbit's drawdown from x_0, corrected
  by the accumulated carry.  Verified on every rotation of every actual cycle
  found at two affine cells, at every prefix length.
""")
rows = 0
for (A, K, c) in [(8, 5, 2**8 - 3**5), (11, 7, -1)]:
    for w in itertools.combinations(range(A), K):
        s = carry(w)
        d = 2**A - 3**K
        if (c * s) % d:
            continue
        x0 = (c * s) // d
        if x0 <= 0:
            continue
        y, orb, ok = x0, [], True
        for j in range(A):
            orb.append(y)
            ok &= ((y & 1) == (j in w))
            y = step(y, c)
        if not ok or y != x0 or min(orb) <= 0:
            continue
        for n in range(1, A):
            f = sum(1 for q in w if q < n)
            sp = carry(tuple(q for q in w if q < n))
            xn = orb[n]
            lhs = Fraction(2**n, 3**f)
            rhs = Fraction(x0, xn) + Fraction(c * sp, 3**f * xn)
            assert lhs == rhs, (A, K, c, w, n, lhs, rhs)
            rows += 1
print(f"  [OK  ] identity exact on {rows} (cycle rotation, prefix) rows"
      f" across the (5,8) c=13 and (7,11) c=-1 cells")
print("""
  READING.  delta_n < 0 is exactly 'the orbit has risen above x_0 by more than
  the carry accounts for'.  So R3's lower edge, delta_r > -2.2270, is a bound
  on the orbit's drawdown at the crossing -- roughly x_{n_r} < 4.68 x_0 once
  the carry term is negligible, and weaker than that once the carry dominates
  (S(P)/3^f can reach 2^{sum d_nu}, which passes x_0 around sum d_nu = 73 at
  the corner, exactly the crossover computed in the strip-edge check).
  WHICH SIDE GOVERNS AT THE CORNER'S DEEP CROSSINGS IS NOT DECIDED HERE: the
  carry term dominates there, so no drawdown bound follows, and R3's posed
  sub-problem stays open exactly as filed.
""")
print("CONVERGE_DELTA_DYNAMICS_OK")
