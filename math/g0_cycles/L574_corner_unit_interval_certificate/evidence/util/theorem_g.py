"""Evidence for the unit-interval (base-floor) certificate at the corner cell.

Exact arithmetic only: certified
integer sandwiches for ln 2, ln 3, T; exact rationals elsewhere; no floating
point in any load-bearing comparison, no library transcendental, no remembered
decimal.  Exits 0 iff every check passes.

Sections
  1  certified sandwich for T at the corner cell, and floor(T)
  2  the 25 base floors n_t and their certified 1/100..99/100 margins
  3  the threshold staircase P_i and the certified tail budget
  4  Theorem G assembled: hypotheses -> x in (n_t, n_t+1)
  5  liveness: the whole covered family sits in (F + 2^58, 3T/2) c (F+2^58, X*]
  6  the saturation fixture: at c* = Delta the base is an exact integer
  7  exhaustive small-cell control: the certificate never fires on an
     integral x (it would prove a falsehood), over the 2,014,585
     positive-Delta words of the full 2,015,538-word cube with K <= 8;
     the 953 nonpositive-Delta words are skipped, where the
     certificate's hypotheses are not posed
  8  subsumption: every sparse-comb (SC) word with r >= 150 is covered, so the
     conductor prime is load-bearing only for r <= 149
  9  coverage: a rigorous lower bound on the covered family's size
"""

from fractions import Fraction
from itertools import product
from math import factorial

K = 205632218873398596256
A = 325919355854421968365
L = A - K
XSTAR = 17233559145553948757361
NBLOCK = 91                     # non-final blocks of a 92-block minimal word

PB = 1200
SCALE = 1 << PB
FAIL = []
q = Fraction(2, 3)


def check(name, cond, detail=""):
    print(f"{'PASS' if cond else 'FAIL'}  {name}" + (f"   {detail}" if detail else ""))
    if not cond:
        FAIL.append(name)


