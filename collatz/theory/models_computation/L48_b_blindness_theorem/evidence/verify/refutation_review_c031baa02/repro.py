#!/usr/bin/env python3
"""Independent reproduction leg for the L48 review (fresh-context reviewer).

Route differs structurally from the author's evidence/main.py:

  * the author enumerates CLASSES s in [0, 2^k), takes the positive
    representative s + 2^k, walks the map forward and tests m^{a_j} > 2^j
    at each step.  Here the survivor set is built WORD-FIRST: enumerate
    all 2^k parity words, test survival against the nu_m thresholds
    (computed once, exactly), then map each surviving word to its class
    by the INVERSE of the class -> word bijection (solve s backwards
    step by step, using the inverse of m mod 2^k).  The two constructions
    share no loop, no representative choice and no comparison direction.
  * a second, forward construction uses NEGATIVE representatives
    (s - 2^k) to exercise the Z-scope of the class-function property.
  * the never-dip of the T_{3,-1} cycle is checked from the closed form
    a_j = j - floor(j/3) and the inequality 9^t > 8^t, not by walking
    the orbit to a cap.
  * the |b| > 1 involution is checked on a grid the author does not
    cover (m in {3,5,7,9,11}, b in {1,3,5,7}).
  * the prefix identity T^j(n) = (m^{a_j} n + rho_j) / 2^j and
    "dip => descent for b = -1" are checked on a two-sided sweep.

All arithmetic is exact integer arithmetic.  Exit 0 = all legs green.
"""

import sys

FAILS = []


def check(name, ok, detail=''):
    tag = 'ok' if ok else 'FAIL'
    print(f'  [{tag}] {name}' + (f' -- {detail}' if detail and not ok else ''))
    if not ok:
        FAILS.append(name)
    return ok


# ---------------------------------------------------------------- maps
def T(n, m, b):
    """Shortcut step on Z; division exact on both branches."""
    if n % 2 == 0:
        q, r = divmod(n, 2)
        assert r == 0
        return q
    q, r = divmod(m * n + b, 2)
    assert r == 0, (n, m, b)
    return q


def nu_table(m, k):
    """nu_m(j) for j = 0..k: least a >= 0 with m^a > 2^j (exact)."""
    nu = [0] * (k + 1)
    a, mp = 0, 1
    for j in range(k + 1):
        while mp <= (1 << j):
            mp *= m
            a += 1
        nu[j] = a
    return nu


def survives(word, nu):
    """Word (0-indexed tuple) survives iff a_j >= nu(j) for all j >= 1."""
    a = 0
    for j, v in enumerate(word, start=1):
        a += v
        if a < nu[j]:
            return False
    return True


def class_of_word(word, m, b):
    """Inverse bijection: the unique class s mod 2^k with this word.

    Recursive on the tail: t = class of word[1:] mod 2^{k-1}; then
    s = 2t if v_0 = 0, s = (2t - b) * m^{-1} mod 2^k if v_0 = 1.
    """
    k = len(word)
    s = 0  # class mod 2^0
    for i in range(k - 1, -1, -1):
        mod = 1 << (k - i)
        v = word[i]
        if v == 0:
            s = (2 * s) % mod
        else:
            minv = pow(m, -1, mod)
            s = ((2 * s - b) * minv) % mod
    return s


def survivors_wordfirst(m, b, k):
    nu = nu_table(m, k)
    out = set()
    for bits in range(1 << k):
        word = tuple((bits >> i) & 1 for i in range(k))
        if survives(word, nu):
            out.add(class_of_word(word, m, b))
    return out


def word_forward(n, m, b, k):
    w = []
    for _ in range(k):
        w.append(n % 2)
        n = T(n, m, b)
    return tuple(w)


def survivors_forward_negative(m, b, k):
    """Forward route on NEGATIVE representatives s - 2^k."""
    nu = nu_table(m, k)
    out = set()
    for s in range(1 << k):
        if survives(word_forward(s - (1 << k), m, b, k), nu):
            out.add(s)
    return out


def neg_set(S, k):
    return {(-s) % (1 << k) for s in S}


# ---------------------------------------------------------------- leg 1
print('leg 1: class -> word is a class function and a bijection (Z-scope)')
for m in (3, 5, 7, 9, 11):
    for b in (1, -1, 3, -3, 5, -5, 7, -7):
        ok = True
        for k in range(1, 9):
            words_pos = {}
            for s in range(1 << k):
                wp = word_forward(s + (1 << k), m, b, k)
                wn = word_forward(s - 3 * (1 << k), m, b, k)
                w0 = word_forward(s, m, b, k)
                if not (wp == wn == w0):
                    ok = False
                words_pos[s] = wp
                if class_of_word(wp, m, b) != s:
                    ok = False
            if len(set(words_pos.values())) != (1 << k):
                ok = False
        check(f'1: m={m} b={b:+d}: word is a class function over Z, '
              f'class->word bijective, inverse solver exact, k<=8', ok)

