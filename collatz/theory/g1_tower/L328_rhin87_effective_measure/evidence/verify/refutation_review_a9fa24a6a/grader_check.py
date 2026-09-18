from fractions import Fraction
from decimal import Decimal, getcontext
getcontext().prec = 150

# Case A window floors, exact integers
assert 2**79 < 3**50 and 3**5 < 2**8 and 3**2050 > 2**3249 and 3**205 < 2**327
assert Fraction(3249, 2050) - Fraction(79, 50) == Fraction(1, 205)
assert Fraction(8, 5) - Fraction(327, 205) == Fraction(1, 205)
assert 360 > 205

# Case B seam: in-window (50p > 79q, 5p < 8q) => p > q >= 1, p >= 2, H = p
viol = [(p, q) for q in range(1, 3001) for p in range(-10, 3 * q + 1)
        if 50 * p > 79 * q and 5 * p < 8 * q
        and not (p >= 2 and p > q and max(abs(-p), abs(q)) == p)]
assert viol == []
assert not any(50 * p > 79 and 5 * p < 8 for p in range(-5, 6))   # q = 1 is Case A

# kappa bracket with an own ln 2 series: ln 2 = sum_{k>=1} 1/(k 2^k)
K = 200
s = sum((Fraction(1, k * 2**k) for k in range(1, K + 1)), Fraction(0))
ln2_lo, ln2_hi = s, s + Fraction(1, (K + 1) * 2**K)
assert Decimal(ln2_lo.numerator) / ln2_lo.denominator < Decimal(2).ln() < Decimal(ln2_hi.numerator) / ln2_hi.denominator
A, B = ln2_hi.numerator, ln2_hi.denominator
Al, Bl = ln2_lo.numerator, ln2_lo.denominator
assert 8**133 * A**10 < 360**10 * 5**133 * B**10          # kappa = 360 valid
assert 8**133 * Al**10 > 359**10 * 5**133 * Bl**10        # 359 invalid
assert 8**133 == 2**399
print("(8/5)^13.3 ln2 =", (Decimal(8) / 5) ** (Decimal(133) / 10) * Decimal(2).ln())

# integer Gauss-map CF of log2 3 (no series, no floats)
def cf_log2_3(n):
    a2, a3, b2, b3 = 0, 1, 1, 0
    out = []
    for _ in range(n):
        j = 0
        while True:
            u, v = (j + 1) * b2 - a2, (j + 1) * b3 - a3
            if u <= 0 and v <= 0: le = True
            elif u >= 0 and v >= 0: le = False
            elif u > 0: le = 2**u <= 3**(-v)
            else: le = 3**v <= 2**(-u)
            if not le: break
            j += 1
        out.append(j)
        a2, a3, b2, b3 = b2, b3, a2 - j * b2, a3 - j * b3
    return out
cf = cf_log2_3(16)
P, Q = [0, 1], [1, 0]
for a in cf:
    P.append(a * P[-1] + P[-2]); Q.append(a * Q[-1] + Q[-2])
conv = list(zip(P[2:], Q[2:]))
print("cf", cf, "\nq_k", [q for _, q in conv])
assert [q for _, q in conv][:10] == [1, 1, 2, 5, 12, 41, 53, 306, 665, 15601]
assert all(q2**10 < 360**10 * q1**133 for (_, q1), (_, q2) in zip(conv, conv[1:]))
for (_, q1), (_, q2) in zip(conv, conv[1:]):                   # measure on convergents
    assert 360**10 * q1**143 > (q1 * (q1 + q2))**10

# consumption arithmetic
prod = 10**7980 * 360**100 * 1000002**100 * 2**53
assert 2**29403 < prod < 2**29405 and prod.bit_length() - 1 == 29404
assert 100 * 133 * 6 == 7980 * 10
assert 2**53 * ln2_lo.numerator**100 > ln2_lo.denominator**100   # 53/100 > log2(1/ln 2)
T = (Decimal(133) / 10) * (Decimal(10)**6).ln() / Decimal(2).ln() + Decimal(360).ln() / Decimal(2).ln() + Decimal(1000002).ln() / Decimal(2).ln() + Decimal(53) / 100
print("T =", T)
assert Decimal("294.03") < T < Decimal("294.05")
print("ALL GRADER CHECKS PASS")
