"""L247 leg 1 — the backward-search algebra, re-derived and attacked.

Attacks (each check names its failing input):
 1. Backstep legality/unit classes/mod-9 steering.  Failing input: a
    v == 2 mod 3 whose child is even or maps elsewhere under T, a
    v == 2/8 mod 9 with non-unit child, or a unit mod 9 needing > 3
    doublings to reach {2, 8}.
 2. Stage deficit invariant.  Failing input: a legal backstep whose
    bitlen drop is outside {0, 1} (d-drop outside {1, 2}).
 3. Deep/shallow dichotomy orientation + doubling invariance.  Failing
    input: a legal v with bitlen((2v-1)/3) = bitlen(v) - 1 but
    v > 3*2^(b-2), or classification changed by doubling.
 4. Exact normalized deep map mu -> (4/3)mu - 4/(3*2^(a+b)).  Failing
    input: any legal deep backstep violating the exact identity.
 5. The no-3-deep bound chain at its stated floor: exact Fractions give
    mu_0 <= 27/32 + 2^(-a0-b) + 3*2^(-a0-a1-b-1) <= 27/32 + 5/2^(b+1),
    < 1 iff b >= 5; at b = 4, a0 = a1 = 0 the bound EQUALS 1
    (432/512 + 32/512 + 48/512).  Failing input: a (b, a0, a1) with
    b >= 5 whose bound reaches 1, or the b = 4 equality failing.
 6. The b <= 4 exception set re-enumerated independently: expected
    exactly 8 unit-child deep-deep prefixes, 6 deep triples, every
    triple passing through v = 1, largest value touched 20, all far
    below 2^60.  Failing input: any triple avoiding v = 1 or touching
    a value above 20, or counts differing from the card's.
 7. Interleaved no-3-deep sweep on a range disjoint from the author's
    (v0 in [5, 2^20)): zero deep triples with positive deep-deep
    coverage.  Failing input: any deep triple at b >= 5.
 8. X4 trick exactness at small and 2000-bit scale.  Failing input: an
    x, l with hop(4^l x) != hop(x) or k not growing by exactly 2l.
 9. The landing combinatorics as a pure word lemma: in any deep/shallow
    drop word with no 3 consecutive deeps, the skipped d-levels contain
    no arithmetic triple (v, v+2, v+4) — so bumps l in {0, 1, 2} land
    under the shared-itinerary hypothesis.  Failing input: a no-3-deep
    word whose skip set contains such a triple.

Exact arithmetic only (int, Fraction).  Rerun:
  $PLASMA_PY l247_backward_algebra.py
"""

import sys

from fractions import Fraction

from l247lib import Legs, T, v2

L = Legs()

# -- 1. legality, unit classes, steering ------------------------------------
ok_leg = ok_unit = True
for v in range(2, 120000):
    legal = (2 * v - 1) % 3 == 0
    if legal != (v % 3 == 2):
        ok_leg = False
    if legal:
        u = (2 * v - 1) // 3
        if not (u & 1) or T(u) != v:
            ok_leg = False
        if (u % 3 != 0) != (v % 9 in (2, 8)):
            ok_unit = False
L.check("backstep legal iff v == 2 mod 3; child odd; T(child) = v "
        "(sweep to 120000)", ok_leg)
L.check("child is a unit mod 3 iff v == 2 or 8 mod 9 (sweep)", ok_unit)
orbit = [pow(2, k, 9) for k in range(1, 7)]
L.check("ord_9(2) = 6; every unit mod 9 reaches {2, 8} in <= 3 doublings",
        orbit[5] == 1 and len(set(orbit)) == 6
        and all(any(u * pow(2, a, 9) % 9 in (2, 8) for a in range(4))
                for u in (1, 2, 4, 5, 7, 8)))