# ---------------------------------------------------------------- leg 2
print('leg 2: conjugation identity T_{m,-b}(-n) = -T_{m,b}(n), grid, sweep')
for m in (3, 5, 7, 9, 11):
    for b in (1, 3, 5, 7):
        ok = all(T(-n, m, -b) == -T(n, m, b) for n in range(-5000, 5001))
        check(f'2: m={m} b={b}: conjugation on |n| <= 5000', ok)

# ---------------------------------------------------------------- leg 3
print('leg 3: survivor sets, four rigs, k <= 13, word-first vs forward, '
      'negation identity')
KMAX = 13
S = {}
for m in (3, 5):
    for b in (1, -1):
        for k in range(1, KMAX + 1):
            A = survivors_wordfirst(m, b, k)
            B = survivors_forward_negative(m, b, k)
            S[(m, b, k)] = A
            check(f'3: ({m},{b:+d}) k={k}: word-first set == forward '
                  f'(negative reps) set, |S|={len(A)}', A == B)
for m in (3, 5):
    for k in range(1, KMAX + 1):
        P, Q = S[(m, 1, k)], S[(m, -1, k)]
        check(f'3: m={m} k={k}: S(m,-1) == negation of S(m,+1), '
              f'counts {len(P)}={len(Q)}',
              Q == neg_set(P, k) and P == neg_set(Q, k) and len(P) == len(Q))

# nesting: reduction mod 2^j of S(k) lies in S(j)
ok = True
for m in (3, 5):
    for b in (1, -1):
        for k in range(2, KMAX + 1):
            for j in range(1, k):
                red = {s % (1 << j) for s in S[(m, b, k)]}
                if not red <= S[(m, b, j)]:
                    ok = False
check('3: nesting: S(k) mod 2^j subset of S(j) for all j < k <= 13, '
      'four rigs (so an intersection at 16 implies one at every k <= 16)',
      ok)

# ---------------------------------------------------------------- leg 4
print('leg 4: |b| > 1 involution on grid m in {3,5,7,9,11}, b in {1,3,5,7}')
KG = 11
for m in (3, 5, 7, 9, 11):
    for b in (1, 3, 5, 7):
        ok = True
        for k in range(1, KG + 1):
            P = survivors_wordfirst(m, b, k)
            Q = survivors_wordfirst(m, -b, k)
            if Q != neg_set(P, k) or len(P) != len(Q):
                ok = False
            # count is b-blind: compare with b = 1 for the same m
            if len(P) != len(survivors_wordfirst(m, 1, k)):
                ok = False
        check(f'4: m={m} b={b}: S(m,-b)(k) == negation of S(m,b)(k) and '
              f'|S| independent of b, k <= {KG}', ok)

# ---------------------------------------------------------------- leg 5
print('leg 5: m = 3 disjointness for every k = 2..13 via mod 4; k = 1 both {1}')
for k in range(2, KMAX + 1):
    P, Q = S[(3, 1, k)], S[(3, -1, k)]
    check(f'5: k={k}: (3,+1) survivors all == 3 mod 4, (3,-1) all == 1 mod 4, '
          f'disjoint',
          all(s % 4 == 3 for s in P) and all(s % 4 == 1 for s in Q)
          and not (P & Q) and len(P) > 0)
check('5: k = 1: S(3,+1)(1) == S(3,-1)(1) == {1}',
      S[(3, 1, 1)] == {1} == S[(3, -1, 1)])
check('5: k = 1: S(5,+1)(1) == S(5,-1)(1) == {1}',
      S[(5, 1, 1)] == {1} == S[(5, -1, 1)])
# general odd b: m = 3, k >= 2 disjointness for every odd b (mod-4 argument)
ok = True
for b in (1, 3, 5, 7, 9, 11):
    for k in range(2, 9):
        P = survivors_wordfirst(3, b, k)
        Q = survivors_wordfirst(3, -b, k)
        want = 3 if (b % 4 == 1) else 1
        if not (all(s % 4 == want for s in P)
                and all(s % 4 == (4 - want) for s in Q) and not (P & Q)):
            ok = False
check('5: m = 3, every odd b in 1..11, k in 2..8: 3s + b == 2 mod 4 forces a '
      'single class mod 4 and S(3,b), S(3,-b) are disjoint', ok)

# ---------------------------------------------------------------- leg 6
print('leg 6: m = 5 intersection at EVERY level k = 2..13, one witness each')
for k in range(2, KMAX + 1):
    I = S[(5, 1, k)] & S[(5, -1, k)]
    eq = S[(5, 1, k)] == S[(5, -1, k)]
    w = min(I) if I else None
    check(f'6: k={k}: |S(5,+1) & S(5,-1)| = {len(I)} > 0 (witness class '
          f'{w}); sets equal? {eq}', len(I) > 0)

# ---------------------------------------------------------------- leg 7
print('leg 7: the T_{3,-1} cycle 5 -> 7 -> 10 -> 5 and its never-dip word')
orb = [5]
for _ in range(3):
    orb.append(T(orb[-1], 3, -1))
check('7: orbit of 5 under T_{3,-1} is 5, 7, 10, 5', orb == [5, 7, 10, 5])
# closed form: word (1,1,0)^infty, a_j = j - floor(j/3)
ok = True
n = 5
a = 0
for j in range(1, 3001):
    v = n % 2
    a += v
    n = T(n, 3, -1)
    if a != j - j // 3:
        ok = False
    if not (3 ** a > 2 ** j):
        ok = False
