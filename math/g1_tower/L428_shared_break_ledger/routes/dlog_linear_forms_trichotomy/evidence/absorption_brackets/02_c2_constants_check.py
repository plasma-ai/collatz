#!/usr/bin/env python3
# 02_c2_constants_check.py -- survey 20.3 seat 02 (trichotomy certify constants)
# Exact-rational certified brackets for every decisive constant in the
# L591(C.2)/(I.3) floor-10 ("no log-d") regime and the trichotomy certify
# branch, plus exact-integer LTE/dependent-face/creature checks and a small
# exact plus-form demand scan.  Fractions throughout; floats display-only.
from fractions import Fraction as F
from decimal import Decimal, getcontext

getcontext().prec = 45

# ---------- certified elementary brackets ----------

def ln_rat(q, terms=140):
    """Certified [lo,hi] for ln(q), rational q>1, atanh series with tail bound."""
    q = F(q)
    assert q > 1
    z = (q - 1) / (q + 1)
    z2 = z * z
    s = F(0)
    zp = z
    for k in range(terms):
        s += zp / (2 * k + 1)
        zp *= z2
    rem = zp / ((2 * terms + 1) * (1 - z2))  # zp == z^(2*terms+1)
    return (2 * s, 2 * s + 2 * rem)

def ln_pos_rat(x):
    """Certified ln of a positive rational (any size)."""
    x = F(x)
    if x > 1:
        return ln_rat(x)
    if x == 1:
        return (F(0), F(0))
    lo, hi = ln_rat(1 / x)
    return (-hi, -lo)

def ln_ival(a):
    """Certified ln of a positive rational interval (monotone)."""
    lo = ln_pos_rat(a[0])
    hi = ln_pos_rat(a[1])
    return (lo[0], hi[1])

def exp_rat(x, terms=200):
    """Certified [lo,hi] for e^x, rational x>0."""
    x = F(x)
    s = F(1)
    t = F(1)
    for k in range(1, terms):
        t = t * x / k
        s += t
    r = x / terms
    assert r < 1
    rem = t * r / (1 - r)
    return (s, s + rem)

# positive-interval arithmetic
def imul(a, b): return (a[0] * b[0], a[1] * b[1])
def idiv(a, b): return (a[0] / b[1], a[1] / b[0])
def iadd(a, b): return (a[0] + b[0], a[1] + b[1])
def isub(a, b): return (a[0] - b[1], a[1] - b[0])
def iaddc(a, c): return (a[0] + F(c), a[1] + F(c))
def ipow(a, n):
    r = (F(1), F(1))
    for _ in range(n):
        r = imul(r, a)
    return r

def dec(x):
    return Decimal(x.numerator) / Decimal(x.denominator)

def show(name, a):
    print(f"  {name:34s} in [{dec(a[0]):.18f}, {dec(a[1]):.18f}]")

def verdict(name, ok, margin=None):
    tag = "PASS" if ok else "FAIL"
    m = "" if margin is None else f"   margin = {margin}"
    print(f"  [{tag}] {name}{m}")
    return ok

print("=" * 78)
print("A. Certified brackets for the base constants (natural logs)")
print("=" * 78)
LN2 = ln_rat(2)          # ln 2
LN3 = ln_rat(3)          # ln 3
LNLN2 = ln_ival(LN2)     # ln ln 2  (negative)
show("ln 2", LN2)
show("ln 3", LN3)
show("ln ln 2", LNLN2)
E96 = exp_rat(F(48, 5))  # e^{9.6}
show("e^{9.6}", E96)

LN2_2 = imul(LN2, LN2)
LN2_3 = imul(LN2_2, LN2)
LN2_4 = imul(LN2_2, LN2_2)
INV_LN3 = idiv((F(1), F(1)), LN3)

