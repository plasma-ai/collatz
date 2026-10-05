#!/usr/bin/env python3
"""Evidence for L338 (two-sided cylinder calculus at critical scale).

What this checks
----------------
1. M-recurrence vs the repaired closed form M s = (8^{s+1}-5^{s+1})/3
   for s = 0..40, exact integers; M 1 = 13, M 2 = 129; integrality.
2. The kernel constant 3^5 < 2^8.
3. All-odd pinning (Lemma F1): for n <= 10 and all x < 2^12, the
   first n Terras points are all odd iff 2^n | x+1.
4. Theorem F + threshold corollary, exhaustively: all x <= 800
   (--quick) / 3000 (full), n <= 20 (25 full), s <= 2 (3 full):
   whenever n <= oddCount + s, both 2^{5^s oddCount} <= (x+1)^{M s}
   and 2^{5^s (n-s)} <= (x+1)^{M s} hold (exact big-int compare,
   with a bit-length short-circuit for speed).
5. L** table j = 2..64 (exact 3-power vs 2-power comparisons):
   L**(j) = min{L : 3^{L-1} >= 2^{j+1}} <= L*(j) always, gap
   L* - L** nondecreasing-ish with exact spot values (j = 16 -> 1,
   j = 64 -> 2 with L* = 45, L** = 43).
6. E_dyn strictness set, L = 2..400: E_dyn(L) > E_min(L) iff
   L in {8, 10} or L >= 12 (floor((L-1) log2 3) computed exactly).
7. Exhaustive block sweeps j = 2..10 (--quick) / 2..12 (full):
   every in-block run's letters are in {1,2} with the pin
   2^{E+1} > 3^{L-1} and E >= E_dyn(L); same-exact-word entries
   congruent mod 2^E and unique once 3^{L-1} >= 2^{j+1}; the
   sharpened law N_j(L) <= 2^{j-E_dyn(L)} + L at every L; and the
   geometric envelope 2^{j-E_dyn(L)} < 2^{j+1} 3^{-(L-1)}
   (cross-multiplied, exact).
8. Lemma R forcing on the same blocks: with m_R(j) = max{m :
   8(m+1)3^m <= 2^j}, the census max dwell M_j >= m_R(j) + 1.
9. Corrected census distribution (recorded constants of the source
   estate, quoted not re-run): internal arithmetic -- total 1027,
   reach-or-pass 2+6+30+60 = 98, margins within [-5, +3].

Exact integer arithmetic in every verdict path; no floats.
Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.4 s (--quick), ~3 s (full; the cost is check 4's
exhaustive x-range and the j = 12 block sweep).
"""

import sys

from tools import Checker, evidence_parser, syr_step

QUICK = evidence_parser("L338 evidence").parse_args().quick

checker = Checker()


