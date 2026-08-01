#!/usr/bin/env python3
"""Carry-NSP pair-balance battery: the universal collapse (THEOREM U),
enemy exclusion peel (THEOREM U2), repetition transport (LEMMA M), the
paperfolding witness (THEOREM W), and the truncation-height obstruction.

Stdlib only; every assertion is exact integer/rational arithmetic; no
float enters any assertion.  All search horizons are fixed constants
declared below and printed in the report.  Deterministic output.

Usage: python resolve_battery.py <report.txt>
"""

import sys
from fractions import Fraction

CHECKS = 0


def ck(cond, msg):
    global CHECKS
    if not cond:
        print("FAIL:", msg)
        sys.exit(1)
    CHECKS += 1


OUT = []


def emit(line=""):
    OUT.append(line)


# fixed horizons (bounded up front)
K_BITS = (96, 288, 576)          # seed identity precisions (bits)
N_RAND = 8                       # random xi words tested
PEEL_NMAX = 10**6                # U2 exclusion zone upper bound on n
PEEL_DEPTH_CAP = 400             # loud-failure cap on peel depth
PF_SCAN = 1 << 17                # paperfolding square-scan horizon
PF_BMAX = 64                     # max square period scanned in pf
EPS_SCAN = 1 << 17               # mu(pf) square-scan horizon
EPS_BMAX = 64                    # max square period scanned in mu(pf)
PAR_SCAN = 200_000               # parity-word square-scan horizon
PAR_BMAX = 100                   # max parity square period scanned
EXH_LEN = 12                     # exhaustive LEMMA M pullback word length
EJS_LEN = 800                    # bounded-square backtrack word length
TRUNC_KMAX = 8                   # truncation-height table depth


# ---------------------------------------------------------------- words

def tm_word(n):
    return [bin(i).count("1") & 1 for i in range(n)]


def pf_fold(n):
    # 0-indexed regular paperfolding: xi_n = pf_{n+1}, pf_m = [odd part
    # of m is 3 mod 4]
    m = n + 1
    while m % 2 == 0:
        m //= 2
    return 1 if m % 4 == 3 else 0


