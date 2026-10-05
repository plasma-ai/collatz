#!/usr/bin/env python3
"""Leg 1 — structurally disjoint reproduction of L198's traversal and
response claims, enumerating BY K with algebraic closed forms.

Route (and why it shares no bug class with the author's): the author's
evidence scans anchor exponents t, computes k(x) by a while-loop search
over integer power comparisons, and ITERATES the map T to read each
window. This leg never iterates an orbit variable and never searches
for k: for each K in [4, 24] it derives the traversing anchors from
the definitional fiber inequalities 2^(K q') <= x^p < 2^((K+1) q')
solved at the boundaries (monotonicity of 2^t - 1 in t closes the
enumeration), generates every window quantity from the closed form
x_j = 3^j 2^(t-j) - 1 (verified per step j by the integer identity
T(3^j 2^(t-j) - 1) = 3^(j+1) 2^(t-j-1) - 1, multiplied out on
integers), and reads valuations by repeated division by 2.

Exact-arithmetic discipline: Python arbitrary-precision integers only;
no floats anywhere; every logarithmic comparison is an integer power
comparison; nu2 by repeated division (not bit tricks).

Failing inputs this leg would catch (per check): a K in [4, 24]
traversed by an anchor set other than {2K+1, 2K+2} (c = 1/2) or
{K+1} (c = 1); an endpoint depth below K + 1 at c = 1/2; any response
coordinate off the CLIMB base (0, -K, 0, 0, 0) or off the LTE deltas
at c = 1; a gamma class pair other than (15, 15) resp.
(15, (2*3^K - 1) mod 16); an even K traversed at c = 2, or a c = 2
member whose window sits inside its climb; a fiber endpoint off by
one. MUTATE=1 flips the c = 1/2 traversal expectation to the wrong
set {2K, 2K+1} and this leg must exit nonzero (run_all asserts it).
"""

import os
import sys

FAIL = []


def check(label, ok):
    print(('PASS ' if ok else 'FAIL ') + label)
    if not ok:
        FAIL.append(label)


def nu2(n):
    assert n != 0
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def reads(x):
    return (x, x + 1, x - 1, x + 3, 3 * x + 1)


def in_fiber(x, p, qp, K):
    """Definitional: 2^(K qp) <= x^p < 2^((K+1) qp), pure integer."""
    return 2 ** (K * qp) <= x ** p < 2 ** ((K + 1) * qp)


def closed_form_window(t, K):
    """Window data for x_0 = 2^t - 1 over K steps from the closed form
    x_j = 3^j 2^(t-j) - 1 (requires K <= t - 1), with the per-step
    integer identity asserted; no orbit variable is iterated."""
    assert K <= t - 1
    xs = [3 ** j * 2 ** (t - j) - 1 for j in range(K + 1)]
    for j in range(K):
        # T on an odd input, multiplied out on integers:
        assert xs[j] % 2 == 1
        assert (3 * xs[j] + 1) % 2 == 0
        assert (3 * xs[j] + 1) // 2 == xs[j + 1]
    x0, xK = xs[0], xs[K]
    o = K  # every step odd: 3^j 2^(t-j) is even for j < t, so x_j is odd
    D = tuple(nu2(ue) - nu2(us) for us, ue in zip(reads(x0), reads(xK)))
    return {'o': o, 'D': D, 'h0': x0 % 16, 'h1': xK % 16,
            'x_end': xK, 'depth': nu2(xK + 1)}


