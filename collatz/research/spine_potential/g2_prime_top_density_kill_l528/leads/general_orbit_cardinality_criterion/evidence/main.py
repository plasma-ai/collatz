#!/usr/bin/env python3
"""Evidence gate for the general orbit-cardinality criterion (Tier 0).

Standard library, exact integers only.  Exit 0 = green.

Legs:
  (1) closed forms:  |Q_pi| = 2^Delta and
      max Q_pi = 2^{S-1} - (1 + sum_{i<L} 2^{s_i})/2 < B/2, for every pattern
      scanned; theta = Delta/S in [1/log2 3, 2/3].
  (2) the reduced-denominator law T1, checked against honest reduction on
      reachable plus-lane states, plus the <3>-coset clause.
  (3) the sharpened k-look-ahead criterion T3 and its finite reduction T4,
      run as a census over primitive supercritical patterns.
  (4) the exact decision T5 on the residual pairs inside the gate's word fuse,
      asserting no surviving orbit.  Pairs beyond the fuse were covered by a
      wider vectorized run that is not retained; this driver covers the fuse
      alone.
  (5) teeth: freeing two separator bits must BREAK the criterion at the first
      pattern (freeing one must not); the traveling identity must fail at the
      wrong exponent pair; and honest shift-coordinate forward iteration must
      agree with the digit prediction on 400 reachable plus-lane states.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from math import gcd, log

MAX_L = 8            # census scope
WORD_FUSE = 1 << 22  # exact-decision word fuse for this gate


# ---------------------------------------------------------------- primitives
def factorint(n):
    f, d = {}, 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def euler_phi(n):
    phi = 1
    for p, e in factorint(n).items():
        phi *= (p - 1) * p ** (e - 1)
    return phi


def mult_order(a, n):
    a %= n
    assert gcd(a, n) == 1
    order = euler_phi(n)
    for p, e in factorint(order).items():
        for _ in range(e):
            if pow(a, order // p, n) == 1:
                order //= p
            else:
                break
    return order


def affine_numerator(pattern):
    c, s = 0, 0
    for d in pattern:
        s += 1 + d
        c = 3**d * c + 2**s
    return c


def window(pattern):
    vals, s = [0], 0
    for d in pattern:
        e = 1 + d
        vals = [v + (r << s) for v in vals for r in range(0, 1 << e, 2)]
        s += e
    return sorted(v // 2 for v in vals)


def least_period(pattern):
    L = len(pattern)
    for p in range(1, L + 1):
        if L % p == 0 and all(pattern[i] == pattern[i % p] for i in range(L)):
            return p
    return L


def geometry(pattern):
    L, delta = len(pattern), sum(pattern)
    S = L + delta
    F = 3**delta - (1 << S)
    C = affine_numerator(pattern)
    G = gcd(C, abs(F))
    return L, delta, S, 1 << S, F, C, G, abs(F) // G


# ------------------------------------------------------------------ leg (1)
def leg_closed_forms(pattern):
    L, delta, S, B, F, C, G, M = geometry(pattern)
    Q = window(pattern)
    assert len(Q) == 1 << delta, (pattern, "window size")
    s, tot = 0, 0
    for d in pattern:
        tot += 1 << s                       # tot = sum_{i<L} 2^{s_i}, always odd
        s += 1 + d
    assert max(Q) == (1 << (S - 1)) - (1 + tot) // 2, (
        pattern, "window max closed form")
    assert max(Q) < B // 2, (pattern, "window not below half-base")
    theta = delta / S
    assert 1.0 / (log(3) / log(2)) - 1e-12 <= theta <= 2.0 / 3 + 1e-12, pattern
    return Q


# ------------------------------------------------------------------ leg (2)
def leg_denominator_law(pattern, M_conductor=7, samples=200):
    """T1 against honest reduction, on reachable plus-lane states."""
    L, delta, S, B, F, C, G, M_pi = geometry(pattern)
    if M_pi == 1:
        return 0
    coset = {(C // 2 // G) * pow(pow(3, v, M_pi), -1, M_pi) % M_pi
             for v in range(mult_order(3, M_pi))}
    checked = 0
    for dprev in (1, 2):
        for b in range(1, 3 ** (M_conductor - dprev), 2):
            A = 3**dprev * b + 1
            x = Fraction(-(A * F + C), 2 * F * 3**M_conductor)
            q, n = x.denominator, -x.numerator
            r = 0
            t = q
            while t % 3 == 0:
                t //= 3
                r += 1
            assert t == M_pi, (pattern, b, "reduced denominator not M_pi*3^r")
            assert n % M_pi in coset, (pattern, b, "numerator off the <3>-coset")
            checked += 1
            if checked >= samples:
                return checked
    return checked


# ------------------------------------------------------------ legs (3) & (4)
def min_bound(q, delta, S):
    best, bk, k = None, None, 1
    while True:
        val = (1 << (k * delta)) * (-(-q // (1 << (k * S))))
        if best is None or val < best:
            best, bk = val, k
        if (1 << (k * S)) >= q:
            break
        k += 1
    return best, bk


def r_tail(M_pi, omega, delta, S):
    sigma, t = 0, S
    while t % 3 == 0:
        sigma += 1
        t //= 3
    a, t = 0, omega
    while t % 3 == 0:
        a += 1
        t //= 3
    theta = delta / S
    num = (delta * log(2) + theta * log(M_pi) + (1 + sigma + a) * log(3)
           - log(omega))
    return max(1 + sigma + a, int(num / ((1 - theta) * log(3))) + 2)


def decide(pattern, r, Q):
    """T5: exact maximal-invariant-subset decision.  True = an orbit survives."""
    L, delta, S, B, F, C, G, M_pi = geometry(pattern)
    q = M_pi * 3**r
    k = 1
    while (1 << (k * S)) < q:
        k += 1
    Bk = 1 << (k * S)
    negq = (-q) % Bk
    tab = [[(negq * (a << (S * j))) % Bk for a in Q] for j in range(k)]
    V, stack = set(), [0]
    for j in range(k):
        stack = [(v + t) % Bk for v in stack for t in tab[j]]
    for v in stack:
        if 0 < v < q and gcd(v, q) == 1:
            V.add(v)
    binv = pow(B, -1, q)
    while V:
        nxt = {n for n in V if (n * binv) % q in V}
        if len(nxt) == len(V):
            break
        V = nxt
    return bool(V), len(V)


def main():
    killed = residual = decided = fused = degenerate = 0
    seen_patterns = 0
    for L in range(1, MAX_L + 1):
        for mask in range(1 << L):
            pat = tuple(1 + ((mask >> (L - 1 - i)) & 1) for i in range(L))
            delta = sum(pat)
            if 3**delta <= (1 << (L + delta)):
                continue                       # not supercritical
            if least_period(pat) != L:
                continue                       # not primitive
            seen_patterns += 1
            Q = leg_closed_forms(pat)
            _, delta, S, B, F, C, G, M_pi = geometry(pat)
            if M_pi == 1:
                degenerate += 1        # pi = (2): the shift lead's own theorem
                continue
            leg_denominator_law(pat)
            omega = mult_order(B % M_pi, M_pi)
            r0 = r_tail(M_pi, omega, delta, S)
            fails = []
            for r in range(r0 + 1):
                q = M_pi * 3**r
                bound, _ = min_bound(q, delta, S)
                if bound >= mult_order(B % q, q):
                    fails.append(r)
            if not fails:
                killed += 1
                continue
            residual += 1
            for r in fails:
                q = M_pi * 3**r
                k = 1
                while (1 << (k * S)) < q:
                    k += 1
                if (1 << (k * delta)) > WORD_FUSE:
                    fused += 1
                    continue
                survives, _ = decide(pat, r, Q)
                assert not survives, (pat, r, "surviving orbit found")
                decided += 1

    # ---------------------------------------------------------- leg (5) teeth
    pi = (1, 2, 2, 2, 2)
    _, delta, S, B, F, C, G, M_pi = geometry(pi)
    omega = mult_order(B % M_pi, M_pi)
    assert min_bound(M_pi, delta, S)[0] < omega, "criterion should hold at r=0"
    assert (1 << (delta + 1)) * (-(-M_pi // B)) < omega, (
        "one freed separator bit should still be survivable")
    widened = 1 << (delta + 2)                 # two separator bits freed
    assert widened * (-(-M_pi // B)) >= omega, "widened-window tooth did not fire"
    # coset non-vacuity: the <3>-coset is a proper subset of the units
    coset = {(C // 2 // G) * pow(pow(3, v, M_pi), -1, M_pi) % M_pi
             for v in range(mult_order(3, M_pi))}
    outside = [n for n in range(1, M_pi)
               if gcd(n, M_pi) == 1 and n % M_pi not in coset]
    assert outside, "coset clause is vacuous"

    # wrong-exponent-pair tooth: the traveling identity holds at (Delta, S)
    # and must fail at (Delta, S+1)
    z = Fraction(C, F)
    assert (3**delta - (1 << S)) * z == C, "traveling identity broken"
    assert (3**delta - (1 << (S + 1))) * z != C, "wrong-exponent tooth did not fire"

    # bridge tooth: honest shift-coordinate iteration must agree with the digit
    # prediction on reachable plus-lane states
    Q_set, Mc, agree = set(window(pi)), 9, 0
    for b in range(1, 3 ** (Mc - 1), 2):
        A = 3 * b + 1
        u = Fraction(-A, 3**Mc)
        if (u.numerator * pow(u.denominator, -1, 2)) % 2 != 0:
            continue
        m, uu, it = Mc, u, 0
        while it < 3:
            ok = True
            for d in pi:
                bit = ((uu.numerator * pow(uu.denominator, -1, 1 << (2 + d)))
                       % (1 << (2 + d))) >> (1 + d) & 1
                if bit != 1:
                    ok = False
                    break
                red = (uu.numerator * pow(uu.denominator, -1, 1 << (1 + d))) \
                    % (1 << (1 + d))
                uu = (uu - red) / (1 << (1 + d)) - Fraction(1, 3 ** (m + d))
                m += d
            if not ok:
                break
            it += 1
        x = (u - Fraction(C, F * 3**Mc)) / 2
        pred = 0
        while pred < 3:
            dig = (x.numerator * pow(x.denominator, -1, 1 << S)) % (1 << S)
            if dig not in Q_set:
                break
            x = (x - dig) / (1 << S)
            pred += 1
        assert it == pred, ("bridge tooth", b, it, pred)
        agree += 1
        if agree >= 400:
            break
    assert agree >= 400, "bridge tooth under-sampled"

    print(f"general orbit-cardinality criterion: {seen_patterns} primitive "
          f"supercritical patterns through L={MAX_L}; "
          f"criterion killed {killed}, residual {residual} "
          f"(exact decisions {decided}, fused {fused}), "
          f"degenerate M_pi=1 {degenerate}; "
          f"coset proper ({len(outside)} units outside); "
          f"teeth fired (widened window, wrong exponent pair, bridge cross-check)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
