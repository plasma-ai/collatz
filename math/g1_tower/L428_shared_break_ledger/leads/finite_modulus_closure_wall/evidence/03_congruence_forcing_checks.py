#!/usr/bin/env python3
"""Survey seat 03 (iteration 20.3): exact-integer checks for the
congruence-forcing boundary report.

Everything below is exact integer arithmetic (no floats anywhere in a
decisive check). Sections:

  A  L597 counterfamily census: ALL m = 7 (mod 24), m < 10^6.
  B  AP-exactness: qualifying set per landing depth D equals the single
     predicted AP  m = 24*t_D + 7 (mod 3*2^{D+3}),
     t_D = 9^{-1}(2^{D-1} - 3) mod 2^D.
  C  Deep instances D in {10, 20, 40, 100, 500}: minimal member, exact
     replay, novelty 3, reset entry 3D - 4.
  D  Steward tuple (t, m, m') = (3, 79, 15) at D = 2.
  E  Generalized forcing menu: joint (gap, landing depth, gcd-class)
     prescriptions are inhabited APs; novelty menu = divisors of 2^g - 1;
     both novelty extremes at the SAME (d, g, D).
  F  Mod-3 landing law + gcd identity + self-quenching + payment word
     functional, at scale on genuine orbits.
  G  Transport-failure exhibits: (i) the both-pay-(3,3) two-hop
     prescription is EMPTY (handoff theorem); (ii) alternating-parity
     words pay at exactly the odd->even transitions.
  H  Creature discipline: q = 2^27 - 3^17 = 5077565, cycle through 1023,
     q-covariant hop identity and mod-3 law; the naive 3x+1-only cofactor
     carrier fails on the creature (inhabited-pole exhibit).
"""

import sys
from math import gcd

FAIL = 0


def check(cond, msg):
    global FAIL
    if not cond:
        FAIL += 1
        print("FAIL:", msg)


def v2(n):
    assert n != 0
    return (n & -n).bit_length() - 1


def hop(d, m, replay=True):
    """One THEOREM U anchor hop of shortcut T from (d, m), m odd.
    Returns (g, d2, m2). If replay: walk the actual orbit and assert the
    run law at every step."""
    assert m % 2 == 1 and d >= 1
    x = (m << d) - 1
    if replay:
        for i in range(d):
            check(x % 2 == 1, f"run point even at (d={d}, m={m}), step {i}")
            check(v2(x + 1) == d - i, f"run law broken at (d={d}, m={m}), step {i}")
            x = (3 * x + 1) // 2
        y = x
        check(y == 3**d * m - 1, f"exit value wrong at (d={d}, m={m})")
    else:
        y = 3**d * m - 1
    check(y % 2 == 0, f"exit odd at (d={d}, m={m})")
    g = v2(y)
    z = y >> g
    d2 = v2(z + 1)
    m2 = (z + 1) >> d2
    # THEOREM U identity, exact:
    check(m2 * (1 << (d2 + g)) == 3**d * m + (1 << g) - 1,
          f"THEOREM U identity fails at (d={d}, m={m})")
    return g, d2, m2


