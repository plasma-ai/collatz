"""Machine evidence for L581 (supercritical count escape).

Verifies, in exact arithmetic, every computational step the claim's proof
stands on:

  A: the S/R/Gamma skeleton and the count/ratio bracket, exhaustively on
     all 4096 parity words of length 12 with their least positive realizers:
     A1  S + R = Gamma (exact affine-carry identity check)
     A2  every supercritical term t satisfies 1/3 < t <= ratio/3
     A3  nu/3 <= S <= nu*ratio/3, and S >= ratio/3 whenever ratio > 1
     A5  harvest recursion: at every odd j, S(j+1) >= (3/2) S(j) + 1/2
     A6  ratio-bracket degenerate case: exists N with S(N)=0, some odd j<N,
         and A(N) > 0 = 3*S*min (statement-hygiene witness, expected FOUND)
     A7  crossing lemma: A(N1) > 2^{W+1} and A(N2) <= 2^W with N1 < N2
         forces a visit to (2^W, 2^{W+1}] in (N1, N2], for W in {0,1}
     MC1 mutation control: the narrow band (2^W, 1.4*2^W] version of A7
         must FAIL on some word (a control that cannot fire is a defect)
     A8  even-run lemma: from tame N, the next odd time j has A(j) <= A(N)
     A9  odd step multiplies A by exactly 3/2
     A10 L325(c) factorization: z_p = z_0 * A(dt_p) * P_p exactly, i.e.
         A(dt_p) equals L326's R_p = z_p / (z_0 P_p) at odd-point times
  B: the critical mechanical schedule (independent regeneration from
     e(n) = max{j : 3^j <= 2^n}, started at its first '11'), to N = 4096:
     B1  A(N) in (1/3, 3) for every N (exact 3^k vs 2^n comparisons)
     B2  ratio(N) < 9 for every N
     B3  A-record-high times (records over N >= 1 on the shifted
         schedule): every earlier odd j is supercritical there; S grows
         along the finite schedule, decided in exact Fractions (10x from
         the 5th record and > 30 at the last -- a finite witness that
         bounded ratio does NOT bound S; the infinite escape is the
         proof page's rotation argument, never this computation)
     MB1 mutation control: some non-record N has nu(N) < #odd j < N

Exact int/Fraction arithmetic, stdlib only; exit 0 = green. Run:
  python3 main.py
"""

from __future__ import annotations

import sys
from fractions import Fraction
from typing import Any

FAIL = []


def check(name: Any, ok: Any, detail: Any = '') -> None:
    """Compute check."""
    tag = 'PASS' if ok else 'FAIL'
    print(f'[{tag}] {name}' + (f' -- {detail}' if detail else ''))
    if not ok:
        FAIL.append(name)


