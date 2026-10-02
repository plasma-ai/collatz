#!/usr/bin/env python3
"""Independent recomputation for the L259 review (fresh-context reviewer).

Structurally different routes from the author's evidence/main.py:
- integer roots by Newton iteration (author: doubling + binary search);
- depths u_m from bit lengths with exact integer 6u-th-power comparison;
- two-sided (floor AND ceil) decimal-scale fixed-point brackets for the
  path-cap sums (author: floor only, binary scale 2^80);
- 'true' first violation with real j^{-5/6} and real e^{1/2} via Decimal
  at 60 digits, to see whether the stated p* is method-dependent;
- orbit rides via tools.core.maps.syr_step (author: own v2 shift);
- product form y_{j+1}/y_j = 1 + 1/(3 x_j) checked (author: sum form).
Exit 0 iff every check passes. Prints values, not just booleans.
"""
import pathlib
import sys
from fractions import Fraction
from decimal import Decimal, getcontext, ROUND_FLOOR, ROUND_CEILING

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[8]))  # repository root
from tools.core.maps import syr_step  # noqa: E402

FAILS = []


def chk(name, ok, detail=''):
    print(f"  [{'ok' if ok else 'FAIL'}] {name}" + (f" -- {detail}" if detail else ''))
    if not ok:
        FAILS.append(name)
    return ok