print()
print("=" * 78)
print("B. (C.2) as printed: prefactor, additive constant, crossover")
print("=" * 78)
PREF = idiv((F(48), F(48)), LN2_4)                       # 48/(ln2)^4
show("48/(ln 2)^4 (C.2 prefactor)", PREF)
ADD = iaddc(LNLN2, F(2, 5))                              # lnln2 + 0.4
show("lnln2 + 0.4 (additive const)", ADD)
CROSS_EXP = isub((F(48, 5), F(48, 5)), LNLN2)            # 9.6 - lnln2
show("9.6 - lnln2 (ln of crossover)", CROSS_EXP)
BSTAR = idiv(E96, LN2)                                   # b'* = e^{9.6}/ln2
show("b'* = e^{9.6}/ln 2 (exact crossover)", BSTAR)

print()
print("  Floor-10 active  <=>  b' = d/ln H_m + 1/ln 3 <= b'*")
print("  Exact d-range:   d <= (e^{9.6}/ln 2 - 1/ln 3) * ln H_m")
R = isub(BSTAR, INV_LN3)
show("R = b'* - 1/ln3 (exact d-coefficient)", R)

print()
print("=" * 78)
print("C. Decisive verdicts on the recollected constants 21300 / 22845 / 15835")
print("=" * 78)
ok = True
# (1) the range coefficient
ok &= verdict("d <= 21300*ln H_m  =>  floor-10 active   (need R >= 21300)",
              R[0] >= 21300, f"{dec(isub(R,(F(21300),F(21300)))[0]):.6f} (of 21300: {float((R[0]-21300)/21300):.2e} rel)")
ok &= verdict("L610's certified remark 'threshold exceeds 21301' (b'* > 21301)",
              BSTAR[0] > 21301, f"{dec(isub(BSTAR,(F(21301),F(21301)))[0]):.6f}")
# equivalent inline form: 21300 + 1/ln3 <= b'*
LHS = iaddc(INV_LN3, 21300)
ok &= verdict("21300 + 1/ln 3 <= b'* (the inline range check)",
              LHS[1] <= BSTAR[0], f"{dec(isub(BSTAR, LHS)[0]):.6f}")
# (2) the nat cap coefficient
CNAT = imul(PREF, imul(LN3, (F(100), F(100))))           # 4800 ln3/ln2^4
show("C_nat = 4800*ln3/(ln2)^4", CNAT)
ok &= verdict("cap coeff (nats): C_nat <= 22845", CNAT[1] <= 22845,
              f"{dec(isub((F(22845),F(22845)), CNAT)[0]):.6f} ({float((22845-CNAT[1])/22845):.2e} rel)")
# (3) the bit cap coefficient
CBIT = imul(CNAT, LN2)                                   # 4800 ln3/ln2^3
show("C_bit = 4800*ln3/(ln2)^3", CBIT)
ok &= verdict("certify coeff (bits): C_bit <= 15835", CBIT[1] <= 15835,
              f"{dec(isub((F(15835),F(15835)), CBIT)[0]):.6f} ({float((15835-CBIT[1])/15835):.2e} rel)")
# (4) the printed '=' between the two roundings
E22845 = imul((F(22845), F(22845)), LN2)
show("22845*ln2 (vs printed 15835)", E22845)
print(f"  note: 22845*ln m = 15835*log2 m as PRINTED is off by "
      f"[{dec(isub((F(15835),F(15835)),E22845)[1]):.6f}, {dec(isub((F(15835),F(15835)),E22845)[0]):.6f}] in the bit coefficient (each rounding separately valid as a cap).")

print()
print("=" * 78)
print("D. The rounded-0.0335 seam: does the range constant survive the route's")
print("   own rounded additive constant?  (crossover e^{10-0.0335} = e^{9.9665})")
print("=" * 78)
E9_9665 = imul(E96, exp_rat(F(733, 2000)))               # e^{9.6}*e^{0.3665}
show("e^{9.9665} (rounded-const crossover)", E9_9665)
Rp = isub(E9_9665, INV_LN3)
show("R' = e^{9.9665} - 1/ln3", Rp)
verdict("under rounded 0.0335 the 21300 range FAILS (expect R' < 21300)",
        Rp[1] < 21300, f"short by {dec(isub((F(21300),F(21300)), Rp)[0]):.6f}")
