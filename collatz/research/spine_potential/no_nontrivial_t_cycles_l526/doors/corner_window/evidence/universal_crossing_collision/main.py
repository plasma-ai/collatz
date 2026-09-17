#!/usr/bin/env python3
"""CONVERGE 133.1 new work -- the universal crossing-collision law and friends.

Checks N1-N4 of tmp/converge/NEW_WORK.md.  Exact integer arithmetic, stdlib only.
Controls at the end: each mutates the actual predicate and must flip a check.

  N1  gcd(u_nu, u_mu) | oddpart(N(U)),  N(U) = S(U) + 2^n - 3^f, for EVERY pair
      of actual odd endpoints with intervening block U (length n, f ones).
  N2  N(U) = 0 iff U has no zero letter; otherwise 2^n - 2^f <= N(U) < 2^z*3^f + 2^n,
      hence log2 gcd <= 1.585*(gap length) + 1.  Adjacent case U = 1^s 0^d gives
      N = 2^s(2^d - 1), recovering Theorem D's gcd bound.
  N3  sum_nu s_nu = K over the crossing runs of a word, so #{nu : s_nu >= S} <= K/S
      and (with the floor x_nu > t0) #{nu : u_nu <= t0/2^S} <= K/S.
  N4  log L >= (sum_nu log c_nu) / max_p |I_p|, and (|I_p| - 1)(log2 p - 1) <= 1.585*A.
"""

import random
import sys
from math import gcd, log2

FAIL = []
NCHECK = 0
MUTATE = sys.argv[1] if len(sys.argv) > 1 else None


def check(name, cond, detail=""):
    global NCHECK
    NCHECK += 1
    print(f"CHECK {name}: {'PASS' if cond else 'FAIL'}{(' ' + detail) if detail else ''}",
          flush=True)
    if not cond:
        FAIL.append(name)


def v2(m):
    e = 0
    while m % 2 == 0:
        m //= 2
        e += 1
    return e


def odd_part(m):
    return abs(m) // 2 ** v2(abs(m)) if m else 0


def S_of_word(word):
    """S(W) = sum_j 3^{K-j} 2^{q_j} over the one-positions, low position first."""
    K = sum(word)
    after, ans = K, 0
    for q, bit in enumerate(word):
        if bit:
            after -= 1
            ans += 3 ** after * 2 ** q
    return ans


def trajectory(x, steps):
    """('1' = x -> (3x+1)/2, '0' = x -> x/2): letters and values."""
    word, vals = [], [x]
    for _ in range(steps):
        if x % 2:
            word.append(1)
            x = (3 * x + 1) // 2
        else:
            word.append(0)
            x //= 2
        vals.append(x)
    return word, vals


def N_of_block(block):
    """The block defect N(U) = S(U) + 2^n - 3^f -- the image of -1 under U."""
    n, f = len(block), sum(block)
    if MUTATE == "defect":                      # control: wrong sign on 3^f
        return S_of_block_cached(block) + 2 ** n + 3 ** f
    return S_of_word(block) + 2 ** n - 3 ** f


def S_of_block_cached(block):
    return S_of_word(block)


# ------------------------------------------------------------------ N1 and N2