def pf_word(n):
    # via the three recurrences xi_{4k}=0, xi_{4k+2}=1, xi_{2k+1}=xi_k
    w = [0] * n
    for i in range(n):
        if i % 4 == 0:
            w[i] = 0
        elif i % 4 == 2:
            w[i] = 1
        else:
            w[i] = w[(i - 1) // 2]
    return w


def mu(xi):
    eps = []
    for b in xi:
        eps.append(b)
        eps.append(1 - b)
    return eps


class LCG:
    def __init__(self, seed):
        self.s = seed & ((1 << 64) - 1)

    def bit(self):
        self.s = (6364136223846793005 * self.s + 1442695040888963407) % (1 << 64)
        return (self.s >> 63) & 1

    def word(self, n):
        return [self.bit() for _ in range(n)]


# ------------------------------------------------- three seed routes

def seed_route1_dynamics(code_depths, tbits):
    """Parity-vector inversion on honest integers: knows nothing of
    deposits.  Returns nu mod 2^tbits (tbits <= total parity length)."""
    r = 0
    y = 0
    odd = 0
    t = 0
    for d in code_depths:
        for w in [1] * d + [0]:
            if t >= tbits:
                return r % (1 << tbits)
            if (y & 1) != w:
                r += 1 << t
                y += pow(3, odd)
            if w:
                y = (3 * y + 1) // 2
                odd += 1
            else:
                y = y // 2
            t += 1
    return r % (1 << tbits)


def seed_route2_ledger(code_depths, kbits):
    """THEOREM I.1: nu = -1 - sum_j 2^{p_j} 3^{-D_{j+1}}, mod 2^kbits."""
    M = 1 << kbits
    total = 0
    N = 0
    D = 0
    for j, d in enumerate(code_depths):
        D += d
        p = N + d          # p_j = N_j + d_j
        N += d + 1
        if p >= kbits:
            break
        total = (total + (1 << p) * pow(pow(3, D, M), -1, M)) % M
    return (-1 - total) % M


def t_series_mod(xi_bits, num, den, kbits, vnum):
    """sum (-1)^{xi_n} (num/den)^n mod 2^kbits; den odd, v2(num)=vnum>0."""
    M = 1 << kbits
    nmax = kbits // vnum + 2
    inv_den = pow(den % M, -1, M)
    alpha = (num % M) * inv_den % M
    tot = 0
    pw = 1
    for n_ in range(min(nmax, len(xi_bits))):
        term = pw if xi_bits[n_] == 0 else (-pw) % M
        tot = (tot + term) % M
        pw = pw * alpha % M
    return tot


def seed_route3_closed(xi_bits, kbits, D=2, m=1):
    """THEOREM U closed form, general (D,m):
    nu = -1 - (2/3)^D [ ((1+c)/2 + c x)/(1-a) + ((1-c)/2) T_xi(a) ],
    x = 2^{D+1}/3^D, c = (2/3)^m, a = c x^2 = 2^{m+2D+2}/3^{m+2D}."""
    M = 1 << kbits
    c = Fraction(2, 3) ** m
    x = Fraction(2 ** (D + 1), 3 ** D)
    a = c * x * x
    rat = Fraction(1) + Fraction(2, 3) ** D * ((1 + c) / 2 + c * x) / (1 - a)
    coeff = Fraction(2, 3) ** D * (1 - c) / 2      # v2 = D-1 >= 1
    anum, aden = a.numerator, a.denominator
    T = t_series_mod(xi_bits, anum, aden, kbits, anum.bit_length() - 1)
    # rational part: denominator odd (power of 3 times 3^u - 2^v odd)
    rnum, rden = rat.numerator, rat.denominator
    ck(rden % 2 == 1, "route3 rational denominator odd")
    part = (-rnum % M) * pow(rden % M, -1, M) % M
    cnum, cden = coeff.numerator, coeff.denominator
    ck(cden % 2 == 1, "route3 coefficient denominator odd")
    part = (part - (cnum % M) * pow(cden % M, -1, M) * T) % M
    return part


def code_from_xi(xi_bits, D=2, m=1):
    return [D + m * b for b in mu(xi_bits)]


# ------------------------------------------------------- square scans

def max_agree_runs(word, bmax):
    """R[b] = max run of consecutive m with word[m] == word[m+b]."""
    n = len(word)
    R = {}
    for b in range(1, bmax + 1):
        best = 0
        cur = 0
        for m_ in range(n - b):
            if word[m_] == word[m_ + b]:
                cur += 1
                if cur > best:
                    best = cur
            else:
                cur = 0
        R[b] = best
    return R


def square_periods(word, bmax):
    R = max_agree_runs(word, bmax)
    return sorted(b for b in R if R[b] >= b), R


def max_equal_run(word):
    best = 1
    cur = 1
    for i in range(1, len(word)):
        if word[i] == word[i - 1]:
            cur += 1
            best = max(best, cur)
        else:
            cur = 1
    return best


# ==================================================================== A
emit("CARRY-NSP PAIR-BALANCE BATTERY")
emit()
emit("[A] word constructions and cross-definitions")

NPF = PF_SCAN
pf = pf_word(NPF)
for i in range(NPF):
    ck(pf[i] == pf_fold(i), "pf recurrences == fold definition at %d" % i)
emit("  paperfolding: recurrence def == fold def on [0, %d)" % NPF)

tm = tm_word(1 << 16)
mt = mu(tm[: 1 << 15])
ck(mt == tm[: 1 << 16], "mu(t) == t (Thue-Morse is the mu fixed point)")
emit("  mu(t) == t verified on %d letters" % (1 << 16))

# ==================================================================== B
emit()
emit("[B] THEOREM U: three-route seed identity (dynamics/ledger/closed)")

rng = LCG(138_003)
test_words = [("thue-morse", tm[:700]),
              ("1-thue-morse", [1 - b for b in tm[:700]]),
              ("paperfolding", pf[:700]),
              ("zero-xi", [0] * 700),
              ("one-xi", [1] * 700),
              ("(01)-xi", [i & 1 for i in range(700)])]
for r_ in range(N_RAND):
    test_words.append(("random-%d" % r_, rng.word(700)))

for name, xi in test_words:
    code = code_from_xi(xi)
    for kb in K_BITS:
        v1 = seed_route1_dynamics(code, kb)
        v2_ = seed_route2_ledger(code, kb)
        v3 = seed_route3_closed(xi, kb)
        ck(v1 == v2_ == v3, "U three-route %s @%d bits" % (name, kb))
    emit("  %-14s three routes agree mod 2^k, k in %s" % (name, K_BITS))

# exact rational controls on the periodic members
M0 = 1 << 288
v_zero = seed_route2_ledger(code_from_xi([0] * 700), 288)
ck(v_zero == (-287 % M0) * pow(115, -1, M0) % M0,
   "xi=0^inf seed == -287/115 (rational, non-integer)")
v_one = seed_route2_ledger(code_from_xi([1] * 700), 288)
ck(v_one == (-251 % M0) * pow(115, -1, M0) % M0,
   "xi=1^inf seed == -251/115 (rational, non-integer)")
emit("  periodic controls: nu(mu(0^inf)) = -287/115, nu(mu(1^inf)) = -251/115")

# non-pair-balanced absolute control: the zero CODE (eps == 0) has nu = -5
zero_code = [2] * 400
ck(seed_route1_dynamics(zero_code, 288) == (-5) % M0,
   "zero code dynamics == -5")
ck(seed_route2_ledger(zero_code, 288) == (-5) % M0, "zero code ledger == -5")
emit("  absolute control: eps==0 code (not pair-balanced) gives nu = -5")

# classical identity: T_t(alpha) == prod (1 - alpha^{2^r}) (TM signed series)
KB = 400
MK = 1 << KB
alpha = 128 * pow(243, -1, MK) % MK
prod = 1
apow = alpha
while True:
    prod = prod * (1 - apow) % MK
    apow = apow * apow % MK
    if apow == 0:
        break
ck(t_series_mod(tm[:200], 128, 243, KB, 7) == prod,
   "T_t(alpha) == product P(alpha) mod 2^%d" % KB)
emit("  T_t(128/243) == prod(1 - (128/243)^(2^r)) mod 2^%d" % KB)

# general (D,m) instances
for (Dg, mg) in ((3, 1), (2, 2), (4, 3)):
    for name, xi in (("paperfolding", pf[:900]), ("random-g", rng.word(900))):
        code = code_from_xi(xi, Dg, mg)
        v1 = seed_route1_dynamics(code, 240)
        v2_ = seed_route2_ledger(code, 240)
        v3 = seed_route3_closed(xi, 240, Dg, mg)
        ck(v1 == v2_ == v3, "U(D=%d,m=%d) %s" % (Dg, mg, name))
    emit("  (D,m)=(%d,%d): three routes agree mod 2^240 (pf + random)" % (Dg, mg))

# mutation controls
xi0 = pf[:700]
bad_pairs = []
for b in xi0:
    bad_pairs += [b, b]            # break pair-balance: doubling, not complement
v_bad = seed_route2_ledger([2 + e for e in bad_pairs], 288)
ck(v_bad != seed_route3_closed(xi0, 288),
   "mutation 1 rejected: pair-balance broken => closed form fails")
M2 = 1 << 288
Tg = t_series_mod(xi0, 128, 243, 288, 7)
Tw = t_series_mod(xi0, 64, 243, 288, 6)   # wrong alpha
wrong = ((-269 % M2) * pow(115, -1, M2) - 2 * pow(27, -1, M2) * Tw) % M2
ck(wrong != seed_route2_ledger(code_from_xi(xi0), 288),
   "mutation 2 rejected: wrong alpha => identity fails")
good = ((-269 % M2) * pow(115, -1, M2) - 2 * pow(27, -1, M2) * Tg) % M2
ck(good == seed_route2_ledger(code_from_xi(xi0), 288),
   "explicit -269/115 - (2/27) T form agrees (pf)")


def seed_route1_twin(code_depths, tbits):
    # 3x-1 lane: odd step y -> (3y-1)/2; the parity-vector inversion
    r = 0
    y = 0
    odd = 0
    t = 0
    for d in code_depths:
        for w in [1] * d + [0]:
            if t >= tbits:
                return r % (1 << tbits)
            if (y & 1) != w:
                r += 1 << t
                y += pow(3, odd)
            if w:
                y = (3 * y - 1) // 2
                odd += 1
            else:
                y = y // 2
            t += 1
    return r % (1 << tbits)


ck(seed_route1_twin([2] * 400, 288) == 5 % M2,
   "twin-lane control: 3x-1 zero code is realized by +5 (5->7->10->5)")
emit("  mutations rejected: 2/2 (pair-balance broken; wrong alpha);")
emit("  explicit -269/115-(2/27)T form confirmed;")
emit("  twin control: on 3x-1 the zero code's seed is +5 exactly (the cycle)")

# ==================================================================== C
emit()
emit("[C] THEOREM U injectivity: v2(nu(xi)-nu(xi')) = 2 + 7 n0")

for n0 in (0, 3, 17):
    kb = 7 * n0 + 60
    Mv = 1 << kb
    xa = pf[:400]
    xb = list(xa)
    xb[n0] = 1 - xb[n0]
    va = seed_route3_closed(xa, kb)
    vb = seed_route3_closed(xb, kb)
    d = (va - vb) % Mv
    v2d = 0
    while d % 2 == 0:
        d //= 2
        v2d += 1
    ck(v2d == 2 + 7 * n0, "injectivity valuation at n0=%d" % n0)
    emit("  first disagreement n0=%-3d  v2(diff) = %d = 2 + 7 n0" % (n0, 2 + 7 * n0))
# a pair differing at n0 AND at many later positions: same valuation
xc = pf[:400]
xd = [1 - b for b in xc]
xd[0] = xc[0]
xd[1] = xc[1]
xd[2] = xc[2]          # first disagreement at n0 = 3, then everywhere
vc = seed_route3_closed(xc, 120)
vd = seed_route3_closed(xd, 120)
dcd = (vc - vd) % (1 << 120)
v2cd = 0
while dcd % 2 == 0:
    dcd //= 2
    v2cd += 1
ck(v2cd == 2 + 7 * 3, "injectivity valuation, dense disagreement from n0=3")
emit("  dense-disagreement pair (n0=3): v2(diff) = 23 = 2 + 7 n0")

# ==================================================================== D
emit()
emit("[D] THEOREM U2: enemy exclusion peel on the pair-balanced class")

# necessity: T = -27(115 n + 269)/230 must be a 2-adic unit
for n_ in range(2000):
    v2n = 0
    q = 115 * n_ + 269
    while q % 2 == 0:
        q //= 2
        v2n += 1
    ck((v2n == 1) == (n_ % 4 == 3), "unit condition <=> n=3 mod 4 at n=%d" % n_)
emit("  v2(115n+269) == 1  <=>  n == 3 (mod 4): verified n < 2000")

# the peel: u_0 = -27(115n+269)/2, u' = 243(u - 115 s)/128, s in {+1,-1}
# forced by u mod 128 in {115, 13}; death when neither matches
max_depth = 0
depth_hist = {}
survivors = 0
for n_ in range(3, PEEL_NMAX + 1, 4):
    u = -27 * (115 * n_ + 269) // 2
    ck(u % 2 != 0, "u0 odd at n=%d" % n_)
    depth = 0
    while depth < PEEL_DEPTH_CAP:
        m128 = u % 128
        if m128 == 115:
            s = 1
        elif m128 == 13:
            s = -1
        else:
            break
        num = 243 * (u - 115 * s)
        ck(num % 128 == 0, "peel divisibility n=%d" % n_)
        u = num // 128
        depth += 1
    else:
        survivors += 1
    depth_hist[depth] = depth_hist.get(depth, 0) + 1
    if depth > max_depth:
        max_depth = depth
ck(survivors == 0, "no peel survivor to depth %d below n=%d"
   % (PEEL_DEPTH_CAP, PEEL_NMAX))
emit("  peel run for all n == 3 mod 4, n <= %d:" % PEEL_NMAX)
emit("    all DEAD; max depth %d; histogram %s"
     % (max_depth, sorted(depth_hist.items())))
emit("    => no pair-balanced code has nu = n for any 0 <= n <= %d" % PEEL_NMAX)

# growth threshold facts for U2(iii)
ck(abs(-27 * (115 * 3 + 269) // 2) == 8289 and 8289 > 243, "u0 size at n=3")
for u_ in (245, 1001, -8289, 10**6 + 1):
    if abs(u_) > 243:
        for s in (1, -1):
            ck(abs(243 * (u_ - 115 * s)) > 128 * abs(u_),
               "strict growth outside the 243-ball at u=%d s=%d" % (u_, s))
emit("  |u| > 243 => |u'| > |u| (checked at sample points; proof in text)")

# ==================================================================== E
emit()
emit("[E] THEOREM W: paperfolding squares have period <= 7")

sq_pf, R_pf = square_periods(pf[:PF_SCAN], PF_BMAX)
ck(max(sq_pf) <= 7, "pf squares period <= 7")
emit("  square periods occurring in pf[0,%d): %s (scan b <= %d)"
     % (PF_SCAN, sq_pf, PF_BMAX))

# the proof's invariants, machine-confirmed on the scanned range
for K in range(1, PF_BMAX + 1):
    if K % 4 == 2:
        ck(R_pf[K] <= 1, "A_K <= 1 at K=%d (K=2 mod 4)" % K)
    elif K % 2 == 1:
        ck(R_pf[K] <= 7, "A_K <= 7 at odd K=%d" % K)
    else:
        a = 0
        KK = K
        while KK % 2 == 0:
            KK //= 2
            a += 1
        ck(R_pf[K] <= (1 << a) - 1, "A_K <= 2^a - 1 at K=%d" % K)
emit("  agreement-run invariants hold: A_K <= 1 (K=2 mod 4), <= 7 (K odd),")
emit("  <= 2^a - 1 (2^a || K): confirmed for all K <= %d" % PF_BMAX)

alt = 1
best_alt = 1
for i in range(1, PF_SCAN):
    if pf[i] != pf[i - 1]:
        alt += 1
        best_alt = max(best_alt, alt)
    else:
        alt = 1
ck(best_alt <= 3, "pf alternating factors have length <= 3")
emit("  longest alternating factor: %d (<= 3)" % best_alt)

per_ok = True
for pd_ in range(1, 65):
    if all(pf[i] == pf[i + pd_] for i in range(PF_SCAN // 2, PF_SCAN // 2 + 4096)):
        per_ok = False
ck(per_ok, "pf has no period <= 64 on a deep window (aperiodicity face)")
emit("  no eventual period <= 64 on a deep window")

# ==================================================================== F
emit()
emit("[F] LEMMA M: repetition transport, and mu(pf) demand silence")

eps_star = mu(pf[: EPS_SCAN // 2])
sq_eps, R_eps = square_periods(eps_star, EPS_BMAX)
ck(max(sq_eps) <= 4 * 7 + 3, "mu(pf) squares period <= 4P+3 = 31")
emit("  square periods in mu(pf)[0,%d): %s (scan b <= %d; bound 4P+3=31)"
     % (EPS_SCAN, sq_eps, EPS_BMAX))
ck(max_equal_run(eps_star) <= 2, "mu-image zero/one windows have length <= 2")
emit("  max equal-letter run in mu(pf): %d (mu images make r <= 2 universal)"
     % max_equal_run(eps_star))

# exhaustive small-word pullback check of LEMMA M's inequality
worst = 0
for v_ in range(1 << EXH_LEN):
    xi = [(v_ >> i) & 1 for i in range(EXH_LEN)]
    P = max([1] + square_periods(xi, EXH_LEN)[0])
    Pe = max([1] + square_periods(mu(xi), 2 * EXH_LEN)[0])
    ck(Pe <= 4 * P + 3, "pullback bound at word %d" % v_)
    worst = max(worst, Pe - 2 * P)
emit("  exhaustive xi in {0,1}^%d: max square period of mu(xi) <= 4P+3 always"
     % EXH_LEN)

# demand ledger on mu(pf): every maximal repetition sigma^q (period b,
# block positions), demand q L_sigma, and the THEOREM V excess upper
# bound q L - (19/12) D_sigma - (7/12) D_j + j  (using 19/12 < log2 3,
# 7/12 < lambda; both certified by 3^12 > 2^19)
ck(3 ** 12 > 2 ** 19, "certificate 3^12 > 2^19")
ck(3 ** 5 < 2 ** 8, "certificate 3^5 < 2^8")
Dpref = [0]
for e in eps_star:
    Dpref.append(Dpref[-1] + 2 + e)
max_demand = 0
max_excess = None
n_reps = 0
for b in range(1, 41):
    m_ = 0
    while m_ < len(eps_star) - b:
        if eps_star[m_] == eps_star[m_ + b]:
            start = m_
            while m_ < len(eps_star) - b and eps_star[m_] == eps_star[m_ + b]:
                m_ += 1
            run = m_ - start
            if run >= b:                       # contains sigma^q, q = run//b + 1
                q = run // b + 1
                j0 = start
                Ds = Dpref[j0 + b] - Dpref[j0]
                Ls = Ds + b
                n_reps += 1
                max_demand = max(max_demand, q * Ls)
                exc = (Fraction(q * Ls)
                       - Fraction(19, 12) * Ds
                       - (Fraction(7, 12) * Dpref[j0] - j0))
                if max_excess is None or exc > max_excess:
                    max_excess = exc
        else:
            m_ += 1
ck(max_demand <= 12 * 31, "block demand q*L <= 12(4P+3)")
ck(max_excess is not None, "repetitions found")
emit("  %d maximal block repetitions (b <= 40): max demand qL = %d"
     % (n_reps, max_demand))
emit("  max THEOREM-V excess upper bound = %s ~ %.2f (bounded, measured;"
     % (max_excess, float(max_excess)))
emit("  the V hypothesis needs +inf along a sequence -- unsatisfiable)")

# parity-level scan (the repetition law's own coordinates)
par = []
for e in eps_star[: (PAR_SCAN * 2) // 7 + 8]:
    par.extend([1] * (2 + e) + [0])
par = par[:PAR_SCAN]
sq_par, _ = square_periods(par, PAR_BMAX)
emit("  parity-word square periods (scan L <= %d on %d steps): max = %d"
     % (PAR_BMAX, PAR_SCAN, max(sq_par)))
emit("  (measurement only: the parity-level law reads these; code-level")
emit("   silence above is the theorem-backed face)")

# second family: EJS-type bounded-square word by bounded backtracking
word = []
stack = [0]
backtracks = 0
while len(word) < EJS_LEN and backtracks < 10**6:
    c = stack[-1]
    if c > 1:
        stack.pop()
        if not word:
            break
        word.pop()
        stack[-1] += 1
        backtracks += 1
        continue
    word.append(c)
    ok = True
    L_ = len(word)
    for p_ in range(3, L_ // 2 + 1):
        if word[L_ - 1] == word[L_ - 1 - p_] and \
                word[L_ - 2 * p_:L_ - p_] == word[L_ - p_:]:
            ok = False
            break
    if ok:
        stack.append(0)
    else:
        word.pop()
        stack[-1] += 1
        backtracks += 1
ck(len(word) == EJS_LEN, "EJS-type word reached %d letters" % EJS_LEN)
sq_ejs, _ = square_periods(word, EJS_LEN // 2)
ck(max(sq_ejs) <= 2, "EJS word squares period <= 2 (full rescan)")
mu_ejs = mu(word)
sq_me, _ = square_periods(mu_ejs, 40)
ck(max(sq_me) <= 4 * 2 + 3, "mu(EJS) squares period <= 11")
emit("  EJS-type control (period<=2 word, %d letters, %d backtracks):"
     % (EJS_LEN, backtracks))
emit("    mu-image square periods %s <= 11 = 4P+3" % sq_me)

# ==================================================================== G
emit()
emit("[G] T_pf functional equation, doubling expansion, truncation heights")

KG = 420
MG = 1 << KG
alG = 128 * pow(243, -1, MG) % MG
Tpf = t_series_mod(pf[:200], 128, 243, KG, 7)
Tpf2 = t_series_mod(pf[:200], 128 * 128, 243 * 243, KG, 14)
lhs = Tpf
rhs = (pow(1 + alG * alG, -1, MG) + alG * Tpf2) % MG
ck(lhs == rhs, "T(a) = 1/(1+a^2) + a T(a^2) mod 2^%d" % KG)
emit("  functional equation T(a) = 1/(1+a^2) + a T(a^2) verified mod 2^%d" % KG)

dbl = 0
k_ = 0
while 7 * ((1 << k_) - 1) < KG + 20:
    e1 = (1 << k_) - 1
    e2 = 1 << (k_ + 1)
    dbl = (dbl + pow(alG, e1, MG) * pow(1 + pow(alG, e2, MG), -1, MG)) % MG
    k_ += 1
ck(dbl == Tpf, "doubling expansion sum_k a^(2^k-1)/(1+a^(2^(k+1)))")
emit("  doubling expansion agrees mod 2^%d (%d terms)" % (KG, k_))

# truncation heights: exact rationals
emit("  truncation table: error valuation 7(2^(k+1)-1) vs cleared height")
aF = Fraction(128, 243)
S = Fraction(0)
for k_ in range(TRUNC_KMAX + 1):
    S += aF ** ((1 << k_) - 1) / (1 + aF ** (1 << (k_ + 1)))
    den = S.denominator
    ck(den % 2 == 1, "truncation denominator odd at k=%d" % k_)
    errv = 7 * ((1 << (k_ + 1)) - 1)
    hbits = den.bit_length() - 1
    # verify the error valuation exactly, 2-adically
    KE = errv + 30
    ME = 1 << KE
    Tfull = t_series_mod(pf[: KE // 7 + 4], 128, 243, KE, 7)
    Strunc = (S.numerator % ME) * pow(den % ME, -1, ME) % ME
    d_ = (Tfull - Strunc) % ME
    v2e = 0
    while d_ % 2 == 0 and v2e < KE:
        d_ //= 2
        v2e += 1
    ck(v2e == errv, "exact error valuation at k=%d" % k_)
    ck(errv < hbits, "LIOU negative at k=%d" % k_)
    emit("    k=%d: v2(err) = %5d   log2(height) in [%5d,%5d]   deficit %s"
         % (k_, errv, hbits, hbits + 1, errv - hbits))
emit("  => the truncation/degree-one route FAILS: deficit -> -inf like")
emit("     (4 log2 243 - 14) 2^k; the open pinch needs order/degree > "
     "log2(243)/7 = 1.1321...")

# TM Pade spot-check (CONVERGE HELD verdict, re-run with fresh code)
for kk in (1, 2, 4, 8, 16):
    prec = 1 + 21 * kk + 40
    MM = 1 << prec
    alM = 128 * pow(243, -1, MM) % MM
    # E(z) = (1-z) P(z) - (1-2z); coefficients from the TM signed series
    nmax = prec // (7 * kk) + 3
    tm_loc = tm_word(nmax + 2)
    ev = 0
    for n_ in range(2, nmax + 2):
        e_n = ((-1) ** tm_loc[n_]) - ((-1) ** tm_loc[n_ - 1])
        ck(e_n in (-2, 0, 2), "E coefficient in {0,+-2} at n=%d" % n_)
        ev = (ev + e_n * pow(alM, kk * n_, MM)) % MM
    v2e = 0
    while ev % 2 == 0 and v2e < prec:
        ev //= 2
        v2e += 1
    ck(v2e == 1 + 21 * kk, "v2(E(alpha^k)) = 1+21k at k=%d" % kk)
emit("  spot-check (inherited HELD verdict): v2(E(alpha^k)) = 1+21k at "
     "k in {1,2,4,8,16}")

# ==================================================================== H
emit()
emit("[H] Spot-check of the inherited FAILED placement (TM kill, own code)")

for m_ in range(1, 11):
    b = 1 << m_
    for i in range(b):
        ck(tm[b + i] == tm[2 * b + i] == 1 - tm[i], "TM square structure")
emit("  t_{b+i} = t_{2b+i} = 1 - t_i for b = 2^m, m <= 10: exact")

for m_ in range(1, 8):
    b = 1 << m_
    Ds = sum(2 + tm[i] for i in range(b, 2 * b))
    ck(Ds * 2 == 5 * b, "D_sigma = 5b/2 at b=%d" % b)
    Db = sum(2 + tm[i] for i in range(b))
    ck(Db * 2 == 5 * b, "D_b = 5b/2 at b=%d" % b)
    Ls = Ds + b
    # THEOREM V excess with exact brackets: 7b - (5b/2)(8/5) - ((5b/2)(3/5)-b)
    exc_lb = (Fraction(2 * Ls)
              - Fraction(8, 5) * Ds
              - (Fraction(3, 5) * Db - b))
    ck(exc_lb >= Fraction(5 * b, 2), "V-excess >= 5b/2 at b=%d" % b)
emit("  V-excess of the TM square at block b: >= 5b/2 (exact brackets)")

emit("  seed-floor certificate n+1 >= 2^(2L)/(3 G (3/2)^Db), G = 3^D - 2^L:")
row = []
for m_ in range(1, 8):
    b = 1 << m_
    Ds = 5 * b // 2
    Ls = Ds + b
    G = 3 ** Ds - 2 ** Ls
    ck(G > 0, "supercritical G > 0 at b=%d" % b)
    # ceil of log2( 2^(2L) / (3 G (3/2)^{Db}) ) computed exactly
    num = 2 ** (2 * Ls) * 2 ** Ds
    den2 = 3 * G * 3 ** Ds
    e_ = 0
    while 2 ** e_ * den2 < num:
        e_ += 1
    row.append((b, e_))
ck([x[1] for x in row] == [3, 6, 12, 24, 49, 100, 201],
   "CONVERGE's certificate table reproduced")
emit("    " + "  ".join("b=%d: 2^%d" % (b, e) for b, e in row))

# ==================================================================== end
emit()
emit("horizons: K_BITS=%s PEEL_NMAX=%d PF_SCAN=%d EPS_SCAN=%d PAR_SCAN=%d "
     "EXH_LEN=%d EJS_LEN=%d" % (str(K_BITS), PEEL_NMAX, PF_SCAN, EPS_SCAN,
                                PAR_SCAN, EXH_LEN, EJS_LEN))
emit("scope: finite identity, finite scans, and proof bookkeeping only; no")
emit("L528 conclusion; universal statements carry only their written proofs.")
emit()
emit("CARRY-NSP BATTERY PASS")
emit("exit-determining checks: %d" % CHECKS)

report = "\n".join(OUT) + "\n"
with open(sys.argv[1], "w") as fh:
    fh.write(report)
print(report, end="")