print("  => the route page's rounded 'B = max{log b' + 0.0335, 10}' cannot")
print("     derive its own printed range 'd <= 21,300 ln m'; only the exact")
print("     additive constant lnln2 + 0.4 sustains 21300 (margin ~0.17).")

print()
print("=" * 78)
print("E. Battery-scale check (mantissas to 2^64, depths to ~10^3)")
print("=" * 78)
UNI = imul((F(21300), F(21300)), LN2)
show("uniform floor range 21300*ln2 (any m)", UNI)
print(f"  floor-10 active for ALL d <= {dec(UNI[0]):.2f} uniformly in m (H_m >= 2);")
print(f"  battery depth ceiling ~10^3 => headroom factor ~{float(UNI[0])/1000:.1f}x.")
M64 = imul((F(21300), F(21300)), imul((F(64), F(64)), LN2))
show("range at m = 2^64: 21300*64*ln2", M64)

print()
print("=" * 78)
print("F. Absorption lemma constants (dissolving the self-referential regime)")
print("=" * 78)
# S* = e^{9.6} ln3/ln2 - 1;  branch coupling b' <= ((v+K)/t + 1)/ln3  (exact,")
# since L3*ln2 = ln3);  case-(ii) endpoint mu(S*) = 10 EXACT (symbolic).
SSTAR = isub(imul(BSTAR, LN3), (F(1), F(1)))
show("S* = e^{9.6}*ln3/ln2 - 1", SSTAR)
ok &= verdict("S* > 23399", SSTAR[0] > 23399, f"{dec(isub(SSTAR,(F(23399),F(23399)))[0]):.6f}")
RATIO = idiv((F(15835), F(15835)), isub(SSTAR, (F(15835), F(15835))))
show("15835/(S* - 15835) (v/K threshold)", RATIO)
ok &= verdict("v >= 2.1*K suffices (need ratio < 2.1)", RATIO[1] < F(21, 10),
              f"{dec(isub((F(21,10),F(21,10)), RATIO)[0]):.6f}")
# numeric confirmation of the exact identity mu(S*) = 10:
LNL3 = ln_ival(LN3)
def ln_big_ival(a, k=15):
    """ln of a large positive interval via ln(x) = ln(x/2^k) + k*ln2 (tight)."""
    red = (a[0] / 2**k, a[1] / 2**k)
    return iadd(ln_ival(red), imul((F(k), F(k)), LN2))
MU = iadd(isub(ln_big_ival(iaddc(SSTAR, 1)), LNL3), iaddc(LNLN2, F(2, 5)))
show("mu(S*) (symbolically = 10 exactly)", MU)
verdict("mu(S*) brackets 10 tightly", MU[0] <= 10 <= MU[1] and MU[1] - MU[0] < F(1, 10**9))
# monotonicity constant: 2sM'/M <= 2/M <= 1/5 < 1 for M >= 10 (elementary).
print("  monotonicity: 2*s*M'/M <= 2/M <= 1/5 < 1 for M >= 10 (elementary).")

print()
print("=" * 78)
print("G. Bare-hop seam (for consumers WITHOUT the branch coupling)")
print("=" * 78)
SEAM = idiv((F(15835), F(15835)), UNI)
show("15835/(21300*ln2) (seam ratio)", SEAM)
print("  a bank at its own certificate d/15835 sits BELOW the floor-active")
print(f"  threshold d/(21300*ln2) by that factor (~{float(SEAM[0]):.4f}): the bare-hop")
print("  certificate does not self-sustain the regime (L610's remark);")
print("  the branch coupling (F) is what absorbs it.")

