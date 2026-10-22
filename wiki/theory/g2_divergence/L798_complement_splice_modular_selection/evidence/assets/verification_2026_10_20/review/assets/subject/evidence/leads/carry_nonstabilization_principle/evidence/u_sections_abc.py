#!/usr/bin/env python3
# [cut]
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

# [cut]
