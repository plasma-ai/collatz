"""R3 addendum: verify the strip's UPPER edge and compare it with minimality."""
import itertools, math
from fractions import Fraction

def carry(w):
    k = len(w)
    return sum(3**(k-1-i) * 2**q for i, q in enumerate(w))

FAILS = []
def check(n, c, d=""):
    if not c: FAILS.append(n)
    print(f"  [{'OK  ' if c else 'FAIL'}] {n}{(' :: ' + d) if d else ''}")

print("=" * 76)
print("A. the band's upper edge  2^n (1 - (2/3)^{K-f}) <= (767/500) 3^f")
print("=" * 76)
print("""  Derivation: S(w) = 3^k S(P) + 2^n S(V) >= 2^n S(V) >= 2^n (3^k - 2^k),
  and the band gives S(w) <= (767/500) 3^K = (767/500) 3^k 3^f.  Divide by 3^k.
  No use of x_0 being the cycle minimum.  Tested on every band-admissible word
  of every Delta>0 toy cell, at every split point with k = K-f >= 1.
""")
tested = worst = 0
worst_row = None
for (A, K) in [(8,5),(9,6),(11,7),(12,8),(13,8),(14,9),(15,10),(16,10)]:
    if 2**A - 3**K <= 0: continue
    band_hi = Fraction(767, 500) * 3**K
    for w in itertools.combinations(range(A), K):
        if carry(w) > band_hi: continue
        for n in range(1, A):
            f = sum(1 for q in w if q < n); k = K - f
            if k < 1: continue
            lhs = 2**n * (1 - Fraction(2,3)**k)
            rhs = Fraction(767,500) * 3**f
            tested += 1
            if lhs > rhs:
                worst += 1; worst_row = (A,K,w,n,float(lhs),float(rhs))
check(f"upper edge holds at every tested split", worst == 0,
      f"{tested} rows, {worst} violations"
      + (f" worst={worst_row}" if worst_row else ""))
print(f"      asymptotic edge: delta = n - f*log2(3) <= log2(767/500) = "
      f"{math.log2(767/500):.4f}")

print()
print("=" * 76)
print("B. the same edge from MINIMALITY, and where each bound wins")
print("=" * 76)
t0 = 11235001691093021257301
print(f"""  x_n = (3^f x_0 + S(P)) / 2^n and x_n >= x_0 (x_0 the cycle minimum) give
      2^n / 3^f  <=  1 + S(P)/(3^f x_0)  <=  1 + 2^(n-f)/x_0,
  since S(P) <= 2^(n-f)(3^f - 2^f).  At the corner x_0 > t_0 = {t0}
  = 2^{math.log2(t0):.2f}, so this reads

      delta_r <= log2( 1 + 2^(sum d_nu - {math.log2(t0):.2f}) ).
""")
print("      sum d_nu   minimality edge        band edge   which is stronger")
for sd in [1, 10, 30, 60, 70, 73, 76, 80, 100, 200]:
    m = math.log2(1 + 2 ** (sd - math.log2(t0)))
    print(f"      {sd:<10} {m:<22.6f} {math.log2(767/500):<11.4f}"
          f" {'minimality' if m < math.log2(767/500) else 'BAND'}")
cross = math.log2(t0) + math.log2(767/500 - 1)
print(f"\n      crossover at sum d_nu = log2(t_0) + log2(267/500) = {cross:.2f}")
check("the band edge is the stronger uniform bound past ~73 halvings-in-excess",
      cross < 80)
print(f"""
  READING.  For the first ~{cross:.0f} halvings-in-excess (so certainly the first
  ~{cross:.0f} crossings, since each block contributes at least one) minimality pins
  delta_r essentially at 0, tightening R3's strip from {math.log2(767/500)+2.2270:.4f} bits to
  ~{2.2270:.4f} bits there.  Past that point minimality decays to vacuity and the
  BAND edge is the only uniform upper bound -- which is exactly the regime the
  MCLD collapse band lives in (r >= r_2, r_2 = 12 at the filed toy cell but
  astronomically larger at the corner).  So R3's stated companion is the right
  one to carry: it is the bound that survives where the program operates.
""")
print("=" * 76)
if FAILS:
    print(f"CONVERGE_STRIP_EDGE_FAIL: {FAILS}"); raise SystemExit(1)
print("CONVERGE_STRIP_EDGE_OK")