print()
print("=" * 78)
print("H. Exact-integer LTE / dependent-face checks (plus and minus forms)")
print("=" * 78)
def v2(n):
    n = abs(n)
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v
plus_ok = all(v2(3**k + 1) == (2 if k % 2 == 1 else 1) for k in range(1, 200))
minus_ok = all(v2(3**k - 1) == (1 if k % 2 == 1 else 2 + v2(k)) for k in range(1, 200))
verdict("v2(3^k+1) = 2 (k odd) / 1 (k even), k=1..199  [plus face <= 2]", plus_ok)
verdict("v2(3^k-1) = 1 (k odd) / 2+v2(k) (k even), k=1..199  [(C.3) as printed]", minus_ok)
# general-gap dependent faces: m = (2^g-1)*3^k  and  m*3^k = 2^g-1
dep1 = all(v2(3**d * ((2**g - 1) * 3**k) + (2**g - 1)) <= 2
           for g in (2, 4, 6, 10) for k in (0, 1, 2, 3) for d in range(1, 60))
dep2 = all(v2(3**d * ((2**g - 1) // 3**k) + (2**g - 1)) <= 2
           for (g, k) in ((2, 1), (4, 1), (6, 2)) if (2**g - 1) % 3**k == 0
           for d in range(1, 60))
verdict("dependent faces of v2(3^d m + 2^g-1): all instances <= 2", dep1 and dep2)
print("  => every arrival with demanded valuation >= 3 is on the independent face.")

print()
print("=" * 78)
print("I. The creature q = 5077565, word (1023, 17, 10)  [inhabited-pole checks]")
print("=" * 78)
q = 2**27 - 3**17
verdict("2^27 - 3^17 == 5077565", q == 5077565)
# Ellison patch margin at q=17: |2^27-3^17| vs 2.56^17/2 = 2^101/5^34 (exact)
lhs = 5077565 * 5**34
rhs = 2**101
verdict("Ellison-leg floor holds at the creature: 5077565 > 2.56^17/2 (exact int)",
        lhs > rhs, f"ratio = {lhs/rhs:.6f} (recorded tightest margin 1.165752)")
# F(17) = 27 ln2 - 17 ln3 > 0 (the burst floor's demand at the creature's cell)
F17 = isub(imul((F(27), F(27)), LN2), imul((F(17), F(17)), LN3))
show("F-demand at D=17: 27ln2-17ln3 (nats)", F17)
verdict("F(17) > 0 and tiny (the creature's cell is allowed, not excluded)",
        F17[0] > 0 and F17[1] < F(1, 10))
# certify display does not exclude the creature's cell: v = 27 needs only
# log2 max(m, 1023) >= 27/15835 -- automatic (>= 10 bits from the carry alone).
verdict("certify at (d,g)=(17,10), v=27: 27 <= 15835*10 (carry alone)", 27 <= 15835 * 10)

print()
print("=" * 78)
print("J. Exact plus-form demand scan (calibration, not proof): v2(3^d m + 1)")
print("=" * 78)
MOD_BITS = 64
MOD = 1 << MOD_BITS
best = (0, None)
p = 1
pow3 = {}
for d in range(1, 401):
    p = (p * 3) % MOD
    pow3[d] = p
for m in range(3, 2002, 2):
    # skip powers of 3 (dependent face)
    mm = m
    while mm % 3 == 0:
        mm //= 3
    if mm == 1:
        continue
    for d in range(1, 401):
        r = (pow3[d] * m + 1) % MOD
        v = MOD_BITS if r == 0 else (r & -r).bit_length() - 1
        if v == MOD_BITS:  # recompute exactly (never expected here)
            v = v2(3**d * m + 1)
        if v > best[0]:
            best = (v, (d, m))
vmax, (dmax, mmax) = best
import math
print(f"  max demanded valuation over odd m in [3,2001] (m != 3^k), d in [1,400]:")
print(f"    v = {vmax} at (d, m) = ({dmax}, {mmax}); cap there = 15835*log2({mmax}) "
      f"~ {15835*math.log2(mmax):,.0f}  [float, display only]")
print(f"    realized/cap ~ {vmax/(15835*math.log2(mmax)):.2e} -- the cap feeds the")
print("     certify branch only; it never binds on the battery (route's finding, reproduced).")

print()
print("=" * 78)
print(f"OVERALL DECISIVE VERDICT: {'ALL PASS' if ok else 'AT LEAST ONE FAIL'}")
print("=" * 78)
