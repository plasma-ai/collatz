#!/usr/bin/env python3
"""pod_P12 round 1, part 1: core lemmas of the balanced-word kill.

Exact integer/Fraction arithmetic throughout.  Sections:
  C1  Lemma P (minus-leaf pricing law), fresh event sweep.
  C2  Lemma SER-P: pole identity, unique-class pinning, floor,
      crude uniform floor 2^{l(m-2)}, A_u <= 2^l((3/2)^o - 1) identity.
  C3  Lemma B (balance => prefix discrepancy |o_n - alpha n| <= B).
  C4  Lemma H (supply law): A_k/2^k <= C_sup(B,s) 2^{D_k} on balanced
      prefixes, C_sup = 3^B 2^{B*L3} / (2(1 - 2^{-s})).
  C5  Cousin controls: (3x-1) positive supercritical poles + the
      5-cycle counterexample; (5x+1) law holds.
"""
from fractions import Fraction
from math import floor, ceil, log2
import random

L3 = log2(3)
GAMMA = 1 / L3  # divergence edge slope for T-words


def v2(n):
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def t_word_rational(x: Fraction, k: int, q=3, c=1):
    """First k T_c-parity letters of x in Z_2 (odd denominator)."""
    w = []
    for _ in range(k):
        if x.numerator % 2 == 1:
            w.append(1)
            x = (q * x + c) / 2
        else:
            w.append(0)
            x = x / 2
    return w


def word_data(u, q=3, c=1):
    """(o, A) with T_c^l(x) = (q^o x + A) / 2^l along word u."""
    o, A = 0, 0
    for i, letter in enumerate(u):
        if letter:
            A = q * A + c * (2 ** i)
            o += 1
    return o, A


def realizer_class(u, q=3, c=1):
    """Unique residue r mod 2^len(u) whose word starts with u (Terras)."""
    r, mod = 0, 1
    for i, letter in enumerate(u):
        # does current r follow u[:i+1]? adjust bit i.
        x = r
        ok = True
        for j in range(i + 1):
            if (x % 2) != u[j]:
                ok = False
                break
            x = (q * x + c) // 2 if x % 2 else x // 2
        if not ok:
            r += mod * 1 if True else 0
            r = r + (1 << i)
        mod <<= 1
    return r


def realizer_class_fast(u, q=3, c=1):
    """Same, O(k^2) bit-fix loop done correctly."""
    k = len(u)
    r = 0
    for i in range(k):
        x = r
        for j in range(i + 1):
            par = x % 2
            if j == i:
                if par != u[i]:
                    r += 1 << i
                break
            x = (q * x + c) // 2 if par else x // 2
    return r


# ------------------------------------------------------------------ C1
def c1():
    print("== C1: Lemma P (pricing law), fresh sweep ==")
    random.seed(12)
    events = 0
    tight = None
    targets = [Fraction(-1), Fraction(-5), Fraction(-7), Fraction(-17),
               Fraction(-1, 3), Fraction(-5, 3), Fraction(-10, 3),
               Fraction(-13, 9), Fraction(-25, 11), Fraction(-91, 27)]
    K = 48
    words = {id(t): t_word_rational(t, K) for t in targets}
    ns = list(range(1, 4000)) + [random.randrange(1, 2 ** 40) | 1
                                 for _ in range(300)]
    for t in targets:
        wt = words[id(t)]
        p, qd = -t.numerator, t.denominator
        for n in ns:
            wn = t_word_rational(Fraction(n), K)
            k = 0
            while k < K and wn[k] == wt[k]:
                k += 1
            if k == 0:
                continue
            val = qd * n + p
            assert val % (2 ** k) == 0, (t, n, k)
            assert val >= 2 ** k
            assert n >= Fraction(2 ** k - p, qd)
            events += 1
            slack = n - Fraction(2 ** k - p, qd)
            if tight is None or slack < tight[0]:
                tight = (slack, t, n, k)
    print(f"  {events} agreement events, valuation + floor hold on all")
    s, t, n, k = tight
    print(f"  tightest: x={t}, n={n}, k={k}, slack={float(s):.4f}")


# ------------------------------------------------------------------ C2
def c2():
    print("== C2: Lemma SER-P ==")
    random.seed(7)
    checked = 0
    for trial in range(4000):
        l = random.randrange(1, 13)
        u = [random.randrange(2) for _ in range(l)]
        o, A = word_data(u)
        if 3 ** o <= 2 ** l:
            continue          # need supercritical
        qd = 3 ** o - 2 ** l
        pole = Fraction(-A, qd)
        # pole's word is u^inf (claim 1)
        wp = t_word_rational(pole, 3 * l)
        assert wp == (u * 3), (u, pole)
        # A_u <= 2^l ((3/2)^o - 1), equality iff all-ones
        assert A * 2 ** o <= 2 ** l * (3 ** o - 2 ** o)
        if all(u):
            assert A == 3 ** l - 2 ** l
        # unique class mod 2^{lm} realizing u^m == pole class; floor
        for m in (2, 3):
            k = l * m
            r = realizer_class_fast(u * m)
            assert (qd * r + A) % (2 ** k) == 0, (u, m)
            nmin = r if r > 0 else r + 2 ** k
            assert nmin >= Fraction(2 ** k - A, qd)
            if m >= 3:
                assert nmin >= 2 ** (l * (m - 2)), (u, m, nmin)
        checked += 1
    print(f"  {checked} supercritical words: pole word = u^inf, "
          f"class pin, floor, crude floor 2^(l(m-2)) all hold")