# -- 2 + 3. deficit drop, dichotomy orientation, doubling invariance --------
ok_drop = ok_dich = ok_dbl = True
for v in range(2, 120000):
    if v % 3 != 2:
        continue
    u = (2 * v - 1) // 3
    b = v.bit_length()
    drop = b - u.bit_length()
    if drop not in (0, 1):
        ok_drop = False
    deep = drop == 1
    if deep != (v <= 3 * (1 << (b - 2))):
        ok_dich = False
    if (not deep) != (v >= 3 * (1 << (b - 2)) + 1):
        ok_dich = False
    for a in (1, 2, 3, 4):
        w = v << a
        bw = w.bit_length()
        if (w <= 3 * (1 << (bw - 2))) != (v <= 3 * (1 << (b - 2))):
            ok_dbl = False
L.check("legal backstep bitlen drop in {0, 1} — d drops by exactly 1 or 2",
        ok_drop)
L.check("deep iff v <= 3*2^(b-2); shallow iff v >= 3*2^(b-2)+1 (exact "
        "complementary orientation)", ok_dich)
L.check("dichotomy is doubling-invariant (a in {1..4})", ok_dbl)

# -- 4. exact normalized deep map -------------------------------------------
ok_mu = True
checked_mu = 0
for v in range(2, 60000):
    if v % 3 == 0:
        continue
    b = v.bit_length()
    for a in range(4):
        w = v << a
        if w % 3 != 2:
            continue
        u = (2 * w - 1) // 3
        if w.bit_length() - u.bit_length() != 1:
            continue                                   # deep only
        mu_v = Fraction(v, 1 << (b - 1))
        mu_u = Fraction(u, 1 << (u.bit_length() - 1))
        if mu_u != Fraction(4, 3) * mu_v - Fraction(4, 3 * (1 << (a + b))):
            ok_mu = False
        checked_mu += 1
L.check(f"exact deep map mu -> (4/3)mu - 4/(3*2^(a+b)) on {checked_mu} "
        "legal deep backsteps (positive coverage required)",
        ok_mu and checked_mu > 10000)

# -- 5. the bound chain at its floor -----------------------------------------
ok_bound = True
for b in range(4, 65):
    for a0 in range(9):
        for a1 in range(9):
            bound = (Fraction(27, 32) + Fraction(1, 1 << (a0 + b))
                     + Fraction(3, 1 << (a0 + a1 + b + 1)))
            loose = Fraction(27, 32) + Fraction(5, 1 << (b + 1))
            if bound > loose:
                ok_bound = False
            if b >= 5 and bound >= 1:
                ok_bound = False
            if b == 4 and a0 == 0 and a1 == 0 and bound != 1:
                ok_bound = False
L.check("mu_0 bound 27/32 + 2^(-a0-b) + 3*2^(-a0-a1-b-1) <= 27/32 + "
        "5/2^(b+1) < 1 for b >= 5; EQUALS 1 at (b, a0, a1) = (4, 0, 0)",
        ok_bound)
L.check("b = 4 equality decomposition 432/512 + 32/512 + 48/512 = 1",
        Fraction(432, 512) + Fraction(32, 512) + Fraction(48, 512) == 1)
# derivation coherence: mu_0 = (9/16)mu_2 + (3/4)2^-(a1+b1) + 2^-(a0+b),
# b1 = b + a0 - 1, and third-deep needs mu_2 <= 3/2 — recompute the bound.
ok_derive = True
for b in range(4, 40):
    for a0 in range(5):
        for a1 in range(5):
            b1 = b + a0 - 1
            bound = (Fraction(9, 16) * Fraction(3, 2)
                     + Fraction(3, 4) / (1 << (a1 + b1))
                     + Fraction(1, 1 << (a0 + b)))
            stated = (Fraction(27, 32) + Fraction(1, 1 << (a0 + b))
                      + Fraction(3, 1 << (a0 + a1 + b + 1)))
            if bound != stated:
                ok_derive = False
L.check("bound derivation: back-solving the two mu recurrences reproduces "
        "the stated bound coefficient by coefficient", ok_derive)

# -- 6. the b <= 4 exception set, independently -------------------------------


