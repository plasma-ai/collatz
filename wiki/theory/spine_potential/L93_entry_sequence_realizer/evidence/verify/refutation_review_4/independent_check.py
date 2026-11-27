#!/usr/bin/env python3
"""Independent refutation-charge checks for claim L93 (stage-1 realizer).

What this checks
----------------
Written by the reviewer without reading or importing the author's evidence
code. It takes routes structurally different from the author's program:

A. (V1) on 48 maps Syr_{a,b} (odd a in -7..7 including a = +-1, odd b in
   -5..5; four of them also at e = 6..8). The exact-word class comes from a
   one-congruence closed form, a^L n + rho_L = 2^e (mod 2^{e+1}). It is then
   compared by SET EQUALITY with a brute-force scan of every odd integer in
   a window [-2^{e+3}, 2^{e+3}) that includes negative integers. This checks
   that the class is nonempty, that it is exactly one class, and its modulus.
B. (V2), (V3), (V4) on pseudo-random pairs of odd integers, not engineered
   class representatives. (V2) is checked at every shared prefix length and
   (V3) at the first difference. (V4) is checked together with its sharpness
   control: v2(y - x) = e exactly must break the j-block word.
C. Periodic points. x_W is computed two ways. The first is the closed form
   rho/(2^sigma - a^P) in exact Fractions. The second is a 2-adic contraction
   that iterates the composed inverse branches letter by letter mod 2^K and
   never uses rho. The two must agree. Also checked: x_W is an odd unit, its
   exact rational orbit has the v-word V repeated, the identity
   a x_W + b = b 2^{v_1} u/(2^sigma - a^P) with u odd, the sign rule for
   a > 0, both numeric examples in the Conventions paragraph, and the shadow
   form of (V4) at x_W.
D. The realizer theorem on many maps (a < 0 included), expanding words and
   schedules. The schedules include d_1 = 0, depths divisible by sigma,
   repeated m_i and N = 1. Each schedule is tested on several class members,
   including a negative member. Depths are computed two ways, by the exact
   rational formula and mod 2^K from the contraction. Hitting the cap raises
   an error instead of returning a value. The program checks the entry bound,
   exact interior entries, exact exits, last-entry exactness, the block-index
   formulas, |U| and e(U), and positivity for a > 0, a + b > 0.
E. The infinite-boundary paragraph: its numeric example (gap (1, 1) gives
   depth 8 and exit 2), the entry bound for arbitrary gap words, exactness
   when the gap's first letter exceeds v_1, failure when it equals v_1, and
   what happens when it is below v_1. The paragraph is silent on that case.
F. A witness for the strong reading of "integrality linked to divergence".
   On Syr_{3,-1} with V = (1) (x_W = 1) and with V = (1, 2) (x_W = 5), the
   generalized schedule whose gap word is V itself has the positive integer
   x_W in every truncation class. So its 2-adic limit is that integer, and
   the orbit is a fixed point or cycle, not a divergent orbit.
G. Finite mixed-word chaining (W changing between entries) on Syr_{3,1}. By
   (V1) it is realized exactly like the fixed-word case.
H. The side clause "for |a| >= 3, expanding words exist inside every residue
   class". A direct construction is checked for every odd class mod 2^k,
   k <= 7, on 24 maps.
I. Evidence-description audit: the author's mutation (b) setup (V = (1, 2),
   depths 10/20, connector c = v_1). Its exit depth is measured.

Exact integer and Fraction arithmetic only; pseudo-random choices use a fixed
seed, so the run is deterministic. Exit 0 iff every check passes.
Standard library only. Runtime: about one second.

Rerun (from the repository root after filing):
  python3 wiki/theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_4/independent_check.py
"""

import random
import sys
from fractions import Fraction
from itertools import product

FAILURES = []
COUNT = [0]


