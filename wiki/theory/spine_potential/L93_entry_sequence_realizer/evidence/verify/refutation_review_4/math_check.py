#!/usr/bin/env python3
"""Grader's independent mathematical checks for claim L93 (stage-1 realizer).

What this checks
----------------
Written by the grader without importing the author's or the reviewer's code.
The exact-word class is built by a third route: composing the inverse
branches y -> (2^v y - b)/a from the last letter back to the first, mod
2^{e+1} (the author lifts by brute force; the reviewer solves one forward
congruence). Depths are v2(n den - num) on the exact rational x_W = num/den.

1. (V1) on 120 maps (odd a in -9..13 with a = +-1, odd b in -9..9, including
   maps with a | b): the inverse-branch class equals, by set equality, the
   brute-force set of exact realizers among all odd n in [-2^{e+3}, 2^{e+3}),
   for every word with e <= 5.
2. (V2)/(V3) exhaustively on every pair of distinct odd x, y in [-255, 255]
   on seven maps, three with a | b, so that one orbit can hit a x + b = 0
   (an infinite valuation). (V4) and its sharpness exhaustively on odd x in
   [-255, 255] for j <= 4.
3. The realizer theorem on 24 maps, all but two outside the reviewer's
   realizer battery (a in {-7, -1, 1, 3, 9, 11}, b in {-5, -1, 1, 7}), on
   expanding AND non-expanding periodic words,
   with schedules including d_1 = 0, sigma-divisible depths and repeated
   m_i: class membership, ENTRY bound, exact interior entries, exact exits,
   the block-index formula, the landing clause, and positivity for a > 0,
   a + b > 0. The non-expanding cases test the report's Finding F10 (the
   proof never uses the expanding hypothesis).
4. The report's witnesses, recomputed: the Finding F1 integral limits
   (Syr_{3,-1}, V = (1) with gap (1), and V = (1, 2) with gap V), plus a
   family of 16 distinct generalized schedules sharing the limit 1, which
   bears on the report's countability argument for "generically is not" (an
   integral limit can be shared by uncountably many generalized schedules,
   so the argument holds when counting limits, not schedules); the d_1 = 0
   witness of Finding F2; the infinite-boundary paragraph's example (entry 8,
   exit 2); the Finding F6 orbit that reaches -b/a; and the Finding F8 exit
   depth 2 of the author's mutation (b).
5. The Conventions side clause "for |a| >= 3, expanding words exist inside
   every residue class" (Finding F4), read two ways for a modulus with an odd
   part. Read as "x_W lies in the class", it fails for the class 0 mod p when
   a prime p divides a but not b: x_W = b 2^{-v_P} (mod p) is never 0.
   Read as "the class holds integers that follow W for m periods", it holds
   for every class mod 3 * 2^k by the Chinese remainder theorem.

Exact integer arithmetic only; no randomness. Exit 0 iff every check passes.
Standard library only. Runtime: about one second.

Rerun:
  python3 math_check.py
"""

import sys
from itertools import product

FAILURES = []


def check(name, ok, detail=''):
    """Record and print one named check."""
    print(f"  [{'ok' if ok else 'FAIL'}] {name}"
          + (f' -- {detail}' if detail and not ok else ''))
    if not ok:
        FAILURES.append(name)
    return ok


# ------------------------------------------------------------- primitives


def v2(n):
    """2-adic valuation of a nonzero integer."""
    assert n != 0
    k = 0
    while not n & 1:
        n >>= 1
        k += 1
    return k


def walk(n, a, b, blocks):
    """Orbit values and letters for up to `blocks` blocks; stops early when
    a n + b = 0 and then appends None as the (infinite) letter."""
    vals, word = [n], []
    for _ in range(blocks):
        t = a * n + b
        if t == 0:
            word.append(None)
            break
        v = v2(t)
        n = t >> v
        vals.append(n)
        word.append(v)
    return vals, word