# ---------------------------------------------------------------- A
print("== A: counterfamily census, all m = 7 (mod 24), m < 10^6 ==")
LIMIT = 10**6
census = {}          # D -> sorted list of m
n_checked = 0
for m in range(7, LIMIT, 24):
    g, d2, m2 = hop(1, m, replay=True)
    check(g == 2, f"gap != 2 at m={m}")
    check(d2 == v2(m + 1) - 2, f"landing depth formula fails at m={m}")
    check(m % 3 == 1, f"m mod 3 != 1 at m={m}")
    e = gcd(m, m2)
    check(e == 1, f"gcd(m,m') != 1 at m={m}")
    check((2**g - 1) // e == 3, f"novelty != 3 at m={m}")
    check(m2 < m, f"m' >= m at m={m}")
    check(m2 % 3 == 0, f"handoff fails: 3 does not divide m' at m={m}")
    check(m2 * (1 << (d2 + 2)) == 3 * m + 3, f"identity fails at m={m}")
    census.setdefault(d2, []).append(m)
    n_checked += 1
print(f"checked {n_checked} values of m; all pass "
      f"(gap 2, depth = v2(m+1)-2, gcd 1, novelty 3, m'<m, 3|m').")
print("landing-depth census (D : count):",
      {D: len(v) for D, v in sorted(census.items())})

# ---------------------------------------------------------------- B
print("\n== B: AP-exactness per landing depth D ==")
for D in sorted(census):
    tD = (pow(9, -1, 1 << D) * ((1 << (D - 1)) - 3)) % (1 << D)
    mD = 24 * tD + 7
    mod = 24 << D                      # 3 * 2^{D+3}
    predicted = [m for m in range(mD % mod, LIMIT, mod) if m >= 7]
    check(predicted == census[D],
          f"AP mismatch at D={D}: predicted {len(predicted)}, census {len(census[D])}")
print("every depth class D equals the single predicted AP "
      "m = 24*t_D + 7 (mod 3*2^{D+3}); geometric counts as displayed.")

# ---------------------------------------------------------------- C
print("\n== C: deep instances (exact big integers) ==")
for D in (10, 20, 40, 100, 500):
    tD = (pow(9, -1, 1 << D) * ((1 << (D - 1)) - 3)) % (1 << D)
    m = 24 * tD + 7
    g, d2, m2 = hop(1, m, replay=True)
    check(g == 2 and d2 == D, f"deep instance fails at D={D}")
    check(gcd(m, m2) == 1 and m2 < m, f"deep gcd/bank fails at D={D}")
    check(m2 * (1 << (D + 2)) == 3 * m + 3, f"deep identity fails at D={D}")
    reset = 3 * d2 - 2 * g
    check(reset == 3 * D - 4, f"reset entry wrong at D={D}")
    print(f"  D={D:3d}: m has {m.bit_length()} bits, landing depth {d2}, "
          f"novelty 3, reset entry 3D-4 = {reset}")

# ---------------------------------------------------------------- D
print("\n== D: steward tuple at D = 2 ==")
tD = (pow(9, -1, 4) * (2 - 3)) % 4
m = 24 * tD + 7
g, d2, m2 = hop(1, m)
check((tD, m, m2) == (3, 79, 15), f"steward tuple mismatch: {(tD, m, m2)}")
check((g, d2) == (2, 2), "steward tuple hop data mismatch")
print(f"  (t, m, m') = ({tD}, {m}, {m2}), gap {g}, landing depth {d2}  [matches steward]")

# ---------------------------------------------------------------- E
print("\n== E: generalized forcing menu ==")


def menu_class(d, g, D, c):
    """The AP of odd m with: gap exactly g, landing depth exactly D,
    m = c (mod 2^g - 1). Returns (residue, modulus)."""
    P = (1 << g) - 1
    two_mod = 1 << (g + D + 1)
    # v2(3^d m - 1) = g exactly and v2((3^d m - 1)/2^g + 1) = D:
    # 3^d m = 1 + 2^g * u with u = 2^D - 1 (mod 2^{D+1})
    target = (1 + (1 << g) * ((1 << D) - 1)) % two_mod
    r2 = (target * pow(3**d % two_mod, -1, two_mod)) % two_mod
    if P == 1:
        return r2, two_mod
    # CRT with m = c (mod P); gcd(2^{g+D+1}, P) = 1
    Mod = two_mod * P
    inv = pow(two_mod, -1, P)
    r = (r2 + two_mod * ((c - r2) % P * inv % P)) % Mod
    return r, Mod


cases = [
    # (d, g, D, c, expected novelty (2^g-1)/gcd(c, 2^g-1))
    (1, 2, 7, 1, 3),     # counterfamily via the menu at D = 7
    (1, 2, 7, 0, 1),     # SAME (d, g, D), saturated: novelty 1
    (1, 3, 5, 1, 7),     # novelty 7 at gap 3
    (1, 3, 5, 0, 1),
    (2, 4, 6, 1, 15),    # full Mersenne novelty at gap 4
    (2, 4, 6, 3, 5),
    (2, 4, 6, 5, 3),
    (2, 4, 6, 0, 1),
    (5, 6, 4, 1, 63),    # gap 6, carrier 63 = 7*9
    (5, 6, 4, 21, 3),    # gcd(21,63)=21, novelty 3
    (3, 2, 9, 2, 3),     # deeper source depth, novelty 3
]
for (d, g, D, c, want) in cases:
    P = (1 << g) - 1
    r, Mod = menu_class(d, g, D, c)
    hits = 0
    for k in range(3):                    # three members per AP
        m = r + k * Mod
        if m % 2 == 0 or m <= 0:
            m += Mod
        gg, dd2, mm2 = hop(d, m, replay=(d * D < 600))
        check(gg == g, f"menu gap fails at {(d, g, D, c)}, member {k}")
        check(dd2 == D, f"menu depth fails at {(d, g, D, c)}, member {k}")
        e = gcd(m, mm2)
        check(e == gcd(m, P), f"gcd identity fails at {(d, g, D, c)}")
        check(P // e == want, f"menu novelty fails at {(d, g, D, c)}: got {P // e}")
        hits += 1
    print(f"  (d={d}, g={g}, D={D}, c={c} mod {P}): AP mod {Mod} inhabited, "
          f"{hits} members verified, novelty {want}")
print("  note (d=1,2,3,5 arbitrary; no d+g=0 mod 3 constraint): the menu is")
print("  free of L597's flatness choice; every joint class is one inhabited AP.")

# ---------------------------------------------------------------- F
print("\n== F: mod-3 landing law, gcd identity, self-quenching, word functional ==")
n_hops = n_seeds = 0
n_pay = n_transitions = 0
quench_viol = 0
for x0 in range(1, 20001, 2):
    d = v2(x0 + 1)
    m = (x0 + 1) >> d
    if m % 2 == 0:
        continue
    n_seeds += 1
    prev_g = None
    prev_pay = False
    for _ in range(120):
        g, d2, m2 = hop(d, m, replay=False)
        # gcd identity:
        check(gcd(m, m2) == gcd(m, (1 << g) - 1),
              f"gcd(m,m') != gcd(m, 2^g-1) at (d={d}, m={m})")
        # mod-3 landing law:
        if g % 2 == 0:
            check(m2 % 3 == 0, f"even-gap handoff fails at (d={d}, m={m})")
        else:
            check(m2 % 3 == (-1) ** (d2 + g) % 3,
                  f"odd-gap class law fails at (d={d}, m={m})")
        # 3-part of the novelty factor:
        pay = (g % 2 == 0) and (m % 3 != 0)
        if prev_g is not None:
            # interior determinism: 3 | m  iff previous gap even
            check((m % 3 == 0) == (prev_g % 2 == 0),
                  f"interior mod-3 determinism fails at (d={d}, m={m})")
            if pay and prev_g % 2 == 1 and g % 2 == 0:
                n_transitions += 1
            if pay and prev_pay:
                quench_viol += 1
        if pay:
            n_pay += 1
        prev_g, prev_pay = g, pay
        d, m = d2, m2
        n_hops += 1
        if (m, d) == (1, 1):
            break
check(quench_viol == 0, "self-quenching violated")
print(f"  {n_seeds} seeds, {n_hops} hops: gcd identity, mod-3 landing law, "
      f"interior determinism all exact; {n_pay} hops pay 3-part novelty; "
      f"consecutive-pay violations: {quench_viol}")

# ---------------------------------------------------------------- G
print("\n== G: transport-failure exhibits ==")
# (i) the two-hop both-pay prescription is empty:
n_first_pay = n_second_pay = 0
for m in range(7, LIMIT, 8):           # m = 7 mod 8: gap exactly 2 at d = 1
    g, d2, m2 = hop(1, m, replay=False)
    check(g == 2, f"gap-2 gate fails at m={m}")
    pay1 = (m % 3 != 0)
    if pay1:
        n_first_pay += 1
        g2, d3, m3 = hop(d2, m2, replay=False)
        if g2 % 2 == 0 and m2 % 3 != 0:
            n_second_pay += 1
check(n_second_pay == 0, "both-pay two-hop prescription is inhabited (!)")
print(f"  (i) m = 7 (mod 8), m < 10^6: {n_first_pay} first-hop 3-payments, "
      f"consecutive second-hop 3-payments: {n_second_pay} (empty, as forced)")
# (ii) alternating-parity gap words pay at every odd->even transition:
best = None
for x0 in range(3, 200000, 2):
    d = v2(x0 + 1)
    m = (x0 + 1) >> d
    gaps, pays = [], []
    for _ in range(14):
        g, d2, m2 = hop(d, m, replay=False)
        gaps.append(g)
        pays.append((g % 2 == 0) and (m % 3 != 0))
        d, m = d2, m2
    alt = 0
    for i in range(len(gaps)):
        if gaps[i] % 2 == (i + 1) % 2:  # odd, even, odd, even, ...
            alt += 1
        else:
            break
    if best is None or alt > best[1]:
        best = (x0, alt, gaps[:alt], pays[:alt])
x0, alt, gaps, pays = best
trans = sum(1 for i in range(1, alt) if gaps[i - 1] % 2 == 1 and gaps[i] % 2 == 0)
paid = sum(1 for i in range(1, alt) if pays[i])
check(paid == trans, "payment count != transition count on alternating prefix")
print(f"  (ii) longest alternating-parity gap prefix among seeds < 2*10^5: "
      f"seed {x0}, length {alt}, gaps {gaps}")
print(f"       interior 3-payments {paid} == odd->even transitions {trans}")

# ---------------------------------------------------------------- H
print("\n== H: creature discipline (q = 2^27 - 3^17) ==")
q = 2**27 - 3**17
check(q == 5077565, "q value wrong")


def factor(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


print(f"  q = {q} = {factor(q)}   (q = 2 mod 3: {q % 3 == 2})")
# The word (1023, 17, 10): ONE anchor block per period — mantissa m = 1023
# = 2^10 - 1 (equal to its word functional), depth d = 17, gap g = 10.
# Anchor value in 3x+q coordinates: x* = 2^17 * 1023 - q.
m_c, d_c, g_c = 1023, 17, 10
x_star = (m_c << d_c) - q
check(x_star == 3**17 - 2**17, "creature anchor value is not 3^17 - 2^17")
x, odd_steps, even_steps = x_star, 0, 0
for i in range(27):
    if x % 2 == 1:
        check(v2(x + q) == d_c - i if i < d_c else True,
              f"creature run law fails at step {i}")
        x = (3 * x + q) // 2
        odd_steps += 1
    else:
        x //= 2
        even_steps += 1
check(x == x_star, "creature cycle does not close after 27 shortcut steps")
check((odd_steps, even_steps) == (17, 10), "creature word shape wrong")
print(f"  cycle closes: 27 shortcut steps from x* = 2^17*1023 - q = {x_star}, "
      f"{odd_steps} odd + {even_steps} even — the word (1023, 17, 10)")
# The single q-hop of the cycle: (d, m) = (17, 1023) -> itself with gap 10.
lhs = m_c * (1 << (d_c + g_c))
rhs = 3**d_c * m_c + q * ((1 << g_c) - 1)
check(lhs == rhs, "creature q-hop identity fails")
check(v2(3**d_c * m_c - q) == g_c, "creature gap is not 10")
print(f"  q-THEOREM-U self-hop exact: 1023*2^27 = 3^17*1023 + q*(2^10 - 1)")
# q-covariant mod-3 landing law: gap 10 even => 3 | m'. m' = 1023 = 3*341.
check(m_c % 3 == 0, "creature even-gap handoff fails (3 must divide m')")
print(f"  q-covariant even-gap handoff holds: 3 | m' = 1023")
# The creature's hop is EXACTLY SATURATED in the naive 3x+1 carrier:
e = gcd(m_c, m_c)
check(e == (1 << g_c) - 1, "creature hop is not exactly saturated")
print(f"  gcd(m, m') = {e} = 2^10 - 1: the creature's unique hop is EXACTLY")
print(f"  SATURATED — naive novelty (2^g - 1)/gcd = {((1 << g_c) - 1) // e}; the")
print(f"  saturated coset m = 0 (mod 2^g - 1) is inhabited by a genuine cycle")
print(f"  of 3x + q — no congruence display may force novelty > 1 across it.")

print()
print("RESULT " + ("GREEN — all exact checks pass, zero failures"
                   if FAIL == 0 else f"RED — {FAIL} failures"))
sys.exit(0 if FAIL == 0 else 1)
