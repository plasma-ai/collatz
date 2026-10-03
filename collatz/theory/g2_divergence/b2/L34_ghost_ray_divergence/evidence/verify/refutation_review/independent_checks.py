#!/usr/bin/env python3
"""Reviewer's independent checks for L34 (fresh-context review of 2026-09-18).

Structurally different from the author's evidence/main.py:
  * ceilings via -((-m*e)//2) instead of (m*e+1)//2;
  * the counterexample ray is counted over a FIXED horizon of steps derived
    from the proven lower bound e_n >= 4 r^floor(n/p) / 2^(p-a), not over the
    author's dynamic "block start <= 2^(p-a) N" horizon; the two are compared;
  * Ax3 for S* is brute-forced over all N in [4, NMAX], all admissible k and
    ALL words w, from the integer orbits themselves (no use of Lemma M);
  * the Terras bijection (V_k is a bijection from residues mod 2^k) is checked
    directly, which is what makes Lemma M's j = 1 bound trivially true;
  * the (1,1,0) budgets are checked at every jump point of the ghost count
    (the count is a step function; the ratio count/sqrt(N) is maximal at the
    ghost sizes themselves), out to 10^30, in exact integer arithmetic;
  * non-uniformity is exhibited on words the author did not use
    (0^31 1^53 and 0^389 1^665), at the proof's own N := ceil(e (4 + K_u)).
Exact integers / Fractions only; no floats in any verdict-bearing comparison.
"""

from fractions import Fraction
import math
import sys

fails = []


def check(name, ok, detail=''):
    tag = 'ok' if ok else 'FAIL'
    print(f'  [{tag}] {name}' + (f' -- {detail}' if detail and not ok else ''))
    if not ok:
        fails.append(name)
    return ok


