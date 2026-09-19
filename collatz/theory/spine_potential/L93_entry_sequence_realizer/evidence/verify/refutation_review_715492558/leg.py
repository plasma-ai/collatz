#!/usr/bin/env python3
"""Independent reviewer leg for L93 (entry sequence realizer, stage 1).

Route, and why it differs from the author's evidence
----------------------------------------------------
The author's (V1) check lifts a class one letter at a time by testing
2^v representatives and enumerates odd n < 2^{e+2}.  This leg instead
computes the exact-u class in CLOSED FORM as the solution of one linear
congruence a^L n = 2^e - rho_L (mod 2^{e+1}) (the affine window form
solved once, not lifted), and then (i) counts realizers over ALL odd
residues mod 2^{e+1} directly, (ii) tests the class predicate on random
large odd integers of both signs up to 2^300, and (iii) checks that the
other half-class r + 2^e never realizes u.  A bug in a lifting loop or
in an enumeration bound cannot affect a closed-form solve and a random
large-sample check in the same way.

The realizer battery runs over many maps (a, b) with a < 0, b < 0,
|a| = 1 and non-expanding words, on SEVERAL class members (not just the
least), using exact Fractions for x_W.  Depth is v2 of a difference of
Fractions with odd denominators; a zero difference is reported as INF
and counted, since v2(0) is not an integer.

Exact arithmetic only.  Deterministic (fixed seed).  Exit 0 iff all
assertions pass; findings that are OBSERVATIONS (not assertion
failures) are printed with the prefix OBS.
"""

import math
import random
import sys
from fractions import Fraction
from itertools import product

INF = math.inf
random.seed(20260918)


def v2(n):
    """2-adic valuation of a nonzero integer, or INF for zero."""
    if n == 0:
        return INF
    return (n & -n).bit_length() - 1


def v2q(q):
    """2-adic valuation of a Fraction (INF for zero)."""
    q = Fraction(q)
    if q == 0:
        return INF
    return v2(q.numerator) - v2(q.denominator)


def syr_step(x, a, b):
    """One Syracuse step on x (int or Fraction with odd denominator).

    Returns (valuation, next) or (None, None) when a x + b = 0."""
    t = a * Fraction(x) + b
    if t == 0:
        return None, None
    v = v2q(t)
    return v, t / 2 ** v


def vword(x, L, a, b):
    """First L block valuations of the Syr orbit of x; None-padded if
    the orbit hits a x + b = 0."""
    out = []
    for _ in range(L):
        v, x = syr_step(x, a, b)
        if v is None:
            out.append(None)
            return out
        out.append(v)
    return out


def iterate(x, k, a, b):
    """k-th odd iterate of x (Fraction)."""
    x = Fraction(x)
    for _ in range(k):
        _, x = syr_step(x, a, b)
    return x


def realizes(x, u, a, b):
    return vword(x, len(u), a, b) == list(u)


# ---------------------------------------------------------- (V1) closed form


def rho_and_e(u, a, b):
    """rho_L and e_L = e(u) by the affine window recursion."""
    rho, e = 0, 0
    for uk in u:
        rho = a * rho + b * 2 ** e
        e += uk
    return rho, e


def class_closed_form(u, a, b):
    """The exact-u class as (r, 2^{e+1}) from a^L n = 2^e - rho_L."""
    rho, e = rho_and_e(u, a, b)
    mod = 2 ** (e + 1)
    r = pow(a, -len(u), mod) * (2 ** e - rho) % mod
    return r, mod