def realizes(n, u, a, b):
    _, w = walk(n, a, b, len(u))
    return w == list(u)


def word_class(u, a, b):
    """Residue mod 2^{e+1} of the exact-u class, by inverse branches."""
    e = sum(u)
    mod = 1 << (e + 1)
    ainv = pow(a, -1, mod)
    y = 1  # any odd end point
    for v in reversed(u):
        y = ((y << v) - b) * ainv % mod
    return y, mod


def compositions(total):
    if total == 0:
        yield ()
        return
    for first in range(1, total + 1):
        for rest in compositions(total - first):
            yield (first,) + rest


def periodic_point(V, a, b):
    """x_W = num/den, den > 0, as integers (rho over 2^sigma - a^P)."""
    num, e = 0, 0
    for j, v in enumerate(V):
        num += b * a ** (len(V) - 1 - j) * 2 ** e
        e += v
    den = 2 ** e - a ** len(V)
    if den < 0:
        num, den = -num, -den
    return num, den


def depth(n, xw):
    """v2(n - x_W); None when n = x_W."""
    num, den = xw
    d = n * den - num
    return None if d == 0 else v2(d)


def expanding(V, a):
    return a ** len(V) > 2 ** sum(V)


# ------------------------------------------------------------------- legs


def leg_v1():
    maps = [(a, b) for a in (-9, -7, -5, -3, -1, 1, 3, 5, 7, 9, 11, 13)
            for b in (-9, -7, -5, -3, -1, 1, 3, 5, 7, 9)]
    words = [w for s in range(6) for w in compositions(s)]
    bad, cases = [], 0
    for a, b in maps:
        for u in words:
            r, mod = word_class(u, a, b)
            half = 1 << (sum(u) + 3)
            hits = {n for n in range(1 - half, half, 2) if realizes(n, u, a, b)}
            want = {n for n in range(1 - half, half, 2) if (n - r) % mod == 0}
            cases += 1
            if not hits or hits != want:
                bad.append((a, b, u))
    check(f'(V1) inverse-branch class equals the brute-force realizer set, '
          f'{cases} (map, word) cases on {len(maps)} maps', not bad,
          f'{bad[:3]}')


def claimed_v3(e, A, B):
    """(V3)'s exact depth e + min(A, B); None is an infinite valuation."""
    if A is None:
        return e + B
    if B is None:
        return e + A
    return e + min(A, B)


def leg_v2_v3_v4():
    maps =[(3, 1), (3, -1), (-3, 1), (1, 1), (3, 3), (3, -9), (5, 5)]
    odds = range(-255, 256, 2)
    v2_bad = v3_bad = pairs = inf_pairs = 0
    for a, b in maps:
        orbits = {x: walk(x, a, b, 12) for x in odds}
        for x in odds:
            xv, xw = orbits[x]
            for y in odds:
                if y <= x:
                    continue
                yv, yw = orbits[y]
                j = 0
                while j < min(len(xw), len(yw)) and xw[j] == yw[j]:
                    j += 1
                if j == min(len(xw), len(yw)):
                    continue  # no difference within 12 blocks: not tested
                e = sum(yw[:j])
                A, B = yw[j], xw[j]
                pairs += 1
                # (V2) at the shared length j
                v2_bad += (yv[j] - xv[j]) * 2 ** e != a ** j * (y - x)
                # (V3) exact divergence; None is an infinite valuation
                inf_pairs += A is None or B is None
                v3_bad += v2(y - x) != claimed_v3(e, A, B)
    check(f'(V2) at the first difference, every pair of distinct odd x, y in '
          f'[-255, 255], {pairs} pairs on {len(maps)} maps', v2_bad == 0)
    check(f'(V3) v2(y - x) = e + min(A, B) on the same pairs, {inf_pairs} of '
          f'them with an infinite valuation (a x + b = 0)',
          v3_bad == 0 and inf_pairs > 0)
    v4_bad = sharp_bad = cases = 0
    for a, b in maps:
        for x in odds:
            _, xw = walk(x, a, b, 4)
            for j in range(1, 5):
                if None in xw[:j]:
                    break
                e = sum(xw[:j])
                for t in (1, -1, 3, 2 ** 20 + 1):
                    cases += 1
                    v4_bad += walk(x + t * 2 ** (e + 1), a, b, j)[1] != xw[:j]
                    sharp_bad += walk(x + t * 2 ** e, a, b, j)[1] == xw[:j]
    check(f'(V4) v2(y - x) >= e + 1 forces the j-block word, and v2(y - x) = '
          f'e breaks it, {cases} cases', v4_bad == 0 and sharp_bad == 0)


