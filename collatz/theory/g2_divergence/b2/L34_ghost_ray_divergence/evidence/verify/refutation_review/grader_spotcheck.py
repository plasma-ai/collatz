#!/usr/bin/env python3
"""Grader's spot-check of L34 as of 2026-09-18 (separately spawned fresh-context
session, Claude Fable 5.1). Routes chosen to differ from BOTH the author's
main.py ((3e+1)//2 ceilings, dynamic 2^(p-a) N horizon, sweep of N) and the
reviewer's independent_checks.py (-((-3e)//2) ceilings, fixed analytic
horizon, jump-point scan):

  * ceilings via divmod with an explicit remainder test;
  * S* Ax1/Ax3 checked at EVERY integer N in [1, 10^7] with a running counter
    (not at jumps, not on a sweep), against C0 = 10 and C2 = 12 directly;
  * the counterexample count by an oversized fixed run of blocks with a
    zero-tail assertion (no horizon formula at all);
  * the exact ghost count of 0^31 1^53 at the proof's own N (the reviewer
    filed only a lower bound from a block prefix);
  * the dip recurrence and drift on a word neither author nor reviewer used
    (0^4 1^7, r = 2187/2048) and on 0^389 1^665 over a fresh block range;
  * the certificates against yet another rational e bound.
Exact integers / Fractions in every verdict-bearing comparison.
"""

from fractions import Fraction
import math
import sys

fails = []


def check(name, ok, detail=''):
    print(f"  [{'ok' if ok else 'FAIL'}] {name}" + (f' -- {detail}' if detail else ''))
    if not ok:
        fails.append(name)


def ceil_div(num, den):
    q, rem = divmod(num, den)
    return q + (1 if rem else 0)


def step(e, letter):
    return ceil_div(3 * e, 2) if letter == 1 else ceil_div(e, 2)


# ---------------------------------------------------------------- certificates
E = Fraction(2718281828459, 10 ** 12)          # e < 2.718281828459
check('(5/4)^9 >= e^2 (1/ln(5/4) <= 4.5)', Fraction(5, 4) ** 9 >= E ** 2,
      f'(5/4)^9 = {float(Fraction(5,4)**9):.5f}, e^2 <= {float(E**2):.5f}')
check('(9/8)^17 >= e^2 (1/ln(9/8) <= 8.5)', Fraction(9, 8) ** 17 >= E ** 2,
      f'(9/8)^17 = {float(Fraction(9,8)**17):.5f}')
check('3^12 > 2^19', 3 ** 12 > 2 ** 19)
# (E2) analytic: f(N) = 2 sqrt N - ln N - 2, f(1) = 0, f'(N) = (sqrt N - 1)/N >= 0.
# Numeric confirmation on a log grid to 10^30 plus every integer to 10^5.
grid = [Fraction(10) ** k for k in range(0, 31)]
check('(E2) ln N <= 2 sqrt N - 2 on integers to 10^5 and powers of 10 to 10^30',
      all(math.log(N) <= 2 * math.sqrt(N) - 2 + 1e-12 for N in range(1, 10 ** 5 + 1))
      and all(math.log(N) <= 2 * math.sqrt(N) - 2 + 1e-9 for N in grid))

# ------------------------------------------------ STEP A: S* budgets, all N
NMAX = 10 ** 7
d = [4]
while d[-1] <= NMAX:
    d.append(step(d[-1], 1))
check('main ray: 2 d_(i+1) - 3 d_i in {0,1} (Ax2 error <= 1/2), d_i >= 4, strictly increasing',
      all(2 * d[i + 1] - 3 * d[i] in (0, 1) and d[i + 1] > d[i] >= 4 for i in range(len(d) - 1)))
ax1_ok = ax3_ok = True
worst_sq = Fraction(0)
worst_N = None
g = 0
gi = 0
for N in range(1, NMAX + 1):
    while gi < len(d) and d[gi] <= N:
        g += 1
        gi += 1
    if g * g > 100 * N:
        ax1_ok = False
    if (g + 3) ** 2 > 144 * N:
        ax3_ok = False
    if g and Fraction(g * g, N) > worst_sq:
        worst_sq, worst_N = Fraction(g * g, N), N