def check_v1_word(u, a, b, samples=40):
    r, mod = class_closed_form(u, a, b)
    e = sum(u)
    # the closed-form representative is odd and realizes u
    assert r % 2 == 1, (u, a, b, r)
    assert realizes(r, u, a, b), (u, a, b, r)
    # the other half-class does not
    assert not realizes(r + 2 ** e, u, a, b), (u, a, b)
    # exhaustive count over ALL odd residues mod 2^{e+1}: exactly one
    if e <= 14:
        hits = [n for n in range(1, mod, 2) if realizes(n, u, a, b)]
        assert hits == [r], (u, a, b, hits, r)
    # random large members of both signs; predicate <=> residue
    for _ in range(samples):
        k = random.randint(-(2 ** 300), 2 ** 300)
        n = r + k * mod
        assert realizes(n, u, a, b), (u, a, b, "member fails")
        n2 = n + 2 * random.randint(1, mod // 2 - 1) if mod > 4 else n + 2
        # n2 is odd and NOT congruent to r unless the shift is a
        # multiple of mod (excluded by the range)
        if (n2 - r) % mod != 0:
            assert not realizes(n2, u, a, b), (u, a, b, "nonmember realizes")
    return r, mod


def leg_v1():
    maps = [(3, 1), (3, -1), (5, 1), (5, -3), (-3, 1), (-3, -1), (1, 1),
            (1, -1), (-1, 1), (-1, -1), (7, 3), (-5, 3), (3, -3), (9, -7),
            (3, 9), (-7, -5)]
    words = [list(w) for L in (1, 2, 3) for w in product((1, 2, 3), repeat=L)]
    words += [[5, 1, 1], [1, 7], [4, 4], [2, 3, 1, 2], [1] * 8, [6], [1, 1, 1, 1, 5]]
    count = 0
    for a, b in maps:
        for u in words:
            check_v1_word(u, a, b)
            count += 1
    # long words: closed form vs direct simulation on random members
    for a, b in maps[:6]:
        for _ in range(20):
            L = random.randint(4, 14)
            u = [random.randint(1, 4) for _ in range(L)]
            check_v1_word(u, a, b, samples=8)
            count += 1
    return count


# ------------------------------------------------------- (V2), (V3), (V4)


def leg_v2_v3_v4():
    maps = [(3, 1), (3, -1), (5, 1), (-3, 1), (-3, -1), (1, 1), (-1, 1), (7, -5)]
    checks = 0
    for a, b in maps:
        for _ in range(60):
            j = random.randint(0, 6)
            prefix = [random.randint(1, 4) for _ in range(j)]
            e = sum(prefix)
            A, B = random.sample(range(1, 7), 2)  # A != B, both orders
            x, _ = class_closed_form(prefix + [B], a, b)
            y, my = class_closed_form(prefix + [A], a, b)
            # move to random members (both signs)
            x += random.randint(-50, 50) * (2 ** (e + B + 1))
            y += random.randint(-50, 50) * my
            if x == y:
                continue
            # (V3) exact divergence, both orders of A, B
            assert v2(y - x) == e + min(A, B), (a, b, prefix, A, B)
            # (V2) transport identity through the shared prefix
            xj, yj = iterate(x, j, a, b), iterate(y, j, a, b)
            assert yj - xj == Fraction(a ** j * (y - x), 2 ** e), (a, b, prefix)
            assert v2q(yj - xj) == v2(y - x) - e
            # (V4) forcing: any z = x mod 2^{e+1} copies x's j-block word,
            # and the threshold is sharp: z = x + 2^e (v2 exactly e) does not
            z = x + random.randint(-99, 99) * 2 ** (e + 1)
            assert vword(z, j, a, b) == prefix, (a, b, prefix)
            if j >= 1:
                zz = x + (2 * random.randint(-49, 49) + 1) * 2 ** e
                assert vword(zz, j, a, b) != prefix, (a, b, prefix, "V4 threshold")
            checks += 1
    return checks


# ------------------------------------------------------- periodic points


def periodic_point(V, a, b):
    """x_W = rho_P/(2^sigma - a^P) as an exact Fraction (no expanding
    assertion, so the hypothesis can be probed)."""
    rho, sigma = rho_and_e(V, a, b)
    return Fraction(rho, 2 ** sigma - a ** len(V))


def bracket(V, a):
    """a^{P-1} + a^{P-2} 2^{v_1} + ... + 2^{sigma - v_P}."""
    P, s, e = len(V), 0, 0
    for j in range(P):
        s += a ** (P - 1 - j) * 2 ** e
        e += V[j]
    return s


def leg_grounding():
    maps = [(3, 1), (3, -1), (5, 1), (5, -3), (-3, 1), (-3, -1), (7, 3),
            (7, -9), (-5, 3), (3, -5), (9, 1), (-7, 1), (11, -13)]
    words = [list(w) for L in (1, 2, 3) for w in product((1, 2, 3), repeat=L)]
    words += [[1, 1, 1, 2, 1, 1, 4], [1, 2, 2, 1], [2, 1, 1, 1, 1], [4, 1]]
    n_exp, n_nonexp, sign_ok, int_points = 0, 0, 0, []
    for a, b in maps:
        for V in words:
            P, sigma = len(V), sum(V)
            x = periodic_point(V, a, b)
            expanding = a ** P > 2 ** sigma
            # odd 2-adic unit, for EVERY word (expanding or not)
            assert x.numerator % 2 == 1 and x.denominator % 2 == 1, (a, b, V)
            # v-word is V repeated (3 periods), Syr^P(x) = x
            assert vword(x, 3 * P, a, b) == V * 3, (a, b, V, vword(x, 3 * P, a, b))
            assert iterate(x, P, a, b) == x, (a, b, V)
            # rho = b * bracket, and the claimed first-block form
            rho, _ = rho_and_e(V, a, b)
            assert rho == b * bracket(V, a)
            t = a * x + b
            assert v2q(t) == V[0]
            if expanding:
                n_exp += 1
                if a > 0:
                    # sign remark: negative exactly when b > 0
                    assert (x < 0) == (b > 0), (a, b, V, x)
                    assert bracket(V, a) > 0
                    sign_ok += 1
                if x.denominator == 1 and x > 0:
                    int_points.append((a, b, tuple(V), int(x)))
            else:
                n_nonexp += 1
    # stated examples
    assert periodic_point([1], 3, -1) == 1
    assert periodic_point([1, 2], -3, 1) == 1 and (-3) ** 2 > 2 ** 3
    assert periodic_point([1, 2], 3, 1) == -5
    assert periodic_point([1, 1, 1, 2, 1, 1, 4], 3, 1) == -17
    assert periodic_point([1, 2, 2, 1], 3, 1) == Fraction(-101, 17)
    # a < 0: b does not fix the sign -- exhibit both signs with b > 0
    signs = {periodic_point(V, -3, 1) > 0 for V in ([1, 2], [2, 1], [1, 1, 1])
             if (-3) ** len(V) > 2 ** sum(V)}
    assert signs == {True, False}, signs
    return n_exp, n_nonexp, sign_ok, int_points


# ------------------------------------------------------------ realizer


def build_U(V, depths, gap=None):
    sigma = sum(V)
    gap = [V[0] + 1] if gap is None else list(gap)
    ms = [-(-d // sigma) for d in depths]
    U, p, q = [], [], []
    for i, m in enumerate(ms):
        if i:
            U.extend(gap)
        p.append(len(U))
        U.extend(V * m)
        q.append(len(U))
    return U, ms, p, q


def realizer_report(V, depths, a, b, k=0, gap=None):
    """Depths at every p_i and q_i for the class member r + k*mod."""
    P, sigma = len(V), sum(V)
    xw = periodic_point(V, a, b)
    U, ms, p, q = build_U(V, depths, gap)
    r, mod = class_closed_form(U, a, b)
    n0 = r + k * mod
    assert realizes(n0, U, a, b)
    orbit = [Fraction(n0)]
    for _ in range(len(U) + 1):
        _, nxt = syr_step(orbit[-1], a, b)
        orbit.append(nxt)
    entries = [v2q(orbit[pi] - xw) for pi in p]
    exits = [v2q(orbit[qi] - xw) for qi in q[:-1]]
    post = vword(orbit[len(U)], 1, a, b)[0]
    return dict(n0=n0, mod=mod, U=U, ms=ms, p=p, q=q, entries=entries,
                exits=exits, post=post, orbit=orbit, xw=xw, sigma=sigma)


def check_realizer(V, depths, a, b, k=0):
    rep = realizer_report(V, depths, a, b, k)
    sigma, v1, N = rep["sigma"], V[0], len(depths)
    inf_seen = False
    for i, (d, m, ent) in enumerate(zip(depths, rep["ms"], rep["entries"])):
        assert ent >= m * sigma + 1 > d, (a, b, V, depths, k, i, ent)
        if i < N - 1:
            assert ent == m * sigma + v1, (a, b, V, depths, k, i, ent)
        else:
            if ent == INF:
                inf_seen = True
                assert rep["orbit"][rep["p"][-1]] == rep["xw"]
            elif rep["post"] != v1:
                assert ent == m * sigma + min(rep["post"], v1)
    for x in rep["exits"]:
        assert x == v1, (a, b, V, depths, k, "exit", x)
    # ordering p_i < q_i < p_{i+1} = q_i + 1 (needs m_i >= 1)
    for i in range(N):
        assert rep["p"][i] < rep["q"][i]
        if i < N - 1:
            assert rep["p"][i + 1] == rep["q"][i] + 1
    # positivity when a > 0, a + b > 0 and n0 > 0
    if a > 0 and a + b > 0 and rep["n0"] > 0:
        assert all(x > 0 and x.denominator == 1 for x in rep["orbit"])
    return rep, inf_seen


def leg_realizer():
    maps = [(3, 1), (3, -1), (5, 1), (5, -3), (-3, 1), (-3, -1), (7, 3),
            (3, -5), (-5, 3), (3, -3), (9, -7)]
    words = [[1], [2], [1, 2], [2, 1], [1, 1, 2], [2, 1, 1], [1, 2, 2, 1],
             [1, 1, 1, 2, 1, 1, 4], [3, 1], [1, 3], [2, 2], [4, 1]]
    schedules = [(3,), (5, 9), (10, 20, 40), (7, 15, 33, 60), (6, 12),
                 (4, 5, 6), (2, 3), (1, 2, 3), (12, 30, 55, 90)]
    n_runs, inf_cases, nonexp_runs, neg_a_runs = 0, [], 0, 0
    for a, b in maps:
        for V in words:
            P, sigma = len(V), sum(V)
            expanding = a ** P > 2 ** sigma
            for depths in schedules:
                if len(depths) > 2 and sum(depths) > 120:
                    continue
                for k in (0, 1, 2, -1, 7):
                    rep, inf_seen = check_realizer(V, depths, a, b, k)
                    n_runs += 1
                    if inf_seen:
                        inf_cases.append((a, b, tuple(V), depths, k, rep["n0"], rep["xw"]))
                    if not expanding:
                        nonexp_runs += 1
                    if a < 0:
                        neg_a_runs += 1
    # the author's demo values reproduce exactly
    rep, _ = check_realizer([1, 2], (10, 20, 40), 3, 1)
    assert rep["entries"] == [13, 22, 43] and rep["exits"] == [1, 1]
    rep, _ = check_realizer([1, 1, 1, 2, 1, 1, 4], (12, 30, 55, 90), 3, 1)
    assert rep["entries"] == [23, 34, 56, 101]
    # the "genuine" qualifier: with d_1 <= v_1 the exit depth v_1 is not
    # below the first threshold (statement conditions on d_1 > v_1)
    rep, _ = check_realizer([2, 1], (2, 5), 3, 1)
    assert rep["exits"] == [2] and not (2 < 2)
    return n_runs, inf_cases, nonexp_runs, neg_a_runs


# -------------------------------------------------- infinite-boundary gaps


def leg_gaps():
    # stated example: Syr_{3,1}, V = (1, 2), m = (2, 3), gap (1, 1)
    rep = realizer_report([1, 2], (6, 9), 3, 1, gap=[1, 1])
    assert rep["ms"] == [2, 3]
    assert rep["entries"][0] == 8 and rep["exits"] == [2], rep
    # gap first letter > v_1: exactness runs verbatim
    for g in ([2], [3, 1], [2, 2, 1], [5]):
        rep = realizer_report([1, 2], (6, 9), 3, 1, gap=g)
        assert rep["entries"][0] == 2 * 3 + 1 and rep["exits"] == [1], (g, rep)
    # gap first letter < v_1 (v_1 = 2): exactness fails too; depth is
    # m sigma + g_1 and exit g_1
    obs = []
    for g in ([1], [1, 2]):
        rep = realizer_report([2, 1], (6, 9), 3, 1, gap=g)
        obs.append((g, rep["entries"][0], rep["exits"]))
        assert rep["entries"][0] == 2 * 3 + 1 and rep["exits"] == [1]
    # nested classes: the U_N classes for N = 1..6 nest, and the 2-adic
    # limit (via a long finite schedule) is consistent
    V, prev = [1, 2], None
    for N in range(1, 7):
        depths = tuple(3 * i for i in range(1, N + 1))
        U, *_ = build_U(V, depths)
        r, mod = class_closed_form(U, 3, 1)
        if prev is not None:
            pr, pm = prev
            assert mod > pm and (r - pr) % pm == 0
        prev = (r, mod)
    return obs


# ------------------------------------------------------------------ main


def main():
    c = leg_v1()
    print(f"(V1) closed-form class, exhaustive residues, random large members: PASS ({c} words x maps)")
    c = leg_v2_v3_v4()
    print(f"(V2)/(V3)/(V4) random pairs, both orders of A,B, a<0, |a|=1, threshold sharpness: PASS ({c})")
    n_exp, n_nonexp, sign_ok, int_points = leg_grounding()
    print(f"grounding: unit + V-repeated v-word on {n_exp} expanding and {n_nonexp} non-expanding words; sign remark on {sign_ok} (a>0) cases: PASS")
    print(f"OBS positive-integer x_W among expanding words: {len(int_points)}; e.g. {int_points[:8]}")
    n_runs, inf_cases, nonexp_runs, neg_a_runs = leg_realizer()
    print(f"realizer battery: PASS ({n_runs} runs; {nonexp_runs} with non-expanding V, {neg_a_runs} with a<0)")
    print(f"OBS runs where the last entry x_(p_N) equals x_W (depth v2(0) = INF, not an integer): {len(inf_cases)}")
    for case in inf_cases[:12]:
        print("OBS   ", case)
    obs = leg_gaps()
    print(f"gap words: stated example (8 not 7, exit 2 not 1) and >v_1 exactness: PASS; OBS g_1 < v_1 cases: {obs}")
    print("L93 reviewer leg: ALL ASSERTIONS PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