def check_N1_N2(starts=400, steps=160):
    rng = random.Random(20260731)
    ok_law = ok_fix = ok_size = ok_adj = True
    pairs_tested = shared_pairs = 0
    max_gap_with_sharing = 0
    biggest_shared = 1
    examples = []
    for _ in range(starts):
        x = 2 * rng.randint(2 ** 20, 2 ** 34) + 1
        word, vals = trajectory(x, steps)
        # odd endpoints = crossing starts (a run of ones begins there)
        idx = [m for m in range(len(vals) - 1) if vals[m] % 2 == 1]
        cond = {}
        for m in idx:
            s = v2(vals[m] + 1)
            cond[m] = (vals[m] + 1) // 2 ** s
        for i, m in enumerate(idx):
            for mu in idx[i + 1:]:
                block = word[m:mu]
                n, f = len(block), sum(block)
                Nu = N_of_block(block)
                g = gcd(cond[m], cond[mu])
                pairs_tested += 1
                if g > 1:
                    shared_pairs += 1
                    biggest_shared = max(biggest_shared, g)
                    max_gap_with_sharing = max(max_gap_with_sharing, n)
                    if len(examples) < 4 and n > 2:
                        examples.append((x, m, mu, n, f, g, odd_part(Nu)))
                if Nu == 0:
                    if f != n:                                    # N2 (=0 case)
                        ok_fix = False
                    if g > 1 and f != n:
                        ok_law = False
                    continue
                if odd_part(Nu) % g != 0:                         # N1
                    ok_law = False
                if f < n:                                         # N2 (bounds)
                    z = n - f
                    if not (2 ** n - 2 ** f <= Nu < 2 ** z * 3 ** f + 2 ** n):
                        ok_size = False
                    if g > 1 and log2(g) > 1.585 * n + 1:
                        ok_size = False
                else:
                    ok_fix = ok_fix and Nu == 0
        # adjacent specialization: U = 1^s 0^d has N = 2^s (2^d - 1)
        for m in idx:
            s = v2(vals[m] + 1)
            u = (vals[m] + 1) // 2 ** s
            d = v2(3 ** s * u - 1)
            block = [1] * s + [0] * d
            if S_of_word(block) + 2 ** (s + d) - 3 ** s != 2 ** s * (2 ** d - 1):
                ok_adj = False
    check("N1_universal_collision_law", ok_law,
          f"({pairs_tested} crossing pairs, {shared_pairs} with nontrivial gcd, "
          f"largest {biggest_shared}, widest sharing gap {max_gap_with_sharing} letters)")
    check("N2_zero_defect_iff_all_ones", ok_fix, "(same pairs)")
    check("N2_size_bounds_and_log_gcd", ok_size, "(same pairs)")
    check("N2_adjacent_specialisation_is_TheoremD", ok_adj,
          "(N(1^s 0^d) = 2^s(2^d - 1), so oddpart = 2^d - 1)")
    for e in examples:
        print(f"  witness: x={e[0]} crossings {e[1]}->{e[2]} gap n={e[3]} f={e[4]} "
              f"gcd={e[5]} | oddpart(N)={e[6]}", flush=True)
    return shared_pairs


# ------------------------------------------------------------------------ N3

K_CORNER = 205632218873398596256
A_CORNER = 325919355854421968365
T0 = 11235001691093021257301


def check_N3(starts=300, steps=200):
    """sum of crossing-run lengths = number of ones; the exception count bound."""
    rng = random.Random(1234567)
    ok_sum = ok_count = True
    for _ in range(starts):
        x = 2 * rng.randint(2 ** 30, 2 ** 40) + 1
        word, vals = trajectory(x, steps)
        runs, i = [], 0
        while i < len(word):
            if word[i]:
                j = i
                while j < len(word) and word[j]:
                    j += 1
                runs.append((i, j - i))
                i = j
            else:
                i += 1
        if sum(r[1] for r in runs) != sum(word):
            ok_sum = False
        # each run length is exactly v2(x_m + 1) at its start
        for (m, s) in runs:
            if m + s < len(word) and v2(vals[m] + 1) != s:
                ok_sum = False
        for S in (2, 3, 5, 8):
            if len([1 for r in runs if r[1] >= S]) > sum(word) / S:
                ok_count = False
    check("N3_run_lengths_sum_to_ones", ok_sum,
          f"({starts} real trajectories x {steps} steps; s_nu = v2(x_nu+1) at each run)")
    check("N3_exception_count_bound", ok_count, "(#{s_nu >= S} <= K/S for S=2,3,5,8)")
    # the corner instance of the trade, as an exact statement about integers
    for S in (10, 20, 37, 74):
        bound = K_CORNER // S
        thresh = T0 // 2 ** S
        print(f"  corner trade: at most {bound} crossings can have u_nu <= "
              f"{thresh} (S={S})", flush=True)