def check(name, ok, detail=''):
    """Record one named check; print it; remember failures."""
    COUNT[0] += 1
    tag = 'ok' if ok else 'FAIL'
    print(f'  [{tag}] {name}' + (f' -- {detail}' if detail and not ok else ''))
    if not ok:
        FAILURES.append(name)
    return ok


class CapReached(Exception):
    """A depth computed mod 2^K reached the cap K: not certified."""


# ------------------------------------------------------------ primitives


def v2(n):
    """2-adic valuation of a nonzero integer via the lowest set bit."""
    if n == 0:
        raise ZeroDivisionError('v2(0)')
    return (n & -n).bit_length() - 1


def step(n, a, b):
    """One Syr_{a,b} block on an odd integer: (next odd value, valuation)."""
    t = a * n + b
    if t == 0:
        raise ZeroDivisionError('a n + b = 0: infinite valuation')
    v = v2(t)
    return t // (1 << v), v


def word_of(n, a, b, length):
    """First `length` block valuations of odd n, or None on a zero hit."""
    out = []
    for _ in range(length):
        try:
            n, v = step(n, a, b)
        except ZeroDivisionError:
            return None
        out.append(v)
    return out


def realizes(n, word, a, b):
    """Does odd n realize `word` exactly?"""
    for u in word:
        t = a * n + b
        if t == 0 or v2(t) != u:
            return False
        n = t // (1 << u)
    return True


def class_closed_form(word, a, b):
    """Residue and modulus of the exact-word class from ONE congruence.

    On the exact class, Syr^L(n) = (a^L n + rho_L)/2^e is odd, so
    a^L n + rho_L = 2^e (mod 2^{e+1}). With a odd this has exactly one
    solution mod 2^{e+1}. Membership is checked separately by enumeration.
    """
    rho, e = 0, 0
    for u in word:
        rho = a * rho + b * (1 << e)
        e += u
    mod = 1 << (e + 1)
    r = ((1 << e) - rho) * pow(a ** len(word), -1, mod) % mod
    return r, mod


def compositions(total):
    """All words of positive integers with the given sum."""
    if total == 0:
        yield ()
        return
    for first in range(1, total + 1):
        for rest in compositions(total - first):
            yield (first,) + rest


# -------------------------------------------------------- periodic points


def periodic_point(V, a, b):
    """Closed form x_W = rho/(2^sigma - a^P) as an exact Fraction."""
    rho, e = 0, 0
    for j, v in enumerate(V):
        rho += b * a ** (len(V) - 1 - j) * (1 << e)
        e += v
    return Fraction(rho, (1 << e) - a ** len(V))


def periodic_point_mod(V, a, b, K):
    """x_W mod 2^K by 2-adic contraction through the inverse branches.

    The inverse of one block with valuation v is y -> (2^v y - b)/a, a
    2-adic contraction by 2^v. Composing the inverses of v_P, ..., v_1 and
    iterating from any start converges to x_W, gaining sigma bits per sweep.
    This route never forms rho.
    """
    mod = 1 << K
    ainv = pow(a, -1, mod)
    x = 1
    sweeps = K // sum(V) + 2
    for _ in range(sweeps):
        for v in reversed(V):
            x = ((x << v) - b) * ainv % mod
    return x


def rational_word(x, a, b, length):
    """Block valuations along the exact Fraction orbit of odd x."""
    out = []
    for _ in range(length):
        t = a * x + b
        v = v2(t.numerator) - v2(t.denominator)
        out.append(v)
        x = t / (1 << v)
    return out


def depth_exact(n, xw):
    """v2(n - x_W) on exact Fractions; None means n == x_W (infinite)."""
    d = n - xw
    if d == 0:
        return None
    return v2(d.numerator) - v2(d.denominator)


def depth_mod(n, xw_mod, K):
    """v2(n - x_W) from x_W mod 2^K; raises CapReached at the cap."""
    d = (n - xw_mod) % (1 << K)
    if d == 0:
        raise CapReached(f'depth >= {K}')
    return v2(d)


def expanding(V, a):
    return a ** len(V) > (1 << sum(V))


