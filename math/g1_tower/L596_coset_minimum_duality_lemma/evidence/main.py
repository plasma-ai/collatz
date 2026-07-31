#!/usr/bin/env python3
"""Exact-integer verification of the coset-minimum duality lemma (L596).

Checks (exit 0 = every check passes; runtime well under a second):

  realizer_identities   both shared-realizer identities as exact integers:
                        2^13*59 = 3^6*663 + 1 and
                        2^28*1768513 = 3^16*11028287 + 1
  M_events              M_6(4) = 59 and M_16(9) = 1768513 recomputed from
                        L561(e)'s definition M_n(k) = rep_{3^n}(2^{-1} 8^{-k}),
                        the (e) identity 2^e M_n(k) = 1 + 3^n t verified at
                        e = 3k+1, t = rep_{2^e}(-3^{-n}); the proper-segment
                        minimum event checked by direct enumeration:
                        min_{0<=j<=4} M_6(j) = 59, attained exactly at j = 4;
                        the stated-segment minimum for the large exhibit:
                        min_{7<=j<=9} M_16(j) = 1768513, attained at j = 9,
                        with M_16(6) = 1497515 < 1768513 (the segment is
                        maximal: it does not extend to j = 6)
  R2_event              R2(6,1,12) = 663 recomputed from the windowed
                        least-representative definition R2(d,g,d') = least
                        positive rep of 3^{-d}(1 - 2^g) mod 2^{d'+g}
  hop_replay            the hop (d, m, g, d', m') = (6, 663, 1, 12, 59)
                        replayed on the actual shortcut-T orbit from
                        x = 2^6*663 - 1: exactly d odd steps (the run law
                        v2(T(x)+1) = v2(x+1) - 1 at every odd step), then
                        exactly g halvings, landing on 2^12*59 - 1, with
                        THEOREM U's identity checked at the hop
  two_sign_stream       on every consecutive anchor hop over odd seeds in
                        [1, 2000): THEOREM U m'*2^{d'+g} = 3^d*m + (2^g - 1);
                        the plus-side event m = +3^{-d} (mod 2^g), not mod
                        2^{g+1} (exactly the gap); and at every g = 1 hop
                        the minus-side event m = -3^{-d} (mod 2^{d'+1}),
                        not mod 2^{d'+2} (exactly the g = 1 depth demand,
                        both next-modulus exclusions checked)
  floor_form_stream     at every g = 1 hop of the same stream, the exact
                        floor form m' = r + q*3^d with r the least positive
                        representative of 2^{-(d'+1)} mod 3^d and q >= 0 an
                        integer, and the genuine iff (m' = r) <=> (m' < 3^d)
"""

import sys


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def M(n: int, k: int) -> int:
    mod = 3 ** n
    return pow(2 * pow(8, k, mod) % mod, -1, mod)


failures = []


def check(name: str, ok: bool) -> None:
    print(("PASS  " if ok else "FAIL  ") + name)
    if not ok:
        failures.append(name)


# realizer_identities
check("realizer_identity_small", 2 ** 13 * 59 == 3 ** 6 * 663 + 1)
check("realizer_identity_scale", 2 ** 28 * 1768513 == 3 ** 16 * 11028287 + 1)

# M_events (L561(e)'s definition, identity, and the proper-segment minimum)
ok = M(6, 4) == 59 and M(16, 9) == 1768513
for (n, k, t_expect) in [(6, 4, 663), (16, 9, 11028287)]:
    e = 3 * k + 1
    t = (-pow(3 ** n, -1, 2 ** e)) % 2 ** e
    ok = ok and t == t_expect and 2 ** e * M(n, k) == 1 + 3 ** n * t
segment = [M(6, j) for j in range(5)]
ok = ok and min(segment) == 59 and segment.index(59) == 4
segment16 = [M(16, j) for j in range(10)]
ok = ok and min(segment16[7:]) == 1768513 and segment16[9] == 1768513
ok = ok and segment16[6] == 1497515 and segment16[6] < 1768513
check("M_events", ok)

# R2_event (windowed least-representative definition)
d, g, dp = 6, 1, 12
mod = 2 ** (dp + g)
check("R2_event", (pow(3 ** d, -1, mod) * (1 - 2 ** g)) % mod == 663)

# hop_replay (the realized THEOREM U hop on the actual orbit)
d, m, g, dp, mp = 6, 663, 1, 12, 59
x = 2 ** d * m - 1
ok = mp * 2 ** (dp + g) == 3 ** d * m + (2 ** g - 1)
for _ in range(d):  # exactly d odd steps, run law at each
    ok = ok and x % 2 == 1 and v2(T(x) + 1) == v2(x + 1) - 1
    x = T(x)
for _ in range(g):  # exactly g halvings
    ok = ok and x % 2 == 0
    x = T(x)
ok = ok and x == 2 ** dp * mp - 1
check("hop_replay", ok)

# two_sign_stream and floor_form_stream (every consecutive anchor hop,
# odd seeds in [1, 2000))
hops, gap1_hops, ok, floor_ok = 0, 0, True, True
for seed in range(1, 2000, 2):
    x, k = seed, 0
    prev = 0
    anchors = []
    while k < 400:
        if x % 2 == 1 and (k == 0 or prev % 2 == 0):
            anchors.append(x)
        prev = x
        x = T(x)
        k += 1
    for a, b in zip(anchors, anchors[1:]):
        da, ma = v2(a + 1), (a + 1) >> v2(a + 1)
        db, mb = v2(b + 1), (b + 1) >> v2(b + 1)
        ga = v2(3 ** da * ma - 1)
        hops += 1
        ok = ok and mb * 2 ** (db + ga) == 3 ** da * ma + (2 ** ga - 1)
        inv = pow(3 ** da, -1, 2 ** (ga + 1))
        ok = ok and ma % 2 ** ga == inv % 2 ** ga  # plus side: the gap
        ok = ok and ma % 2 ** (ga + 1) != inv % 2 ** (ga + 1)  # exactly
        if ga == 1:  # minus side: the g = 1 depth demand
            gap1_hops += 1
            mod = 2 ** (db + 1)
            ok = ok and ma % mod == (-pow(3 ** da, -1, mod)) % mod
            mod2 = 2 ** (db + 2)
            ok = ok and ma % mod2 != (-pow(3 ** da, -1, mod2)) % mod2  # exactly
            r = pow(2, -(db + 1), 3 ** da)  # floor form, genuine iff
            q, rem = divmod(mb - r, 3 ** da)
            floor_ok = floor_ok and rem == 0 and q >= 0
            floor_ok = floor_ok and (mb == r) == (mb < 3 ** da)
check("two_sign_stream", ok and hops > 10000 and gap1_hops > 1000)
check("floor_form_stream", floor_ok and gap1_hops > 1000)
print(f"work: two_sign hops={hops} gap1_hops={gap1_hops}")

sys.exit(1 if failures else 0)