def T(x: Any) -> Any:
    """Compute T."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def realizer(word: Any) -> Any:
    """Least positive x whose T-parity word starts with `word` (bit lift)."""
    L = len(word)
    x = 1 if word[0] == 1 else 2  # any start with right parity mod 2
    x = word[0] if word[0] == 1 else 2  # x=1 odd, x=2 even
    for j in range(1, L):
        y = x
        for _ in range(j):
            y = T(y)
        if y % 2 != word[j]:
            x += 1 << j
    # final check
    y = x
    for j in range(L):
        if y % 2 != word[j]:
            raise AssertionError(f'lift failed for {word}')
        y = T(y)
    return x


def orbit(x: Any, L: Any) -> Any:
    """Compute orbit."""
    xs = [x]
    for _ in range(L):
        x = T(x)
        xs.append(x)
    return xs


def A_seq(word: Any) -> Any:
    """A(N) = 3^{O(N)} / 2^N as exact Fractions, N = 0..L."""
    out = [Fraction(1)]
    odd_cnt = 0
    for N, w in enumerate(word):
        odd_cnt += w
        out.append(Fraction(3**odd_cnt, 2 ** (N + 1)))
    return out


def SRG(word: Any, A: Any, N: Any) -> Any:
    """Exact S(N), R(N), nu(N), ratio(N) (ratio None if no odd j < N)."""
    S = Fraction(0)
    R = Fraction(0)
    nu = 0
    mu = None
    for j in range(N):
        if word[j] == 1:
            mu = A[j] if mu is None or A[j] < mu else mu
            t = A[N] / (3 * A[j])
            if A[j] < A[N]:
                S += t
                nu += 1
            elif A[j] > A[N]:
                R += t
    ratio = None if mu is None else A[N] / mu
    return S, R, nu, ratio


L = 12
ok_a1 = ok_a2 = ok_a3 = ok_a5 = ok_a8 = ok_a9 = ok_a10 = True
a6_witness = None
ok_a7 = True
mc1_violation = None
n_words = 0
n_endpoints = 0
n_sc_terms = 0

for m in range(2**L):
    word = [(m >> i) & 1 for i in range(L)]
    x0 = realizer(word)
    xs = orbit(x0, L)
    A = A_seq(word)
    # parities of orbit match word (realizer sanity, part of A1's ground)
    for j in range(L):
        if xs[j] % 2 != word[j]:
            raise AssertionError(f'orbit parity mismatch at j={j} for word {word}')
    n_words += 1
    # A9: odd step factor
    for j in range(L):
        if word[j] == 1 and A[j + 1] != A[j] * Fraction(3, 2):
            ok_a9 = False
    # A10: factorization z_p = z0 * A(dt) * P_p at odd points, tail at first odd
    odds = [j for j in range(L) if word[j] == 1]
    if odds:
        t0 = odds[0]
        P = Fraction(1)
        for p, tp in enumerate(odds):
            # z_p = xs[tp]; product over odd points before tp in tail
            if p > 0:
                pass
            lhs = Fraction(xs[tp])
            At = Fraction(3**p, 2 ** (tp - t0))
            if lhs != Fraction(xs[t0]) * At * P:
                ok_a10 = False
            P *= 1 + Fraction(1, 3 * xs[tp])
    for N in range(1, L + 1):
        S, R, nu, ratio = SRG(word, A, N)
        n_endpoints += 1
        G = Fraction(xs[N]) - A[N] * Fraction(x0)
        if S + R != G:
            ok_a1 = False
        # A2 terms
        for j in range(N):
            if word[j] == 1 and A[j] < A[N]:
                t = A[N] / (3 * A[j])
                n_sc_terms += 1
                if not (t > Fraction(1, 3) and t <= ratio / 3):
                    ok_a2 = False
        # A3
        if not (Fraction(nu, 3) <= S):
            ok_a3 = False
        if nu >= 1 and not (Fraction(nu) * ratio / 3 >= S):
            ok_a3 = False
        if ratio is not None and ratio > 1 and not (ratio / 3 <= S):
            ok_a3 = False
        # A6 degenerate witness: S = 0, odd j exists, A(N) > 0
        if a6_witness is None and ratio is not None and S == 0 and A[N] > 0:
            a6_witness = (m, N)
    # A5 harvest
    for j in range(L):
        if word[j] == 1:
            Sj = SRG(word, A, j)[0]
            Sj1 = SRG(word, A, j + 1)[0]
            if not (Sj1 >= Fraction(3, 2) * Sj + Fraction(1, 2)):
                ok_a5 = False
    # A7 crossing + MC1, W in {0, 1}
    for W in (0, 1):
        lo, hi = Fraction(2**W), Fraction(2 ** (W + 1))
        for N1 in range(L + 1):
            if A[N1] <= hi:
                continue
            for N2 in range(N1 + 1, L + 1):
                if A[N2] <= lo:
                    if not any(lo < A[t] <= hi for t in range(N1 + 1, N2 + 1)):
                        ok_a7 = False
                    break
        # MC1 narrow band (2^W, 1.4*2^W]
        nhi = lo * Fraction(7, 5)
        if mc1_violation is None:
            for N1 in range(L + 1):
                if A[N1] <= nhi:
                    continue
                for N2 in range(N1 + 1, L + 1):
                    if A[N2] <= lo:
                        if not any(lo < A[t] <= nhi for t in range(N1 + 1, N2 + 1)):
                            mc1_violation = (m, W, N1, N2)
                        break
                if mc1_violation:
                    break
    # A8 even-run, W = 0
    for N in range(L + 1):
        if A[N] <= 1:
            for j in range(N, L):
                if word[j] == 1:
                    if not A[j] <= A[N]:
                        ok_a8 = False
                    break

check('A1 S+R=Gamma exact', ok_a1, f'{n_words} words x {L} endpoints')
check('A2 supercritical term in (1/3, ratio/3]', ok_a2, f'{n_sc_terms} terms')
check('A3 nu/3 <= S <= nu*ratio/3; S >= ratio/3 if ratio>1', ok_a3)
check('A5 harvest S(j+1) >= (3/2)S(j) + 1/2 at odd j', ok_a5)
check(
    'A6 ratio-bracket degenerate witness FOUND',
    a6_witness is not None,
    f'word {a6_witness}',
)
check('A7 crossing lemma (factor-2 band), W in {0,1}', ok_a7)
check(
    'MC1 narrow-band (x1.4) crossing FAILS somewhere (control fires)',
    mc1_violation is not None,
    f'witness {mc1_violation}',
)
check('A8 even-run lemma (next odd time still tame)', ok_a8)
check('A9 odd step multiplies A by 3/2 exactly', ok_a9)
check('A10 L325(c) factorization A(dt_p)=R_p at odd points', ok_a10)

# ---- PART B: mechanical schedule ----
NMAX = 4096
# e(n) = max{j : 3^j <= 2^n}; w_n = e(n+1) - e(n); start at first '11'
pow3 = [1]
while len(pow3) < NMAX + 64:
    pow3.append(pow3[-1] * 3)


def e_of(n: Any) -> Any:
    """Compute e of."""
    # largest j with 3^j <= 2^n (integer seed corrected by exact power bounds)
    j = (n * 630929753) // 10**9
    while pow3[j + 1] <= (1 << n):
        j += 1
    while pow3[j] > (1 << n):
        j -= 1
    return j


w_full = [e_of(n + 1) - e_of(n) for n in range(NMAX + 40)]
start = next(i for i in range(len(w_full) - 1) if w_full[i] == 1 and w_full[i + 1] == 1)
word_b = w_full[start : start + NMAX]
A = A_seq(word_b)
third, three = Fraction(1, 3), Fraction(3)
ok_b1 = all(third < A[N] < three for N in range(NMAX + 1))
check(
    f"B1 schedule multipliers in (1/3,3), N<=4096 (start at first '11', shift {start})",
    ok_b1,
)

odd_times = [j for j in range(NMAX) if word_b[j] == 1]
mu_run = None
ok_b2 = True
records = []
best = Fraction(0)
for N in range(1, NMAX + 1):
    if word_b[N - 1] == 1:
        mu_run = A[N - 1] if mu_run is None or A[N - 1] < mu_run else mu_run
    if mu_run is not None and A[N] / mu_run >= 9:
        ok_b2 = False
    if A[N] > best:
        best = A[N]
        records.append(N)
check('B2 schedule ratio < 9 everywhere', ok_b2)

# B3: at record times every earlier odd is supercritical; S grows
ok_b3 = True
S_at_records = []
for N in records:
    S, R, nu, ratio = SRG(word_b, A, N)
    if nu != sum(1 for j in odd_times if j < N):
        ok_b3 = False
    S_at_records.append((N, S))  # exact Fraction; floats only for display
growth = (
    len(records) >= 10
    and S_at_records[-1][1] > 10 * S_at_records[4][1]
    and S_at_records[-1][1] > 30
)
s5, slast = float(S_at_records[4][1]), float(S_at_records[-1][1])
check(
    'B3 record highs: all earlier odds supercritical; S grows along the '
    'finite schedule (exact: 10x from 5th record, > 30 at last)',
    ok_b3 and growth,
    f'{len(records)} records; S at 5th/last: {s5:.1f} / {slast:.1f}',
)
print(
    '    S along record highs (N, S):',
    [(n, round(float(s), 1)) for n, s in S_at_records[:: max(1, len(records) // 8)]],
)

# MB1: some non-record N has nu < #odd
mb1 = None
for N in range(1, NMAX + 1):
    if N in records:
        continue
    S, R, nu, ratio = SRG(word_b, A, N)
    if nu < sum(1 for j in odd_times if j < N):
        mb1 = N
        break
check(
    'MB1 non-record N with nu < #odd exists (control fires)',
    mb1 is not None,
    f'N={mb1}',
)

print()
if FAIL:
    print('OVERALL FAIL:', FAIL)
    sys.exit(1)
print('OVERALL PASS')
