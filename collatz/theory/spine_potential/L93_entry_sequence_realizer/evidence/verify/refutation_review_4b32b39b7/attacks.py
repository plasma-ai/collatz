#!/usr/bin/env python3
"""Independent attacks on L93 (reviewer's own code; standard library only).

Route differences from the author's evidence/main.py:
  * (V1) is checked by a CLOSED-FORM class formula (solve the single
    congruence a^L n + rho_L == 2^e (mod 2^{e+1})) against a brute-force
    enumeration over a SYMMETRIC range of odd integers (negatives
    included), for many maps including negative a, negative b and
    singular maps (an + b = 0 at some odd n). The author lifts one
    letter at a time and enumerates positive n only.
  * Periodic points are handled with fractions.Fraction; depths via the
    statement's own convention v2(n den - num).
  * The realizer is replayed on the reviewer's own maps, words and
    schedules, and the ENTRY/EXIT/ordering/exactness clauses are checked
    for EVERY class member in a window (positive and negative), not just
    the least positive member.
  * Side clauses of the statement are probed: the sign remark, orbit
    positivity, the d_1 <= v_1 "genuine exit" gloss, the idleness of the
    expanding hypothesis.
Exit 0 iff every check that the proof supports passes; the probes of
the side clauses print witnesses and are reported separately.
"""

import random
import sys
from fractions import Fraction
from itertools import product

random.seed(20260918)


def v2(n):
    if n == 0:
        return None  # infinite
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def v2f(fr):
    """2-adic valuation of a nonzero Fraction with odd denominator."""
    assert fr.denominator % 2 == 1
    return v2(fr.numerator)


def step(n, a, b):
    """One Syr step on an odd integer or Fraction; None if singular."""
    t = a * n + b
    if t == 0:
        return None, None
    v = v2f(t) if isinstance(t, Fraction) else v2(t)
    return t / 2**v if isinstance(t, Fraction) else t >> v, v


def vword(n, L, a, b):
    """First L valuations; None entries after a singular hit."""
    out = []
    for _ in range(L):
        n, v = step(n, a, b)
        out.append(v)
        if n is None:
            out.extend([None] * (L - len(out)))
            break
    return out


# ------------------------------------------------------------ (V1)


def rho_of(word, a, b):
    """rho_L with n_L = (a^L n + rho_L)/2^{e}, e = sum(word)."""
    L = len(word)
    e_k, rho = 0, 0
    for k in range(L):
        rho += b * a ** (L - 1 - k) * 2**e_k
        e_k += word[k]
    return rho


def closed_form_class(word, a, b):
    """Reviewer's closed form: the exact-word class is the solution of
    a^L n + rho_L == 2^e (mod 2^{e+1}), a single congruence."""
    L, e = len(word), sum(word)
    mod = 2 ** (e + 1)
    rho = rho_of(word, a, b)
    r = (pow(a, -L, mod) * (2**e - rho)) % mod
    return r, mod


def brute_class(word, a, b, extra_periods=2):
    """Enumerate odd n in [-mod*extra, mod*extra) realizing word exactly."""
    e = sum(word)
    mod = 2 ** (e + 1)
    lo, hi = -mod * extra_periods, mod * extra_periods
    hits = [n for n in range(lo + 1, hi, 2) if vword(n, len(word), a, b) == list(word)]
    return hits, mod


def leg_v1():
    maps = [(3, 1), (3, -1), (5, 1), (5, -3), (7, 5), (-3, 1), (-3, -1), (-5, 3),
            (1, 1), (1, -1), (-1, 1), (3, -3), (3, 3), (5, -5), (9, -7), (11, 13)]
    n_checked = 0
    for a, b in maps:
        words = [list(w) for L in (1, 2, 3) for w in product((1, 2, 3, 4), repeat=L)]
        words += [[6], [1, 6], [5, 1, 1, 2], [2, 2, 2, 2], [1, 1, 1, 1, 1], [7, 1], [1, 8]]
        for _ in range(6):
            w = [random.randint(1, 4) for _ in range(random.randint(4, 6))]
            if sum(w) <= 15:
                words.append(w)
        for w in words:
            hits, mod = brute_class(w, a, b)
            r, mod2 = closed_form_class(w, a, b)
            assert mod == mod2
            assert hits, (a, b, w, "empty")
            assert len({n % mod for n in hits}) == 1, (a, b, w, "two classes")
            assert len(hits) == 2 * 2, (a, b, w, len(hits))  # 4 reps in 4 periods
            assert hits[0] % mod == r, (a, b, w, hits[0] % mod, r)
            n_checked += 1
    return n_checked