# ------------------------------------------------------------------ legs


ODD_A = [-7, -5, -3, -1, 1, 3, 5, 7]
ODD_B = [-5, -3, -1, 1, 3, 5]


def leg_a_v1():
    """(V1): closed-form class == brute-force realizer set in a window."""
    maps = [(a, b) for a in ODD_A for b in ODD_B]
    deep = [(3, 1), (3, -1), (-3, 1), (5, 3)]
    words_all = [w for s in range(0, 6) for w in compositions(s)]
    words_deep = [w for s in range(6, 9) for w in compositions(s)]
    bad = []
    tested = 0
    for (a, b), words in [(m, words_all) for m in maps] + \
            [(m, words_deep) for m in deep]:
        for w in words:
            e = sum(w)
            r, mod = class_closed_form(w, a, b)
            half = 1 << (e + 3)
            window = range(-half + 1, half, 2)
            hits = {n for n in window if realizes(n, w, a, b)}
            want = {n for n in window if (n - r) % mod == 0}
            tested += 1
            if not hits or hits != want or len(hits) != (2 * half) // mod:
                bad.append(((a, b), w))
    check(f'(V1) exact-word set equals one nonempty class mod 2^(e+1) '
          f'(window incl. negatives), {tested} (map, word) cases',
          not bad, f'first bad {bad[:3]}')


def leg_b_v2_v3_v4():
    """(V2)/(V3)/(V4) on pseudo-random pairs, with a sharpness control."""
    rng = random.Random(93)
    maps = [(a, b) for a in ODD_A for b in ODD_B]
    v2_bad = v3_bad = v4_bad = sharp_bad = 0
    pairs = v4_cases = 0
    for a, b in maps:
        for _ in range(120):
            x = rng.randrange(-(1 << 60), 1 << 60) | 1
            s = rng.randrange(1, 40)
            y = x + (rng.randrange(-(1 << 20), 1 << 20) | 1) * (1 << s)
            # walk both orbits while their letters agree
            xs, ys, e, j = x, y, 0, 0
            ok_pair = True
            while True:
                tx, ty = a * xs + b, a * ys + b
                if tx == 0 or ty == 0:
                    ok_pair = False
                    break
                A, B = v2(ty), v2(tx)
                if A != B:
                    break
                xs, ys = tx // (1 << B), ty // (1 << A)
                e += A
                j += 1
                # (V2) at every shared length j
                if (ys - xs) * (1 << e) != a ** j * (y - x):
                    v2_bad += 1
                if v2(ys - xs) != v2(y - x) - e:
                    v2_bad += 1
            if not ok_pair:
                continue
            pairs += 1
            if v2(y - x) != e + min(A, B):
                v3_bad += 1
        # (V4) and its sharpness control on this map
        for _ in range(60):
            x = rng.randrange(-(1 << 50), 1 << 50) | 1
            j = rng.randrange(1, 8)
            wx = word_of(x, a, b, j)
            if wx is None:
                continue
            e = sum(wx)
            t = rng.randrange(-(1 << 30), 1 << 30) or 1
            y = x + t * (1 << (e + 1))
            if word_of(y, a, b, j) != wx:
                v4_bad += 1
            # control: v2(y - x) = e exactly must break the j-block word
            z = x + (rng.randrange(-(1 << 30), 1 << 30) | 1) * (1 << e)
            if word_of(z, a, b, j) == wx:
                sharp_bad += 1
            v4_cases += 1
    check(f'(V2) Syr^j y - Syr^j x = a^j (y - x)/2^e at every shared length, '
          f'{pairs} random pairs on {len(maps)} maps', v2_bad == 0,
          f'{v2_bad} failures')
    check(f'(V3) v2(y - x) = e + min(A, B) at the first difference, '
          f'{pairs} random pairs', v3_bad == 0, f'{v3_bad} failures')
    check(f'(V4) v2(y - x) >= e + 1 forces the j-block word, {v4_cases} cases',
          v4_bad == 0, f'{v4_bad} failures')
    check(f'(V4) sharpness control: v2(y - x) = e breaks the j-block word, '
          f'{v4_cases} cases', sharp_bad == 0, f'{sharp_bad} failures')


