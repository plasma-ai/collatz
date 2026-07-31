"""Exact evidence for the positional height-complexity fence.

Companion to the lead page (``../_index.md``).  Stdlib only; every verdict is
an integer or Fraction comparison.  ``exit 0`` = green.  Each load-bearing leg
carries a firing mutation control.

Legs
----
L1  H_w computed two independent ways agrees (and equals the seed-1 trajectory).
L2  LEMMA 1's exact integer ceiling  3^{O_N} + C_N + 2^N <= 2*3^N.
L3  inequality (2.1)  x_N <= M * H_w(N)  on real integer T-orbits.
L4  COROLLARY 3 fires: exact least K for family members at three seed scales,
    against the proved bounds; compared with the schedule-family section's own
    envelope (pd_ladder_and_h1_reach lead).
L5  COROLLARY 4 fires on a Sturmian (Fibonacci) word at exact least K.
L6  L614's saturation word REVERSE-fires (consistent with its filed all-K
    obstruction) -- the fence must not claim it.
L7  DIV* status of every test word is measured, never assumed.
"""

from fractions import Fraction
import math
import sys

CHECKS = []
FAILURES = []
MUTATIONS = []


def check(ok, label, detail=""):
    CHECKS.append(label)
    line = f"{'PASS' if ok else 'FAIL'} {label}"
    if detail:
        line += f" -- {detail}"
    print(line)
    if not ok:
        FAILURES.append(label)


def mutation(fired, label, detail=""):
    MUTATIONS.append(label)
    line = f"{'PASS MUTATION FIRED' if fired else 'FAIL MUTATION SILENT'} {label}"
    if detail:
        line += f" -- {detail}"
    print(line)
    if not fired:
        FAILURES.append("mutation silent: " + label)


# ---------------------------------------------------------------- words


def ceil_a_log2(num, den, x):
    """ceil((num/den) * log2(x)) by exact integer search: least m with 2^{m den} >= x^num."""
    target = x ** num
    m = 0
    while 2 ** (m * den) < target:
        m += 1
    return m


def greedy_m(O, N, D):
    """max{m >= 0 : 3^{O+D+m} >= 2^{N+D+1+3m}} by exact integer search."""
    m = 0
    while 3 ** (O + D + m + 1) >= 2 ** (N + D + 1 + 3 * (m + 1)):
        m += 1
    return m


def family_word(a_num, a_den, b, length):
    """The greedy word W(D(a,b)) of the pd_ladder_and_h1_reach lead's
    schedule-family section, built from the rule."""
    w = []
    N = O = i = 0
    depths = []
    while N < length:
        D = b + ceil_a_log2(a_num, a_den, i + 2)
        m = greedy_m(O, N, D)
        block = [1] * D + [0] + [1, 0, 0] * m
        w.extend(block)
        depths.append((D, m))
        N += len(block)
        O += D + m
        i += 1
    return w[:length], depths


def fibonacci_word(length):
    """The Fibonacci word over {1,0} (Sturmian: p(K) = K+1), slope 1/phi = 0.618."""
    s, t = [1], [1, 0]
    while len(t) < length:
        s, t = t, t + s
    return t[:length]