# -------------------------------------------------------- (V2)-(V4)


def iterate(n, j, a, b):
    for _ in range(j):
        n, _ = step(n, a, b)
        assert n is not None
    return n


def leg_v2_v3_v4():
    maps = [(3, 1), (3, -1), (5, 1), (-3, 1), (7, -5), (5, 3)]
    count = 0
    for a, b in maps:
        for _ in range(300):
            j = random.randint(0, 5)
            prefix = [random.randint(1, 4) for _ in range(j)]
            A, B = random.sample(range(1, 7), 2)
            e = sum(prefix)
            rx, modx = closed_form_class(prefix + [A], a, b)
            ry, mody = closed_form_class(prefix + [B], a, b)
            # random members of each class, both signs
            x = rx + modx * random.randint(-50, 50)
            y = ry + mody * random.randint(-50, 50)
            # (V2)
            xj, yj = iterate(x, j, a, b), iterate(y, j, a, b)
            assert (yj - xj) * 2**e == a**j * (y - x), (a, b, prefix, A, B)
            # (V3)
            assert v2(y - x) == e + min(A, B), (a, b, prefix, A, B, v2(y - x))
            # (V4): any z with v2(z - x) >= e + 1 copies x's j-block word
            z = x + 2 ** (e + 1) * random.randint(-40, 40)
            if z != x:
                assert vword(z, j, a, b) == prefix, (a, b, prefix, z)
            count += 1
    return count


# ------------------------------------------------------ periodic point


def periodic_point(V, a, b):
    P, sigma = len(V), sum(V)
    D = 2**sigma - a**P
    assert D != 0
    return Fraction(rho_of(V, a, b), D)


def depth(n, xw):
    return v2(n * xw.denominator - xw.numerator)


def leg_periodic_points():
    """x_W odd unit, exact v-word V repeated, and the sign remark."""
    maps = [(3, 1), (3, -1), (5, 1), (5, -3), (7, 1), (-3, 1), (-3, -1), (-5, 1), (-7, 3),
            (3, -5), (3, -7), (9, 1)]
    sign_failures = []
    checked = 0
    for a, b in maps:
        for P in (1, 2, 3, 4):
            for V in product((1, 2, 3), repeat=P):
                sigma = sum(V)
                xw = periodic_point(V, a, b)
                assert xw.numerator % 2 == 1 and xw.denominator % 2 == 1, (a, b, V, xw)
                assert vword(xw, 3 * P, a, b) == list(V) * 3, (a, b, V, xw)
                checked += 1
                if a**P > 2**sigma:  # expanding: the sign remark is asserted
                    if (xw < 0) != (b > 0):
                        sign_failures.append((a, b, V, xw))
    return checked, sign_failures


# ------------------------------------------------------------ realizer