def schedule_word(V, ds, gaps=None):
    sigma = sum(V)
    ms = [-(-d // sigma) for d in ds]
    if gaps is None:
        gaps = [(V[0] + 1,)] * (len(ds) - 1)
    U, ps, qs = [], [], []
    for i, m in enumerate(ms):
        if i:
            U.extend(gaps[i - 1])
        ps.append(len(U))
        U.extend(list(V) * m)
        qs.append(len(U))
    return U, ms, ps, qs


def leg_realizer():
    maps = [(a, b) for a in (-7, -1, 1, 3, 9, 11) for b in (-5, -1, 1, 7)]
    words = [w for P in (1, 2, 3) for w in product((1, 2, 3), repeat=P)]
    flags = dict(member=True, entry=True, interior=True, exits=True,
                 index=True, landing=True, positive=True, xw_word=True)
    runs = {True: 0, False: 0}
    for a, b in maps:
        for V in words:
            P, sigma, v1 = len(V), sum(V), V[0]
            xw = periodic_point(V, a, b)
            num, den = xw
            # x_W's own word is V repeated (exact rational orbit, 2 periods)
            x, ok = (num, den), True
            for k in range(2 * P):
                top = a * x[0] + b * x[1]
                ok &= top != 0 and v2(top) == V[k % P]
                if not ok:
                    break
                x = (top >> v2(top), x[1])
            flags['xw_word'] &= ok
            for ds in [(0, 4, 9), (sigma, 2 * sigma, 3 * sigma), (2, 3),
                       (1, 7, 8, 20), (0,), (13,)]:
                U, ms, ps, qs = schedule_word(V, ds)
                r, mod = word_class(U, a, b)
                runs[expanding(V, a)] += 1
                N = len(ds)
                flags['index'] &= all(ps[i] == sum(ms[:i]) * P + i
                                      for i in range(N))
                for n0 in (r, r + mod, r + 7 * mod, r - mod):
                    vals, w = walk(n0, a, b, len(U))
                    flags['member'] &= w == U
                    if w != U:
                        continue
                    for i in range(N):
                        ent = depth(vals[ps[i]], xw)
                        flags['entry'] &= (ent is None
                                           or ent >= ms[i] * sigma + 1 > ds[i])
                        if i < N - 1:
                            flags['interior'] &= ent == ms[i] * sigma + v1
                            flags['exits'] &= depth(vals[qs[i]], xw) == v1
                    if depth(vals[ps[-1]], xw) is None:
                        # landed on x_W: the orbit follows V from there
                        tail = walk(vals[ps[-1]], a, b, 3 * P)[1]
                        flags['landing'] &= tail == list(V) * 3
                    if a > 0 and a + b > 0 and n0 > 0:
                        flags['positive'] &= all(x > 0 for x in vals)
    tag = (f'{runs[True]} expanding and {runs[False]} non-expanding '
           f'(word, schedule) runs on {len(maps)} maps')
    check("realizer: x_W's exact rational orbit has word V repeated, every "
          "word (expanding or not)", flags['xw_word'])
    for key, text in (('member', 'members realize U exactly'),
                      ('index', 'p_i = (m_1 + ... + m_{i-1}) P + (i - 1)'),
                      ('entry', 'ENTRY v2(x_(p_i) - x_W) >= m_i sigma + 1 > d_i'),
                      ('interior', 'interior entries exactly m_i sigma + v_1'),
                      ('exits', 'exits exactly v_1'),
                      ('landing', 'last entry infinite only on landing, and '
                                  'then the orbit follows W'),
                      ('positive', 'a > 0, a + b > 0: orbit of n_0 > 0 '
                                   'positive')):
        check(f'realizer: {text}, {tag}', flags[key])


def leg_witnesses():
    # F1: integral, bounded 2-adic limits of generalized schedules
    ok = True
    for a, b, V, gap in ((3, -1, (1,), (1,)), (3, -1, (1, 2), (1, 2))):
        num, den = periodic_point(V, a, b)
        ok &= den == 1 and num > 0 and expanding(V, a)
        prev = 0
        for N in range(1, 31):
            ds = list(range(1, N + 1))
            U, _, _, _ = schedule_word(V, ds, [gap] * (N - 1))
            r, mod = word_class(U, a, b)
            ok &= (num - r) % mod == 0 and mod > prev
            prev = mod
        ok &= walk(num, a, b, len(V))[0][-1] == num  # a cycle through x_W
    check('F1 witnesses: x_W = 1 and x_W = 5 on Syr_(3,-1) lie in all 30 '
          'nested generalized-schedule classes and are periodic, so the limit '
          'is a positive integer with a bounded orbit', ok)
    # one integral limit, many schedules: on Syr_(3,-1), V = (1), choose each
    # gap length 1 or 2 by the bits of a pattern (depths d_i = 2i); binary
    # choices at every gap give uncountably many schedules with limit 1
    fiber_ok = True
    for pattern in range(16):
        for N in range(1, 21):
            ds = [2 * i for i in range(1, N + 1)]
            gaps = [(1,) * (1 + ((pattern >> (i % 4)) & 1))
                    for i in range(N - 1)]
            U, _, _, _ = schedule_word((1,), ds, gaps)
            r, mod = word_class(U, 3, -1)
            fiber_ok &= (1 - r) % mod == 0
    check('F1 fiber: 16 distinct generalized schedules on Syr_(3,-1), V = (1), '
          'with gap lengths 1 or 2 set by a bit pattern, all keep 1 in every '
          'nested class (20 levels): counted by schedules, integral limits are '
          'not exceptional', fiber_ok)
    # F2: d_1 = 0 on Syr_(3,1), V = (1, 2), d = (0, 5)
    V, a, b = (1, 2), 3, 1
    xw = periodic_point(V, a, b)
    U, ms, ps, qs = schedule_word(V, (0, 5))
    r, mod = word_class(U, a, b)
    vals, _ = walk(r, a, b, len(U))
    check('F2 witness: U = (2, 1, 2, 1, 2), class 505 mod 512, p_1 = q_1 = 0, '
          'entries (1, 7), exit 1',
          U == [2, 1, 2, 1, 2] and (r, mod) == (505, 512)
          and ps[0] == qs[0] == 0 and ps[1] == 1
          and [depth(vals[p], xw) for p in ps] == [1, 7]
          and depth(vals[qs[0]], xw) == 1)
    # infinite-boundary example: gap (1, 1) after V^2, then V^3
    U, ms, ps, qs = schedule_word(V, (6, 9), [(1, 1)])
    r, mod = word_class(U, a, b)
    got = set()
    for n0 in (r, r + mod, r + 5 * mod):
        vals, _ = walk(n0, a, b, len(U))
        got.add((depth(vals[ps[0]], xw), depth(vals[qs[0]], xw)))
    check('infinite-boundary example: Syr_(3,1), V = (1, 2), m = (2, 3), gap '
          '(1, 1): first entry 8, exit 2', ms == [2, 3] and got == {(8, 2)})
    # F6: Syr_(3,-9), V = (1), d = (1): n_0 = 5 reaches -b/a = 3 after U
    V, a, b = (1,), 3, -9
    xw = periodic_point(V, a, b)
    U, ms, ps, qs = schedule_word(V, (1,))
    r, mod = word_class(U, a, b)
    vals, w = walk(5, a, b, 2)
    check('F6 example: Syr_(3,-9), V = (1): x_W = 9, class 1 mod 4, n_0 = 5 '
          'enters at depth 2 and its orbit reaches 3 = -b/a, where a x + b = 0',
          xw == (9, 1) and (r, mod) == (1, 4) and depth(5, xw) == 2
          and vals == [5, 3] and w == [1, None])
    # F8: the author's mutation (b): connector c = v_1 on V = (1, 2), d 10/20
    V, a, b = (1, 2), 3, 1
    xw = periodic_point(V, a, b)
    U, ms, ps, qs = schedule_word(V, (10, 20), [(1,)])
    r, mod = word_class(U, a, b)
    vals, _ = walk(r, a, b, len(U))
    check('F8: with connector c = v_1 the exit depth is 2 (< d_1 = 10), entry '
          '1 is 14', depth(vals[qs[0]], xw) == 2
          and depth(vals[ps[0]], xw) == 14)


def leg_side_clause():
    words = [w for P in range(1, 6) for w in product((1, 2, 3, 4), repeat=P)]
    never_zero, cases = True, 0
    for a, b, p in ((3, 1, 3), (3, -1, 3), (-3, 1, 3), (5, 1, 5), (9, 1, 3),
                    (-5, 3, 5), (7, -1, 7)):
        for V in words:
            if not expanding(V, a):
                continue
            num, den = periodic_point(V, a, b)
            cases += 1
            # x_W mod p is num * den^{-1}; den = 2^sigma - a^P is a unit mod p
            never_zero &= num % p != 0
            # num/den = b 2^{-v_P} (mod p), that is, num 2^{v_P} = b den
            never_zero &= (num * 2 ** V[-1] - b * den) % p == 0
    check(f'side clause, periodic-point reading: x_W = b 2^(-v_P) (mod p) is '
          f'never 0 mod p for a prime p | a, p not | b, {cases} expanding '
          f'(word, map) cases on 7 maps', never_zero and cases > 0)
    hosted, cases = True, 0
    for a, b in ((3, 1), (3, -1), (-3, 1)):
        for k in range(1, 6):
            for r in range(1, 2 ** k, 2):
                # expanding W with x_W = r (mod 2^k): prefix of r's word with
                # at least k - 1 evens, then letters 1 until expanding
                _, w = walk(r, a, b, k)
                u, e = [], 0
                for v in w:
                    if e >= k - 1:
                        break
                    u.append(v)
                    e += v
                V = list(u)
                while not expanding(V, a):
                    V.append(1)
                num, den = periodic_point(V, a, b)
                m = 3
                c, cmod = word_class(V * m, a, b)
                for s in range(3):
                    # Chinese remainder: n = c (mod cmod), n = s (mod 3)
                    n = c + cmod * ((s - c) * pow(cmod, -1, 3) % 3)
                    cases += 1
                    hosted &= (n % 3 == s and (n - r) % 2 ** k == 0
                               and realizes(n, V * m, a, b)
                               and (num - r * den) % 2 ** k == 0)
    check(f'side clause, hosting reading: every class mod 3 * 2^k (k <= 5) '
          f'holds integers that follow an expanding W for 3 periods, '
          f'{cases} (map, class) cases', hosted)


def main():
    leg_v1()
    leg_v2_v3_v4()
    leg_realizer()
    leg_witnesses()
    leg_side_clause()
    if FAILURES:
        print(f'FAILURES ({len(FAILURES)}): ' + '; '.join(FAILURES))
        return 1
    print('ALL CHECKS PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())