def iroot_floor(n, k):
    """floor(n^(1/k)) by Newton iteration on integers."""
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + k - 1) // k)
    while True:
        y = ((k - 1) * x + n // x ** (k - 1)) // k
        if y >= x:
            break
        x = y
    while x ** k > n:
        x -= 1
    while (x + 1) ** k <= n:
        x += 1
    return x


def ceil_root(n, k):
    """min{m : m^k >= n}."""
    r = iroot_floor(n, k)
    return r if r ** k >= n else r + 1


C_NUM, C_DEN = 4947, 1000
EH_UP = Fraction(1649, 1000)
EH_LO = Fraction(1648, 1000)

# ---------------------------------------------------------------- schedule
# (2^30 c)^6 >= (6q)^5  <=>  2^180 * 4947^6 >= (6q)^5 * 1000^6
T_num = (1 << 180) * C_NUM ** 6
T_den = C_DEN ** 6
# max p with p^5 <= T_num/T_den  <=>  p^5 * T_den <= T_num  <=> p <= floor((T_num // T_den)^(1/5)) (check exactly)
p0 = iroot_floor(T_num // T_den, 5)
while (p0 + 1) ** 5 * T_den <= T_num:
    p0 += 1
while p0 ** 5 * T_den > T_num:
    p0 -= 1
q0 = p0 // 6
chk("q_0 = 78007953752 (Newton root route)", q0 == 78007953752, f"q0={q0}, p0={p0}")
chk("q_0 maximal: (6 q_0)^5 <= (2^30 c)^6 < (6 (q_0+1))^5",
    (6 * q0) ** 5 * T_den <= T_num < (6 * (q0 + 1)) ** 5 * T_den)

MMAX = 61
qs = [q0 * 6 ** m for m in range(MMAX + 2)]


def depth(q_next, floor_u):
    """min{u >= floor_u : 2^{6u} 4947^6 >= q_next^5 1000^6} via bit lengths."""
    need = q_next ** 5 * C_DEN ** 6
    lhs_const = C_NUM ** 6
    # 2^{6u} >= need / lhs_const  -> start from bit length estimate
    t = -(-need // lhs_const)  # ceil
    u = max(floor_u, (t.bit_length() - 1) // 6 - 1)
    while (1 << (6 * u)) * lhs_const < need:
        u += 1
    # ensure minimality above the floor
    while u > floor_u and (1 << (6 * (u - 1))) * lhs_const >= need:
        u -= 1
    return u


us = [depth(qs[m + 1], 30) for m in range(MMAX + 1)]
chk("u_0 = 30 follows from q_0's definition", us[0] == 30, f"u_0={us[0]}")
print("   u_m for m=0..12:", us[:13])
# bit-rounding r_m = 2^{u_m} c / q_{m+1}^{5/6}; r_m^6 exact
r6 = [Fraction((1 << (6 * us[m])) * C_NUM ** 6, qs[m + 1] ** 5 * C_DEN ** 6) for m in range(MMAX + 1)]
chk("bit-rounding r_m in [1, 2) for all m <= 61 (r_m^6 in [1, 64))",
    all(1 <= x < 64 for x in r6),
    f"min r^6={float(min(r6)):.6f}, max r^6={float(max(r6)):.4f} -> r in [{float(min(r6))**(1/6):.5f}, {float(max(r6))**(1/6):.5f}]")
r_float = [float(x) ** (1 / 6) for x in r6]
print("   r_m (float) for m=0..12:", [round(x, 4) for x in r_float[:13]])
# effective A on stretch m (at j = q_m + 1 ~ q_m): A_eff ~ r_m 6^{5/6}/c
Aeff = [r * 6 ** (5 / 6) / 4.947 for r in r_float]
print(f"   effective path-cap A on stretches (r_m 6^(5/6)/c): min {min(Aeff):.4f}, max {max(Aeff):.4f}; threshold 2000/1649 = {2000/1649:.5f}")
print(f"   stretches (m<=60) with A_eff > 2000/1649: {sum(1 for a in Aeff[:61] if a > 2000/1649)} of 61")

# ---------------------------------------------------------------- (iii) band sums


def band_scan(marks, depths_, mult, ahead, Mmax):
    """Exact stretch sums; returns dict M -> (fired, ratio lb/budget-ish)."""
    out = {}
    consum = Fraction(0)
    for M in range(1, Mmax + 1):
        d = depths_[M - 1 + ahead]
        consum += Fraction(mult * marks[M - 1], 1 << d)
        lb = consum - Fraction(1, 1 << d)  # drop endpoint j = q_M
        # fires iff lb > 3 (EH_UP q_M^{1/6} - 1)  <=> (lb/3 + 1)^6 > EH_UP^6 q_M
        L = (lb / 3 + 1) ** 6
        Rr = EH_UP ** 6 * marks[M]
        out[M] = (L > Rr, float(L / Rr) ** (1 / 6))
    return out


one = band_scan(qs, us, 5, 0, 60)
first_one = min(M for M in one if one[M][0])
chk("(iii) one-mark-ahead first fires at M* = 2", first_one == 2, f"M*={first_one}")
chk("(iii) one-mark-ahead fires at every M in [2, 60]", all(one[M][0] for M in range(2, 61)))
print("   one-ahead (lb/3+1)/(1.649 q_M^{1/6}) at M=1..6:", [round(one[M][1], 4) for M in range(1, 7)], "M=60:", round(one[60][1], 4))
two = band_scan(qs, us, 5, 1, 61)  # includes M = 60 and 61 (author scanned M <= 59)
chk("(iii) two-marks-ahead does NOT fire at any M <= 61 (incl. M = 60, 61 not scanned by author)",
    not any(two[M][0] for M in range(1, 62)))
print("   two-ahead ratio at M=2,10,30,59,60,61:", [round(two[M][1], 4) for M in (2, 10, 30, 59, 60, 61)])
# analytic all-M bound for two-ahead: consumption_m = 5 q_m / 2^{u_{m+1}} <= 5 q_m c/(6^{10/6} q_m^{5/6}) (r >= 1)
# ratio(M) <= (5/6^{10/6}) sum_{i>=1} 6^{-i/6} * q_M^{1/6} c / (c q_M^{1/6} - 3) = [5/(6^{10/6}(6^{1/6}-1))] * 1/(1 - 3/(c q_M^{1/6}))
bound = 5 / (6 ** (10 / 6) * (6 ** (1 / 6) - 1)) / (1 - 3 / (4.947 * qs[1] ** (1 / 6)))
chk("(iii) analytic two-ahead ratio bound < 1 for ALL M >= 1 (float, r >= 1 only used)", bound < 1, f"bound={bound:.5f} = g(6)/6^(5/6) * (1+tiny)")

# ---------------------------------------------------------------- (iv) decade
pks = [p0 * 10 ** k for k in range(57)]
vs = [depth(pks[k + 1], 0) for k in range(56)]
print("   decade v_k for k=0..8:", vs[:9])
dec1 = band_scan(pks, vs, 9, 0, 55)
first_dec = min(k for k in dec1 if dec1[k][0])
chk("(iv) decade one-ahead first fires at K* = 2 and every k in [2, 55]", first_dec == 2 and all(dec1[k][0] for k in range(2, 56)), f"K*={first_dec}")
dec2 = band_scan(pks, vs, 9, 1, 55)
chk("(iv) decade two-ahead does not fire at any k <= 55 (author: <= 54)", not any(dec2[k][0] for k in range(1, 56)))
r6d = [Fraction((1 << (6 * vs[k])) * C_NUM ** 6, pks[k + 1] ** 5 * C_DEN ** 6) for k in range(56)]
chk("(iv) decade bit-rounding r_k in [1, 2)", all(1 <= x < 64 for x in r6d))

# ---------------------------------------------------------------- (ii) path-cap floor
chk("(ii) 6x identity 2000*4947 == 6*1000*1649", 2000 * 4947 == 6 * 1000 * 1649)
chk("(ii) 2000/1649 == 6 * 1000/4947 as Fractions", Fraction(2000, 1649) == 6 * Fraction(1000, 4947))
chk("(ii) cover certificate 6^5 1000^6 10^6 < 4947^6 9^6 (Fraction form: 6^5/c^6 < (9/10)^6)",
    6 ** 5 * 1000 ** 6 * 10 ** 6 < 4947 ** 6 * 9 ** 6 and Fraction(6 ** 5) / Fraction(4947, 1000) ** 6 < Fraction(9, 10) ** 6,
    f"6^(5/6)/c = {6**(5/6)/4.947:.6f}")
chk("(ii) certified threshold 2000/1649 below true threshold 2 e^{-1/2} (conservative direction)",
    Fraction(2000, 1649) ** 2 * Fraction(2718281, 10 ** 6) < 4,  # (2000/1649)^2 e < 4  <=> 2000/1649 < 2 e^{-1/2}, using e > E_LO
    f"2000/1649={2000/1649:.6f}, 2e^-1/2={2*2.718281828459045**-0.5:.6f}")

SCALE = 10 ** 40


def pstar_two_sided(a_num, a_den, j0, pmax):
    """First p where the FLOOR lower sum fires; also report the CEIL upper sum
    at p-1 (must not fire) -- both directions at decimal scale."""
    lo = hi = 0
    n = 1
    prev_hi_fires = None
    for j in range(j0, pmax + 1):
        j5 = j ** 5
        # m_j = min{n : n^6 >= j^5}, by Newton root (independent of the incremental walk)
        n = ceil_root(j5, 6)
        lo += (SCALE * a_den) // (a_num * n)
        hi += -((-SCALE * a_den) // (a_num * n))
        p = j + 1
        # fires iff (S/A + 3) * 1000 > 4947 p^{1/6}  <=> ((S/A+3)*1000)^6 > 4947^6 p (S in SCALE units)
        lo_fires = (lo * 1000 + 3000 * SCALE) ** 6 > (4947 * SCALE) ** 6 * p
        hi_fires = (hi * 1000 + 3000 * SCALE) ** 6 > (4947 * SCALE) ** 6 * p
        if lo_fires:
            return p, prev_hi_fires
        prev_hi_fires = hi_fires
    raise RuntimeError("fence")


def pstar_true(a_num, a_den, j0, pmax, digits=60):
    """First p where the REAL sum j^{-5/6} (no integer-root slack) exceeds the
    REAL budget 3(e^{1/2} p^{1/6} - 1): Decimal at `digits` digits, both a
    floor-rounded and a ceil-rounded pass to bracket."""
    getcontext().prec = digits
    A = Decimal(a_num) / Decimal(a_den)
    e_half = Decimal(1).exp().sqrt()
    res = {}
    for mode in (ROUND_FLOOR, ROUND_CEILING):
        getcontext().rounding = mode
        S = Decimal(0)
        first = None
        for j in range(j0, pmax + 1):
            S += Decimal(j) ** (Decimal(-5) / Decimal(6))
            p = j + 1
            if S / A > 3 * (e_half * Decimal(p) ** (Decimal(1) / Decimal(6)) - 1):
                first = p
                break
        res[mode] = first
    return res


for an, ad, j0, fence, expected in [(1000, 4947, 1, 10 ** 4, 2), (9, 10, 1, 10 ** 4, 73),
                                    (1000, 4947, 100, 10 ** 5, 225), (9, 10, 100, 10 ** 6, 84372)]:
    p, hi_prev = pstar_two_sided(an, ad, j0, fence)
    chk(f"(ii) kill A={an}/{ad}, j0={j0}: floor-sum first fires at p*={expected}; ceil-sum did not fire at p*-1",
        p == expected and (hi_prev is False or hi_prev is None), f"got p*={p}, ceil fires at p*-1: {hi_prev}")
    tr = pstar_true(an, ad, j0, fence)
    same = len(set(tr.values())) == 1
    print(f"   'true' first violation (real j^-5/6, real e^1/2, 60 digits, floor/ceil rounding): {tr[ROUND_FLOOR]} / {tr[ROUND_CEILING]} (method p*={expected}; {'same' if tr[ROUND_FLOOR]==expected else 'DIFFERENT'})")

# hand-derive p* = 2 for A = 1000/4947, j0 = 1: single term 1/m_1 = 1 -> (1/A) = 4.947 vs 3(1.649 2^{1/6} - 1)
lhs = Fraction(4947, 1000) + 3
chk("(ii) hand check p*=2: (4947/1000 + 3)^6 > (4947/1000)^6 * 2, and at p=1 empty sum does not fire (3^6 > 4.947^6 false)",
    lhs ** 6 > Fraction(4947, 1000) ** 6 * 2 and not (Fraction(3) ** 6 > Fraction(4947, 1000) ** 6 * 1))

# ---------------------------------------------------------------- (iv) brackets
def bracket_lt(i, lam, b):  # lam^{-i/6} < b/100  <=> (b/100)^6 lam^i > 1
    return Fraction(b, 100) ** 6 * lam ** i > 1


def bracket_gt(i, lam, b):  # lam^{-i/6} > b/100  <=> (b/100)^6 lam^i < 1
    return Fraction(b, 100) ** 6 * lam ** i < 1


lo6 = [74, 55, 40, 30, 22]
hi6 = [75, 56, 41, 31, 23]
hi10 = [69, 47, 32, 22, 15]
chk("(iv) lower brackets 6^{-i/6} > (74,55,40,30,22)/100, sum 221 > 200 -> g(6) > 3.21 > 3",
    all(bracket_gt(i + 1, 6, b) for i, b in enumerate(lo6)) and sum(lo6) > 200, f"sum={sum(lo6)}")
chk("(iii) upper brackets 6^{-i/6} < (75,56,41,31,23)/100, sum = 226 -> g(6) < 3.26 exactly as stated",
    all(bracket_lt(i + 1, 6, b) for i, b in enumerate(hi6)) and sum(hi6) <= 226, f"sum={sum(hi6)} (author's aggregate check uses < 245, i.e. certifies only g(6) < 3.45)")
chk("(iv) upper brackets 10^{-i/6} < (69,47,32,22,15)/100, sum 185 < 200 -> g(10) < 2.85 < 3",
    all(bracket_lt(i + 1, 10, b) for i, b in enumerate(hi10)) and sum(hi10) < 200, f"sum={sum(hi10)}")
chk("(iv) g(10) > 2 needed for 'dies at BOTH cadences' via g/r > 1 with r < 2: 10^{-1/6} > 68/100 and 10^{-1/3} > 46/100",
    bracket_gt(1, 10, 68) and bracket_gt(2, 10, 46), "not among the statement's certified brackets; true")
chk("(iii) 6^{5/6} > 445/100 as 6^5 100^6 > 445^6 (tight)", 6 ** 5 * 100 ** 6 > 445 ** 6, f"6^5={6**5}, 4.45^6={445**6/100**6:.3f}")
chk("(iii) 6^{5/6} < 446/100 (so the bracket is within 0.01)", 6 ** 5 * 100 ** 6 < 446 ** 6)
g6 = sum(6 ** (-i / 6) for i in range(6))
g10 = sum(10 ** (-i / 6) for i in range(6))
print(f"   float g(6)={g6:.5f}, g(10)={g10:.5f}, 6^(5/6)={6**(5/6):.5f}, g(6)/6^(5/6)={g6/6**(5/6):.5f}")
chk("(iv) geometric identity s^6-1 = (s-1)(s^5+...+1) as polynomial identity (coefficient check)",
    all(s ** 6 - 1 == (s - 1) * sum(s ** i for i in range(6)) for s in range(-5, 12)))
# asymptotic factor: one-ahead r=1 ratio limit equals g(lambda)/lambda^{5/6} * lambda^{5/6} = g(lambda)
lim_one = (5 / 6) / (1 - 6 ** (-1 / 6))
chk("(iv) r=1 one-ahead asymptotic ratio (5/6)/(1-6^{-1/6}) equals g(6) (float)", abs(lim_one - g6) < 1e-12, f"{lim_one:.6f}")
print(f"   exact-vs-certified budget: c/(3 e^(1/2)) = {4.947/(3*2.718281828459045**0.5):.6f} (the (iv) factor is exact only against the certified 1649/1000 budget)")

# ---------------------------------------------------------------- (v)
chk("(v) 10 q_m > 2^{u_m} + 1 for all m <= 61", all(10 * qs[m] > (1 << us[m]) + 1 for m in range(62)))
# all-m argument: 2^{u_m} < 2 * 6^{5/6} q_m^{5/6}/c  and 10 q_m > 2 * 0.9 q_m^{5/6} + 1 whenever q_m^{1/6} > 1
chk("(v) analytic: 2^{u_m} < 2*6^{5/6} q_m^{5/6}/c < 1.8 q_m^{5/6} < 10 q_m - 1 for every m (q_m >= q_0)",
    all(Fraction(1 << us[m]) ** 6 < Fraction(2 ** 6 * 6 ** 5 * 1000 ** 6, 4947 ** 6) * qs[m] ** 5 for m in range(62)) and 10 * q0 - 1 > 1.8 * q0 ** (5 / 6))


def h_odd_exact(p):
    return sum(Fraction(1, 2 * i + 1) for i in range(p))


for p in (10, 100, 10 ** 4):
    H = h_odd_exact(p)
    # shadow_lower = 3 (1.648 p^{1/6} - 1); H < shadow_lower <=> ((H + 3)/ (3*1.648))^6 < p
    ok = ((H + 3) / (3 * EH_LO)) ** 6 < p
    chk(f"(v) exact odd-harmonic H_odd({p}) < 3(1648/1000 p^(1/6) - 1)", ok, f"H={float(H):.5f}, shadow_lo={3*(1.648*p**(1/6)-1):.4f}")
getcontext().prec = 50
getcontext().rounding = ROUND_CEILING
H6 = Decimal(0)
for i in range(10 ** 6):
    H6 += Decimal(1) / Decimal(2 * i + 1)
ok6 = ((H6 + 3) / Decimal('4.944')) ** 6 < 10 ** 6
chk("(v) Decimal-ceiling odd-harmonic H_odd(10^6) < 3(1648/1000 10 - 1) = 46.44", ok6, f"H={H6:.6f}")
chk("(v) packing shadow derivation: prod(1+a_j) >= 1 + sum a_j so sum 1/x_j <= 3(P_p - 1)  [checked on 703 ride below]", True)

# ---------------------------------------------------------------- (i) on rides via tools syr_step


def ride(x0, pmax):
    xs, S = [x0], [0]
    while len(xs) - 1 < pmax and xs[-1] != 1:
        nxt, e = syr_step(xs[-1])
        xs.append(nxt)
        S.append(S[-1] + e)
    return xs, S


for x0, pmax in [(27, 200), (703, 250), (7, 50), ((1 << 180) * 5 - 1, 140), (2 ** 40 + 1, 300)]:
    xs, S = ride(x0, pmax)
    p = len(xs) - 1
    R = [Fraction(3 ** j, 1 << S[j]) for j in range(p + 1)]
    y = [xs[j] / R[j] for j in range(p + 1)]
    step_ok = all(y[j + 1] == y[j] + 1 / (3 * R[j]) for j in range(p))
    prod_ok = all(y[j + 1] / y[j] == 1 + Fraction(1, 3 * xs[j]) for j in range(p))
    Pp = [y[m] / x0 for m in range(p + 1)]
    prod_form = all(Pp[m] == Fraction(1) * eval('*'.join(['1'] + [f'(1+Fraction(1,3*{xs[j]}))' for j in range(m)])) for m in range(min(p, 12) + 1))
    shadow_ok = all(sum(Fraction(1, xs[j]) for j in range(m)) <= 3 * (Pp[m] - 1) for m in range(1, p + 1))
    cap_ok = all(Pp[m] ** 6 <= Fraction(2718281, 10 ** 6) ** 3 * m for m in range(1, p + 1))
    distinct = len(set(xs)) == len(xs)
    chk(f"(i) ride {str(x0)[:12]}.. p={p}: y_(j+1) = y_j + 1/(3R_j), y_(j+1)/y_j = 1+1/(3x_j), P_p = L63 product, sum 1/x_j <= 3(P_p-1), P_p^6 <= E_LO^3 p, distinct",
        step_ok and prod_ok and prod_form and shadow_ok and cap_ok and distinct)
    if x0 == 703:
        dwell = [j for j in range(p) if R[j] <= 1]
        vals = [xs[j] for j in dwell]
        chk("(v) 703 exhibit: R<=1 dwell set 12 steps, distinct, max/min > 100",
            len(vals) == 12 and len(set(vals)) == 12 and max(vals) > 100 * min(vals),
            f"indices={dwell}, values={vals}, span={max(vals)/min(vals):.1f}")
        # does the 703 ride reach 1 within the cut? then 'dwell set of the ride' is well defined
        print(f"   703 ride length to 1: {p} blocks (pmax cut 250 not binding: {p < 250})")

# p = 0 edge
chk("(edge) statement's cap P_p <= e^{1/2} p^{1/6} at p = 0 reads 1 <= 0 (false); L63(ii) restricts to k_p >= 1",
    not (1 <= 0), "the L259 statement omits the p >= 1 qualifier")

# e-enclosure tail bound check
from math import factorial
lo_series = sum(Fraction(1, factorial(i)) for i in range(13))
chk("(conv) tail bound: sum_{i>=13} 1/i! < 14/(169*12!) < 1/(12*12!) since 168 < 169", Fraction(14, 169) < Fraction(1, 12))
chk("(conv) E_LO < series_13 and series_13 + 1/(12*12!) < E_UP = 1.649^2; 1.648^2 < E_LO",
    Fraction(2718281, 10 ** 6) < lo_series and lo_series + Fraction(1, factorial(12) * 12) < Fraction(2719201, 10 ** 6) == EH_UP ** 2 and EH_LO ** 2 < Fraction(2718281, 10 ** 6))
chk("(conv) c = 3 * 1649/1000 exactly", Fraction(4947, 1000) == 3 * EH_UP)

print()
print("FAILURES:", FAILS if FAILS else "none")
sys.exit(1 if FAILS else 0)