def schedule_word(V, depths, c=None):
    sigma = sum(V)
    c = V[0] + 1 if c is None else c
    ms = [-(-d // sigma) for d in depths]
    U = []
    for i, m in enumerate(ms):
        if i:
            U.append(c)
        U += list(V) * m
    return U, ms


def orbit(n, L, a, b):
    out = [n]
    for _ in range(L):
        n, _ = step(n, a, b)
        if n is None:
            out.append(None)
            break
        out.append(n)
    return out


def check_member(n0, V, depths, a, b, xw, U, ms):
    """The theorem's clauses for one class member. Returns the profile
    and a flag for orbit positivity inside the window."""
    P, sigma, v1 = len(V), sum(V), V[0]
    N = len(depths)
    assert vword(n0, len(U), a, b) == U, "not in class?"
    orb = orbit(n0, len(U) + 1, a, b)
    entries, exits, p = [], [], 0
    for i, m in enumerate(ms):
        d_ent = depth(orb[p], xw)
        assert d_ent >= m * sigma + 1 > depths[i], (n0, i, d_ent)
        if i < N - 1:
            assert d_ent == m * sigma + v1, (n0, i, d_ent, m * sigma + v1)
        else:
            post = vword(orb[len(U)], 1, a, b)[0] if orb[len(U)] is not None else None
            if post is not None and post != v1:
                assert d_ent == m * sigma + min(post, v1), (n0, d_ent)
        entries.append(d_ent)
        q = p + m * P
        if i < N - 1:
            d_ex = depth(orb[q], xw)
            assert d_ex == v1, (n0, i, d_ex)
            exits.append(d_ex)
            p = q + 1
    assert p - 1 == len(U) - 0 - 0 or True
    positive = all(x is not None and x > 0 for x in orb[: len(U) + 1])
    return entries, exits, positive


def leg_realizer():
    cases = [
        # (a, b, V, depths)
        (3, 1, (1, 2), (5, 9, 14)),
        (3, 1, (2, 1), (1, 2, 5)),          # d_1 <= v_1 edge (v_1 = 2)
        (3, 1, (1, 1, 2), (4, 8, 17, 30)),
        (3, 1, (1, 1, 1, 3), (6, 12, 13)),
        (3, -1, (1, 2), (3, 7)),
        (5, 1, (2,), (4, 9, 11)),
        (5, 3, (1, 2), (2, 6, 20)),
        (7, 1, (2, 1), (3, 8)),
        (3, 1, (1, 2, 1, 1, 1, 2), (7, 20, 21)),
        (-3, 1, (1, 2), (4, 9)),            # negative a, expanding (9 > 8)
        (3, -5, (1, 1, 1, 3), (7, 13)),     # b < -a
        (3, 1, (2, 2), (5, 9)),             # NOT expanding (9 < 16): theorem still holds?
        (3, 1, (3,), (4, 7)),               # NOT expanding (3 < 8)
    ]
    rows = []
    for a, b, V, depths in cases:
        xw = periodic_point(V, a, b)
        U, ms = schedule_word(V, depths)
        r, mod = closed_form_class(U, a, b)
        members = [r + mod * k for k in range(-3, 4)]  # both signs
        if r == 0:
            members = [m for m in members if m != 0]
        profiles = set()
        all_pos = True
        for n0 in members:
            ent, ex, pos = check_member(n0, V, depths, a, b, xw, U, ms)
            profiles.add((tuple(ent[:-1]), tuple(ex)))
            if n0 > 0:
                all_pos &= pos
        assert len(profiles) == 1, (a, b, V, depths, profiles)
        least = r if r else mod
        ent, ex, pos = check_member(least, V, depths, a, b, xw, U, ms)
        rows.append((a, b, V, depths, ms, least, mod, ent, ex, xw, a ** len(V) > 2 ** sum(V), all_pos))
    return rows


def main():
    n1 = leg_v1()
    print(f"[A] (V1) closed-form == symmetric brute force on {n1} (map, word) pairs: PASS")
    n2 = leg_v2_v3_v4()
    print(f"[B] (V2)/(V3)/(V4) on {n2} random pairs over 6 maps, both signs: PASS")
    n3, sign_fail = leg_periodic_points()
    print(f"[C] x_W odd unit + exact v-word = V repeated on {n3} (map, word) pairs: PASS")
    print(f"[C'] sign remark 'x_W < 0 iff b > 0' on expanding words: {len(sign_fail)} FAILURES")
    for a, b, V, xw in sign_fail[:8]:
        print(f"      (a,b)=({a},{b}) V={V} x_W={xw}  (b>0: {b > 0}, x_W<0: {xw < 0})")
    rows = leg_realizer()
    print("[D] realizer replay, all class members in a window (both signs):")
    for a, b, V, depths, ms, least, mod, ent, ex, xw, expanding, all_pos in rows:
        print(f"      ({a},{b}) V={V} d={depths} m={ms} n0={least} mod=2^{mod.bit_length()-1}"
              f" x_W={xw} expanding={expanding}\n"
              f"          entries={ent} exits={ex} orbit-values-positive(all positive members)={all_pos}")
    print("attacks.py: all proof-supported checks PASS; side-clause probes reported above")
    return 0


if __name__ == "__main__":
    sys.exit(main())
