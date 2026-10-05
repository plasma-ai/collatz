#!/usr/bin/env python3
"""Evidence for L263 (OLA-3 termwise identification + certified
bracket).

What this checks
----------------
1. Menu closed forms as exact truncated polynomial identities over
   Z, degree < 195: (1 - z^6) f_ks = z^4 + z^6,
   (1 - z^6) f_k4 = z^2 + z^6, (1 - z^6) f_k6 = z^2 + z^4 (menus
   from the 2-of-3-filtered even alphabet, letters <= 200).
2. Kill-smallest = termwise minimum: the n-th smallest surviving
   letter under kill-smallest dominates both alternatives at every
   n <= 66, and the per-triple survivor table (6t+4, 6t+6) vs
   (6t+2, 6t+6) vs (6t+2, 6t+4) holds on every triple in range.
3. Channel closed forms: the append recursion
   R -> 2^e R + 3^(i-1) equals the suffix-placement form and the
   reversed-word prefix-placement form on every formal word of
   depth <= 4 over letters {2, ..., 12} (1554 words; --quick
   depth <= 3, 258 words).
4. Menu <-> placement-gap bijection: depth-r kill-smallest word
   counts by total E equal increasing-placement-sequence counts
   with gaps in the menu, counted by independent methods (word DP
   vs placement DFS), depth <= 4, E <= 40, exhaustive.
5. Certified bracket comparisons at precision 2^-160
   (integer-interval brackets via exact integer q-th roots, no
   floats; a verdict is issued only when intervals separate):
   M_ks(407/1024) > 1, M_ks(51/128) < 1 (so theta* in
   (407/1024, 408/1024), one step wide), and both alternatives
   supercritical at the bracket top and at 27/64
   (M_k4, M_k6 > 1 at 51/128 and at 27/64).

Caps: --quick reduces the word exhibit to depth <= 3; everything
else is identical in both modes. Runtimes: ~0.9 s in both modes
(the bracket certificates dominate). Exact integer/rational
arithmetic throughout; exit 0 = green.
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

DEG = 200
PREC = 160
LETTERS = [2, 4, 6, 8, 10, 12]


def menu(kill, top):
    """Surviving letters <= top under the 2-of-3 rule: from each
    triple {6t + 2, 6t + 4, 6t + 6} remove member `kill` (0 =
    smallest, 1 = middle, 2 = largest)."""
    out = []
    t = 0
    while 6 * t + 6 <= top:
        triple = [6 * t + 2, 6 * t + 4, 6 * t + 6]
        del triple[kill]
        out += triple
        t += 1
    return out


def series_times_1_minus_z6(m):
    """Coefficients of (1 - z^6) * sum_{e in m} z^e, degree <= DEG."""
    coef = [0] * (DEG + 1)
    for e in m:
        coef[e] += 1
    out = list(coef)
    for i in range(DEG, 5, -1):
        out[i] -= coef[i - 6]
    return out


def rho_recursion(w):
    R = 0
    for i, e in enumerate(w):
        R = (1 << e) * R + 3 ** i
    return R


def rho_suffix_form(w):
    r = len(w)
    return sum(3 ** i * (1 << sum(w[i + 1:])) for i in range(r))


def rho_prefix_form_reversed(w):
    r = len(w)
    rev = w[::-1]
    return sum(3 ** (r - 1 - j) * (1 << sum(rev[:j])) for j in range(r))


def words(depth):
    if depth == 0:
        yield ()
        return
    for w in words(depth - 1):
        for e in LETTERS:
            yield w + (e,)


def count_words_dp(m, depth, budget):
    """Words of given depth, letters in m, letter-sum <= budget:
    {total: count} by dynamic programming."""
    tot = {0: 1}
    for _ in range(depth):
        new = {}
        for s, k in tot.items():
            for e in m:
                if s + e <= budget:
                    new[s + e] = new.get(s + e, 0) + k
        tot = new
    return tot


def count_placements_dfs(m, depth, budget):
    """Increasing placement sequences 0 = S_0 < ... < S_depth with
    gaps in m and S_depth <= budget: {S_depth: count} by DFS."""
    out = {}

    def rec(pos, d):
        if d == depth:
            out[pos] = out.get(pos, 0) + 1
            return
        for e in m:
            if pos + e <= budget:
                rec(pos + e, d + 1)

    rec(0, 0)
    return out


def root_bracket(base, p, q):
    """Certified Fraction bracket (lo, hi) for base^(p/q) with
    hi - lo = 2^-PREC: exact integer q-th root of
    base^p * 2^(q * PREC)."""
    x = base ** p << (q * PREC)
    n = 1 << ((x.bit_length() + q - 1) // q)  # seed >= x^(1/q)
    while True:
        nn = ((q - 1) * n + x // n ** (q - 1)) // q
        if nn >= n:
            break
        n = nn
    while (n + 1) ** q <= x:
        n += 1
    while n ** q > x:
        n -= 1
    return (Fraction(n, 1 << PREC), Fraction(n + 1, 1 << PREC))


def m_gt_1(menu_name, p, q):
    """Certified verdict on M_menu(p/q) > 1: True / False /
    None (undecided). With A = 3^theta, W = 2^theta:
    ks: A (W^2 + 1) vs W^6 - 1; k4: A (W^4 + 1) vs W^6 - 1;
    k6: A (W^2 + 1) vs W^4 - W^-2."""
    A = root_bracket(3, p, q)
    W = root_bracket(2, p, q)
    if menu_name == 'ks':
        lo, hi = A[0] * (W[0] ** 2 + 1), A[1] * (W[1] ** 2 + 1)
        r_lo, r_hi = W[0] ** 6 - 1, W[1] ** 6 - 1
    elif menu_name == 'k4':
        lo, hi = A[0] * (W[0] ** 4 + 1), A[1] * (W[1] ** 4 + 1)
        r_lo, r_hi = W[0] ** 6 - 1, W[1] ** 6 - 1
    else:  # k6
        lo, hi = A[0] * (W[0] ** 2 + 1), A[1] * (W[1] ** 2 + 1)
        r_lo, r_hi = W[0] ** 4 - 1 / W[0] ** 2, W[1] ** 4 - 1 / W[1] ** 2
    if lo > r_hi:
        return True
    if hi < r_lo:
        return False
    return None


def main():
    arguments = evidence_parser(
        'Verify L263: the OLA-3 termwise identification (closed '
        'forms, termwise minimum, channel formula, bijection) and '
        'the certified critical bracket.').parse_args()
    checker = Checker()
    depth_max = 3 if arguments.quick else 4

    ks, k4, k6 = menu(0, DEG), menu(1, DEG), menu(2, DEG)

    # 1. Closed forms of the three placement series.
    ok = True
    for m, a, b in ((ks, 4, 6), (k4, 2, 6), (k6, 2, 4)):
        prod = series_times_1_minus_z6(m)
        want = [0] * (DEG + 1)
        want[a], want[b] = 1, 1
        ok = ok and prod[:DEG - 5] == want[:DEG - 5]
    checker.check(
        'closed forms exact to degree < 195: (1 - z^6) f_ks = '
        'z^4 + z^6, (1 - z^6) f_k4 = z^2 + z^6, (1 - z^6) f_k6 = '
        'z^2 + z^4', ok)

    # 2. Termwise minimum.
    n_cap = min(len(ks), len(k4), len(k6))
    triple_table = all(
        (6 * t + 4, 6 * t + 6) == (ks[2 * t], ks[2 * t + 1])
        and (6 * t + 2, 6 * t + 6) == (k4[2 * t], k4[2 * t + 1])
        and (6 * t + 2, 6 * t + 4) == (k6[2 * t], k6[2 * t + 1])
        for t in range(len(ks) // 2))
    checker.check(
        'kill-smallest = termwise minimum: n-th smallest surviving '
        'letter ks >= k4 and ks >= k6 at every n <= %d (menus to '
        'letter 200); per-triple survivor table exact' % n_cap,
        all(ks[i] >= k4[i] and ks[i] >= k6[i] for i in range(n_cap))
        and triple_table and n_cap == 66)

    # 3. Channel closed forms on the word exhibit.
    ok = True
    cnt = 0
    for r in range(1, depth_max + 1):
        for w in words(r):
            cnt += 1
            R = rho_recursion(w)
            ok = ok and R == rho_suffix_form(w) \
                and R == rho_prefix_form_reversed(w)
    expected = 258 if arguments.quick else 1554
    checker.check(
        'append recursion == suffix-placement form == reversed '
        'prefix-placement form on all %d formal words (depth <= %d, '
        'letters {2, ..., 12})' % (cnt, depth_max),
        ok and cnt == expected)

    # 4. Menu <-> placement-gap bijection.
    m40 = [e for e in ks if e <= 40]
    ok = all(
        count_words_dp(m40, depth, 40)
        == count_placements_dfs(m40, depth, 40)
        for depth in (1, 2, 3, 4))
    checker.check(
        'menu words <-> placement-gap tuples: counts agree '
        'exhaustively (depth <= 4, E <= 40, independent DP vs DFS)',
        ok)

    # 5. Certified bracket comparisons.
    checker.check(
        'bracket certified at 2^-160: M_ks(407/1024) > 1 and '
        'M_ks(51/128) < 1 -- theta* in (407/1024, 408/1024), one '
        'step wide',
        m_gt_1('ks', 407, 1024) is True
        and m_gt_1('ks', 51, 128) is False)
    checker.check(
        'both alternatives supercritical at the bracket top and at '
        '27/64: M_k4, M_k6 > 1 certified at 51/128 and at 27/64',
        m_gt_1('k4', 51, 128) is True
        and m_gt_1('k6', 51, 128) is True
        and m_gt_1('k4', 27, 64) is True
        and m_gt_1('k6', 27, 64) is True)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
