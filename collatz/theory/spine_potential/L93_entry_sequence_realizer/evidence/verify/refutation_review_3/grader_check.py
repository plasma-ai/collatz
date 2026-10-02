#!/usr/bin/env python3
"""Grader's spot-check for the L93 review at revision 149450573.

Route (distinct from both the author's lifting constructor and the
reviewer's closed-form congruence solver): (V1) is checked by a COMPLETE
sweep of every odd residue mod 2^{e(u)+1}, counting the residues that
realize u exactly (must be exactly one), and by re-testing that residue on
negative and far-away representatives; x_W is obtained two ways, as the
card's rational and as the 2-adic limit read off the nested V^m class
residues, which must agree mod 2^{m sigma + 1}; the realizer clauses are
then measured on exact Fractions for several members of each class.
Exit 0 iff every check passes."""

import sys
from fractions import Fraction
from itertools import product

BAD = []


def bad(msg):
    BAD.append(msg)
    print("FAIL:", msg)


def v2(x):
    """2-adic valuation; None stands for +infinity (x == 0)."""
    if x == 0:
        return None
    if isinstance(x, Fraction):
        return v2(x.numerator) - v2(x.denominator)
    v = 0
    while x % 2 == 0:
        x //= 2
        v += 1
    return v


def step(x, a, b):
    t = a * x + b
    if t == 0:
        return None, None
    v = v2(t)
    return (t / 2 ** v if isinstance(t, Fraction) else t // 2 ** v), v


def word_of(x, L, a, b):
    out = []
    for _ in range(L):
        if x is None:
            out.append(None)
            continue
        x, v = step(x, a, b)
        out.append(v)
    return out


def orbit_of(x, L, a, b):
    out = [x]
    for _ in range(L):
        x = None if x is None else step(x, a, b)[0]
        out.append(x)
    return out


def full_sweep_class(u, a, b):
    """Sweep every odd residue mod 2^{e+1}; return the list of residues
    realizing u exactly (Lemma V says exactly one)."""
    e = sum(u)
    mod = 2 ** (e + 1)
    return [r for r in range(1, mod, 2) if word_of(r, len(u), a, b) == list(u)], mod


def check_v1():
    maps = [(3, 1), (3, -1), (5, 1), (-3, 1), (-3, -1), (3, -3), (1, 1), (-1, 1),
            (5, -3), (7, -7), (-5, 3), (9, 5)]
    words = [list(w) for L in (0, 1, 2, 3) for w in product((1, 2, 3), repeat=L)]
    words += [[4, 1], [1, 5], [2, 2, 2, 1], [1, 1, 1, 1, 1, 1]]
    n = 0
    for a, b in maps:
        for u in words:
            hits, mod = full_sweep_class(u, a, b)
            if len(hits) != 1:
                bad(f"(V1) {len(hits)} residues realize {u} on {(a, b)} mod {mod}: {hits[:4]}")
                continue
            r = hits[0]
            # residue-determination: far and negative representatives behave alike
            for k in (-7, -1, 1, 13, 1000):
                if word_of(r + k * mod, len(u), a, b) != list(u):
                    bad(f"(V1) representative {r + k * mod} of the class fails {u} on {(a, b)}")
            n += 1
    print(f"(V1) complete residue sweeps: {n} (map, word) pairs, exactly one class each")


def x_w_rational(V, a, b):
    P, sigma = len(V), sum(V)
    rho = sum(b * a ** (P - 1 - j) * 2 ** sum(V[:j]) for j in range(P))
    return Fraction(rho, 2 ** sigma - a ** P)


def check_periodic_point():
    """x_W from the card's formula agrees with the 2-adic limit of the V^m
    classes, is an odd unit, and has word V forever; sign sentence for a > 0."""
    maps = [(3, 1), (3, -1), (5, 1), (-3, 1), (3, -3), (5, -3), (-5, 3), (7, 3), (3, -7)]
    words = [(1,), (2,), (1, 2), (2, 1), (1, 1, 2), (2, 1, 1), (3, 1, 1), (1, 2, 2, 1)]
    n = 0
    for a, b in maps:
        for V in words:
            P, sigma = len(V), sum(V)
            xw = x_w_rational(list(V), a, b)
            if xw.denominator % 2 == 0 or xw.numerator % 2 == 0:
                bad(f"x_W not an odd unit {(a, b)} {V}")
            if word_of(xw, 3 * P, a, b) != list(V) * 3 or orbit_of(xw, P, a, b)[P] != xw:
                bad(f"x_W word/periodicity wrong {(a, b)} {V}")
            for m in (1, 2, 3):
                hits, mod = full_sweep_class(list(V) * m, a, b)
                if len(hits) != 1:
                    bad(f"V^m class not unique {(a, b)} {V} m {m}")
                    continue
                if (xw.numerator * pow(xw.denominator, -1, mod) - hits[0]) % mod:
                    bad(f"x_W not congruent to the V^{m} class residue {(a, b)} {V}")
            if a ** P > 2 ** sigma and a > 0 and ((xw < 0) != (b > 0)):
                bad(f"sign sentence fails {(a, b)} {V} x_W={xw}")
            n += 1
    # the card's worked examples
    if x_w_rational([1], 3, -1) != 1:
        bad("Syr_{3,-1} V=(1) x_W != 1")
    if x_w_rational([1, 2], -3, 1) != 1 or orbit_of(1, 2, -3, 1) != [1, -1, 1]:
        bad("Syr_{-3,1} V=(1,2): x_W != 1 or cycle 1 -> -1 -> 1 wrong")
    print(f"x_W rational vs 2-adic class limit, unit, word, sign: {n} pairs OK")


def check_v3_direct():
    """(V3) directly: y in the exact (prefix+A) class, x in the exact
    (prefix+B) class, A != B; v2(y - x) == e + min(A, B). Includes an
    infinite B: x whose orbit hits the undefined point of Syr_{3,-3}."""
    n = 0
    for a, b in [(3, 1), (3, -1), (-3, 1), (5, -3), (3, -3)]:
        for prefix in ([], [1], [2], [2, 1], [1, 3], [1, 1, 2]):
            e = sum(prefix)
            for A, B in ((1, 2), (2, 1), (1, 4), (3, 2), (4, 1)):
                hx, modx = full_sweep_class(prefix + [B], a, b)
                hy, mody = full_sweep_class(prefix + [A], a, b)
                if len(hx) != 1 or len(hy) != 1:
                    bad(f"class not unique in (V3) setup {(a, b)} {prefix} {A} {B}")
                    continue
                for kx, ky in ((0, 0), (1, -2), (-3, 5)):
                    x, y = hx[0] + kx * modx, hy[0] + ky * mody
                    if v2(y - x) != e + min(A, B):
                        bad(f"(V3) {(a, b)} prefix {prefix} A {A} B {B}: v2 {v2(y - x)} != {e + min(A, B)}")
                    # (V2) transport
                    j = len(prefix)
                    ox, oy = orbit_of(x, j, a, b), orbit_of(y, j, a, b)
                    if Fraction(oy[j] - ox[j]) != Fraction(a ** j * (y - x), 2 ** e):
                        bad(f"(V2) {(a, b)} prefix {prefix} x {x} y {y}")
                    n += 1
    # infinite B on Syr_{3,-3}: undefined point n* = 1; x = 1 has prefix [] and B = inf
    a, b = 3, -3
    for A in (1, 2, 3):
        hy, mody = full_sweep_class([A], a, b)
        for k in (0, 1, -1):
            y = hy[0] + k * mody
            if v2(y - 1) != A:
                bad(f"(V3) infinite-B on (3,-3): v2({y} - 1) != {A}")
            n += 1
    print(f"(V2)/(V3) direct class pairs incl. infinite B: {n} OK")


def realizer(V, depths, a, b, gap=None, members=(0, 1, -1, 3, -4), tag=""):
    P, sigma, v1 = len(V), sum(V), V[0]
    if a ** P <= 2 ** sigma:
        return 0
    ms = [int(-((-Fraction(d)) // sigma)) for d in depths]
    if min(ms) < 0:
        return 0
    g = [v1 + 1] if gap is None else list(gap)
    U = []
    for i, m in enumerate(ms):
        if i:
            U += g
        U += list(V) * m
    hits, mod = full_sweep_class(U, a, b) if sum(U) + 1 <= 22 else (None, 2 ** (sum(U) + 1))
    if hits is None:
        # too large for a complete sweep: lift block by block instead (author-style),
        # but verify the lifted residue realizes U on several representatives
        r = 1
        e = 0
        for k in range(len(U)):
            e_new = e + U[k]
            cands = [r + t * 2 ** (e + 1) for t in range(2 ** U[k])
                     if word_of(r + t * 2 ** (e + 1), k + 1, a, b) == U[:k + 1]]
            if len(cands) != 1:
                bad(f"lifting not unique {tag}")
                return 0
            r, e = cands[0] % 2 ** (e_new + 1), e_new
        hits = [r]
    if len(hits) != 1:
        bad(f"U class not unique {tag}: {len(hits)}")
        return 0
    r = hits[0]
    xw = x_w_rational(list(V), a, b)
    N = len(ms)
    ps, qs, p = [], [], 0
    for m in ms:
        ps.append(p)
        qs.append(p + m * P)
        p = p + m * P + len(g)
    checked = 0
    for k in members:
        n0 = r + k * mod
        orb = orbit_of(n0, len(U) + 1, a, b)
        if None in orb:
            bad(f"orbit undefined within U {tag} n0={n0}")
            continue
        if word_of(n0, len(U), a, b) != U:
            bad(f"n0 does not realize U {tag} n0={n0}")
        if a > 0 and a + b > 0 and n0 > 0 and any(x <= 0 for x in orb):
            bad(f"positivity fails {tag} n0={n0}")
        for i, m in enumerate(ms):
            ent = v2(Fraction(orb[ps[i]]) - xw)
            d = depths[i]
            if ent is None:  # landed on x_W
                if i < N - 1 and g[0] != v1:
                    bad(f"interior landing on x_W {tag} n0={n0}")
                if word_of(orb[ps[i]], 3 * P, a, b) != list(V) * 3:
                    bad(f"landed on x_W but does not follow W {tag}")
                checked += 1
                continue
            if not (ent >= m * sigma + 1 > d):
                bad(f"ENTRY {tag} n0={n0} i={i} ent={ent} m sigma+1={m * sigma + 1} d={d}")
            if i < N - 1:
                if g[0] > v1 and ent != m * sigma + v1:
                    bad(f"interior exactness {tag} n0={n0} i={i} ent={ent}")
                ex = v2(Fraction(orb[qs[i]]) - xw)
                if g[0] > v1 and ex != v1:
                    bad(f"EXIT {tag} n0={n0} i={i} ex={ex}")
                if qs[i] + len(g) != ps[i + 1]:
                    bad(f"ordering {tag}")
            else:
                nxt = word_of(orb[len(U)], 1, a, b)[0] if orb[len(U)] is not None else None
                if nxt is None or nxt != v1:
                    want = m * sigma + (v1 if nxt is None else min(nxt, v1))
                    if ent != want:
                        bad(f"last-entry exactness {tag} n0={n0} ent={ent} want={want}")
            checked += 1
    return checked


def check_realizer():
    maps = [(3, 1), (3, -1), (5, 1), (-3, 1), (-3, -1), (3, -3), (5, -3), (-5, 3), (7, 3), (3, -7)]
    words = [(1,), (1, 2), (2, 1), (1, 1, 2), (2, 1, 1), (3, 1, 1), (2,), (1, 2, 2, 1)]
    scheds = [(10, 20, 40), (1, 2, 5), (3, 6), (0, 4), (Fraction(5, 2), Fraction(17, 3), 11),
              (25,), (2, 3), (3,), (6, 12), (1, 4, 7, 12)]
    total = 0
    for a, b in maps:
        for V in words:
            for d in scheds:
                total += realizer(list(V), d, a, b, tag=f"{(a, b)} {V} {d}")
    print(f"realizer clauses on {len(maps)} maps: {total} (member, entry) items OK")


def check_witnesses():
    """The card's and the report's concrete witnesses."""
    # card (I2): (3,1), V=(1,2), m=(2,3), gap (1,1): first entry 8 not 7, exit 2 not 1
    a, b, V, ms, g = 3, 1, [1, 2], [2, 3], [1, 1]
    U = list(V) * ms[0] + g + list(V) * ms[1]
    hits, mod = full_sweep_class(U, a, b)
    xw = x_w_rational(V, a, b)
    orb = orbit_of(hits[0], len(U), a, b)
    got = (v2(Fraction(orb[0]) - xw), v2(Fraction(orb[4]) - xw))
    print(f"  card gap example (3,1) V=(1,2) m=(2,3) gap (1,1): entry {got[0]}, exit {got[1]} (card says 8, 2)")
    if got != (8, 2):
        bad("card (I2) example mismatch")
    # report finding 2: V=(2,1), m=(2,3), gap (1): entry 7, exit 1
    V, g = [2, 1], [1]
    U = list(V) * ms[0] + g + list(V) * ms[1]
    hits, mod = full_sweep_class(U, a, b)
    xw = x_w_rational(V, a, b)
    orb = orbit_of(hits[0], len(U), a, b)
    got = (v2(Fraction(orb[0]) - xw), v2(Fraction(orb[4]) - xw))
    print(f"  report finding 2 (3,1) V=(2,1) m=(2,3) gap (1): entry {got[0]}, exit {got[1]} (report says 7, 1)")
    if got != (7, 1):
        bad("report finding 2 example mismatch")
    # report finding 3: (3,-1) V=(1,2): x_W = 5, cycle 5 -> 7 -> 5
    if x_w_rational([1, 2], 3, -1) != 5 or orbit_of(5, 2, 3, -1) != [5, 7, 5]:
        bad("finding 3 witness (3,-1) V=(1,2) x_W=5 wrong")
    # landing at the last entry: (3,-3), V=(2,1), d=(2,3) least member and (3,-1), V=(1), d=(3,)
    for a, b, V, d in [(3, -3, [2, 1], (2, 3)), (3, -1, [1], (3,))]:
        sigma, P, v1 = sum(V), len(V), V[0]
        ms = [-((-x) // sigma) for x in d]
        U = []
        for i, m in enumerate(ms):
            if i:
                U.append(v1 + 1)
            U += list(V) * m
        hits, mod = full_sweep_class(U, a, b)
        xw = x_w_rational(V, a, b)
        pN = sum(ms[:-1]) * P + len(ms) - 1
        n0 = hits[0]
        orb = orbit_of(n0, len(U) + 1, a, b)
        landed = orb[pN] == xw
        print(f"  landing probe {(a, b)} V={V} d={d}: n0={n0} class {hits[0]} mod {mod}, x_W={xw}, x_pN={orb[pN]}, landed={landed}, orbit {orb[:len(U)+1]}")
        if landed and word_of(orb[pN], 4 * P, a, b) != list(V) * 4:
            bad("landed but does not follow W")
        if len(ms) > 1:
            e1 = v2(Fraction(orb[0]) - xw)
            x1 = v2(Fraction(orb[ms[0] * P]) - xw)
            if e1 != ms[0] * sigma + v1 or x1 != v1:
                bad(f"clauses before landing fail {(a, b)} {V} {d}: {e1} {x1}")
    # (C7) for |a| = 1: no expanding word exists at all
    for a1 in (1, -1):
        for L in range(1, 7):
            for V in product((1, 2, 3), repeat=L):
                if a1 ** L > 2 ** sum(V):
                    bad("unexpected expanding word for |a| = 1")
    # (C7) for a = 5 and a = -3 too (reviewer checked (3,1) only): every odd class mod 2^k, k <= 8
    for a, b in [(5, 1), (-3, 1), (3, -1)]:
        for k in range(1, 9):
            mod = 2 ** k
            for r in range(1, mod, 2):
                V, e, x = [], 0, r
                while e < k - 1:
                    x, v = step(x, a, b)
                    if x is None:
                        break
                    V.append(v)
                    e += v
                if x is None:
                    continue
                while a ** len(V) <= 2 ** sum(V):
                    V.append(1)
                xw = x_w_rational(V, a, b)
                if (xw.numerator * pow(xw.denominator, -1, mod) - r) % mod:
                    bad(f"(C7) construction fails {(a, b)} class {r} mod {mod}")
    print("  (C7): no expanding word for |a| = 1; padded construction places an expanding x_W in every odd class mod 2^k, k <= 8, on (5,1), (-3,1), (3,-1)")


def main():
    check_v1()
    check_periodic_point()
    check_v3_direct()
    check_realizer()
    check_witnesses()
    if BAD:
        print(f"{len(BAD)} FAILURES")
        return 1
    print("grader spot-check: ALL PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