def main():
    mutate = os.environ.get('MUTATE') == '1'

    # ---- c = 1/2 (p = 1, q' = 2): traversal by K, boundary-exact ----
    ok_trav = ok_resp = True
    for K in range(4, 25):
        want = [2 * K, 2 * K + 1] if mutate else [2 * K + 1, 2 * K + 2]
        # boundary derivation: anchors 2^t - 1 lie in the integer
        # interval [2^(2K), 2^(2K+2) - 1] iff t in {2K+1, 2K+2};
        # monotonicity of 2^t - 1 in t makes the boundary checks total.
        inside = [t for t in want if in_fiber(2 ** t - 1, 1, 2, K)]
        ok_trav = (ok_trav and inside == want
                   and not in_fiber(2 ** (want[0] - 1) - 1, 1, 2, K)
                   and not in_fiber(2 ** (want[1] + 1) - 1, 1, 2, K))
        for t in (2 * K + 1, 2 * K + 2):
            wd = closed_form_window(t, K)
            ok_resp = (ok_resp and wd['depth'] == t - K >= K + 1
                       and wd['o'] == K and wd['D'] == (0, -K, 0, 0, 0)
                       and wd['h0'] == 15 and wd['h1'] == 15)
    check('c=1/2: every K in [4,24] traversed exactly at t = 2K+1, 2K+2 '
          '(fiber boundaries exact)', ok_trav)
    check('c=1/2: closed-form response = CLIMB base (o=K, D=(0,-K,0,0,0), '
          'gamma 15->15, depth t-K >= K+1)', ok_resp)

    # ---- c = 1 (p = 1, q' = 1): shallow edge ----
    ok = True
    for K in range(4, 25):
        ok = (ok and in_fiber(2 ** (K + 1) - 1, 1, 1, K)
              and not in_fiber(2 ** K - 1, 1, 1, K)
              and not in_fiber(2 ** (K + 2) - 1, 1, 1, K))
        # deeper anchors never scheduled at window K: t >= K + 2 puts
        # 2^t - 1 above the fiber's top 2^(K+1) - 1
        ok = ok and 2 ** (K + 2) - 1 > 2 ** (K + 1) - 1
        wd = closed_form_window(K + 1, K)
        lte = (nu2(3 ** K - 1), nu2(3 ** K + 1), nu2(3 ** (K + 1) - 1))
        ok = (ok and wd['x_end'] == 2 * 3 ** K - 1 and wd['depth'] == 1
              and wd['o'] == K
              and wd['D'] == (0, -K, lte[0], lte[1], lte[2])
              and wd['h0'] == 15
              and wd['h1'] == (2 * 3 ** K - 1) % 16
              and K + 1 < K + 4 + 6)  # climb lemma threshold unmet
    check('c=1: every K traversed exactly once at t = K+1; endpoint '
          '2*3^K - 1 at depth 1; D = C1 base + LTE deltas; gamma '
          '15 -> (2*3^K - 1) mod 16; t = K+1 below the climb-lemma '
          'threshold K + m + 6', ok)

    # ---- c = 2 (p = 2, q' = 1): overshoot, empty instantiation ----
    ok = True
    for t in range(2, 41):
        x = 2 ** t - 1
        # (2^t - 1)^2 = 2^(2t) - 2^(t+1) + 1 in [2^(2t-1), 2^(2t))
        ok = (ok and in_fiber(x, 2, 1, 2 * t - 1)
              and (2 * t - 1) % 2 == 1 and 2 * t - 1 > t - 1)
        # the window includes step t (K = 2t-1 >= t+1 for t >= 2) and
        # x_t = 3^t - 1 is even: the word is not 1^K
        ok = ok and 2 * t - 1 >= t + 1 and (3 ** t - 1) % 2 == 0
    for K in range(4, 25):
        # no member with window inside the climb: t >= K+1 forces
        # fiber value 2t-1 >= 2K+1 > K
        ok = ok and all(not in_fiber(2 ** t - 1, 2, 1, K)
                        for t in range(K + 1, K + 6))
        ok = ok and 2 * (K + 1) - 1 > K
    check('c=2: fiber value of every anchor t >= 2 is exactly K = 2t-1 '
          '(odd, > t-1); window overruns the climb (x_t = 3^t - 1 even); '
          'no t >= K+1 traverses K in [4,24]: coupled instantiation '
          'table EMPTY', ok)

    # ---- supporting fibers: exact endpoints at lo-1, lo, hi, hi+1 ----
    ok = True
    for K in range(4, 25):
        lo, hi = 2 ** (2 * K), 2 ** (2 * K + 2) - 1
        ok = (ok and in_fiber(lo, 1, 2, K) and in_fiber(hi, 1, 2, K)
              and not in_fiber(lo - 1, 1, 2, K)
              and not in_fiber(hi + 1, 1, 2, K))
        lo, hi = 2 ** K, 2 ** (K + 1) - 1
        ok = (ok and in_fiber(lo, 1, 1, K) and in_fiber(hi, 1, 1, K)
              and not in_fiber(lo - 1, 1, 1, K)
              and not in_fiber(hi + 1, 1, 1, K))
    # c = 2, K = 1 fiber empty: no integer x with 2 <= x^2 < 4
    ok = ok and not any(in_fiber(x, 2, 1, 1) for x in range(1, 8))
    check('fibers: c=1/2 [2^(2K), 2^(2K+2)-1] and c=1 [2^K, 2^(K+1)-1] '
          'exact at all four boundary points, K in [4,24]; c=2 K=1 '
          'EMPTY', ok)

    # ---- s2a contrast: exhaustive small-range fiber identity ----
    ok = True
    for x in range(1, 2 ** 14):
        s = nu2(x + 1)
        if s <= 12:
            ok = ok and x % 2 ** (s + 1) == 2 ** s - 1
    for s in range(0, 13):
        for j in (2, 7, 1001):
            ok = ok and nu2((2 ** s - 1 + j * 2 ** (s + 1)) + 1) == s
    check('s2a contrast: {x : nu2(x+1) = s} == class 2^s - 1 mod '
          '2^(s+1), exhaustive to 2^14 and at large members (unbounded '
          'residue classes)', ok)

    print(f'\nleg1: {len(FAIL)} failing check(s)')
    sys.exit(1 if FAIL else 0)


if __name__ == '__main__':
    main()