check('7: a_j = j - floor(j/3) and 3^{a_j} > 2^j for j <= 3000 (exact)', ok)
# algebraic never-dip: 3^{2t} = 9^t > 8^t = 2^{3t}; j = 3t+1: 3*9^t > 2*8^t;
# j = 3t+2: 9^{t+1} > 4*8^t. Checked exactly for t <= 2000.
ok = all(3 * 9 ** t > 2 * 8 ** t and 9 ** (t + 1) > 4 * 8 ** t
         for t in range(0, 2001)) and all(9 ** t > 8 ** t for t in range(1, 2001))
check('7: the three residue-class inequalities behind the closed form '
      '(j = 3t, t >= 1; j = 3t+1, 3t+2, t >= 0), t <= 2000', ok)
# class of 5 mod 2^k is in S(3,-1)(k) at every k <= 13
check('7: class 5 mod 2^k lies in S(3,-1)(k) for every k <= 13',
      all((5 % (1 << k)) in S[(3, -1, k)] for k in range(1, KMAX + 1)))
# and 5's class under (3,+1): the negation -5 mod 2^k survives for (3,+1)
check('7: class -5 mod 2^k lies in S(3,+1)(k) for every k <= 13 '
      '(the negative-start cycle of 3n+1)',
      all(((-5) % (1 << k)) in S[(3, 1, k)] for k in range(1, KMAX + 1)))


# ---------------------------------------------------------------- leg 8
print('leg 8: prefix identity, rho <= 0 for b < 0, dip => descent for b = -1')


def prefix(n, m, b, j):
    """(a_j, rho_j) by the 0-indexed recursion rho_{i+1} = m^{v_i} rho_i + v_i b 2^i."""
    a, rho = 0, 0
    for i in range(j):
        v = n % 2
        rho = (m ** v) * rho + v * b * (1 << i)
        a += v
        n = T(n, m, b)
    return a, rho, n


ok = True
for m in (3, 5, 7):
    for b in (1, -1, 3, -3):
        for n in range(-300, 301):
            for j in range(0, 13):
                a, rho, tj = prefix(n, m, b, j)
                num = (m ** a) * n + rho
                if num % (1 << j) != 0 or num // (1 << j) != tj:
                    ok = False
check('8: T^j(n) = (m^{a_j} n + rho_j) / 2^j exactly, |n| <= 300, j <= 12, '
      'm in {3,5,7}, b in {+-1,+-3}', ok)

# rho <= 0 for b = -1 on all words to length 16 (m = 3, 5, 7); the words
# are enumerated directly (no orbit), so any word is covered.
ok = True
for m in (3, 5, 7):
    for L in range(1, 17):
        for bits in range(1 << L):
            rho = 0
            for i in range(L):
                v = (bits >> i) & 1
                rho = (m ** v) * rho - v * (1 << i)
            if rho > 0:
                ok = False
check('8: rho_L <= 0 for b = -1 on ALL words of length <= 16, m in {3,5,7}', ok)

# dip => descent for b = -1 on positive starts: at the FIRST level j with
# 2^j > 3^{a_j}, T^j(n) < n.  Also record that this fails for b = +1.
ok_minus, fail_plus_seen = True, False
for n in range(1, 20001):
    for b in (-1, 1):
        a, rho, cur = 0, 0, n
        for j in range(1, 60):
            v = cur % 2
            rho = (3 ** v) * rho + v * b * (1 << (j - 1))
            a += v
            cur = T(cur, 3, b)
            if (1 << j) > 3 ** a:
                if b == -1 and not (cur < n):
                    ok_minus = False
                if b == 1 and not (cur < n):
                    fail_plus_seen = True
                break
check('8: b = -1: the first coefficient dip forces T^j(n) < n for every '
      'n <= 20000 (m = 3)', ok_minus)
check('8: b = +1 control: some n <= 20000 dips in coefficient without '
      'descending (threshold not vacuous)', fail_plus_seen)

# ---------------------------------------------------------------- leg 9
print('leg 9: attack the involution with the WRONG maps: identity and shift')
for k in (8, 11, 13):
    P, Q = S[(3, 1, k)], S[(3, -1, k)]
    check(f'9: k={k}: identity map does NOT carry S(3,+1) to S(3,-1)', P != Q)
    check(f'9: k={k}: shifted map s -> 2^k - s + 2 does NOT carry S(3,+1) '
          f'to S(3,-1)', Q != {(-s + 2) % (1 << k) for s in P})
    P5, Q5 = S[(5, 1, k)], S[(5, -1, k)]
    check(f'9: k={k}: m=5: identity map does NOT carry S(5,+1) to S(5,-1) '
          f'(sets differ)', P5 != Q5)

# ---------------------------------------------------------------- summary
n_fail = len(FAILS)
print('FAILURES:' if n_fail else 'ALL LEGS PASS')
for f in FAILS:
    print('  ', f)
sys.exit(1 if n_fail else 0)