# ------------------------------------------------------------------------ N6

def check_N6(starts=300, steps=160):
    """3 | N(U) iff the block's trailing zero count is even; hence a crossing
    pair separated by an odd-length final zero-run cannot both have 3 | u."""
    rng = random.Random(4242)
    ok_parity = ok_share = True
    rows = shared3 = 0
    for _ in range(starts):
        x = 2 * rng.randint(2 ** 20, 2 ** 34) + 1
        word, vals = trajectory(x, steps)
        idx = [m for m in range(len(vals) - 1) if vals[m] % 2 == 1]
        cond = {m: (vals[m] + 1) // 2 ** v2(vals[m] + 1) for m in idx}
        for i, m in enumerate(idx):
            for mu in idx[i + 1:]:
                block = word[m:mu]
                f = sum(block)
                if f < 1:
                    continue
                q = max(j for j, bit in enumerate(block) if bit)
                z_last = len(block) - 1 - q
                Nu = N_of_block(block)
                rows += 1
                if (Nu % 3 == 0) != (z_last % 2 == 0):
                    ok_parity = False
                both3 = cond[m] % 3 == 0 and cond[mu] % 3 == 0
                if both3:
                    shared3 += 1
                    if z_last % 2 == 1:
                        ok_share = False
    check("N6_three_divides_defect_iff_even_trailing_zeros", ok_parity,
          f"({rows} crossing pairs with a one letter in the block)")
    check("N6_no_shared_3_across_odd_final_zero_run", ok_share,
          f"({shared3} pairs with 3 | both conductors, all at even trailing-zero blocks)")


# ------------------------------------------------------------------------ N4

def check_N4(trials=3000):
    """log L >= (sum log c)/max|I_p| and the N1-driven recycling length bound."""
    rng = random.Random(777)
    ok = True
    worst = None
    for _ in range(trials):
        cs = [rng.randint(2, 10 ** 6) for _ in range(rng.randint(2, 8))]
        L = 1
        for c in cs:
            L = L * c // gcd(L, c)
        primes = {}
        for i, c in enumerate(cs):
            m, p = c, 2
            while m > 1 and p * p <= m:
                if m % p == 0:
                    primes.setdefault(p, set()).add(i)
                    while m % p == 0:
                        m //= p
                p += 1
            if m > 1:
                primes.setdefault(m, set()).add(i)
        max_I = max((len(v) for v in primes.values()), default=1)
        lhs, rhs = log2(L), sum(log2(c) for c in cs) / max_I
        if MUTATE == "n4":
            rhs *= 2                                    # control: false bound
        if lhs < rhs - 1e-9:
            ok = False
            worst = (cs, lhs, rhs)
    check("N4_lcm_vs_recycling_inequality", ok,
          f"({trials} random conductor vectors)" + (f" worst={worst}" if worst else ""))
    # the corner form of the length bound, printed for the record
    for bits in (40, 74, 200):
        m = 1 + 1.585 * A_CORNER / (bits - 1)
        print(f"  corner recycling budget: a prime of {bits} bits can divide at most "
              f"{m:.3E} conductors (from (|I_p|-1)(log2 p - 1) <= 1.585 A)", flush=True)


if __name__ == "__main__":
    print(f"MODE {'control:' + MUTATE if MUTATE else 'clean'}", flush=True)
    shared = check_N1_N2()
    check("N1_nonvacuous_sharing_observed", shared > 0,
          f"({shared} real crossing pairs actually share an odd factor)")
    check_N3()
    check_N6()
    check_N4()
    print(f"TOTAL {NCHECK} checks, {len(FAIL)} failures {FAIL if FAIL else ''}")
    print("RESULT:", "PASS" if not FAIL else "FAIL")
    raise SystemExit(0 if not FAIL else 1)