# ---------------------------------------------------------------- helpers
def terras_step(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def M(s):
    return (8 ** (s + 1) - 5 ** (s + 1)) // 3


def e_min(L):
    return (L - 1) + (L - 1) // 2


def floor_log2_pow3(g):
    """floor(g log2 3) = bit_length(3^g) - 1, exactly."""
    return (3**g).bit_length() - 1


def e_dyn(L):
    return max(e_min(L), floor_log2_pow3(L - 1))


def block_runs(j):
    """Exhaustive dwell/word census of B_j.

    Returns dict odd x -> (dwell, word tuple) where word is the
    letter sequence of x's in-block run started at x.
    """
    lo, hi = 1 << j, 1 << (j + 1)
    out = {}
    for x in range(lo + 1, hi, 2):
        word = []
        p = x
        dwell = 1
        while True:
            q, v = syr_step(p)
            if lo <= q < hi:
                word.append(v)
                p = q
                dwell += 1
            else:
                break
        out[x] = (dwell, tuple(word))
    return out


# ------------------------------------------------- 1. M closed form
rec = [1]
for s in range(40):
    rec.append(8 * rec[-1] + 5 ** (s + 1))
checker.check(
    "M-recurrence equals repaired closed form, s = 0..40; M1 = 13, M2 = 129",
    all(rec[s] == M(s) for s in range(41))
    and all((8 ** (s + 1) - 5 ** (s + 1)) % 3 == 0 for s in range(41))
    and M(1) == 13
    and M(2) == 129,
)

# ------------------------------------------------- 2. kernel constant
checker.check("3^5 < 2^8", 3**5 < 2**8)

# ------------------------------------------------- 3. all-odd pinning
pin_ok = True
for x in range(1, 1 << 12):
    p, all_odd = x, True
    for n in range(1, 11):
        all_odd &= p % 2 == 1
        p = terras_step(p)
        pin_ok &= all_odd == ((x + 1) % (1 << n) == 0)
checker.check("Lemma F1: first n points all odd iff 2^n | x+1", pin_ok)

# ------------------------------------------------- 4. Theorem F sweep
X_MAX, N_MAX, S_MAX = (800, 20, 2) if QUICK else (3000, 25, 3)
f_ok = True
f_hits = 0
for x in range(1, X_MAX + 1):
    odd_count = [0]
    p = x
    for _ in range(N_MAX):
        odd_count.append(odd_count[-1] + (p % 2))
        p = terras_step(p)
    for n in range(N_MAX + 1):
        k = odd_count[n]
        for s in range(S_MAX + 1):
            if n > k + s:
                continue
            f_hits += 1
            lhs_exp, m_s = 5**s * k, M(s)
            # bit-length short-circuit: (x+1)^{M s} >= 2^{M s (bl-1)}
            if lhs_exp > m_s * ((x + 1).bit_length() - 1):
                f_ok &= 2**lhs_exp <= (x + 1) ** m_s
            f_ok &= 5**s * (n - s) <= lhs_exp  # corollary reduction
checker.check(
    f"Theorem F + corollary on x <= {X_MAX}, n <= {N_MAX}, s <= {S_MAX} "
    f"({f_hits} triggered instances)",
    f_ok and f_hits > 0,
)

# ------------------------------------------------- 5. L** table
def l_star(j):
    L = 2
    while e_min(L) < j + 1:
        L += 1
    return L


def l_star_star(j):
    L = 2
    while 3 ** (L - 1) < 2 ** (j + 1):
        L += 1
    return L


table_ok = all(l_star_star(j) <= l_star(j) for j in range(2, 65))
checker.check(
    "L** <= L* for j = 2..64; spot gaps (j=16 -> 1, j=64 -> 2, L*=45, L**=43)",
    table_ok
    and l_star(16) - l_star_star(16) == 1
    and l_star(64) == 45
    and l_star_star(64) == 43,
)

# ------------------------------------------------- 6. E_dyn strictness
strict_ok = all(
    (e_dyn(L) > e_min(L)) == (L in (8, 10) or L >= 12) for L in range(2, 401)
)
checker.check("E_dyn strict iff L in {8,10} or L >= 12 (L = 2..400)", strict_ok)

# ------------------------------------------------- 7. block sweeps
J_MAX = 10 if QUICK else 12
pin_run_ok = uniq_ok = law_ok = env_ok = True
for j in range(2, J_MAX + 1):
    census = block_runs(j)
    words = {}
    max_dwell = 0
    for x, (dwell, word) in census.items():
        max_dwell = max(max_dwell, dwell)
        E = sum(word)
        L = dwell
        pin_run_ok &= all(v in (1, 2) for v in word)
        pin_run_ok &= 2 ** (E + 1) > 3 ** (L - 1) and E >= e_dyn(L)
        words.setdefault(word, []).append(x)
    for word, xs in words.items():
        E, L = sum(word), len(word) + 1
        uniq_ok &= all((a - b) % 2**E == 0 for a in xs for b in xs)
        if 3 ** (L - 1) >= 2 ** (j + 1):
            uniq_ok &= len(xs) == 1
    for L in range(2, max_dwell + 1):
        n_jl = sum(1 for d, _ in census.values() if d >= L)
        law_ok &= n_jl * 2 ** e_dyn(L) <= 2**j + L * 2 ** e_dyn(L)
        env_ok &= 3 ** (L - 1) * 2**j < 2 ** (j + 1) * 2 ** e_dyn(L)
    # ------------------------------------------- 8. Lemma R forcing
    m_r = 0
    while 8 * (m_r + 2) * 3 ** (m_r + 1) <= 2**j:
        m_r += 1
    if 8 * 1 * 3**0 <= 2**j:  # m = 0 admissible
        checker.check(
            f"Lemma R at j = {j}: max dwell {max_dwell} >= m_R + 1 = {m_r + 1}",
            max_dwell >= m_r + 1,
        )
checker.check("in-run pin 2^{E+1} > 3^{L-1} and E >= E_dyn on all runs", pin_run_ok)
checker.check("same-word congruence mod 2^E; uniqueness past L**", uniq_ok)
checker.check("sharpened law N_j(L) <= 2^{j-E_dyn(L)} + L, exhaustive", law_ok)
checker.check("geometric envelope 2^{j-E_dyn} < 2^{j+1} 3^{-(L-1)}", env_ok)

# ------------------------------------------------- 9. census constants
dist = {3: 2, 2: 6, 1: 30, 0: 60, -1: 164, -2: 350, -3: 332, -4: 82, -5: 1}
checker.check(
    "corrected census distribution: total 1027, reach-or-pass 98, margins in [-5,3]",
    sum(dist.values()) == 1027
    and sum(v for k, v in dist.items() if k >= 0) == 98
    and min(dist) == -5
    and max(dist) == 3,
)

sys.exit(checker.finish())
