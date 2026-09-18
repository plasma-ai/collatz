"""Attack (2): definitions. Independent of the author's code.

Checks, with exact Fractions:
  - the cycle equation x_0 = rho_c(w)/D(w) against a direct simulation of
    T_c on rationals with odd denominator (parity = parity of x mod 2 in Z_2,
    i.e. numerator * inverse(denominator) mod 2);
  - the lower Christoffel formula: p ones, q zeros, starts with 0, ends with
    1 (p,q >= 1), balanced; the trivial slopes 0/1 and 1/0 under the formula;
  - the known cycles' words and D values, including the 17-cycle of T_{-1};
  - rotation invariance of gcd(rho, D);
  - the equivalence gcd <= |D|/2  <=>  D does not divide rho (D odd, 3 ∤ D).
"""
from fractions import Fraction
from math import gcd, floor
import itertools, random

def christoffel(p, q):
    n = p + q
    return tuple(floor((i + 1) * p / n) - floor(i * p / n) for i in range(n))

def christoffel_exact(p, q):
    n = p + q
    return tuple(((i + 1) * p) // n - (i * p) // n for i in range(n))

def rho_D(w, c):
    n = len(w); b = sum(w)
    D = 2 ** n - 3 ** b
    rho = 0
    for k in range(n):
        if w[k]:
            ones_after = sum(w[k + 1:])
            rho += c * 3 ** ones_after * 2 ** k
    return rho, D

def parity(x):
    # x a Fraction with odd denominator: parity in Z_2
    assert x.denominator % 2 == 1
    return (x.numerator * pow(x.denominator, -1, 2)) % 2  # denominator odd -> inverse mod 2 is 1

def T(x, c):
    if parity(x) == 1:
        return (3 * x + c) / 2
    return x / 2

def simulate_word(x, c, n):
    w = []
    for _ in range(n):
        w.append(parity(x))
        x = T(x, c)
    return tuple(w), x

random.seed(411)
# 1. cycle equation vs simulation on random words, both signs
bad = 0
for trial in range(3000):
    n = random.randint(1, 14)
    w = tuple(random.randint(0, 1) for _ in range(n))
    for c in (1, -1):
        rho, D = rho_D(w, c)
        x0 = Fraction(rho, D)
        word, xn = simulate_word(x0, c, n)
        if word != w or xn != x0:
            bad += 1
            print("MISMATCH", w, c, x0, word, xn)
print("cycle equation vs simulation: mismatches =", bad, "(3000 random words x 2 signs)")

# 2. Christoffel formula
issues = 0
for p in range(1, 40):
    for q in range(1, 40):
        if gcd(p, q) != 1:
            continue
        w = christoffel_exact(p, q)
        assert w == christoffel(p, q) or (p + q) > 50  # float formula agrees at small sizes
        if sum(w) != p or len(w) != p + q or w[0] != 0 or w[-1] != 1:
            issues += 1
        # balance: any two factors of equal length differ in #ones by <= 1 (cyclically)
        ww = w + w
        for L in range(1, p + q):
            counts = {sum(ww[i:i + L]) for i in range(p + q)}
            if max(counts) - min(counts) > 1:
                issues += 1
                break
print("Christoffel formula (p,q<40): issues =", issues)
print("Christoffel 3/5 =", "".join(map(str, christoffel_exact(3, 5))), "(expected 00100101)")
print("Christoffel 7/4 =", "".join(map(str, christoffel_exact(7, 4))))
print("trivial slopes under the formula: 0/1 ->", christoffel_exact(0, 1), " 1/0 ->", christoffel_exact(1, 0))

# 3. Known cycles
for name, w, c in [("T+1 {1,2}", (0, 1), 1), ("T-1 {1}", (1,), -1), ("T-1 {5,7,10}", (0, 1, 1), -1),
                   ("T-1 17-cycle", (1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0), -1), ("T-1 17-cycle rot", (0, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1), -1),
                   ("fixed point 0", (0,), 1)]:
    rho, D = rho_D(w, c)
    x0 = Fraction(rho, D)
    word, _ = simulate_word(x0, c, len(w))
    orbit = [x0]
    for _ in range(len(w) - 1):
        orbit.append(T(orbit[-1], c))
    print(f"{name}: w={''.join(map(str,w))} D={D} rho={rho} x0={x0} integer={x0.denominator==1} orbit={[int(o) for o in orbit] if x0.denominator==1 else orbit}")

# 4. rotation invariance of gcd(rho, D) and equivalence of the bound with non-divisibility
viol_rot = 0; viol_equiv = 0; three_divides = 0
for n in range(1, 13):
    for w in itertools.product((0, 1), repeat=n):
        rho, D = rho_D(w, 1)
        g = gcd(abs(rho), abs(D))
        for r in range(1, n):
            wr = w[r:] + w[:r]
            rr, Dr = rho_D(wr, 1)
            if gcd(abs(rr), abs(Dr)) != g:
                viol_rot += 1
        divides = (rho % D == 0)
        bound = (2 * g <= abs(D))
        if divides == bound:
            viol_equiv += 1
        if sum(w) >= 1 and D % 3 == 0:
            three_divides += 1
print("rotation invariance violations (all words n<=12):", viol_rot)
print("cases where (D | rho) and (gcd <= |D|/2) fail to be opposites:", viol_equiv)
print("words with b>=1 and 3 | D:", three_divides)