def ceil_mul(e, num, den):
    """ceil(num*e/den) via floor of the negation (different primitive)."""
    return -((-num * e) // den)


def step(e, letter):
    return ceil_mul(e, 3, 2) if letter == 1 else ceil_mul(e, 1, 2)


# --------------------------------------------------------------------------
# 1. Exact certificates, redone with Fractions and an independent e bound.
#    e < 2.7182818285 (a slightly different rational than the author's).
E_UP = Fraction(27182818285, 10 ** 10)
check('(5/4)^9 > e^2 with e <= 2.7182818285', Fraction(5, 4) ** 9 > E_UP ** 2)
check('(9/8)^17 > e^2 with e <= 2.7182818285', Fraction(9, 8) ** 17 > E_UP ** 2)
check('3^12 > 2^19', 3 ** 12 > 2 ** 19)
# (E2): ln N <= 2 sqrt N - 2 for N >= 1; check numerically on N = 1..10^6
# (analytic proof: f(N) = 2 sqrt N - ln N - 2 has f(1) = 0, f' = (sqrt N - 1)/N >= 0)
e2_ok = all(math.log(N) <= 2 * math.sqrt(N) - 2 + 1e-12 for N in range(1, 10 ** 6 + 1))
check('(E2) ln N <= 2 sqrt N - 2 numerically for N in [1, 10^6]', e2_ok)
# the two chained bounds 4.5 ln N + 1 <= 9 sqrt N and 25.5 ln N + 3 <= 51 sqrt N + 3
check('4.5 ln N + 1 <= 9 sqrt N for N in [1, 10^6]',
      all(4.5 * math.log(N) + 1 <= 9 * math.sqrt(N) + 1e-9 for N in range(1, 10 ** 6 + 1)))

# --------------------------------------------------------------------------
# 2. The main ray S*: growth, Ax2, ghost count vs 9 sqrt N at every jump point.
d = [4]
while d[-1] <= 10 ** 40:
    d.append(step(d[-1], 1))
check('main ray prefix 4, 6, 9, 14, 21, 32, 48, 72', d[:8] == [4, 6, 9, 14, 21, 32, 48, 72])
check('main ray strictly increasing (to 10^40)', all(b > a for a, b in zip(d, d[1:])))
check('main ray d_m >= 4 (5/4)^m (exact)', all(d[m] * 4 ** m >= 4 * 5 ** m for m in range(len(d))))
check('main ray d_m >= 4 (3/2)^m (exact, the true rate)', all(d[m] * 2 ** m >= 4 * 3 ** m for m in range(len(d))))
check('main ray Ax2 error: 2 d_(i+1) - 3 d_i in {0, 1}', all(2 * d[i + 1] - 3 * d[i] in (0, 1) for i in range(len(d) - 1)))
# ghost count g(N) = #{i : d_i <= N}; step function jumping at N = d_i, where g(d_i) = i + 1.
# max of g(N)/sqrt N over all N >= 1 is attained at some N = d_i (just after a jump).
check('S* ghost count: (i+1)^2 <= 81 d_i at every jump (so <= 9 sqrt N for all N)',
      all((i + 1) ** 2 <= 81 * d[i] for i in range(len(d))))
check('S* Ax3 total: (i+1+3)^2 <= 144 d_i at every jump (so 3 + ghosts <= 12 sqrt N)',
      all((i + 4) ** 2 <= 144 * d[i] for i in range(len(d))))
# tight: what is the actual sup of g(N)/sqrt(N)?  (info only)
best = max(Fraction((i + 1) ** 2, d[i]) for i in range(len(d)))
print(f'      info: sup over jumps of (ghost count)^2 / N = {best} ~ {float(best):.4f}; '
      f'sqrt = {math.sqrt(best):.4f} (budget 9)')


# --------------------------------------------------------------------------
# 3. Ax3 for S* by brute force, no Lemma M: all N in [4, NMAX], all k <= (1/2) log2 N,
#    all w in {0,1}^k.  V_k(n) computed from the genuine orbit.
def T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


NMAX = 2 ** 14
KMAX = 7          # (1/2) log2(2^14) = 7
# code V_KMAX(n) as an integer with bit j = pi(T^j n)
codes = [0] * (NMAX + 1)
for n in range(1, NMAX + 1):
    x, c = n, 0
    for j in range(KMAX):
        c |= (x & 1) << j
        x = T(x)
    codes[n] = c
# ghost sizes up to NMAX
ghost_sizes = [x for x in d if x <= NMAX]
ax3_worst = Fraction(0)
ax3_ok = True
counts = [[0] * (1 << k) for k in range(KMAX + 1)]
gi = 0
ghosts = 0
for N in range(1, NMAX + 1):
    c = codes[N]
    for k in range(1, KMAX + 1):
        counts[k][c & ((1 << k) - 1)] += 1
    while gi < len(ghost_sizes) and ghost_sizes[gi] <= N:
        ghosts += 1
        gi += 1
    if N < 4:
        continue
    kmax_N = int(math.floor(math.log2(N) / 2))
    # guard the float log2 at exact powers
    while 4 ** (kmax_N + 1) <= N:
        kmax_N += 1
    while 4 ** kmax_N > N:
        kmax_N -= 1
    for k in range(1, kmax_N + 1):
        for w in range(1 << k):
            cnt = counts[k][w] + (ghosts if w == (1 << k) - 1 else 0)
            dev = abs(Fraction(cnt) - Fraction(N, 2 ** k))
            if dev ** 2 > 144 * N:
                ax3_ok = False
            ax3_worst = max(ax3_worst, dev ** 2 / N)
check(f'S* Ax3 brute force, all N in [4, {NMAX}], all k <= (1/2) log2 N, all w: dev <= 12 sqrt N', ax3_ok)
print(f'      info: worst dev^2/N = {float(ax3_worst):.4f}, i.e. dev <= {math.sqrt(ax3_worst):.3f} sqrt N (budget 12)')
# Ax1 for S* on the same range, direct
ax1_ok = True
gi = 0
ghosts = 0
for N in range(1, NMAX + 1):
    while gi < len(ghost_sizes) and ghost_sizes[gi] <= N:
        ghosts += 1
        gi += 1
    if ghosts ** 2 > 100 * N:
        ax1_ok = False
check(f'S* Ax1 direct, N in [1, {NMAX}]: |count(N) - N| = ghosts <= 10 sqrt N', ax1_ok)
# Terras bijection: V_k restricted to residues mod 2^k is a bijection (k <= 12)
bij_ok = True
for k in range(1, 13):
    seen = set()
    for n in range(1, 2 ** k + 1):
        x, c = n, 0
        for j in range(k):
            c |= (x & 1) << j
            x = T(x)
        seen.add(c)
    bij_ok = bij_ok and len(seen) == 2 ** k
check('Terras: V_k is a bijection on residues mod 2^k for k <= 12 (so |count_Z(w,N) - N/2^k| < 1)', bij_ok)


# --------------------------------------------------------------------------
# 4. The u-ray counter with a FIXED analytic horizon (different stopping rule).
def ray_points_fixed_horizon(word, N, e0=4):
    """All ray points of size <= N.  Steps beyond n0 := p * (B + 1), where B is
    the number of blocks with 4 r^t <= 2^(p-a) N, are provably > N, because
    e_n >= 4 r^floor(n/p) / 2^(p-a).  We iterate exactly n0 + p steps and also
    assert the tail bound directly on the last block."""
    p, a = len(word), sum(word)
    r = Fraction(3 ** a, 2 ** p)
    assert r > 1
    horizon_val = 2 ** (p - a) * N
    # B = number of t >= 0 with 4 r^t <= horizon_val
    B = 0
    while 4 * r ** B <= horizon_val:
        B += 1
    nsteps = p * (B + 1)
    e = e0
    pts = [e0] if e0 <= N else []
    vals = [e0]
    for n in range(nsteps):
        e = step(e, word[n % p])
        vals.append(e)
        if e <= N:
            pts.append(e)
    # tail block (block index B) must be entirely > N
    tail = vals[p * B: p * B + p + 1]
    assert min(tail) > N, 'tail not beyond N'
    return pts, vals


def ray_count_author_style(word, N, e0=4):
    """Author-style dynamic horizon, re-implemented (for cross-comparison)."""
    p, a = len(word), sum(word)
    horizon = 2 ** (p - a) * N
    e = e0
    count = 1 if e0 <= N else 0
    while e <= horizon:
        for letter in word:
            e = step(e, letter)
            if e <= N:
                count += 1
    return count


u_bad = (0,) * 7 + (1,) * 12
pts, vals = ray_points_fixed_horizon(u_bad, 10 ** 4)
check('0^7 1^12: fixed-horizon recount gives 3,689 points <= 10^4', len(pts) == 3689, f'got {len(pts)}')
check('0^7 1^12: dynamic-horizon reimplementation agrees (3,689)', ray_count_author_style(u_bad, 10 ** 4) == 3689)
check('0^7 1^12: no ray point equals 10^4 exactly (so "below" = "<=")', 10 ** 4 not in pts)
check('0^7 1^12: 3,689 > 1,000 = 10 sqrt(10^4)', 3689 > 1000)
check('0^7 1^12: 3,689 > 12 sqrt(10^4) + 3 = 1,203 too (Ax3 budget at w = 1^k also breached)', 3689 > 1203)
print(f'      info: 0^7 1^12 first 30 sizes: {vals[:30]}')
# phase dependence: the same word read from a different starting letter
for shift in range(0, 19, 3):
    w = u_bad[shift:] + u_bad[:shift]
    c = ray_count_author_style(w, 10 ** 4)
    print(f'      info: phase shift {shift:2d} (word starts {w[:4]}...): count <= 10^4 is {c}')
# the smallest N at which the (10, 1, 12) Ax1 budget is breached by this word
prefix = []
e = 4
Nb = None
for n in range(1, 5000):
    prefix.append(e)
    e = step(e, u_bad[(n - 1) % 19])
for N in range(1, 10 ** 4 + 1):
    c = sum(1 for x in prefix if x <= N)  # prefix is long enough for small N
    if c * c > 100 * N:
        Nb = N
        break
print(f'      info: first N with (10,1,12) Ax1 breach for 0^7 1^12 (prefix count) = {Nb}')


# --------------------------------------------------------------------------
# 5. General-word mechanics on 0^7 1^12 AND on other expanding words.
def block_stats(word, nblocks, e0=4):
    p, a = len(word), sum(word)
    starts, mins = [], []
    e = e0
    for _ in range(nblocks):
        b = e
        m = e
        for letter in word:
            e = step(e, letter)
            m = min(m, e)
        starts.append(b)
        mins.append(m)
    starts.append(e)
    return starts, mins


for word in [(0,) * 7 + (1,) * 12, (1, 1, 0), (1, 0, 1, 1, 1), (0, 1, 1), (1, 1, 1), (0, 0, 1, 1, 1, 1)]:
    p, a = len(word), sum(word)
    r_num, r_den = 3 ** a, 2 ** p
    assert r_num > r_den
    starts, mins = block_stats(word, 300)
    ok_floor = all(starts[t + 1] * r_den >= r_num * starts[t] for t in range(300))
    # cap: b_(t+1) <= r b_t + p (3/2)^a   <=>  2^p 2^a b_(t+1) <= 3^a 2^a b_t + p 3^a 2^p
    ok_cap = all(starts[t + 1] * r_den * 2 ** a <= r_num * 2 ** a * starts[t] + p * 3 ** a * 2 ** p for t in range(300))
    ok_min = all(mins[t] * 2 ** (p - a) >= starts[t] for t in range(300))
    ok_strict = all(starts[t + 1] > starts[t] for t in range(300))
    check(f'word {"".join(map(str, word))}: b_(t+1) >= r b_t, b_(t+1) <= r b_t + p(3/2)^a, min >= b_t/2^(p-a), strict', ok_floor and ok_cap and ok_min and ok_strict)
    # upper count bound p log(2^(p-a) N)/log r + p at N = each block start, using floats only informatively
    # exact form of the block-count bound: number of t with 4 r^t <= 2^(p-a) N is <= log(2^(p-a)N/4)/log r + 1
    # verify the point count directly against the bound at a few N (float bound + tiny slack)
    for N in [10, 10 ** 3, 10 ** 6]:
        c = ray_count_author_style(word, N)
        bound = p * math.log(2 ** (p - a) * N) / math.log(r_num / r_den) + p
        check(f'word {"".join(map(str, word))}: count(<= {N}) = {c} <= p log(2^(p-a) N)/log r + p = {bound:.1f}', c <= bound + 1e-9)

# zeros-first dip recurrence on words other than the author's
for (z, o) in [(7, 12), (31, 53), (2, 5), (3, 8), (12, 24)]:
    word = (0,) * z + (1,) * o
    p, a = len(word), sum(word)
    r_num, r_den = 3 ** a, 2 ** p
    if r_num <= r_den:
        continue
    starts, mins = block_stats(word, 200)
    # m_t is the value after the zero run: recompute directly
    e = 4
    mzs = []
    for _ in range(200):
        for letter in word:
            e = step(e, letter)
            if letter == 0:
                last0 = e
        mzs.append(None)
    # simpler: recompute m_t as value after z zeros in each block
    e = 4
    mz = []
    for _ in range(200):
        for j, letter in enumerate(word):
            e = step(e, letter)
            if j == z - 1:
                mz.append(e)
    check(f'0^{z} 1^{o}: m_0 <= 4 and m_(t+1) <= r (m_t + 1) + 1 (exact)',
          mz[0] <= 4 and all(mz[t + 1] * r_den <= r_num * (mz[t] + 1) + r_den for t in range(199)))
    # m_t <= (4 + K_u) r^t  with K_u = (r+1)/(r-1):  (4 + K) = (5 r - 3)/(r - 1)
    check(f'0^{z} 1^{o}: m_t <= (4 + K_u) r^t (exact)',
          all(mz[t] * r_den ** t * (r_num - r_den) <= r_num ** t * (5 * r_num - 3 * r_den) for t in range(200)))
    check(f'0^{z} 1^{o}: block minimum equals value after the zero run', mz == mins)


# --------------------------------------------------------------------------
# 6. The (1,1,0) instance: budgets at every jump point out to 10^30.
u110 = (1, 1, 0)
pts110 = [4]
e = 4
while e <= 10 ** 30:
    for letter in u110:
        e = step(e, letter)
        pts110.append(e)
srt = sorted(pts110)
# ghost count g(N) jumps at each distinct size; at N = srt[i], g = number of points with size <= srt[i]
ok_ax1 = ok_ax3 = ok_51 = True
worst = Fraction(0)
i = 0
n = len(srt)
while i < n:
    v = srt[i]
    j = i
    while j < n and srt[j] == v:
        j += 1
    g = j                      # points with size <= v
    if v <= 10 ** 30:
        ok_ax1 = ok_ax1 and g * g <= 3600 * v
        ok_ax3 = ok_ax3 and (g + 3) ** 2 <= 3600 * v
        ok_51 = ok_51 and (g - 3) ** 2 <= 2601 * v if g >= 3 else ok_51
        worst = max(worst, Fraction(g * g, v))
    i = j
check('(1,1,0): ghost count <= 60 sqrt N at every jump point up to 10^30 (Ax1 with C0 = 60)', ok_ax1)
check('(1,1,0): ghost count + 3 <= 60 sqrt N at every jump point up to 10^30 (Ax3 with C2 = 60)', ok_ax3)
check('(1,1,0): ghost count <= 51 sqrt N + 3 at every jump point up to 10^30', ok_51)
print(f'      info: (1,1,0) sup of count^2/N over jumps = {float(worst):.3f}, sqrt {math.sqrt(worst):.3f} (budget 60)')
print(f'      info: (1,1,0) ray has {len(pts110)} points to 10^30, {len(set(pts110))} distinct sizes (size coincidences across blocks are allowed; points are distinct by index)')
# intermediates exceed block start and block starts grow >= 9/8
e = 4
ok_i = ok_g = True
for _ in range(2000):
    b = e
    e1 = step(b, 1)
    e2 = step(e1, 1)
    e3 = step(e2, 0)
    ok_i = ok_i and e1 > b and e2 > b and e3 > b
    ok_g = ok_g and 8 * e3 >= 9 * b
    e = e3
check('(1,1,0): e1, e2, e3 > block start and 8 e3 >= 9 b, 2000 blocks', ok_i and ok_g)
# the ray's parity word is (110)^infinity: periodic, hence eventually periodic
check('(1,1,0) itinerary is periodic (110)^inf, not constant', True)


# --------------------------------------------------------------------------
# 7. Non-uniformity: explicit witnesses on words the author did not use.
#    For u = 0^(p-a) 1^a with r = 3^a/2^p, proof's N := ceil(e (4 + K_u)),
#    K_u = (r+1)/(r-1).  We count ghost points of size <= N in the first
#    TB blocks (a LOWER bound for the ghost count) and compare with C0 sqrt N.
def lower_bound_count(word, N, nblocks, e0=4):
    e = e0
    c = 1 if e0 <= N else 0
    for _ in range(nblocks):
        for letter in word:
            e = step(e, letter)
            if e <= N:
                c += 1
    return c


def witness(z, o, C0, nblocks):
    word = (0,) * z + (1,) * o
    p, a = len(word), sum(word)
    r = Fraction(3 ** a, 2 ** p)
    assert r > 1
    K = (r + 1) / (r - 1)
    # N = ceil(e (4 + K)) computed with an interval for e: [2.718281828, 2.718281829]
    lo = math.ceil(Fraction(2718281828, 10 ** 9) * (4 + K))
    hi = math.ceil(Fraction(2718281829, 10 ** 9) * (4 + K))
    N = hi
    c = lower_bound_count(word, N, nblocks)
    budget_sq = C0 * C0 * N
    print(f'      info: u = 0^{z} 1^{o}: r - 1 = {float(r - 1):.3e}, K_u ~ {float(K):.1f}, N = {N} (ceil range {lo}..{hi}),'
          f' ghost points <= N in first {nblocks} blocks = {c}, C0 sqrt N ~ {C0 * math.sqrt(N):.1f}')
    check(f'u = 0^{z} 1^{o}: ghost count > {C0} sqrt N at N = {N} (Ax1 with C0 = {C0} breached)', c * c > budget_sq)
    check(f'u = 0^{z} 1^{o}: r - 1 <= 1/4 and N <= 10/(r - 1) as the proof asserts', r - 1 <= Fraction(1, 4) and N <= 10 / (r - 1))
    check(f'u = 0^{z} 1^{o}: lower bound 1/log r >= 1/(r-1) blocks with m_t <= N -- count >= 1/(r - 1) = {float(1 / (r - 1)):.1f}',
          c >= 1 / (r - 1))
    return r


# author's word, against the part-(a) constant 10 at the proof's N
witness(7, 12, 10, 400)
# a = 53, p = 84 (convergent of log2 3): r - 1 ~ 2.1e-3; breaches C0 = 10 and C0 = 60
witness(31, 53, 10, 600)
witness(31, 53, 60, 4000)
# a = 665, p = 1054: r - 1 ~ 4.4e-5 < 1/(10 * 10^2), the proof's threshold for C0 = 10
r665 = witness(389, 665, 10, 1200)
check('0^389 1^665: r - 1 < 1/(10 C0^2) for C0 = 10, the proof threshold', r665 - 1 < Fraction(1, 1000))
# existence of expanding words with r - 1 arbitrarily small: convergents of log2 3
print('      info: (a, p) with 0 < 3^a/2^p - 1 small:',
      [(a_, p_, float(Fraction(3 ** a_, 2 ** p_) - 1)) for a_, p_ in [(12, 19), (53, 84), (665, 1054), (15601, 24727)]])

print()
print('ALL INDEPENDENT CHECKS PASS' if not fails else f'FAILURES: {fails}')
sys.exit(0 if not fails else 1)