def unit_child_steps(v):
    """All (w, u) with w = v*2^a, a in 0..3, w == 2 or 8 mod 9, u the child."""
    out = []
    for a in range(4):
        w = v << a
        if w % 9 in (2, 8):
            out.append((w, (2 * w - 1) // 3))
    return out


def is_deep(w, u):
    return w.bit_length() - u.bit_length() == 1


prefixes, triples, touched = 0, [], 0
for v0 in range(1, 16):
    if v0 % 3 == 0 or 2 * v0 > 3 * (1 << (v0.bit_length() - 1)):
        continue                                       # v0 not deep-position
    for w0, v1 in unit_child_steps(v0):
        if not is_deep(w0, v1):
            continue
        if 2 * v1 > 3 * (1 << (v1.bit_length() - 1)):
            continue                                   # v1 not deep-position
        for w1, v2_ in unit_child_steps(v1):
            if not is_deep(w1, v2_):
                continue
            prefixes += 1
            if 2 * v2_ > 3 * (1 << (v2_.bit_length() - 1)):
                continue
            for w2, v3 in unit_child_steps(v2_):
                if is_deep(w2, v3):
                    triples.append((v0, w0, v1, w1, v2_, w2, v3))
                    touched = max(touched, w0, w1, w2, v0, v1, v2_, v3)
L.check(f"b <= 4 exception: {prefixes} unit-child deep-deep prefixes "
        f"(expect 8), {len(triples)} deep triples (expect 6), every triple "
        f"through v = 1, largest value touched {touched} (expect 20), all "
        "below 2^60",
        prefixes == 8 and len(triples) == 6
        and all(1 in (t[0], t[2], t[4], t[6]) for t in triples)
        and touched == 20 and touched < (1 << 60))

# -- 7. interleaved no-3-deep, disjoint sweep range ---------------------------
deep_deep, third_deep = 0, 0
for v0 in range(5, 1 << 20):
    if v0 % 3 == 0 or 2 * v0 > 3 * (1 << (v0.bit_length() - 1)):
        continue
    for w0, v1 in unit_child_steps(v0):
        if not is_deep(w0, v1) or 2 * v1 > 3 * (1 << (v1.bit_length() - 1)):
            continue
        for w1, v2_ in unit_child_steps(v1):
            if not is_deep(w1, v2_):
                continue
            deep_deep += 1
            if 2 * v2_ > 3 * (1 << (v2_.bit_length() - 1)):
                for w2, v3 in unit_child_steps(v2_):
                    if is_deep(w2, v3):
                        third_deep += 1
L.check(f"no-3-deep with steering interleaved, v0 in [5, 2^20): "
        f"{deep_deep} deep-deep configurations (positive coverage), "
        f"{third_deep} deep triples (expect 0)",
        deep_deep > 0 and third_deep == 0)

# -- 8. X4 trick ---------------------------------------------------------------
from l247lib import hop, horizon_k  # noqa: E402

ok_x4 = True
for x in (3, 7, 27, (1 << 61) + 5, (1 << 2000) + 4685, (1 << 2000) + 2001):
    h0, k0 = hop(x), horizon_k(x)
    for l in (1, 2, 3):
        y = x << (2 * l)
        if hop(y) != h0 or horizon_k(y) != k0 + 2 * l:
            ok_x4 = False
L.check("X4 trick hop(4^l x) = hop(x), k += 2l exactly (incl. 2000-bit x)",
        ok_x4)

# -- 9. landing word lemma ------------------------------------------------------


def words(n):
    """All drop words (1 = shallow, 2 = deep) of length n, no 3 straight 2s."""
    if n == 0:
        yield ()
        return
    for w in words(n - 1):
        run = 0
        for s in reversed(w):
            if s == 2:
                run += 1
            else:
                break
        yield w + (1,)
        if run < 2:
            yield w + (2,)


ok_word, n_words = True, 0
for n in range(1, 19):
    for w in words(n):
        n_words += 1
        skipped = set()
        s = 0
        for d in w:
            if d == 2:
                skipped.add(s + 1)
            s += d
        if any(v in skipped and v + 2 in skipped and v + 4 in skipped
               for v in skipped):
            ok_word = False
L.check(f"no-3-deep drop words (n <= 18, {n_words} words): skipped landing "
        "levels never contain a triple (v, v+2, v+4) — some l in {0,1,2} "
        "bump lands under shared itinerary", ok_word and n_words > 100000)

sys.exit(L.finish())
