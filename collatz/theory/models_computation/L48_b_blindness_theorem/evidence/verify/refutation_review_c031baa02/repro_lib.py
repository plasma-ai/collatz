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