def floor_n_over_sqrt2(n):
    """floor(n/sqrt(2)) exactly: the largest m with 2m^2 <= n^2."""
    m = math.isqrt(n * n // 2)
    while 2 * (m + 1) ** 2 <= n * n:
        m += 1
    while 2 * m * m > n * n:
        m -= 1
    return m


def sturmian_sqrt2_word(length):
    """Mechanical word of irrational slope 1/sqrt(2) = 0.7071 > 1/log2(3) = 0.6309.

    Sturmian, so p(K) = K+1; its one-density exceeds the critical value, which is
    what makes it a DIV* inhabitant (measured in L7).
    """
    return [floor_n_over_sqrt2(n + 1) - floor_n_over_sqrt2(n) for n in range(length)]


def l614_word(d0, length):
    """L614's saturation word 1^{d0} 0 1^{d0+1} 0 ... (single-zero gaps)."""
    w = []
    d = d0
    while len(w) < length:
        w.extend([1] * d + [0])
        d += 1
    return w[:length]


def pseudorandom_word(seed, length):
    """A deterministic pseudorandom word (no Math.random dependence)."""
    w = []
    x = seed
    for _ in range(length):
        x = (1103515245 * x + 12345) % (2 ** 31)
        w.append((x >> 16) & 1)
    return w


# ------------------------------------------------- positional height


def height_stream(w):
    """Yield (N, O_N, C_N) with C the cylinder carry; H_w(N) = (3^{O_N}+C_N)/2^N."""
    O = C = 0
    yield 0, 0, 0
    for N, bit in enumerate(w):
        C = (3 * C + 2 ** N) if bit else C
        O += bit
        yield N + 1, O, C


def height_via_carry(w, upto):
    out = []
    for N, O, C in height_stream(w):
        if N > upto:
            break
        out.append(Fraction(3 ** O + C, 2 ** N))
    return out


def height_via_P_S(w, upto):
    """H = P_N (1 + S_N) built from P and S separately -- an independent route."""
    out = []
    O = 0
    S = Fraction(0)
    for N in range(upto + 1):
        P = Fraction(3 ** O, 2 ** N)
        out.append(P * (1 + S))
        if N < len(w) and N < upto + 1:
            if w[N]:
                S += Fraction(2 ** N, 3 ** (O + 1))
                O += 1
    return out


def height_via_trajectory(w, upto):
    """H = the seed-1 trajectory: y_0 = 1, y' = (3y+1)/2 on a one, y/2 on a zero."""
    out = [Fraction(1)]
    y = Fraction(1)
    for N in range(upto):
        y = (3 * y + 1) / 2 if w[N] else y / 2
        out.append(y)
    return out


# --------------------------------------------------------- complexity


def complexity(w, K):
    """Number of distinct length-K factors occurring in the given finite word."""
    s = "".join(map(str, w))
    return len({s[i:i + K] for i in range(len(s) - K + 1)})


# ------------------------------------------------------------- orbits


def T_orbit(seed, steps):
    x = seed
    xs = [x]
    par = []
    for _ in range(steps):
        par.append(x & 1)
        x = (3 * x + 1) // 2 if x & 1 else x // 2
        xs.append(x)
    return xs, par


# ================================================================ L1


print("== L1: H_w computed three independent ways ==")
WORDS = {
    "family a=1,b=20 (= W-star)": family_word(1, 1, 20, 600)[0],
    "family a=3/2,b=20": family_word(3, 2, 20, 600)[0],
    "fibonacci": fibonacci_word(600),
    "L614 d0=4": l614_word(4, 600),
    "pseudorandom s=7": pseudorandom_word(7, 600),
}
for name, w in WORDS.items():
    a = height_via_carry(w, 400)
    b = height_via_P_S(w, 400)
    c = height_via_trajectory(w, 400)
    check(a == b == c, f"L1 {name}: three routes to H_w agree", f"{len(a)} values")

# mutation: break the carry recursion by dropping the 3-multiplier
w = WORDS["fibonacci"]
bad = []
O = C = 0
bad.append(Fraction(1))
for N, bit in enumerate(w[:400]):
    C = (C + 2 ** N) if bit else C   # MUTANT: 3*C -> C
    O += bit
    bad.append(Fraction(3 ** O + C, 2 ** (N + 1)))
mutation(bad != height_via_carry(w, 400), "L1 mutant carry recursion (3C -> C) disagrees")

# ================================================================ L2

print()
print("== L2: LEMMA 1 exact ceiling  3^{O_N} + C_N + 2^N <= 2*3^N ==")
for name, w in WORDS.items():
    worst = None
    ok = True
    for N, O, C in height_stream(w):
        if 3 ** O + C + 2 ** N > 2 * 3 ** N:
            ok = False
            worst = N
            break
    check(ok, f"L2 {name}: ceiling holds at every N <= {len(w)}",
          "no violation" if ok else f"violated at N={worst}")

# extra: the all-ones word attains the ceiling shape
allones = [1] * 300
tight = max(Fraction(3 ** O + C + 2 ** N, 2 * 3 ** N)
            for N, O, C in height_stream(allones))
check(tight == 1, "L2 all-ones word attains the ceiling exactly", f"max ratio = {tight}")

# mutation: constant 1 instead of 2
fired = any(3 ** O + C + 2 ** N > 1 * 3 ** N
            for N, O, C in height_stream(WORDS["family a=1,b=20 (= W-star)"]))
mutation(fired, "L2 mutant ceiling constant 2 -> 1 is violated")

# ================================================================ L3

print()
print("== L3: inequality (2.1)  x_N <= M * H_w(N)  on real integer T-orbits ==")
for seed in (1, 3, 7, 27, 703, 10 ** 6 + 1):
    xs, par = T_orbit(seed, 220)
    H = height_via_carry(par, 220)
    ok = all(xs[N] <= seed * H[N] for N in range(221))
    check(ok, f"L3 seed {seed}: x_N <= M*H_w(N) at every N <= 220",
          f"max ratio = {max(Fraction(xs[N], 1) / H[N] for N in range(221))}")
    # the exact identity behind it
    ident = all(Fraction(xs[N]) == H[N] * 1 if seed == 1 else True for N in range(221))
    if seed == 1:
        check(ident, "L3 seed 1: H_w IS the orbit (M=1 case of (0.1))")

# mutation: M-1 in place of M must fail for some seed with M >= 2
xs, par = T_orbit(27, 220)
H = height_via_carry(par, 220)
mutation(any(xs[N] > (27 - 1) * H[N] for N in range(221)),
         "L3 mutant envelope M -> M-1 is violated on seed 27")

# ================================================================ L4

print()
print("== L4: COROLLARY 3 fires on the family, exact least K ==")

GAMMA_OK = 3 * 2 ** 14  # placeholder, replaced per member below


def const_ok(c_exp, B):
    """Exact check 2^{c_exp} >= C_B = 2^{gamma + lambda B}, i.e. 3*2^{c_exp+B} >= 8*3^B."""
    return 3 * 2 ** (c_exp + B) >= 8 * 3 ** B


def degree_ok(d, a_num, a_den):
    """Exact check d >= a*lambda, i.e. 2^{d*a_den + a_num} >= 3^{a_num}."""
    return 2 ** (d * a_den + a_num) >= 3 ** a_num


def p_bound(K):
    return 256 * (K + 1) ** 2


def fires_mine(K, M, c_exp, d):
    """M*H*(p(K)) + 1 < 2^K + 2 using H*(n) <= 2^{c_exp} (n+2)^d (3+n)/3."""
    n = p_bound(K)
    lhs = Fraction(M * 2 ** c_exp * (n + 2) ** d * (3 + n), 3) + 1
    return lhs < 2 ** K + 2


def fires_theirs(K, M, c_exp, d):
    """The schedule-family section's own envelope: C_B (n+2)^{A lambda}(M + n/3) + 1."""
    n = p_bound(K)
    lhs = Fraction(2 ** c_exp * (n + 2) ** d * (3 * M + n), 3) + 1
    return lhs < 2 ** K + 2


def least_K(pred, *args, cap=4000):
    for K in range(1, cap):
        if pred(K, *args):
            return K
    return None


MEMBERS = [(1, 2, 20), (1, 1, 20), (3, 2, 20), (7, 3, 25), (3, 1, 20)]
for a_num, a_den, b in MEMBERS:
    B = b + 1
    d = 1
    while not degree_ok(d, a_num, a_den):
        d += 1
    c_exp = 1
    while not const_ok(c_exp, B):
        c_exp += 1
    check(degree_ok(d, a_num, a_den) and const_ok(c_exp, B),
          f"L4 a={a_num}/{a_den},b={b}: exact surrogates for (A*lambda, C_B)",
          f"d={d} >= a*lambda, 2^{c_exp} >= C_B")
    rows = []
    for M in (1, 2 ** 20, 2 ** 100):
        km = least_K(fires_mine, M, c_exp, d)
        kt = least_K(fires_theirs, M, c_exp, d)
        rows.append((M.bit_length(), km, kt))
        check(km is not None, f"L4 a={a_num}/{a_den},b={b},M~2^{M.bit_length()-1}: "
                              f"positional fence fires", f"least K = {km}")
        check(km is not None and not fires_mine(km - 1, M, c_exp, d),
              f"L4 a={a_num}/{a_den},b={b},M~2^{M.bit_length()-1}: K-1 does NOT fire",
              f"least K exact at {km}")
    check(all(km is not None and kt is not None and km - kt <= M.bit_length()
              for (_, km, kt) in rows),
          f"L4 a={a_num}/{a_den},b={b}: positional cost <= log2(M) as stated",
          f"(bits(M), K_mine, K_theirs) = {rows}")

# consistency: the proved complexity bound dominates measured prefix counts
fam, depths = family_word(1, 1, 20, 30000)
meas = {K: complexity(fam, K) for K in (8, 16, 32, 64, 128)}
check(all(v <= p_bound(K) for K, v in meas.items()),
      "L4 measured prefix complexity sits under 256(K+1)^2", f"{meas}")

# mutation: shrink the complexity bound below the measured truth
mutation(any(complexity(fam, K) > (K + 1) for K in (32, 64)),
         "L4 mutant complexity bound 256(K+1)^2 -> (K+1) is violated")

# ================================================================ L5

print()
print("== L5: COROLLARY 4 fires on a Sturmian word, exact least K ==")
fib = fibonacci_word(40000)
stu = sturmian_sqrt2_word(40000)
for nm, wd in (("Fibonacci (slope 1/phi = 0.618)", fib),
               ("slope 1/sqrt(2) = 0.7071", stu)):
    sturm_ok = all(complexity(wd, K) == K + 1 for K in range(1, 60))
    check(sturm_ok, f"L5 {nm}: prefix complexity is exactly K+1 for K < 60",
          "consistent with the classical Sturmian value p(K)=K+1 "
          "(cited, not proved here)")


def fires_ceiling(K, M):
    """M*H*(n) + 1 < 2^K + 2 with H*(n) <= 2(3/2)^n - 1 and n = p(K) = K+1."""
    n = K + 1
    lhs = Fraction(M * (2 * 3 ** n - 2 ** n), 2 ** n) + 1
    return lhs < 2 ** K + 2


for M in (1, 2 ** 20, 2 ** 100):
    k = least_K(fires_ceiling, M)
    check(k is not None, f"L5 M~2^{M.bit_length()-1}: universal-ceiling fence fires",
          f"least K = {k}")
    check(k is not None and not fires_ceiling(k - 1, M),
          f"L5 M~2^{M.bit_length()-1}: K-1 does NOT fire", f"least K exact at {k}")

check(fires_ceiling(4, 1) and not fires_ceiling(3, 1),
      "L5 hand-checkable instance: 3^5 = 243 < 256 = 4^4 gives K=4 at M=1",
      f"3^5={3**5} < 4^4={4**4}")

# mutation: the sub-kappa hypothesis is load-bearing -- a slope above kappa must not fire
def fires_ceiling_slope(K, M, slope_num, slope_den):
    n = (slope_num * K) // slope_den
    lhs = Fraction(M * (2 * 3 ** n - 2 ** n), 2 ** n) + 1
    return lhs < 2 ** K + 2


mutation(least_K(lambda K, M: fires_ceiling_slope(K, M, 2, 1), 1, cap=400) is None,
         "L5 mutant slope 2 > kappa=1.7095 never fires (hypothesis is load-bearing)")

# ================================================================ L6

print()
print("== L6: L614's saturation word does NOT satisfy (F) -- the fence must not claim it ==")
sat = l614_word(4, 60000)
satH = height_via_carry(sat, 6000)
satHstar = []
best = Fraction(0)
for h in satH:
    best = max(best, h)
    satHstar.append(best)


def log2_floor(fr):
    return fr.numerator.bit_length() - fr.denominator.bit_length()


# (F) asks for liminf_K H*(p(K))/2^K = 0.  Measure log2 of that ratio: it must
# GROW without bound, which is (F)'s negation.  (Excluding one small M is not
# (F): the fence excludes every M only when the ratio dips arbitrarily low.)
rows = []
for K in (8, 12, 16, 20, 24, 28):
    n = complexity(sat, K)
    rows.append((K, n, log2_floor(satHstar[n]) - K))
rising = all(rows[i][2] < rows[i + 1][2] for i in range(len(rows) - 1))
check(rising and rows[-1][2] > 0,
      "L6 L614 word: log2(H*(p(K))/2^K) rises without bound -- (F) FAILS",
      f"(K, p(K), log2 ratio) = {rows}")
# consequently large realizers are never excluded at any tested K
Mbig = 2 ** 64
never = all(Mbig * satHstar[complexity(sat, K)] + 1 >= 2 ** K + 2
            for K in (8, 12, 16, 20, 24, 28))
check(never, "L6 L614 word: at M = 2^64 the firing inequality HOLDS at every "
             "tested K (no exclusion) -- consistent with L614's filed all-K obstruction")
# its height is exponential, not polynomial: log2 H(N)/N is bounded away from 0
ratios = [Fraction(log2_floor(satH[N]), N) for N in (500, 1000, 2000, 4000, 6000)]
check(all(r > Fraction(1, 4) for r in ratios),
      "L6 L614 word has exponential positional height (Cor. 3 hypothesis fails)",
      f"log2 H(N)/N ~ {[round(float(r), 4) for r in ratios]}")

# mutation: a polynomial-height word must NOT show this rising signature
famH = height_via_carry(family_word(1, 1, 20, 6000)[0], 6000)
fam_ratios = [Fraction(log2_floor(famH[N]), N) for N in (2000, 4000, 6000)]
mutation(all(r < Fraction(1, 4) for r in fam_ratios),
         "L6 mutant: the family word FAILS the exponential-height signature "
         "that L614 passes", f"log2 H(N)/N ~ {[round(float(r), 4) for r in fam_ratios]}")

# ================================================================ L7

print()
print("== L7: DIV* status measured, never assumed ==")
DIV_PROBE = {
    "family a=1,b=20 (= W-star)": family_word(1, 1, 20, 20000)[0],
    "family a=3/2,b=20": family_word(3, 2, 20, 20000)[0],
    "Fibonacci (slope 0.618 < 0.6309)": fib[:20000],
    "Sturmian (slope 0.7071 > 0.6309)": stu[:20000],
    "L614 d0=4": sat[:20000],
    "pseudorandom s=7": pseudorandom_word(7, 20000),
}
for name, w in DIV_PROBE.items():
    H = height_via_carry(w, 6000)
    sup = [max(H[:n + 1]) for n in (1000, 2000, 4000, 6000)]
    growing = all(sup[i] < sup[i + 1] for i in range(len(sup) - 1))
    print(f"     {name}: sup H at N=1000..6000 grows = {growing}, "
          f"log2 sup H = {[log2_floor(s) for s in sup]}")

# The two findings this probe settles, both load-bearing for Cor. 4's reach:
fibH = height_via_carry(fib[:6000], 6000)
check(max(fibH) < 100,
      "L7 FINDING A: the Fibonacci word's positional height stays BOUNDED, so it "
      "is NOT a DIV* word -- Cor. 4 does not apply to it",
      f"sup H over 6000 letters = {float(max(fibH)):.6g}")
stuH = height_via_carry(stu[:6000], 6000)
stu_sup = [max(stuH[:n + 1]) for n in (1000, 2000, 4000, 6000)]
check(all(log2_floor(stu_sup[i]) < log2_floor(stu_sup[i + 1]) for i in range(3)),
      "L7 FINDING B: the slope-1/sqrt(2) Sturmian word IS DIV* (positional height "
      "grows exponentially) and has p(K) = K+1 < kappa*K -- so Cor. 4's sub-kappa "
      "stratum is INHABITED by a continuum of Sturmian slopes above 1/log2(3)",
      f"log2 sup H = {[log2_floor(s) for s in stu_sup]}")

# ================================================================ L8

print()
print("== L8: does H1 force superlinear complexity?  (the vacuity question) ==")
# Cor. 4's sub-kappa branch is linear-complexity terrain, and every linear-
# complexity word has BOUNDED runs (Sturmian: runs of length <= 1/(1-delta)+1),
# while H1 needs pd depths -> infinity, hence UNBOUNDED runs.  Measured:
maxrun_rows = []
for name, w in (("Sturmian 1/sqrt(2)", stu[:20000]), ("Fibonacci", fib[:20000])):
    runs, cur = [], 0
    for bit in w:
        cur = cur + 1 if bit else 0
        runs.append(cur)
    maxrun_rows.append((name, max(runs)))
check(all(m <= 4 for _, m in maxrun_rows),
      "L8 the tested Sturmian words have BOUNDED maximal runs, so they fail H1",
      f"max run = {maxrun_rows}")
# and the H1 words we have are measurably superlinear in complexity.
# A prefix count is a LOWER bound on p(K) and saturates once K approaches the
# scale at which new depth-stretches have not yet appeared, so the range is
# stated and the saturation is diagnosed rather than absorbed.
fam30 = family_word(1, 1, 20, 30000)[0]
pk = {K: complexity(fam30, K) for K in (16, 32, 64, 128, 256)}
ratio = {K: Fraction(pk[K], K) for K in pk}
check(all(ratio[b] > ratio[a] for a, b in ((16, 32), (32, 64), (64, 128))),
      "L8 the family word's p(K)/K is strictly increasing for K <= 128 on a "
      "30,000-letter prefix -- superlinear complexity",
      f"p(K)/K = { {K: round(float(v), 3) for K, v in ratio.items()} }")
fam120 = family_word(1, 1, 20, 120000)[0]
p256_30, p256_120 = complexity(fam30, 256), complexity(fam120, 256)
check(p256_120 > p256_30,
      "L8 the K=256 dip above is PREFIX TRUNCATION, not a complexity plateau: a "
      "4x longer prefix strictly increases p(256)",
      f"p(256) = {p256_30} on 30k letters, {p256_120} on 120k letters "
      f"(p(256)/256 rises {round(p256_30/256, 3)} -> {round(p256_120/256, 3)})")
print("     OPEN QUESTION recorded (not claimed here): if H1 forces p(K)/K -> infinity,")
print("     then Cor. 4's sub-kappa branch -- and the published kappa floor -- are")
print("     VACUOUS on L527's supply class, and only Cor. 3 does work there.")

# ================================================================ done

print()
print(f"checks={len(CHECKS)} mutations={len(MUTATIONS)} failures={len(FAILURES)}")
if FAILURES:
    for f in FAILURES:
        print(f"  FAILED: {f}")
    sys.exit(1)
print("ALL LEGS GREEN")