# ------------------------------------------------------------------ C3
def mech_word(alpha: Fraction, rho: Fraction, n0: int, length: int):
    return [floor((n + 1) * alpha + rho) - floor(n * alpha + rho)
            for n in range(n0, n0 + length)]


def cf_to_alpha(cf):
    x = Fraction(cf[-1])
    for a in reversed(cf[:-1]):
        x = a + 1 / x
    return 1 / x  # alpha = [0; cf...]


def c3():
    print("== C3: Lemma B (prefix discrepancy) on mechanical words ==")
    random.seed(3)
    worst = Fraction(0)
    for trial in range(40):
        cf = [random.randrange(1, 6) for _ in range(12)]
        alpha = cf_to_alpha(cf)
        rho = Fraction(random.randrange(0, 1000), 1000)
        w = mech_word(alpha, rho, 0, 3000)
        o = 0
        for n, letter in enumerate(w, start=1):
            o += letter
            dev = abs(o - alpha * n)
            if dev > worst:
                worst = dev
    print(f"  max |o_n - alpha n| over 40 words x 3000 prefixes: "
          f"{float(worst):.4f} (B=1 predicts < 1)")
    assert worst < 1


# ------------------------------------------------------------------ C4
def c4():
    print("== C4: Lemma H (supply law constant) ==")
    random.seed(5)
    B = 1
    worst_ratio = 0.0
    worst_at = None
    for trial in range(30):
        cf = [random.randrange(1, 5) for _ in range(12)]
        alpha = cf_to_alpha(cf)
        s = float(alpha) * L3 - 1
        if s <= 0.005:
            continue
        rho = Fraction(random.randrange(0, 997), 997)
        w = mech_word(alpha, rho, 0, 1200)
        Csup = 3 ** B * 2 ** (B * L3) / (2 * (1 - 2 ** (-s)))
        o, A = 0, 0
        for i, letter in enumerate(w):
            if letter:
                A = 3 * A + 2 ** i
                o += 1
            k = i + 1
            Dk = o * L3 - k
            ratio = (A / 2 ** k) / (2 ** Dk * Csup)
            if ratio > worst_ratio:
                worst_ratio, worst_at = ratio, (cf[:6], k, s)
    print(f"  max (A_k/2^k) / (C_sup 2^(D_k)) = {worst_ratio:.4f} "
          f"(law needs <= 1); at {worst_at}")
    assert worst_ratio <= 1.0


# ------------------------------------------------------------------ C5
def c5():
    print("== C5: cousin controls ==")
    # twin 3x-1: supercritical poles POSITIVE; 5 realizes (110)^inf
    u = [1, 1, 0]
    o, A = word_data(u, q=3, c=-1)
    qd = 3 ** o - 2 ** len(u)
    pole = Fraction(-A, qd)
    print(f"  twin: word 110, A={A}, pole={pole} (positive integer!)")
    assert pole == 5
    w5 = t_word_rational(Fraction(5), 30, q=3, c=-1)
    assert w5 == (u * 10)
    print(f"  twin: 5 realizes (110)^inf forever; pricing floor "
          f"(2^30-|A|)/q = {(2**30 - abs(A))//qd} >> 5: law FAILS on twin "
          f"exactly at its positive pole")
    # random supercritical twin words: poles all positive
    random.seed(9)
    npos = 0
    for _ in range(2000):
        l = random.randrange(1, 12)
        u = [random.randrange(2) for _ in range(l)]
        o, A = word_data(u, q=3, c=-1)
        if 3 ** o <= 2 ** l or o == 0:
            continue
        assert Fraction(-A, 3 ** o - 2 ** l) > 0
        npos += 1
    print(f"  twin: {npos} supercritical words, pole > 0 on ALL "
          f"(sign(pole) = -c with c = -1)")
    # 5x+1: law holds (poles negative on 5-supercritical words)
    events = 0
    for _ in range(2000):
        l = random.randrange(1, 12)
        u = [random.randrange(2) for _ in range(l)]
        o, A = word_data(u, q=5, c=1)
        if 5 ** o <= 2 ** l or o == 0:
            continue
        qd = 5 ** o - 2 ** l
        assert Fraction(-A, qd) < 0
        r = realizer_class_fast(u * 2, q=5, c=1)
        nmin = r if r > 0 else r + 2 ** (2 * l)
        assert nmin >= Fraction(2 ** (2 * l) - A, qd)
        events += 1
    print(f"  5x+1: {events} supercritical words, pole < 0 and floor "
          f"holds on all (law TRUE but balanced words irrelevant there)")


if __name__ == "__main__":
    c1(); print()
    c2(); print()
    c3(); print()
    c4(); print()
    c5()
    print("\nALL CORE CHECKS PASS")