check(f'S* Ax1 at every N in [1, {NMAX}]: ghosts(N) <= 10 sqrt N', ax1_ok)
check(f'S* Ax3 total at every N in [1, {NMAX}]: 3 + ghosts(N) <= 12 sqrt N', ax3_ok)
print(f'      info: sup ghosts^2/N = {worst_sq} at N = {worst_N} (reviewer: 25/21 at N = 21)')
check('sup of ghosts^2/N on [1, 10^7] is 25/21 at N = 21, as the reviewer found',
      worst_sq == Fraction(25, 21) and worst_N == 21)
# Also the proof's analytic chain, evaluated exactly where it can be: for every
# ghost size d_i, i + 1 <= 4.5 ln(d_i) + 1 (the count bound before (E2)).
check('analytic chain: (i+1) <= 4.5 ln d_i + 1 at every ghost size d_i <= 10^7',
      all(i + 1 <= 4.5 * math.log(d[i]) + 1 + 1e-9 for i in range(len(d))))

# Integer part of Ax3 without Lemma M: V_k is a bijection on residues mod 2^k,
# hence count_Z(w, N) is one residue class and |count_Z - N/2^k| < 1 (<= 3).
def T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def vk(n, k):
    c = 0
    for j in range(k):
        c = (c << 1) | (n & 1)
        n = T(n)
    return c


bij = all(len({vk(n, k) for n in range(2 ** k)}) == 2 ** k for k in range(1, 11))
check('Terras bijection V_k on residues mod 2^k, k <= 10 (so Lemma M j=1 bound 3 is safe)', bij)

# ------------------------------------------------ STEP B: non-uniformity (d)
def block_minima_after_zero_run(z, o, nblocks, e0=4):
    """m_t := value after the zero run of block t, zeros-first word 0^z 1^o."""
    e = e0
    mz = []
    for _ in range(nblocks):
        for _ in range(z):
            e = step(e, 0)
        mz.append(e)
        for _ in range(o):
            e = step(e, 1)
    return mz


for (z, o, nb) in [(4, 7, 400), (389, 665, 60), (7, 12, 1000)]:
    p, a = z + o, o
    rn, rd = 3 ** a, 2 ** p
    assert rn > rd
    mz = block_minima_after_zero_run(z, o, nb)
    # m_(t+1) <= r (m_t + 1) + 1  <=>  rd * m_(t+1) <= rn (m_t + 1) + rd
    rec = all(rd * mz[t + 1] <= rn * (mz[t] + 1) + rd for t in range(nb - 1))
    # m_t <= (4 + K) r^t, 4 + K = (5r - 3)/(r - 1)  <=>  m_t rd^t (rn - rd) <= rn^t (5 rn - 3 rd)
    drift = all(mz[t] * rd ** t * (rn - rd) <= rn ** t * (5 * rn - 3 * rd) for t in range(nb))
    check(f'0^{z} 1^{o}: m_0 <= 4, recurrence m_(t+1) <= r(m_t+1)+1 and drift m_t <= (4+K_u) r^t, {nb} blocks',
          mz[0] <= 4 and rec and drift)

# The breach at the proof's own N for 0^31 1^53, EXACT total count (not a prefix
# lower bound): iterate blocks until the block start exceeds 2^(p-a) N, past which
# the within-block minimum start/2^(p-a) exceeds N; assert monotone starts.
def exact_count(z, o, N, e0=4):
    word = (0,) * z + (1,) * o
    p, a = len(word), o
    e = e0
    c = 1 if e0 <= N else 0
    prev = 0
    while e <= 2 ** (p - a) * N:
        assert e > prev, 'block start did not increase'
        prev = e
        for letter in word:
            e = step(e, letter)
            if e <= N:
                c += 1
    return c


