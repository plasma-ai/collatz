from decimal import Decimal, getcontext
from fractions import Fraction
getcontext().prec = 120
ln2 = Decimal(2).ln(); ln3 = Decimal(3).ln(); L3 = ln3 / ln2
assert 2**79 < 3**50 and 3**5 < 2**8 and 3**2050 > 2**3249 and 3**205 < 2**327
assert Fraction(3249,2050)-Fraction(79,50) == Fraction(1,205) == Fraction(8,5)-Fraction(327,205)
print("(8/5)^13.3 ln2 =", (Decimal(8)/5) ** (Decimal(133)/10) * ln2)
lo = Fraction(693147180559945309417232121458176568, 10**36); hi = lo + Fraction(1, 10**36)
assert Decimal(lo.numerator)/lo.denominator < ln2 < Decimal(hi.numerator)/hi.denominator
assert 2**399 * hi.numerator**10 < 360**10 * 5**133 * hi.denominator**10   # kappa = 360 valid
assert 2**399 * lo.numerator**10 > 359**10 * 5**133 * lo.denominator**10   # kappa = 359 invalid
x = L3; cf = []
for _ in range(30):
    a = int(x); cf.append(a); x = 1/(x - a)
P, Q = [0,1], [1,0]
for a in cf:
    P.append(a*P[-1]+P[-2]); Q.append(a*Q[-1]+Q[-2])
conv = list(zip(P[2:], Q[2:]))
print("cf", cf, "\nq_k", [q for _, q in conv[:16]])
ratios = [abs(L3 - Decimal(p)/q) * 360 * Decimal(q) ** (Decimal(143)/10) for p, q in conv[:28]]
print("min slack ratio over convergents", min(ratios))
assert all(q2**10 < 360**10 * q1**133 for (_, q1), (_, q2) in zip(conv, conv[1:28]))
T = Decimal(133)/10 * (Decimal(10)**6).ln()/ln2 + Decimal(360).ln()/ln2 + Decimal(1000002).ln()/ln2 + Decimal(53)/100
prod = 10**7980 * 360**100 * 1000002**100 * 2**53
print("T =", T, " floor(100T) =", prod.bit_length()-1, " log2(1/ln2) =", -(ln2.ln())/ln2)
assert 2**29403 < prod < 2**29405 and prod.bit_length()-1 == 29404
bad = [(p,q) for q in range(1, 2001) for p in range(-5, 2*q+5)
       if Fraction(79,50) < Fraction(p,q) < Fraction(8,5) and not (p > q and p >= 2)]
assert bad == [] and not any(Fraction(79,50) < p < Fraction(8,5) for p in range(-3, 5))
print("all independent checks pass")