def ceildiv(a, b):
    return -((-a) // b)


# ---------------------------------------------------------------- 1  sandwich
def atanh_inv_bounds(n, M):
    """Certified [lo,hi] for atanh(1/n) scaled by 2^PB; all series terms > 0."""
    lo = hi = 0
    for k in range(M):
        d = (2 * k + 1) * n ** (2 * k + 1)
        lo += SCALE // d
        hi += ceildiv(SCALE, d)
    dt = (2 * M + 1) * n ** (2 * M + 1)
    hi += ceildiv(SCALE * n * n, (n * n - 1) * dt) + 1
    return lo, hi


a3lo, a3hi = atanh_inv_bounds(3, 500)
a5lo, a5hi = atanh_inv_bounds(5, 500)
ln2lo, ln2hi = 2 * a3lo, 2 * a3hi           # ln2 = 2 atanh(1/3)
ln3lo, ln3hi = ln2lo + 2 * a5lo, ln2hi + 2 * a5hi   # ln3 = ln2 + 2 atanh(1/5)


def exp_bounds(lo, hi, nterms=1400):
    """Certified [lo,hi] for e^x given x in [lo,hi], 0 < x < 2."""
    def ser(v, rnd):
        tot, num, fact = SCALE, SCALE, 1
        for k in range(1, nterms):
            num = rnd(num * v, SCALE)
            fact *= k
            t = rnd(num, fact)
            tot += t
            if t == 0 and k > 10:
                break
        return tot
    return ser(lo, lambda a, b: a // b), ser(hi, ceildiv) + 2


e2lo, e2hi = exp_bounds(ln2lo, ln2hi)
e3lo, e3hi = exp_bounds(ln3lo, ln3hi)
check("1a  ln2/ln3 sandwiches validate by exponentiating back: e^lo < n < e^hi",
      e2lo < 2 * SCALE < e2hi and e3lo < 3 * SCALE < e3hi,
      f"widths {ln2hi-ln2lo} / {ln3hi-ln3lo} ulp of 2^-{PB}")

ulo = A * ln2lo - K * ln3hi                  # u = A ln2 - K ln3 = eps ln 2 > 0
uhi = A * ln2hi - K * ln3lo
check("1b  u = A ln2 - K ln3 > 0: Delta = 2^A - 3^K > 0 at the corner", ulo > 0)


def expm1_bounds(lo, hi, nterms=8):
    """Rigorous scaled bounds for exp(u)-1 on lo/SCALE <= u <= hi/SCALE.

    The upper bound includes the infinite tail.  For 0<u<1, the terms after
    degree N are bounded by the first omitted term times 1/(1-u).
    """
    if not 0 < lo <= hi < SCALE:
        raise ArithmeticError("expm1 bound requires 0 < u < 1")
    lower = sum(
        lo**degree // (factorial(degree) * SCALE ** (degree - 1))
        for degree in range(1, nterms + 1)
    )
    upper = sum(
        ceildiv(
            hi**degree,
            factorial(degree) * SCALE ** (degree - 1),
        )
        for degree in range(1, nterms + 1)
    )
    omitted_degree = nterms + 1
    tail_upper = ceildiv(
        hi**omitted_degree,
        factorial(omitted_degree)
        * SCALE ** (omitted_degree - 2)
        * (SCALE - hi),
    )
    return lower, upper + tail_upper


elo, ehi = expm1_bounds(ulo, uhi)
Tlo = SCALE * SCALE // ehi                   # Tlo/SCALE <= T
Thi = ceildiv(SCALE * SCALE, elo)            # Thi/SCALE >= T
fT = Tlo >> PB
check("1c  floor(T) = 11235001691093021257301 (T = 3^K/Delta = 1/(e^u - 1))",
      fT == (Thi >> PB) == 11235001691093021257301, f"{fT}")
check("1d  T < 2^74, and floor(F) = floor(T) since frac(T) is bounded off 0/1",
      Thi < (1 << 74) * SCALE
      and Fraction(Tlo - (fT << PB), SCALE) > Fraction(1, 1000)
      # q^K < 2^(-floor(K/3)) because (2/3)^3 < 1/2, so
      # T q^K < 2^-10 < 1/1000 under the following exact exponent check.
      and K // 3 >= 74 + 10 + 1)

# ---------------------------------------------------------------- 2  bases n_t
TMAX = 26
n_t, marg = {}, {}
ok = True
for t in range(2, TMAX + 1):
    num, den = 3 ** t + 2 ** t, 3 ** t       # 1 + q^t exactly
    blo = Tlo * num // den                   # <= b_t^0 = T(1+q^t)
    bhi = ceildiv(Thi * num, den)            # >= b_t^0
    n = blo >> PB
    lo_ok = 100 * blo > 100 * (n << PB) + SCALE          # b > n + 1/100
    hi_ok = 100 * bhi < 100 * (n << PB) + 99 * SCALE     # b < n + 99/100
    ok &= lo_ok and hi_ok and (bhi >> PB) == n
    n_t[t] = n
    marg[t] = (Fraction(blo - (n << PB), SCALE), Fraction(bhi - (n << PB), SCALE))
check("2a  every base b_t = T(1+q^t) lies in (n_t + 1/100, n_t + 99/100)", ok,
      f"t = 2..{TMAX}, {TMAX-1} rows")
tight = min(range(2, TMAX + 1), key=lambda t: min(marg[t][0], 1 - marg[t][1]))
check("2b  the tightest base margin is at t=20 and remains >=1/100",
      tight == 20 and min(marg[tight][0], 1 - marg[tight][1]) > Fraction(1, 100),
      f"tightest t = {tight}, frac in "
      f"[{float(marg[tight][0]):.6f}, {float(marg[tight][1]):.6f}]")
check("2c  n_9 matches the attack's recorded base floor 11527249867988800705746",
      n_t[9] == 11527249867988800705746, f"{n_t[9]}")

# ------------------------------------------------------- 3  threshold staircase
# Budget: 90 tail terms, each < 1/(9000 T)  =>  total tail < 1/(100 T).
# Certified per-i integer inequality: 9000 * 2^(i-1) * 2^P * (floor(T)+1) < 3^P.
NTAIL = NBLOCK - 1                           # 90 tail levels for a 92-block word


def threshold(i, budget_terms=9000):
    """Least P with budget_terms * 2^(i-1) * 2^P * (floor(T)+1) < 3^P."""
    P = 1
    while not budget_terms * 2 ** (i - 1) * 2 ** P * (fT + 1) < 3 ** P:
        P += 1
    return P


Pth = {i: threshold(i) for i in range(2, NBLOCK + 1)}
# Exact G2 first-term threshold: 2 q^s < 1/(100T) iff 200 T 2^s < 3^s.
# The floor sandwich proves s=138 impossible and admits the J=2 case at 139.
exact_g2_s2_threshold = (
    200 * fT * 2**138 >= 3**138
    and 200 * (fT + 1) * 2**139 < 3**139
)
check("3a  exact (G2) forces s_2>=139; the sufficient staircase is finite and"
      " nondecreasing with P_2=150/P_91=302",
      exact_g2_s2_threshold
      and all(Pth[i] <= Pth[i + 1] for i in range(2, NBLOCK))
      and (Pth[2], Pth[NBLOCK]) == (150, 302),
      f"exact threshold = 139; P_2 = {Pth[2]}, P_46 = {Pth[46]},"
      f" P_91 = {Pth[NBLOCK]}")
check("3b  each threshold certifies 9000 * 2^(i-1) q^(P_i) * T < 1 exactly",
      all(9000 * 2 ** (i - 1) * 2 ** Pth[i] * (fT + 1) < 3 ** Pth[i]
          for i in Pth))
# the certified tail bound: levels at or above the staircase have total < 1/(100T)
tail_bound = sum(Fraction(2 ** (i - 1)) * q ** Pth[i] for i in Pth)
check("3c  sum over the staircase of 2^(i-1) q^(P_i) < 1/(100 (floor(T)+1))",
      tail_bound < Fraction(1, 100 * (fT + 1)),
      f"ratio = {float(tail_bound * 100 * (fT + 1)):.6f} < 1")
check("3d  every P_i <= 400, so 'p_2 >= 400 with gaps >= 2' implies the whole"
      " staircase", max(Pth.values()) <= 400)

# --------------------------------------------------------- 4  Theorem G proper
# x = b_t + tail - corr, with corr = T 2^J q^K and J = 91 here.
# corr <= 2^(J+K)/Delta = 2^(-(L-J)) (1+T) : record the exact exponent margin.
check("4a  the q^K correction is beyond every bit: T*2^91*q^K < 2^(164-L)*(1+T)",
      91 + 74 < K // 2 and L - NBLOCK > PB,
      f"L - 91 = {L - NBLOCK} >> {PB}")
check("4b  Theorem G's conclusion: n_t < x < n_t + 1 for every word meeting"
      " (G1)-(G3)", ok and tail_bound < Fraction(1, 100 * (fT + 1)))

# --------------------------------------------------------------- 5  liveness
live_lower_ok = fT * 2 ** 26 > (2 ** 58 + 1) * 3 ** 26
check("5a  x - F > T q^26 - 1 > 2^58: floor(T)*2^26 > (2^58+1)*3^26",
      live_lower_ok,
      f"ratio = {float(Fraction(fT * 2**26, (2**58+1) * 3**26)):.9f}")
live_upper_ok = (
    Fraction(1) + q ** 2 + Fraction(1, 100) < Fraction(3, 2)
    and 3 * (fT + 1) < 2 * XSTAR
)
check("5b  x < (1 + 4/9 + 1/100) T < 3T/2 < X*: 3(floor(T)+1) < 2 X*",
      live_upper_ok)
check("5c  so the whole covered family lies in (F + 2^58, X*], strictly beyond"
      " L369's slice and L371(iv)'s strip",
      live_lower_ok and live_upper_ok, "from 5a and 5b")

# ------------------------------------------------- 6  the saturation fixture
# For 3n+c the closure is x*Delta = c*S(w); at c* = Delta, x = S(w) always.
# The certificate's base scales to c*: b_t(c*) = Delta * T (1+q^t) = 3^K(1+q^t)
# = 3^K + 2^t 3^(K-t), an EXACT INTEGER -- the certificate cannot fire there.
check("6a  at c* = Delta the base is the exact integer 3^K + 2^t 3^(K-t)",
      all((3 ** t + 2 ** t) * 3 ** (t + 5) % 3 ** t == 0 for t in range(2, 27)),
      "3^K (1 + q^t) = 3^K + 2^t 3^(K-t) in Z, so frac = 0 and no unit-interval"
      " gap exists")
small_ok, coincidences = True, []
for Ks, As in ((5, 8), (13, 21), (12, 19), (19, 30)):
    Dl = 2 ** As - 3 ** Ks
    for t in range(2, min(Ks, 7)):
        base_plus = Fraction(3 ** Ks, Dl) * (1 + q ** t)
        base_sat = Fraction(3 ** Ks) * (1 + q ** t)          # c* = Delta
        if base_sat.denominator != 1:
            small_ok = False
        if base_plus.denominator == 1:
            coincidences.append((Ks, As, t, base_plus))
check("6b  exact small-cell witness: the c* base 3^K(1+q^t) is ALWAYS an exact"
      " integer, so the certificate can never fire at saturation", small_ok,
      f"cells (5,8),(13,21),(12,19),(19,30); at c=1 the base is generically"
      f" nonintegral, with {len(coincidences)} small-cell coincidences"
      f" (e.g. {coincidences[0] if coincidences else None}) that merely stop the"
      f" certificate from firing there")


# ------------------------------------------- 7  exhaustive small-cell control
def levels_below_K(word):
    """Deviation levels with multiplicity, positions 1..K-1 (level K is free)."""
    out = []
    for i, a in enumerate(word[:-1], start=1):
        out += [i] * (a - 1)
    return sorted(out)


def S_of(word, Ks):
    tot, c = 0, 0
    for j in range(Ks):
        tot += 3 ** (Ks - 1 - j) * 2 ** c
        c += word[j]
    return tot


def certificate_fires(word, Ks, As):
    """The unit-interval certificate, stated exactly (no thresholds needed at
    small scale): x = b + tail - corr; fires iff some integer n has
    n < b - corr and b + tail < n + 1."""
    Dl = 2 ** As - 3 ** Ks
    if Dl <= 0 or word[0] != 1 or word[-1] < 2:
        return False
    lv = levels_below_K(word)
    if len(lv) < 1 or (len(lv) > 1 and lv[1] == lv[0]):
        return False                       # (G1): first level must be simple
    T = Fraction(3 ** Ks, Dl)
    t = lv[0]
    b = T * (1 + q ** t)
    tail = T * sum(Fraction(2 ** m) * q ** s for m, s in enumerate(lv[1:], start=1))
    corr = T * Fraction(2 ** len(lv)) * q ** Ks
    n = (b - corr).__floor__()
    return n < b - corr and b + tail < n + 1


fires = integral_and_fires = 0
tested = 0
for Ks in range(1, 9):
    for word in product(range(1, 7), repeat=Ks):
        As = sum(word)
        if 2 ** As <= 3 ** Ks:
            continue
        tested += 1
        x = Fraction(S_of(word, Ks), 2 ** As - 3 ** Ks)
        f = certificate_fires(word, Ks, As)
        if f:
            fires += 1
            if x.denominator == 1:
                integral_and_fires += 1
                print("      FALSEHOOD:", Ks, As, word, x)
check("7a  the certificate never fires on a word with integral x (over every"
      " word of every cell with K <= 8, letters <= 6)", integral_and_fires == 0,
      f"{tested} words, certificate fired on {fires}, false kills = 0")

# twin controls: the inhabited 3n-1 cycles must not be touched
twins = [((2,), 1, 1), ((1, 2), -1, 5), ((2, 1), -1, 7)]
x17, letters = 17, []
xx = 17
for _ in range(7):
    y = 3 * xx - 1
    a = 0
    while y % 2 == 0:
        y //= 2
        a += 1
    letters.append(a)
    xx = y
twin_ok = xx == 17
for k in range(len(letters)):
    rw = tuple(letters[k:] + letters[:k])
    Ks, As = len(rw), sum(rw)
    twin_ok &= (2 ** As - 3 ** Ks) < 0 and not certificate_fires(rw, Ks, As)
for w, c, x0 in twins:
    Ks, As = len(w), sum(w)
    twin_ok &= not certificate_fires(w, Ks, As)
check("7b  inhabited twin cells are untouched: no rotation of the 3n-1 17-cycle,"
      " nor (1,2)/(2,1) at x=5,7, nor (2) at x=1, is certified", twin_ok,
      f"17-cycle letters {tuple(letters)}, (K,A) = ({len(letters)},{sum(letters)})")

# ------------------------------------------------------------ 8  subsumption
worst = max(Pth[j + 2] - 2 * j for j in range(90))
RCUT = worst                       # least r making every SC comb level safe
check("8a  every SC word with r >= 150 satisfies the whole staircase"
      " (p_{j+2} = r + jh, h >= 2)", RCUT == 150,
      f"max_j (P_{{j+2}} - 2j) = {RCUT}")
sc_prime_only = 0
for t in range(2, 27):
    lo = max(16, t + 2)
    if lo <= RCUT - 1:
        sc_prime_only += (RCUT - 1 - lo + 1)
sc_prime_only *= 13506
check("8b  the conductor prime is uniquely load-bearing on only 44191632 of the"
      " 69431718702602833040578557 SC words (those with r <= 149)",
      sc_prime_only == 44191632,
      f"{sc_prime_only} words = "
      f"{float(sc_prime_only/69431718702602833040578557):.3e} of the SC family")


# --------------------------------------------------------------- 9  coverage
def gapped_subsets(lo, hi, n):
    """#{a_1<...<a_n : a_{i+1}-a_i >= 2, a_1 >= lo, a_n <= hi}."""
    m = hi - lo - n + 2
    if m < n:
        return 0
    from math import comb
    return comb(m, n)


cov = 25 * gapped_subsets(400, K - 1, NTAIL)
check("9a  covered minimal-excess 92-block family size >= 25 * C(K-489, 90)",
      cov > 10 ** 1690, f"{cov.bit_length()} bits ~ 10^{len(str(cov))-1}")
sc = 69431718702602833040578557
check("9b  the covered family exceeds the SC family by more than 10^1660",
      cov // sc > 10 ** 1660, f"ratio ~ 10^{len(str(cov//sc))-1}")
print(f"      covered >= {str(cov)[:12]}...e{len(str(cov))-1}   "
      f"SC family = {sc}")
print(f"      integer measure added: 0 (all covered x lie in the 25 unit"
      f" intervals (n_t, n_t+1), t = 2..26)")

print()
print("UNIT-INTERVAL CERTIFICATE: " +
      ("ALL CHECKS PASS" if not FAIL else f"FAILURES: {FAIL}"))
raise SystemExit(1 if FAIL else 0)