z, o = 31, 53
r = Fraction(3 ** o, 2 ** (z + o))
K = (r + 1) / (r - 1)
N = math.ceil(E * (4 + K))         # E is an upper bound on e; ceil(e(4+K)) <= this
c_exact = exact_count(z, o, N)
print(f'      info: 0^31 1^53: r - 1 = {float(r-1):.4e}, K_u = {float(K):.1f}, N = {N}, exact ghost count <= N = {c_exact}')
check('0^31 1^53 at the proof\'s N: exact ghost count > 60 sqrt N (breaches C0 = 60 and C0 = 10)',
      c_exact ** 2 > 3600 * N)
check('0^31 1^53: N <= 10/(r - 1) and blocks with m_t <= N number > 1/(r - 1)',
      N <= 10 / (r - 1) and sum(1 for m in block_minima_after_zero_run(z, o, 2000) if m <= N) > 1 / (r - 1))
# reviewer's prefix lower bound (5378 in 4000 blocks) must not exceed the exact count
check('reviewer\'s prefix lower bound 5378 <= exact count', 5378 <= c_exact)

# the sufficient condition r - 1 < 1/(10 C0^2) for C0 = 10 is met by (665, 1054)
r665 = Fraction(3 ** 665, 2 ** 1054)
check('(a, p) = (665, 1054): 1 < r and r - 1 < 1/1000', 1 < r665 and r665 - 1 < Fraction(1, 1000))

# -------------------------------------------- the 3,689 recount, third route
word = (0,) * 7 + (1,) * 12
NB = 3000                  # oversized: ~936 blocks reach the 2^7 10^4 horizon
e = 4
pts_by_block = []
cnt = 1 if e <= 10 ** 4 else 0
for t in range(NB):
    cb = 0
    for letter in word:
        e = step(e, letter)
        if e <= 10 ** 4:
            cb += 1
    pts_by_block.append(cb)
    cnt += cb
check('0^7 1^12: oversized fixed run of 3000 blocks gives exactly 3,689 points <= 10^4', cnt == 3689, f'got {cnt}')
check('0^7 1^12: blocks 1000..2999 contribute zero points <= 10^4 (tail is clear)', sum(pts_by_block[1000:]) == 0)
check('0^7 1^12: 3,689 > 1,000 = 10 sqrt(10^4)', 3689 ** 2 > 100 * 10 ** 4)

# -------------------------------------------- the (1,1,0) instance, all N
LIM = 10 ** 6
pts = [4]
e = 4
while e <= LIM:
    for letter in (1, 1, 0):
        e = step(e, letter)
        pts.append(e)
srt = sorted(x for x in pts if x <= LIM)
ok60 = ok60_3 = ok51 = True
g = 0
gi = 0
for N in range(1, LIM + 1):
    while gi < len(srt) and srt[gi] <= N:
        g += 1
        gi += 1
    ok60 = ok60 and g * g <= 3600 * N
    ok60_3 = ok60_3 and (g + 3) ** 2 <= 3600 * N
    ok51 = ok51 and (g <= 3 or (g - 3) ** 2 <= 2601 * N)
check(f'(1,1,0) at every N in [1, {LIM}]: ghosts <= 51 sqrt N + 3, <= 60 sqrt N, ghosts + 3 <= 60 sqrt N',
      ok60 and ok60_3 and ok51)
e = 4
ok = True
for _ in range(500):
    e1, e2, e3 = step(e, 1), step(step(e, 1), 1), step(step(step(e, 1), 1), 0)
    ok = ok and e1 > e and e2 > e and 8 * e3 >= 9 * e
    e = e3
check('(1,1,0): e1, e2 > block start and next start >= 9/8 start, 500 blocks', ok)

print()
print('GRADER SPOT-CHECK: ALL PASS' if not fails else f'GRADER SPOT-CHECK FAILURES: {fails}')
sys.exit(0 if not fails else 1)