def leg_c_periodic_points():
    """x_W two ways; unit; v-word; identity; sign; shadow form of (V4)."""
    maps = [(a, b) for a in (-7, -5, -3, 3, 5, 7) for b in ODD_B]
    words = [w for P in (1, 2, 3, 4) for w in product((1, 2, 3, 4), repeat=P)]
    K = 96
    agree = unit = vword = ident = sign = shadow = True
    n_exp = 0
    for a, b in maps:
        for V in words:
            xw = periodic_point(V, a, b)
            # the unit property holds for every word, expanding or not
            unit &= xw.numerator % 2 == 1 and xw.denominator % 2 == 1
            xm = periodic_point_mod(V, a, b, K)
            agree &= (xw.numerator - xm * xw.denominator) % (1 << K) == 0
            vword &= rational_word(xw, a, b, 3 * len(V)) == list(V) * 3
            sigma, P = sum(V), len(V)
            u = (a * xw + b) * ((1 << sigma) - a ** P) / (b * (1 << V[0]))
            ident &= u.denominator == 1 and u.numerator % 2 == 1
            if expanding(V, a):
                if a > 0:
                    n_exp += 1
                    sign &= (xw < 0) == (b > 0)
                # shadow form of (V4): y = x_W mod 2^K follows V^m
                m = (K - 1) // sigma
                for t in (0, 1, -3):
                    y = xm + t * (1 << K)
                    shadow &= word_of(y, a, b, m * P) == list(V) * m
    check('periodic point: closed form agrees with the rho-free 2-adic '
          'contraction mod 2^96 (all words P <= 4, letters <= 4, 36 maps)',
          agree)
    check('periodic point: x_W an odd 2-adic unit for every word', unit)
    check('periodic point: exact rational orbit of x_W has v-word V repeated '
          '(3 periods)', vword)
    check('periodic point: a x_W + b = b 2^{v_1} u/(2^sigma - a^P), u odd '
          'integer', ident)
    check(f'periodic point: a > 0 expanding => x_W < 0 iff b > 0 '
          f'({n_exp} expanding (word, map) cases with a > 0)', sign)
    check('(V4) shadow form: v2(y - x_W) >= m sigma + 1 forces V^m '
          '(3 lifts each)', shadow)
    # the Conventions paragraph's two numeric examples
    ex1 = periodic_point((1,), 3, -1)
    ex2 = periodic_point((1, 2), -3, 1)
    check('Conventions examples: Syr_{3,-1} V=(1) gives +1; Syr_{-3,1} '
          'V=(1,2) expanding (9 > 8) gives +1',
          ex1 == 1 and ex2 == 1 and expanding((1, 2), -3))
    # for a < 0 the sign is not fixed by b: exhibit both signs with b > 0
    signs = {periodic_point(V, -3, 1) > 0 for V in words
             if expanding(V, -3)}
    check('Conventions: for a < 0 the sign of x_W is not fixed by b '
          '(both signs occur on Syr_{-3,1})', signs == {True, False})


def build_U(V, ms, gaps):
    """V^{m_1} g_1 V^{m_2} g_2 ... V^{m_N} with explicit gap words."""
    U = []
    for i, m in enumerate(ms):
        if i:
            U.extend(gaps[i - 1])
        U.extend(list(V) * m)
    return U


