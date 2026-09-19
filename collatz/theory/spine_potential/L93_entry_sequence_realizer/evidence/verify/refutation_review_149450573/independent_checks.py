#!/usr/bin/env python3
"""Independent checks for the L93 review (fresh-context reviewer).

Route: the exact-word class is computed in CLOSED FORM by solving the
congruence chain of the affine window form (no brute-force lifting),
periodic points and depths use exact Fractions, and every clause of the
statement is tested over many maps (a < 0, a + b <= 0, undefined points),
words with v_1 > 1, several class members (including negative ones),
non-integer depths, gap words, (V4), infinite-B (V3), nested classes,
the landing case x_{p_N} = x_W, and the sign sentence.
Exit 0 iff every check passes; every failure prints FAIL and the witness.
"""

import random
import sys
from fractions import Fraction
from itertools import product

FAILS = []


def fail(msg):
    FAILS.append(msg)
    print("FAIL:", msg)


def v2(x):
    """2-adic valuation of a nonzero integer or Fraction (None for 0)."""
    if isinstance(x, Fraction):
        if x == 0:
            return None
        return v2(x.numerator) - v2(x.denominator)
    if x == 0:
        return None
    v = 0
    while x % 2 == 0:
        x //= 2
        v += 1
    return v


def undefined_point(a, b):
    """The odd n with a n + b = 0, if it is an integer; else None."""
    if b % a == 0 and (-b // a) % 2 == 1:
        return -b // a
    return None


def syr_step(x, a, b):
    """One Syracuse step on an odd integer or odd Fraction; None if undefined."""
    t = a * x + b
    if t == 0:
        return None, None
    v = v2(t)
    return t / (2 ** v) if isinstance(t, Fraction) else t // 2 ** v, v


def vword(x, length, a, b):
    """First `length` valuations along the orbit; None entries after an
    undefined point."""
    out = []
    for _ in range(length):
        if x is None:
            out.append(None)
            continue
        x, v = syr_step(x, a, b)
        out.append(v)
    return out


def orbit(x, length, a, b):
    """x_0, ..., x_length (None after an undefined point)."""
    out = [x]
    for _ in range(length):
        if x is None:
            out.append(None)
            continue
        x, _ = syr_step(x, a, b)
        out.append(x)
    return out


# ---------------------------------------------------------------------------
# Closed-form exact class: solve the congruence chain of the affine form.
# n_k = (a^k n + rho_k) / 2^{e_k}; letter u_{k+1} means
# a n_k + b = 2^{u} (mod 2^{u+1}), i.e. n_k = t_u (mod 2^{u+1}) with
# t_u = a^{-1} (2^u - b); hence a^k n + rho_k = 2^{e_k} t_u (mod 2^{e_k+u+1}).
# ---------------------------------------------------------------------------


def exact_class_closed_form(u, a, b):
    """(residue, modulus) of the exact-u class, computed by congruence
    solving, and the affine data (rho_k, e_k) along the way."""
    r, mod = 1, 2  # base: the odd class
    rho, e = 0, 0
    for k, letter in enumerate(u):
        newmod = 2 ** (e + letter + 1)
        ainv = pow(a, -1, newmod)
        t = (ainv * (2 ** letter - b)) % 2 ** (letter + 1)
        akinv = pow(a, -k, newmod) if k else 1
        r_new = (akinv * (2 ** e * t - rho)) % newmod
        # consistency: the refinement must sit inside the previous class
        if r_new % mod != r:
            fail(f"closed-form class inconsistent at letter {k} of {u} on {(a, b)}")
        r, mod = r_new, newmod
        rho = a * rho + b * 2 ** e
        e += letter
    return r, mod


def exact_class_bruteforce(u, a, b):
    """All odd n in [1, 2*2^{e+1}) realizing u exactly (for small words)."""
    e = sum(u)
    mod = 2 ** (e + 1)
    hits = [n for n in range(1, 2 * mod, 2) if vword(n, len(u), a, b) == list(u)]
    return hits, mod


def periodic_point(V, a, b):
    """x_W as a Fraction, solving x = Syr^P(x) along V symbolically:
    the affine image of x after the word is (A x + B)/2^sigma."""
    A, B, e = 1, 0, 0
    for v in V:
        A, B = a * A, a * B + b * 2 ** e
        e += v
    sigma = e
    # x = (A x + B) / 2^sigma  ->  x (2^sigma - A) = B
    xw = Fraction(B, 2 ** sigma - A)
    # compare with the card's formula rho/(2^sigma - a^P)
    P = len(V)
    rho = sum(b * a ** (P - 1 - j) * 2 ** sum(V[:j]) for j in range(P))
    if xw != Fraction(rho, 2 ** sigma - a ** P):
        fail(f"periodic point formula mismatch for {V} on {(a, b)}")
    return xw


def depth(n, xw):
    """v2(n - x_W) for an odd integer n and odd unit x_W (None if equal)."""
    return v2(Fraction(n) - xw)


def build_U(V, ms, gap):
    U = []
    for i, m in enumerate(ms):
        if i:
            U.extend(gap)
        U.extend(list(V) * m)
    return U


def ceil_div(d, s):
    """ceil(d / s) for a rational or integer d and positive integer s."""
    return -((-Fraction(d)) // s)


# ---------------------------------------------------------------------------
# Attack 1/2: (V1) closed form vs brute force over many maps, including maps
# with an undefined odd point (a + b = 0, a | b) and |a| = 1.
# ---------------------------------------------------------------------------


def attack_v1():
    maps = [(3, 1), (3, -1), (5, 1), (5, -3), (-3, 1), (-3, -1), (-5, 3),
            (3, -3), (3, 3), (1, 1), (1, -1), (-1, 1), (-1, -1), (7, -7),
            (3, 5), (5, -7), (-7, 5), (9, -3)]
    words = [list(w) for L in (0, 1, 2, 3) for w in product((1, 2, 3), repeat=L)]
    words += [[5, 1, 1], [1, 7], [4, 4], [2, 3, 1, 2], [1, 1, 1, 1, 1]]
    count = 0
    for a, b in maps:
        for u in words:
            r, mod = exact_class_closed_form(u, a, b)
            hits, mod2 = exact_class_bruteforce(u, a, b)
            if mod != mod2 or sorted(hits) != [r, r + mod]:
                fail(f"(V1) fails on {(a, b)} word {u}: closed {r} mod {mod}, hits {hits}")
            count += 1
            # the undefined point, when it exists, is never in a nonempty-word class
            up = undefined_point(a, b)
            if up is not None and u and up % mod == r:
                fail(f"(V1) class contains the undefined point on {(a, b)} word {u}")
    print(f"(V1) closed-form vs brute-force: {count} (map, word) pairs OK")


# ---------------------------------------------------------------------------
# Attack 3: (V2), (V3), including infinite B (orbit reaching the undefined point).
# ---------------------------------------------------------------------------


def attack_v2_v3():
    rng = random.Random(93)
    maps = [(3, 1), (3, -1), (5, 1), (-3, 1), (-3, -1), (3, -3), (5, -5), (7, 3)]
    n_pairs = 0
    for a, b in maps:
        for _ in range(60):
            j = rng.randint(0, 4)
            prefix = [rng.randint(1, 4) for _ in range(j)]
            A, B = rng.sample(range(1, 6), 2)
            e = sum(prefix)
            rx, modx = exact_class_closed_form(prefix + [A], a, b)
            ry, mody = exact_class_closed_form(prefix + [B], a, b)
            # arbitrary members, including negative ones
            x = rx + rng.randint(-3, 3) * modx
            y = ry + rng.randint(-3, 3) * mody
            ox = orbit(x, j, a, b)
            oy = orbit(y, j, a, b)
            if v2(y - x) != e + min(A, B):
                fail(f"(V3) fails: {(a, b)} prefix {prefix} A {A} B {B} x {x} y {y}")
            if Fraction(oy[j] - ox[j]) != Fraction(a ** j * (y - x), 2 ** e):
                fail(f"(V2) fails: {(a, b)} prefix {prefix} x {x} y {y}")
            n_pairs += 1
    # (V3) with B infinite: x's orbit hits the undefined point at block j+1
    for a, b in [(3, -3), (5, -5), (1, -1), (3, 3), (7, -7)]:
        up = undefined_point(a, b)
        for prefix in ([], [1], [2, 1], [1, 1, 2], [3]):
            # x: the odd integer whose j-th iterate is the undefined point:
            # solve backwards is hard in general; instead search small x
            j = len(prefix)
            e = sum(prefix)
            found = None
            for x in range(-4000, 4000, 2):
                x += 1
                if vword(x, j, a, b) == prefix:
                    ox = orbit(x, j, a, b)
                    if ox[j] == up:
                        found = x
                        break
            if found is None:
                continue
            for A in (1, 2, 3, 4):
                ry, mody = exact_class_closed_form(prefix + [A], a, b)
                y = ry
                if v2(y - found) != e + A:
                    fail(f"(V3) infinite-B fails on {(a, b)} prefix {prefix} A {A}")
                n_pairs += 1
    print(f"(V2)/(V3) random pairs incl. infinite B: {n_pairs} OK")


# ---------------------------------------------------------------------------
# Attack 4: (V4) forcing, integer x and x = x_W.
# ---------------------------------------------------------------------------


def attack_v4():
    rng = random.Random(4)
    maps = [(3, 1), (3, -1), (5, 1), (-3, 1), (3, -3)]
    n = 0
    for a, b in maps:
        for _ in range(100):
            j = rng.randint(1, 6)
            x = rng.randrange(-10 ** 6, 10 ** 6) | 1
            w = vword(x, j, a, b)
            if None in w:
                continue
            e = sum(w)
            y = x + rng.randrange(-50, 50) * 2 ** (e + 1)
            if vword(y, j, a, b) != w:
                fail(f"(V4) fails: {(a, b)} x {x} y {y} j {j}")
            n += 1
    # shadow form with x_W
    for a, b, V in [(3, 1, (1, 2)), (3, 1, (2, 1, 1)), (5, 1, (1, 2)), (-3, 1, (1, 2)),
                    (3, -1, (1, 2)), (3, -3, (2, 1)), (7, -5, (2, 1)), (3, 1, (3, 1, 1, 1))]:
        if a ** len(V) <= 2 ** sum(V):
            continue
        xw = periodic_point(V, a, b)
        sigma = sum(V)
        for m in (1, 2, 3):
            r, mod = exact_class_closed_form(list(V) * m, a, b)
            # y = x_W (mod 2^{m sigma + 1}): y = r + k mod, since x_W is in the class
            if (xw.numerator * pow(xw.denominator, -1, mod)) % mod != r:
                fail(f"x_W not in its own V^m class: {(a, b)} {V} m {m}")
            for k in range(-3, 4):
                y = r + k * mod
                if depth(y, xw) is not None and depth(y, xw) < m * sigma + 1:
                    fail(f"(V4) shadow: depth too small {(a, b)} {V} y {y}")
                if vword(y, m * len(V), a, b) != list(V) * m:
                    fail(f"(V4) shadow fails: {(a, b)} {V} m {m} y {y}")
                n += 1
    print(f"(V4) forcing incl. shadow form: {n} OK")


# ---------------------------------------------------------------------------
# Attack 5/6: periodic point, unit property, its exact word, sign sentence,
# the two worked examples, the rotation identity, P = 1 collapse.
# ---------------------------------------------------------------------------


def attack_periodic_point():
    n = 0
    maps = [(3, 1), (3, -1), (5, 1), (5, -3), (-3, 1), (-3, -1), (-5, 3), (3, -3),
            (3, 3), (7, -5), (3, 5), (5, -7), (-7, 5), (9, -3), (11, 1)]
    words = [list(w) for L in (1, 2, 3, 4) for w in product((1, 2, 3), repeat=L)]
    words += [[1, 1, 1, 2, 1, 1, 4], [4, 1, 1, 1, 1], [2, 1, 1, 1, 1, 1]]
    for a, b in maps:
        for V in words:
            P, sigma = len(V), sum(V)
            xw = periodic_point(V, a, b)
            if xw.denominator % 2 == 0 or xw.numerator % 2 == 0:
                fail(f"x_W not an odd unit: {(a, b)} {V} {xw}")
            # x_W realizes V repeated exactly (3 periods), and is periodic
            if vword(xw, 3 * P, a, b) != list(V) * 3:
                fail(f"x_W word wrong: {(a, b)} {V} {xw} {vword(xw, 3 * P, a, b)}")
            ox = orbit(xw, P, a, b)
            if ox[P] != xw:
                fail(f"x_W not periodic: {(a, b)} {V}")
            # rotation identity: Syr(x_W) is the periodic point of the rotated word
            if ox[1] != periodic_point(V[1:] + V[:1], a, b):
                fail(f"rotation identity fails: {(a, b)} {V}")
            # (C5): a x_W + b = b 2^{v_1} u / (2^sigma - a^P), u odd
            t = (a * xw + b) * (2 ** sigma - a ** P) / (b * 2 ** V[0])
            if t.denominator != 1 or t.numerator % 2 == 0:
                fail(f"(C5) u not odd: {(a, b)} {V} u={t}")
            expanding = a ** P > 2 ** sigma
            if expanding and a > 0:
                if (xw < 0) != (b > 0):
                    fail(f"sign sentence fails: {(a, b)} {V} x_W {xw}")
            n += 1
    # worked examples
    if periodic_point([1], 3, -1) != 1:
        fail("example Syr_{3,-1} V=(1) x_W != 1")
    if periodic_point([1, 2], -3, 1) != 1:
        fail("example Syr_{-3,1} V=(1,2) x_W != 1")
    # P = 1 collapse
    for a, b in maps:
        for v in (1, 2, 3):
            if periodic_point([v], a, b) != Fraction(b, 2 ** v - a):
                fail(f"P=1 collapse fails {(a, b)} v {v}")
    # planted word class 107 mod 128
    xw = periodic_point([1, 2, 2, 1], 3, 1)
    if xw != Fraction(-101, 17):
        fail("planted x_W != -101/17")
    if (xw.numerator * pow(xw.denominator, -1, 128)) % 128 != 107:
        fail("planted class != 107 mod 128")
    print(f"periodic point / unit / word / rotation / sign: {n} OK")


# ---------------------------------------------------------------------------
# Attack 7-14: the realizer on many maps, words, schedules, members; gap words.
# ---------------------------------------------------------------------------


def realizer_check(V, depths, a, b, gap=None, members=(0, 1, 2, -1, -2, 5), label=""):
    """Check every realizer clause for several class members. Returns the
    number of checked (member, clause) items. `gap` = None means c = v_1+1."""
    P, sigma, v1 = len(V), sum(V), V[0]
    if a ** P <= 2 ** sigma:
        return 0
    xw = periodic_point(V, a, b)
    ms = [int(ceil_div(d, sigma)) for d in depths]
    if min(ms) < 0:
        return 0
    g = [v1 + 1] if gap is None else list(gap)
    U = build_U(V, ms, g)
    r, mod = exact_class_closed_form(U, a, b)
    eU = sum(U)
    if mod != 2 ** (eU + 1):
        fail(f"modulus mismatch {label}")
    if not (0 < r < mod and r % 2 == 1):
        fail(f"least member not in (0, mod) {label}")
    # block indexes
    ps, qs = [], []
    p = 0
    for i, m in enumerate(ms):
        ps.append(p)
        q = p + m * P
        qs.append(q)
        p = q + len(g)
    if len(U) != P * sum(ms) + (len(ms) - 1) * len(g):
        fail(f"|U| mismatch {label}")
    checked = 0
    N = len(ms)
    up = undefined_point(a, b)
    for k in members:
        n0 = r + k * mod
        orb = orbit(n0, len(U) + 1, a, b)
        if None in orb[: len(U) + 1]:
            fail(f"orbit undefined inside U: {label} n0 {n0}")
            continue
        if vword(n0, len(U), a, b) != U:
            fail(f"n0 does not realize U: {label} n0 {n0}")
        if a > 0 and a + b > 0 and n0 > 0 and any(x <= 0 for x in orb):
            fail(f"positivity fails: {label} n0 {n0}")
        for i, m in enumerate(ms):
            ent = depth(orb[ps[i]], xw)
            d = depths[i]
            if ent is None:
                # landed on x_W: must be an integer and then follow W forever
                if xw.denominator != 1 or orb[ps[i]] != xw:
                    fail(f"depth None but x != x_W {label}")
                if vword(orb[ps[i]], 3 * P + 1, a, b) != (list(V) * 3 + [V[0]]):
                    fail(f"landed on x_W but does not follow W {label}")
                if i < N - 1 and g[0] != v1:
                    # interior with c != v_1: the orbit reads c next but x_W reads v_1
                    fail(f"interior landing on x_W (impossible) {label}")
                checked += 1
                continue
            if not (ent >= m * sigma + 1 and m * sigma + 1 > d):
                fail(f"ENTRY bound fails {label} n0 {n0} i {i} ent {ent} m {m} d {d}")
            if i < N - 1:
                nxt = g[0]
                if nxt != v1:
                    if ent != m * sigma + min(nxt, v1):
                        fail(f"interior exactness fails {label} n0 {n0} i {i} ent {ent}")
                else:
                    if ent == m * sigma + v1:
                        fail(f"interior exactness unexpectedly holds with g1 = v1 {label}")
                ex = depth(orb[qs[i]], xw)
                if ex is None:
                    fail(f"exit at x_W?? {label}")
                elif nxt != v1:
                    if ex != min(nxt, v1):
                        fail(f"EXIT exactness fails {label} n0 {n0} i {i} ex {ex}")
                else:
                    if ex == v1:
                        fail(f"exit exactness unexpectedly holds with g1 = v1 {label}")
                if qs[i] + len(g) != ps[i + 1]:
                    fail(f"ordering fails {label}")
            else:
                # last entry: conditional exactness
                xlast = orb[len(U)]
                if xlast is None or xlast == up:
                    nxt = None  # infinite valuation
                else:
                    nxt = vword(xlast, 1, a, b)[0]
                if nxt is None:
                    if ent != m * sigma + v1:
                        fail(f"last entry with infinite next letter: {label} ent {ent}")
                elif nxt != v1:
                    if ent != m * sigma + min(nxt, v1):
                        fail(f"last entry exactness fails {label} n0 {n0} ent {ent} nxt {nxt}")
                else:
                    if ent < m * sigma + v1 + 1:
                        fail(f"last entry with next = v1 too shallow {label}")
            checked += 1
    return checked


def attack_realizer():
    rng = random.Random(2026)
    maps = [(3, 1), (3, -1), (5, 1), (5, -3), (-3, 1), (-3, -1), (-5, 3), (3, -3),
            (3, 3), (7, -5), (3, 5), (5, -7), (-7, 5), (9, -3), (-3, 5), (5, 5)]
    words = [(1,), (1, 2), (2, 1), (1, 1, 2), (2, 1, 1), (3, 1, 1), (1, 2, 2, 1),
             (2, 2, 1, 1, 1), (3, 1, 1, 1, 1), (1, 1, 1, 2, 1, 1, 4), (2,), (3, 2, 1, 1)]
    schedules = [(10, 20, 40), (7, 15, 33, 60), (25,), (6, 12), (1, 2, 3), (0, 4),
                 (Fraction(5, 2), Fraction(17, 3), 11), (3, 6, 9, 12), (2, 5)]
    total = 0
    for a, b in maps:
        for V in words:
            for d in schedules:
                total += realizer_check(list(V), d, a, b, label=f"{(a, b)} {V} {d}")
    # random schedules
    for _ in range(200):
        a, b = rng.choice(maps)
        V = list(rng.choice(words))
        N = rng.randint(1, 4)
        d = sorted(rng.sample(range(0, 40), N))
        total += realizer_check(V, d, a, b, label=f"rand {(a, b)} {V} {d}")
    print(f"realizer clauses over maps/words/schedules/members: {total} items OK")


def attack_gap_words():
    rng = random.Random(15)
    maps = [(3, 1), (3, -1), (5, 1), (-3, 1), (3, -3)]
    words = [(1, 2), (2, 1), (3, 1, 1), (2, 2, 1, 1, 1), (1, 1, 2)]
    total = 0
    for a, b in maps:
        for V in words:
            v1 = V[0]
            for _ in range(12):
                L = rng.randint(1, 3)
                g = [rng.randint(1, 4) for _ in range(L)]
                d = sorted(rng.sample(range(1, 30), rng.randint(2, 3)))
                total += realizer_check(list(V), d, a, b, gap=g, members=(0, 1, -1),
                                        label=f"gap {(a, b)} {V} {d} g {g}")
    # the card's example: (3,1), V=(1,2), m=(2,3), gap (1,1): entry 8 not 7, exit 2 not 1
    V, ms, g = [1, 2], [2, 3], [1, 1]
    U = build_U(V, ms, g)
    r, mod = exact_class_closed_form(U, 3, 1)
    xw = periodic_point(V, 3, 1)
    orb = orbit(r, len(U), 3, 1)
    e1, x1 = depth(orb[0], xw), depth(orb[4], xw)
    if (e1, x1) != (8, 2):
        fail(f"(I2) example mismatch: entry {e1} exit {x1}")
    # g_1 < v_1 case (not covered by the card's sentence): V=(2,1), gap (1,)
    V, ms, g = [2, 1], [2, 3], [1]
    U = build_U(V, ms, g)
    r, mod = exact_class_closed_form(U, 3, 1)
    xw = periodic_point(V, 3, 1)
    orb = orbit(r, len(U), 3, 1)
    e1, x1 = depth(orb[0], xw), depth(orb[4], xw)
    print(f"  g_1 < v_1 probe on (3,1) V=(2,1) m=(2,3) gap (1): entry {e1} (exact clause would say 8), exit {x1} (exact clause would say 2)")
    print(f"gap-word clauses (I1)/(I2): {total} items OK")


# ---------------------------------------------------------------------------
# Attack 16: nested classes and the 2-adic limit; (I4) converse reading.
# ---------------------------------------------------------------------------


def attack_nesting():
    for a, b, V in [(3, 1, [1, 2]), (5, 1, [2, 1]), (-3, 1, [1, 2])]:
        depths = [3 * i + 1 for i in range(1, 9)]
        prev = None
        for N in range(1, 9):
            ms = [int(ceil_div(d, sum(V))) for d in depths[:N]]
            U = build_U(V, ms, [V[0] + 1])
            r, mod = exact_class_closed_form(U, a, b)
            if prev is not None:
                pr, pmod = prev
                if mod <= pmod or r % pmod != pr:
                    fail(f"classes do not nest {(a, b)} N {N}")
            prev = (r, mod)
    print("nested classes with moduli -> infinity: OK")


# ---------------------------------------------------------------------------
# Attack 13: landing on x_W (integer periodic point) at the last entry.
# ---------------------------------------------------------------------------


def attack_landing():
    found = 0
    for a, b, V in [(3, -1, [1, 2]), (3, -1, [1]), (3, -3, [2, 1]), (3, -1, [1, 1, 2])]:
        xw = periodic_point(V, a, b)
        if xw.denominator != 1:
            continue
        P, sigma, v1 = len(V), sum(V), V[0]
        for d in [(1,), (2,), (3,), (3, 6), (2, 5), (4, 7), (1, 4), (5, 9), (2, 8)]:
            ms = [int(ceil_div(x, sigma)) for x in d]
            U = build_U(V, ms, [v1 + 1])
            r, mod = exact_class_closed_form(U, a, b)
            pN = sum(ms[:-1]) * P + len(ms) - 1
            for k in range(0, 64):
                n0 = r + k * mod
                orb = orbit(n0, len(U) + 1, a, b)
                if orb[pN] == xw:
                    found += 1
                    if vword(orb[pN], 4 * P, a, b) != list(V) * 4:
                        fail(f"landed but not following W: {(a, b)} {V} {d}")
                    # all earlier clauses
                    for i in range(len(ms) - 1):
                        pi = sum(ms[:i]) * P + i
                        qi = pi + ms[i] * P
                        if depth(orb[pi], xw) != ms[i] * sigma + v1 or depth(orb[qi], xw) != v1:
                            fail(f"clauses before landing fail: {(a, b)} {V} {d} n0 {n0}")
                    break
    print(f"landing case x_(p_N) = x_W realized {found} times; follows W forever: OK")


# ---------------------------------------------------------------------------
# Attack: (C7) context sentence -- expanding words inside every residue class
# (for (3,1) small moduli), and the |a| = 1 failure of that sentence.
# ---------------------------------------------------------------------------


def attack_c7():
    """(C7) for (3,1): build, for each odd class r mod 2^k, an expanding word
    whose periodic point lies in the class: take r's own valuation word until
    its evens reach k-1, then pad with 1's until expanding; x_W realizes V
    exactly, hence x_W = r (mod 2^{e(V)+1}) with e(V)+1 >= k."""
    a, b = 3, 1
    for k in range(1, 12):
        mod = 2 ** k
        for r in range(1, mod, 2):
            V, e = [], 0
            x = r
            while e < k - 1:
                x, v = syr_step(x, a, b)
                V.append(v)
                e += v
            while a ** len(V) <= 2 ** sum(V):
                V.append(1)
            xw = periodic_point(V, a, b)
            if (xw.numerator * pow(xw.denominator, -1, mod)) % mod != r:
                fail(f"(C7) construction fails for class {r} mod {mod}: V {V}")
    # |a| = 1: no expanding word at all
    for a1 in (1, -1):
        for L in range(1, 6):
            for V in product((1, 2), repeat=L):
                if a1 ** L > 2 ** sum(V):
                    fail(f"unexpected expanding word for a = {a1}")
    print("(C7) on (3,1) every odd class up to mod 2^11 hosts an expanding periodic point: OK; |a| = 1 has no expanding words")


# ---------------------------------------------------------------------------
# Observation: intra-run depth relative to x_W for V = (2, 1).
# ---------------------------------------------------------------------------


def observe_intra_run():
    V, d = [2, 1], (7, 13)
    a, b = 3, 1
    sigma = sum(V)
    ms = [int(ceil_div(x, sigma)) for x in d]
    U = build_U(V, ms, [V[0] + 1])
    r, mod = exact_class_closed_form(U, a, b)
    xw = periodic_point(V, a, b)
    orb = orbit(r, len(U), a, b)
    prof = [depth(x, xw) for x in orb[: len(U)]]
    print(f"  intra-run profile (3,1) V=(2,1) d={d}: U={U}")
    print(f"  depths by block: {prof}")


def main():
    attack_v1()
    attack_v2_v3()
    attack_v4()
    attack_periodic_point()
    attack_realizer()
    attack_gap_words()
    attack_nesting()
    attack_landing()
    attack_c7()
    observe_intra_run()
    if FAILS:
        print(f"{len(FAILS)} FAILURES")
        return 1
    print("independent checks: ALL PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