def measure(n0, V, a, b, xw, xm, K, ms, gaps):
    """Walk the orbit of n0; return (orbit, entry depths, exit depths, p, q)."""
    P = len(V)
    U = build_U(V, ms, gaps)
    orbit = [n0]
    n = n0
    for _ in range(len(U)):
        n, _ = step(n, a, b)
        orbit.append(n)
    ps, qs, ents, exs = [], [], [], []
    p = 0
    for i, m in enumerate(ms):
        q = p + m * P
        ps.append(p)
        qs.append(q)
        de = depth_exact(orbit[p], xw)
        dm = None if de is None else depth_mod(orbit[p], xm, K)
        if de != dm:
            raise AssertionError('depth routes disagree')
        ents.append(de)
        if i < len(ms) - 1:
            # None (x_(q_i) = x_W) is recorded and fails the exit check
            dx = depth_exact(orbit[q], xw)
            if dx is not None and dx != depth_mod(orbit[q], xm, K):
                raise AssertionError('exit depth routes disagree')
            exs.append(dx)
            p = q + len(gaps[i])
    return U, orbit, ents, exs, ps, qs


def leg_d_realizer():
    """The stage-1 theorem on many maps, words, schedules and members."""
    rng = random.Random(1993)
    maps = [(a, b) for a in (-5, -3, 3, 5, 7) for b in (-3, -1, 1, 3)]
    words = [w for P in (1, 2, 3) for w in product((1, 2, 3), repeat=P)]
    stats = dict(runs=0, members=0)
    flags = dict(member=True, entry=True, interior=True, exits=True,
                 last=True, index=True, sizes=True, positive=True,
                 ordering_weak=True)
    strict_ordering_fails = []
    zero_hits = []
    for a, b in maps:
        exp_words = [V for V in words if expanding(V, a)]
        for V in rng.sample(exp_words, min(5, len(exp_words))):
            P, sigma, v1 = len(V), sum(V), V[0]
            xw = periodic_point(V, a, b)
            schedules = [(0, 5, 11), (sigma, 2 * sigma, 4 * sigma), (25,),
                         (1, 2), (0,)]
            for _ in range(3):
                N = rng.randrange(1, 5)
                schedules.append(tuple(sorted(rng.sample(range(0, 60), N))))
            for ds in schedules:
                ms = [-(-d // sigma) for d in ds]
                N = len(ds)
                gaps = [(v1 + 1,)] * (N - 1)
                U = build_U(V, ms, gaps)
                e = sum(U)
                flags['sizes'] &= (len(U) == P * sum(ms) + (N - 1)
                                   and e == sigma * sum(ms) + (N - 1) * (v1 + 1))
                r, mod = class_closed_form(U, a, b)
                K = e + 8 * sigma + 64
                xm = periodic_point_mod(V, a, b, K)
                members = [r, r + mod, r + 5 * mod, r + (2 ** 20 + 3) * mod,
                           r - mod]
                stats['runs'] += 1
                for n0 in members:
                    flags['member'] &= realizes(n0, U, a, b)
                    _, orbit, ents, exs, ps, qs = measure(
                        n0, V, a, b, xw, xm, K, ms, gaps)
                    stats['members'] += 1
                    for i in range(N):
                        flags['index'] &= ps[i] == sum(ms[:i]) * P + i
                        ent = ents[i]
                        flags['entry'] &= (ent is None
                                           or ent >= ms[i] * sigma + 1 > ds[i])
                        if i < N - 1:
                            flags['interior'] &= ent == ms[i] * sigma + v1
                            flags['ordering_weak'] &= ps[i] <= qs[i] < ps[i + 1]
                            if not ps[i] < qs[i]:
                                strict_ordering_fails.append((a, b, V, ds))
                    flags['exits'] &= all(x == v1 for x in exs)
                    # the letter after U; None when a x + b = 0 there, which
                    # happens only when a divides b (x = -b/a)
                    nxt = word_of(orbit[len(U)], a, b, 1)
                    if nxt is None:
                        zero_hits.append((a, b, n0))
                        # infinite next valuation: (V3) gives m_N sigma + v_1
                        flags['last'] &= ents[-1] == ms[-1] * sigma + v1
                    if ents[-1] is not None and nxt is not None:
                        if nxt[0] != v1:
                            flags['last'] &= ents[-1] == ms[-1] * sigma + min(
                                nxt[0], v1)
                        else:
                            flags['last'] &= ents[-1] > ms[-1] * sigma + v1
                    if a > 0 and a + b > 0 and n0 > 0:
                        flags['positive'] &= all(x > 0 for x in orbit)
    tag = f"{stats['runs']} schedules x 5 members ({stats['members']} orbits)"
    check(f'realizer: every listed member realizes U exactly, {tag}',
          flags['member'])
    check('realizer: |U| = P sum m_i + N - 1 and e(U) = sigma sum m_i + '
          '(N-1)(v_1+1)', flags['sizes'])
    check('realizer: p_i = (m_1 + ... + m_{i-1}) P + (i - 1)', flags['index'])
    check(f'realizer ENTRY: v2(x_(p_i) - x_W) >= m_i sigma + 1 > d_i, {tag}',
          flags['entry'])
    check('realizer: interior entries exactly m_i sigma + v_1 (two depth '
          'routes agree)', flags['interior'])
    check('realizer EXIT: v2(x_(q_i) - x_W) = v_1 exactly', flags['exits'])
    check('realizer: last entry = m_N sigma + min(next, v_1) when next != v_1, '
          'and > m_N sigma + v_1 when next = v_1', flags['last'])
    check('realizer: a > 0, a + b > 0 => every orbit value of a positive n_0 '
          'is a positive integer', flags['positive'])
    check('realizer: p_i <= q_i < p_(i+1) holds (weak ordering)',
          flags['ordering_weak'])
    print(f'    orbits reaching x = -b/a right after U (next step undefined): '
          f'{len(zero_hits)}, maps {sorted({z[:2] for z in zero_hits})}')
    check('convention gap: Syr_(a,b) is undefined at x = -b/a, and realized '
          'orbits do reach it after U on maps with a | b (none with a > 0, '
          'a + b > 0, n_0 > 0)',
          bool(zero_hits) and all(z[1] % z[0] == 0 for z in zero_hits)
          and not any(z[0] > 0 and z[0] + z[1] > 0 and z[2] > 0
                      for z in zero_hits))
    check('proof sentence "p_i < q_i" fails exactly when d_1 = 0 (m_1 = 0): '
          'witness found and every failure has d_1 = 0',
          bool(strict_ordering_fails)
          and all(f[3][0] == 0 for f in strict_ordering_fails),
          f'{strict_ordering_fails[:2]}')
    # explicit d_1 = 0 witness for the report
    V, a, b = (1, 2), 3, 1
    xw = periodic_point(V, a, b)
    ms, gaps = [0, 2], [(2,)]
    U = build_U(V, ms, gaps)
    r, mod = class_closed_form(U, a, b)
    _, _, ents, exs, ps, qs = measure(r, V, a, b, xw,
                                      periodic_point_mod(V, a, b, 80), 80,
                                      ms, gaps)
    print(f'    d_1 = 0 witness on Syr_(3,1), V = (1, 2), d = (0, 5): '
          f'U = {U}, class {r} mod {mod}, p = {ps}, q = {qs}, '
          f'entries {ents}, exits {exs}')
    check('d_1 = 0 witness: p_1 = q_1 = 0, entry 1 = exit 1 = v_1 = 1, '
          'entry 2 >= 7',
          ps[0] == qs[0] == 0 and ents[0] == 1 and exs == [1]
          and ents[1] >= 7)


def leg_e_infinite_boundary():
    """Gap words: the paragraph's example and its exactness conditions."""
    a, b = 3, 1
    V = (1, 2)
    xw = periodic_point(V, a, b)
    K = 120
    xm = periodic_point_mod(V, a, b, K)
    ms, gaps = [2, 3], [(1, 1)]
    U = build_U(V, ms, gaps)
    r, mod = class_closed_form(U, a, b)
    got = []
    for n0 in (r, r + mod, r + 9 * mod):
        _, _, ents, exs, _, _ = measure(n0, V, a, b, xw, xm, K, ms, gaps)
        got.append((ents[0], exs[0]))
    check('infinite boundary example: Syr_(3,1), V=(1,2), m=(2,3), gap (1,1)'
          ': first entry 8 (not 7), exit 2 (not 1), 3 members',
          all(g == (8, 2) for g in got), f'{got}')
    # arbitrary gap words over several maps and words
    rng = random.Random(7)
    bound_ok = gt_ok = eq_ok = True
    lt_seen = []
    for a, b in [(3, 1), (3, -1), (5, 1), (-3, 1), (7, -3)]:
        for V in [(1, 2), (2, 1), (1, 1, 2), (3, 1, 1, 1), (2, 2, 1, 1)]:
            if not expanding(V, a):
                continue
            sigma, v1 = sum(V), V[0]
            xw = periodic_point(V, a, b)
            for _ in range(12):
                N = rng.randrange(2, 4)
                ms = sorted(rng.randrange(1, 6) for _ in range(N))
                gaps = [tuple(rng.randrange(1, 5)
                              for _ in range(rng.randrange(1, 4)))
                        for _ in range(N - 1)]
                U = build_U(V, ms, gaps)
                r, mod = class_closed_form(U, a, b)
                K = sum(U) + 8 * sigma + 64
                xm = periodic_point_mod(V, a, b, K)
                _, _, ents, exs, _, _ = measure(r, V, a, b, xw, xm, K, ms,
                                                gaps)
                for i in range(N):
                    bound_ok &= ents[i] is None or ents[i] >= ms[i] * sigma + 1
                for i in range(N - 1):
                    g = gaps[i][0]
                    if g > v1:
                        gt_ok &= (ents[i] == ms[i] * sigma + v1
                                  and exs[i] == v1)
                    elif g == v1:
                        eq_ok &= (ents[i] > ms[i] * sigma + v1
                                  and exs[i] > v1)
                    else:
                        lt_seen.append((ents[i] - ms[i] * sigma, exs[i], g,
                                        v1))
    check('infinite boundary: entry bound >= m_i sigma + 1 for ANY gap word',
          bound_ok)
    check('infinite boundary: gap first letter > v_1 => entry exactly '
          'm_i sigma + v_1 and exit exactly v_1', gt_ok)
    check('infinite boundary: gap first letter = v_1 => both exactness '
          'clauses fail (strictly deeper)', eq_ok)
    lt_ok = bool(lt_seen) and all(s == g and x == g
                                  for s, x, g, _ in lt_seen)
    check(f'infinite boundary (case the paragraph leaves unstated): first '
          f'letter g < v_1 => entry m_i sigma + g and exit g, '
          f'{len(lt_seen)} cases', lt_ok)


def leg_f_divergence_reading():
    """Generalized schedule with gap word V: integral, non-divergent limit."""
    results = []
    for a, b, V in [(3, -1, (1,)), (3, -1, (1, 2))]:
        xw = periodic_point(V, a, b)
        sigma = sum(V)
        ok = xw.denominator == 1 and xw > 0 and expanding(V, a)
        x = xw.numerator
        prev_mod = 1
        for N in range(1, 31):
            ds = list(range(1, N + 1))
            ms = [-(-d // sigma) for d in ds]
            U = build_U(V, ms, [tuple(V)] * (N - 1))
            r, mod = class_closed_form(U, a, b)
            ok &= (x - r) % mod == 0 and realizes(x, U, a, b)
            ok &= mod > prev_mod
            prev_mod = mod
        # the orbit of x is periodic: it returns to x after one period
        y = x
        for _ in range(len(V)):
            y, _ = step(y, a, b)
        ok &= y == x
        results.append(ok)
        print(f'    Syr_({a},{b}), V = {V}: x_W = {x}, a positive integer in '
              f'all 30 nested truncation classes (final modulus 2^'
              f'{prev_mod.bit_length() - 1}); its orbit is a cycle')
    check('strong-reading witness: generalized schedule with gap word V has '
          'a positive integral 2-adic limit whose orbit is a cycle, not '
          'divergent', all(results))


def leg_g_mixed_words():
    """Finite mixed-word chaining on Syr_(3,1) is realized by (V1)."""
    a, b = 3, 1
    words = [(1, 2), (1, 1, 1, 2, 1, 1, 4), (1,), (1, 2)]
    ms = [3, 2, 9, 5]
    U = []
    for i, (V, m) in enumerate(zip(words, ms)):
        if i:
            U.append(words[i - 1][0] + 1)  # leave the previous shadow
        U.extend(list(V) * m)
    r, mod = class_closed_form(U, a, b)
    ok = True
    for n0 in (r, r + mod, r + 3 * mod):
        ok &= realizes(n0, U, a, b)
        orbit = [n0]
        n = n0
        for _ in range(len(U)):
            n, _ = step(n, a, b)
            orbit.append(n)
        p = 0
        for i, (V, m) in enumerate(zip(words, ms)):
            if i:
                p += 1
            xw = periodic_point(V, a, b)
            ok &= depth_exact(orbit[p], xw) >= m * sum(V) + 1
            p += m * len(V)
    check('mixed words: a finite schedule through the shadows of -5, -17, -1, '
          '-5 on Syr_(3,1) is one nonempty class and every member enters '
          'each shadow at depth >= m_i sigma_i + 1', ok)


def leg_h_expanding_in_every_class():
    """|a| >= 3: an expanding word with x_W in every odd class mod 2^k."""
    ok = True
    cases = 0
    for a in (-7, -5, -3, 3, 5, 7):
        for b in (-3, -1, 1, 3):
            for k in range(1, 8):
                for r in range(1, 1 << k, 2):
                    # a representative avoiding a zero hit
                    for t in range(0, 64):
                        y = r + t * (1 << k)
                        u, e = [], 0
                        while e < k - 1:
                            w = word_of(y, a, b, len(u) + 1)
                            if w is None:
                                break
                            u, e = w, sum(w)
                        else:
                            break
                    V = list(u)
                    while not expanding(V, a):
                        V.append(1)
                    xw = periodic_point(tuple(V), a, b)
                    cases += 1
                    ok &= (xw.numerator - r * xw.denominator) % (1 << k) == 0
    check(f'side clause: for |a| >= 3 every odd class mod 2^k (k <= 7) holds '
          f'some expanding x_W, {cases} (map, class) cases', ok)


def leg_i_mutation_b_rationale():
    """Author's mutation (b) setup: connector c = v_1 still yields an exit."""
    a, b = 3, 1
    V = (1, 2)
    ds = (10, 20)
    sigma, v1 = sum(V), V[0]
    ms = [-(-d // sigma) for d in ds]
    gaps = [(v1,)]
    U = build_U(V, ms, gaps)
    r, mod = class_closed_form(U, a, b)
    xw = periodic_point(V, a, b)
    K = sum(U) + 64
    _, _, ents, exs, _, _ = measure(r, V, a, b, xw,
                                    periodic_point_mod(V, a, b, K), K,
                                    ms, gaps)
    print(f'    mutation (b) setup: entries {ents}, exit {exs}')
    check('evidence audit: with c = v_1 the match DOES break; the exit depth '
          'is 2 < d_1 = 10 (a genuine exit in the card\'s sense), not v_1',
          exs == [2] and exs[0] < ds[0])


def main():
    leg_a_v1()
    leg_b_v2_v3_v4()
    leg_c_periodic_points()
    leg_d_realizer()
    leg_e_infinite_boundary()
    leg_f_divergence_reading()
    leg_g_mixed_words()
    leg_h_expanding_in_every_class()
    leg_i_mutation_b_rationale()
    if FAILURES:
        print(f'FAILURES ({len(FAILURES)} of {COUNT[0]}): '
              + '; '.join(FAILURES))
        return 1
    print(f'ALL CHECKS PASS ({COUNT[0]} checks)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
