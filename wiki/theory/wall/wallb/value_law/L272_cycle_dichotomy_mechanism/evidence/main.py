#!/usr/bin/env python3
"""Evidence for L272 (cycle dichotomy mechanism).

What this checks
----------------
1.  Consequence A ground truth (window-free): the 11 frontier
    rungs at q = 3 (five at c = +1, six at c = -1) all map to the
    anchor in one T_c step, and T_c(1) = 1 at both signs -- the
    forward orbit of any rung u != 1 is u, 1, 1, ... and never
    returns to u.
2.  M0 off-cycle census (corroboration): every enumerated chain
    into the 11 rungs (r <= 7, E <= 30 in full mode; 46,925
    chains) is SIMPLE -- zero state revisits.
3.  M0 anchor side: over all INTO-1 chains (r <= 7, E <= 26 in
    full mode; 4,106 chains) every revisiting chain revisits ONLY
    the state 1 and rides the 1-loop (all letters equal s from
    the first occurrence of 1 in forward time onward); revisiting
    chains exist (the dichotomy is not vacuous).
4.  Negative control: a synthetic state sequence with a
    non-anchor revisit is flagged by the same scan logic.
5.  M1 rung-price identity: among odd q <= 31, c = +-1, exactly
    eight pairs are loop-admitting (q + c = 2^s), including
    composite q = 15; at each the anchor self-loops with letter
    exactly s = v_2(q + c); at no non-admitting pair does the
    anchor self-loop.
6.  The -s witness at (3, +1), r = 2: the rung bid is
    e_5 + B~_5(2) = 4 + 5 = 9 and E_fail(2) = 7 = 9 - s, NOT
    9 - s(r + 1) = 3.
7.  B_1(r) = s r at q = 3, r <= 10, both signs, with the budget
    cap sound (cap = s * 10, and the enumerated minimum lies
    within it); the all-s ride word realizes at every depth.
8.  Even-letter lemma: for e <= 30, (2^e - 1)/3 is an odd integer
    iff e is even (and e >= 2); every anchor-adjacent letter in
    the c = +1 INTO-1 census is even.
9.  The r = 5 sub-2r kill at c = +1: E <= 7 is impossible
    (2^E < 3^5 = 243), E = 8 forces rho = 13 below the exponent
    floor 211, and E = 9 (rho = 269) dies by exhaustive
    partial-sum analysis: 27 2^a + 9 2^b + 3 2^c + 2^d = 188 has
    NO solution with 1 <= a < b < c < d.
10. M1-G at the eight admitting pairs (e <= 30): the
    T_c-predecessors of 1 are exactly {(2^e - c)/q : 2^e == c
    (mod q)} (verified against an independent value-side search,
    all odd), the anchor-adjacent letter set is exactly the class
    e == s (mod ord_q(2)), the minimum s is attained uniquely by
    the loop edge v = 1, the first proper entry sits exactly at
    s + ord_q(2), and B_1(r) = s r holds in-window (r <= 3,
    budget cap 3s) at every pair.
11. M1-G controls: at (5, +1) the class is e == 0 (mod 4) with
    minimal entry (4, 3) a proper rung -- 3 is the 2-cycle
    partner (T(1) = 3 letter 1, T(3) = 1 letter 4) and the
    anchor does not self-loop; at (7, -1) the subgroup <2> mod 7
    is {1, 2, 4}, -1 is not in it, and the anchor letter set is
    EMPTY (e <= 30).
12. M2 pigeonhole floor E >= s (r - (|S| - 1)) on every INTO-1
    chain of check 3 with S the chain's own states; the corrupted
    floor mu = s + 1 is violated by every pure loop ride
    r = 2..10, both signs: 18/18 probes bite.
13. Cycle inventory at q = 3 (exhaustive odd minima <= 10^5 in
    full mode; orbit caps 10^15 in value, 3000 steps): c = +1 has
    EXACTLY the 1-loop with letter 2; c = -1 exactly the 1-loop
    (letter 1), the 2-cycle {5, 7} (letters 1, 2), and the
    7-state 17-cycle with letter sum 11; zero aborts, both signs.
14. q = 21 abort contrast: 21 + c is a 2-power at neither sign,
    and the same census aborts on thousands of minima per sign
    (full mode pins the sweep <= 2 x 10^4: 9,170 at c = +1,
    9,165 at c = -1) -- the zero-abort property of check 13 is
    admitting-specific.
15. On-cycle contrast: ride-append B_u(r + L) <= B_u(r) + Sigma
    on every dual-window-certified cell for u = 5, 7 at (3, -1)
    (L = 2, Sigma = 3) and the anchor u = 1 at (5, +1) (L = 2,
    Sigma = 5); the certified tables pin to B_5 = 2, 3, 5, 6, 8,
    ... and B_7 = 1, 3, 4, 6, 7, ... with alternating dB (1, 2)
    resp. (2, 1) of period sum 3 from onset 0, and
    B_1 = 4, 5, 9, 10, 14, 15, 19, 20 at (5, +1) with dB
    (1, 4) of period sum 5 from onset 0.
16. The block law as spine arithmetic: prepending the anchor-ride
    prefix (4, 1) to ANY realized (5, +1) INTO-1 word keeps it
    realized, adds depth 2 and budget 5, and transforms
    rho'' = 25 rho + 7 2^E exactly (checked on every enumerated
    word E <= 14, plus the empty-word base 7 = 25*0 + 7*2^0).

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~1.1 s (--quick: censuses at r <= 5, E <= 24/22,
inventory minima <= 10^4, q = 21 sweep <= 4 x 10^3 -- count pins
skipped), ~1.2 s (default = full fences as stated per check).
"""

from __future__ import annotations

import sys
from typing import Any

from tools import Checker, evidence_parser


def v2(n: Any) -> Any:
    """Compute v2."""
    n = abs(int(n))
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def ord2_mod(m: Any) -> Any:
    """Compute ord2 mod."""
    d, x = 1, 2 % m
    while x != 1:
        x = (2 * x) % m
        d += 1
    return d


def T_map(q: Any, c: Any, u: Any) -> Any:
    """Full-extraction odd map T_c: (image, letter)."""
    m = q * u + c
    e = v2(m)
    return m >> e, e


def loop_letter(q: Any, c: Any) -> Any:
    """Compute loop letter."""
    m = q + c
    return v2(m) if m == (1 << v2(m)) else None


def rungs(q: Any, c: Any, f_max: Any) -> Any:
    """Non-leaf anchor preimages of 1: [(u, e_u)] with q u + c = 2^{e_u}, u odd != 1, q not dividing u."""
    out = []
    for f in range(1, f_max + 1):
        num = (1 << f) - c
        if num % q:
            continue
        u = num // q
        if u == 1 or u % 2 == 0 or u % q == 0:
            continue
        out.append((u, f))
    return out


def enum_words(q: Any, c: Any, r_max: Any, e_max: Any, anchor: Any = 1) -> Any:
    """All realized backward-walk words from `anchor` (walk order, depths 1..r_max, budget <= e_max): {word: (r, E, rho, deep)}; the INTO-u margin identity is asserted at every node."""
    out = {}
    stack = [(anchor, 0, 0, 0, ())]
    while stack:
        v, r, E, rho, w = stack.pop()
        if r >= r_max:
            continue
        for e in range(1, e_max - E + 1):
            num = (1 << e) * v - c
            if num <= 0 or num % q:
                continue
            nv = num // q
            if nv % 2 == 0:
                continue
            nrho = q**r + (1 << e) * rho
            if not (q ** (r + 1) * nv == (1 << (E + e)) * anchor - c * nrho):
                raise AssertionError(
                    'check failed: q ** (r + 1) * nv == (1 << (E + e)) * anchor - c * nrho'
                )
            out[(*w, e)] = (r + 1, E + e, nrho, nv)
            stack.append((nv, r + 1, E + e, nrho, (*w, e)))
    return out


def states_of(q: Any, c: Any, word: Any, anchor: Any) -> Any:
    """Walk-order state list [anchor, v_1, ..., v_r]; reversed it is the forward T_c-orbit (deep end first)."""
    seq, v = [anchor], anchor
    for e in word:
        v = ((1 << e) * v - c) // q
        seq.append(v)
    return seq


def loop_ride_scan(seq_walk: Any, word: Any, s: Any) -> Any:
    """M0 dichotomy scan on one chain: returns (revisits, ok) -- ok iff the repeated-state set is exactly {1} and, reading forward (deep end first), every letter from the first occurrence of 1 onward equals s."""
    if len(set(seq_walk)) == len(seq_walk):
        return False, True
    rep = {x for x in seq_walk if seq_walk.count(x) > 1}
    fwd_states = list(reversed(seq_walk))
    fwd_letters = list(reversed(word))
    i1 = fwd_states.index(1)
    return True, rep == {1} and all(e == s for e in fwd_letters[i1:])


def replay_rho(q: Any, c: Any, word: Any, anchor: Any = 1) -> Any:
    """Replay a walk word; (realized, E, rho) with rho by the same recursion as enum_words."""
    v, E, rho = anchor, 0, 0
    for r, e in enumerate(word):
        num = (1 << e) * v - c
        if num <= 0 or num % q:
            return False, None, None
        v = num // q
        if v % 2 == 0:
            return False, None, None
        rho = q**r + (1 << e) * rho
        E += e
    return True, E, rho


def b_table(q: Any, c: Any, u: Any, r_max: Any, e_max: Any) -> Any:
    """{r: B_u(r)} = min budget per depth over realized words."""
    B = {}
    stack = [(u, 0, 0)]
    while stack:
        v, r, E = stack.pop()
        if r >= r_max:
            continue
        for e in range(1, e_max - E + 1):
            num = (1 << e) * v - c
            if num <= 0 or num % q:
                continue
            nv = num // q
            if nv % 2 == 0:
                continue
            if r + 1 not in B or E + e < B[r + 1]:
                B[r + 1] = E + e
            stack.append((nv, r + 1, E + e))
    return B


def cycle_min_inventory(
    q: Any, c: Any, x_max: Any, val_cap: Any = 10**15, step_cap: Any = 3000
) -> Any:
    """All T_c-cycle minima <= x_max (odd x is a cycle minimum iff its forward orbit returns to x without dipping below x); orbits exceeding a cap abort.

    {min: (states, letters)}, aborts.
    """
    found, aborts = {}, 0
    for x in range(1, x_max + 1, 2):
        y, steps = x, 0
        while True:
            y, _e = T_map(q, c, y)
            steps += 1
            if y == x:
                states, letters, z = [x], [], x
                while True:
                    nz, ee = T_map(q, c, z)
                    letters.append(ee)
                    if nz == x:
                        break
                    states.append(nz)
                    z = nz
                found[x] = (states, letters)
                break
            if y < x:
                break
            if y > val_cap or steps > step_cap:
                aborts += 1
                break
    return found, aborts


# -------------------------------------------------------------- main

arguments = evidence_parser(
    'Verify L272: Consequence A ground truth, the M0 revisit '
    'censuses with a synthetic control, the M1 rung-price identity '
    'and its certified B_1 = s r legs, the even-letter lemma and '
    'the r = 5 partial-sum kill, M1-G with its controls, the M2 '
    'pigeonhole floor with a corrupted control, the q = 3 cycle '
    'inventory with the q = 21 abort contrast, the on-cycle '
    'ride-append tables, and the block law as spine arithmetic.'
).parse_args()
checker = Checker()

QUICK = arguments.quick
R_MAX = 5 if QUICK else 7  # census depth
E_OFF = 24 if QUICK else 30  # off-cycle (into-rung) budget
E_ANC = 22 if QUICK else 26  # anchor-side (INTO-1) budget
X_INV = 10**4 if QUICK else 10**5  # q = 3 inventory sweep
X_21 = 4 * 10**3 if QUICK else 2 * 10**4  # q = 21 sweep

S = {1: 2, -1: 1}
R3 = {1: rungs(3, 1, 16), -1: rungs(3, -1, 19)}

# 1. Consequence A ground truth, window-free
ca_ok = all(T_map(3, c, 1) == (1, S[c]) for c in (1, -1))
for c in (1, -1):
    for u, f in R3[c]:
        img, e = T_map(3, c, u)
        ca_ok &= img == 1 and e == f and u != 1
checker.check(
    'Consequence A ground truth: the 11 rungs (5 at c = +1, 6 at '
    'c = -1) all satisfy T_c(u) = 1 with letter e_u, and '
    'T_c(1) = 1 with letter s at both signs -- rung forward '
    'orbits are u, 1, 1, ... and never return',
    ca_ok and len(R3[1]) == 5 and len(R3[-1]) == 6,
)

# 2. M0 off-cycle census: zero revisits into the 11 rungs
n_off, off_bad = 0, 0
for c in (1, -1):
    for u, _f in R3[c]:
        W = enum_words(3, c, R_MAX, E_OFF, anchor=u)
        for w in W:
            n_off += 1
            seq = states_of(3, c, w, u)
            if len(set(seq)) != len(seq):
                off_bad += 1
checker.check(
    f'M0 off-cycle census: zero state revisits over all {n_off} '
    f'enumerated chains into the 11 rungs (r <= {R_MAX}, '
    f'E <= {E_OFF}, both signs)' + ('' if QUICK else '; chain count = 46,925 exactly'),
    off_bad == 0 and (n_off == 46925 or QUICK),
)

# 3. M0 anchor side: revisits ride the 1-loop only
ANCH = {}
n_anch = n_rev = anch_bad = 0
for c in (1, -1):
    ANCH[c] = enum_words(3, c, R_MAX, E_ANC, anchor=1)
    for w in ANCH[c]:
        n_anch += 1
        seq = states_of(3, c, w, 1)
        rev, ok = loop_ride_scan(seq, w, S[c])
        n_rev += rev
        anch_bad += not ok
checker.check(
    f'M0 anchor side: over all {n_anch} INTO-1 chains '
    f'(r <= {R_MAX}, E <= {E_ANC}, both signs) every revisiting '
    f'chain ({n_rev} of them) revisits ONLY state 1 and rides the '
    '1-loop (letters s from the first forward occurrence of 1 on)'
    + ('' if QUICK else '; chain count = 4,106 exactly'),
    anch_bad == 0 and n_rev > 0 and (n_anch == 4106 or QUICK),
)

# 4. synthetic non-anchor revisit is flagged
rev, ok = loop_ride_scan([1, 7, 11, 7], (2, 1, 3), 2)
checker.check(
    'negative control: a synthetic chain revisiting the '
    'non-anchor state 7 is flagged by the M0 scan logic',
    rev and not ok,
)

# 5. M1 rung-price identity over odd q <= 31
ADM = []
m1_ok = True
for q in range(3, 32, 2):
    for c in (1, -1):
        s = loop_letter(q, c)
        img, e = T_map(q, c, 1)
        if s is not None:
            ADM.append((q, c, s))
            m1_ok &= q + c == (1 << s) and img == 1 and e == s
        else:
            m1_ok &= img != 1
checker.check(
    'M1 rung-price identity: exactly eight loop-admitting pairs '
    'with odd q <= 31 -- (3, +-1), (5, -1), (7, +1), (9, -1), '
    '(15, +1), (17, -1), (31, +1), composite q = 15 included -- '
    'each with q + c = 2^s and the anchor self-looping at letter '
    'exactly s = v_2(q + c); no non-admitting anchor self-loops',
    m1_ok
    and [(q, c) for q, c, s in ADM]
    == [(3, 1), (3, -1), (5, -1), (7, 1), (9, -1), (15, 1), (17, -1), (31, 1)],
)

# 6. the -s witness at (3, +1), r = 2
W1 = enum_words(3, 1, 3, 14, anchor=1)
mu = {}
for _w, (r, E, rho, _deep) in W1.items():
    if (r, E) not in mu or rho < mu[(r, E)]:
        mu[(r, E)] = rho
ef2 = None
for E in sorted(E for (r, E) in mu if r == 2):
    if mu.get((3, E + 2)) != 3 * mu[(2, E)] + (1 << E):
        ef2 = E
        break
bt = None
for _w, (r, E, _rho, _deep) in enum_words(3, 1, 2, 12, anchor=5).items():
    if r == 2 and (2, 4 + E - 2) in mu and (bt is None or bt > E):
        bt = E
checker.check(
    'the -s witness at (3, +1), r = 2: rung bid e_5 + B~_5(2) = '
    '4 + 5 = 9 and E_fail(2) = 7 = 9 - s, not 9 - s(r + 1) = 3',
    bt == 5 and ef2 == 7 and ef2 == (4 + bt) - 2 and ef2 != (4 + bt) - 2 * 3,
)

# 7. B_1(r) = s r, r <= 10, both signs, cap-sound
b1_ok = True
for c in (1, -1):
    s = S[c]
    cap = 10 * s
    B = b_table(3, c, 1, 10, cap)
    b1_ok &= all(B.get(r) == s * r for r in range(1, 11))
    b1_ok &= all(s * r <= cap for r in range(1, 11))  # cap soundness
    b1_ok &= replay_rho(3, c, (s,) * 10)[0]  # all-s ride
checker.check(
    'B_1(r) = s r at q = 3, r = 1..10 both signs (c = +1: 2, 4, '
    '..., 20 under cap 20; c = -1: 1, 2, ..., 10 under cap 10; '
    'the enumerated minimum lies within the cap, so it is the '
    'true minimum); the all-s ride realizes at every depth',
    b1_ok,
)

# 8. even-letter lemma
alg_ok = True
for e in range(1, 31):
    num = (1 << e) - 1
    hit = num % 3 == 0 and (num // 3) % 2 == 1
    alg_ok &= hit == (e % 2 == 0 and e >= 2)
cen_ok = all(w[0] % 2 == 0 for w in ANCH[1])
checker.check(
    'even-letter lemma: (2^e - 1)/3 is an odd integer iff e is '
    'even (e <= 30 sweep; forces e >= 2), and every '
    'anchor-adjacent letter in the c = +1 INTO-1 census is even',
    alg_ok and cen_ok,
)

# 9. the r = 5 sub-2r kill at c = +1
lo_ok = all((1 << E) < 243 for E in range(8))  # E <= 7
floor211 = 81 + 27 * 2 + 9 * 4 + 3 * 8 + 16  # minimal tuple
e8_ok = (1 << 8) - 243 == 13 and 13 < floor211 == 211  # E = 8
sols = [
    (a, b, cc, d)
    for a in range(1, 10)
    for b in range(a + 1, 10)
    for cc in range(b + 1, 10)
    for d in range(cc + 1, 10)
    if 27 * 2**a + 9 * 2**b + 3 * 2**cc + 2**d == 188
]
checker.check(
    'r = 5 sub-2r kill at c = +1: E <= 7 impossible (2^E < 3^5 = '
    '243), E = 8 forces rho = 13 < 211 (the strictly-increasing '
    'exponent floor), and E = 9 (rho = 269) has NO decomposition '
    '27 2^a + 9 2^b + 3 2^c + 2^d = 188 with 1 <= a < b < c < d',
    lo_ok and e8_ok and sols == [],
)

# 10. M1-G at the eight admitting pairs
m1g_ok = True
for q, c, s in ADM:
    ordq = ord2_mod(q)
    lets = [e for e in range(1, 31) if pow(2, e, q) == c % q]
    preds_formula = {((1 << e) - c) // q for e in lets}
    # independent value-side search: odd v with q v + c a 2-power
    v_cap = ((1 << 30) - c) // q
    preds_value = set()
    v = 1
    while v <= v_cap:
        m = q * v + c
        if m == (1 << v2(m)):
            preds_value.add(v)
        v += 2
        if v > 10**6:  # value-side sweep bound; formula side
            break  # is checked in full via the letter list
    m1g_ok &= all(u % 2 == 1 for u in preds_formula)
    m1g_ok &= preds_value == {u for u in preds_formula if u <= min(10**6, v_cap)}
    m1g_ok &= lets == list(range(s, 31, ordq))  # class e == s mod ord
    m1g_ok &= min(lets) == s and ((1 << s) - c) // q == 1
    proper = [e for e in lets if e > s]
    m1g_ok &= proper[0] == s + ordq and ((1 << proper[0]) - c) // q >= 3
    Bq = b_table(q, c, 1, 3, 3 * s)
    m1g_ok &= all(Bq.get(r) == s * r for r in (1, 2, 3))
checker.check(
    'M1-G at all 8 admitting pairs (e <= 30): predecessors of 1 '
    'are exactly {(2^e - c)/q : 2^e == c mod q} (independent '
    'value-side search agrees; all odd), the letter set is '
    'exactly the class e == s (mod ord_q(2)), min s uniquely at '
    'the loop edge v = 1, first proper entry exactly at '
    's + ord_q(2) with v >= 3, and B_1(r) = s r in-window '
    '(r <= 3, cap 3s) at every pair',
    m1g_ok,
)

# 11. M1-G controls: (5, +1) proper-rung minimum, (7, -1) empty
lets5 = [e for e in range(1, 31) if pow(2, e, 5) == 1]
c5_ok = (
    loop_letter(5, 1) is None
    and lets5 == list(range(4, 31, 4))
    and ((1 << 4) - 1) // 5 == 3
    and T_map(5, 1, 1) == (3, 1)
    and T_map(5, 1, 3) == (1, 4)
)
sub7 = {pow(2, k, 7) for k in range(1, 4)}
c7_ok = (
    ord2_mod(7) == 3
    and sub7 == {1, 2, 4}
    and 6 not in sub7
    and [e for e in range(1, 31) if pow(2, e, 7) == 6] == []
)
checker.check(
    'M1-G controls: (5, +1) letters are e == 0 (mod 4) with '
    'minimal entry (4, 3) a proper rung and {1, 3} the anchor '
    '2-cycle (T(1) = 3 letter 1, T(3) = 1 letter 4, no '
    'self-loop); (7, -1) has <2> = {1, 2, 4} mod 7, -1 outside, '
    'and an EMPTY anchor letter set (e <= 30)',
    c5_ok and c7_ok,
)

# 12. M2 pigeonhole floor + corrupted control
m2_ok, n_m2 = True, 0
for c in (1, -1):
    s = S[c]
    for w, (r, E, _rho, _deep) in ANCH[c].items():
        n_m2 += 1
        seq = states_of(3, c, w, 1)
        m2_ok &= s * (r - (len(set(seq)) - 1)) <= E
bites = 0
for c in (1, -1):
    s = S[c]
    for r in range(2, 11):
        E = s * r  # the pure loop ride, S = {1}
        bites += (s + 1) * (r - 0) > E
checker.check(
    f'M2 pigeonhole floor E >= s (r - (|S| - 1)) on all {n_m2} '
    "INTO-1 chains (S = the chain's own states, mu = s); the "
    'corrupted floor mu = s + 1 is violated by every pure loop '
    'ride r = 2..10, both signs: 18/18 probes bite',
    m2_ok and n_m2 == n_anch and bites == 18,
)

# 13. cycle inventory at q = 3
inv, ab = {}, {}
for c in (1, -1):
    inv[c], ab[c] = cycle_min_inventory(3, c, X_INV)
i17 = inv[-1].get(17)
inv_ok = (
    set(inv[1]) == {1}
    and inv[1][1] == ([1], [2])
    and set(inv[-1]) == {1, 5, 17}
    and inv[-1][1] == ([1], [1])
    and inv[-1][5] == ([5, 7], [1, 2])
    and i17 is not None
    and len(i17[0]) == 7
    and sum(i17[1]) == 11
    and ab == {1: 0, -1: 0}
)
checker.check(
    f'cycle inventory at q = 3 (exhaustive odd minima <= {X_INV}, '
    'caps 10^15 value / 3000 steps, ZERO aborts both signs): '
    'c = +1 exactly the 1-loop (letter 2); c = -1 exactly the '
    '1-loop (letter 1), the 2-cycle {5, 7} (letters 1, 2), and '
    'the 7-state 17-cycle with letter sum 11 -- three cycles '
    'versus one',
    inv_ok,
)

# 14. q = 21 abort contrast
inv21, ab21 = {}, {}
for c in (1, -1):
    inv21[c], ab21[c] = cycle_min_inventory(21, c, X_21)
c21_ok = (
    loop_letter(21, 1) is None
    and loop_letter(21, -1) is None
    and ab21[1] > 0
    and ab21[-1] > 0
)
if not QUICK:
    c21_ok &= ab21 == {1: 9170, -1: 9165}
checker.check(
    'q = 21 abort contrast: admitting at neither sign (22 and 20 '
    f'are not 2-powers), and the census over minima <= {X_21} '
    'aborts on thousands of minima per sign'
    + ('' if QUICK else ' (9,170 at c = +1, 9,165 at c = -1)')
    + ' -- the zero-abort property is admitting-specific',
    c21_ok,
)

# 15. on-cycle contrast: ride-append + certified table pins
RIDE = [(3, -1, 5, 3, 12), (3, -1, 7, 3, 12), (5, 1, 1, 5, 8)]
B_PIN = {
    (3, -1, 5): [2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17, 18],
    (3, -1, 7): [1, 3, 4, 6, 7, 9, 10, 12, 13, 15, 16, 18],
    (5, 1, 1): [4, 5, 9, 10, 14, 15, 19, 20],
}
DB_PIN = {(3, -1, 5): (1, 2), (3, -1, 7): (2, 1), (5, 1, 1): (1, 4)}
ride_ok = True
for q, c, u, sigma, r_hi in RIDE:
    B24 = b_table(q, c, u, r_hi, 24)
    B20 = b_table(q, c, u, r_hi, 20)
    cert = sorted(r for r in B24 if r in B20 and B24[r] == B20[r])
    ride_ok &= cert == list(range(1, len(cert) + 1))
    vals = [B24[r] for r in cert]
    ride_ok &= vals == B_PIN[(q, c, u)][: len(cert)] and len(cert) >= (
        8 if q == 5 else 10
    )
    db = [vals[i + 1] - vals[i] for i in range(len(vals) - 1)]
    d0, d1 = DB_PIN[(q, c, u)]
    ride_ok &= all(d == (d0 if i % 2 == 0 else d1) for i, d in enumerate(db))  # onset 0
    ride_ok &= d0 + d1 == sigma  # period sum
    ride_ok &= all(
        B24[r + 2] <= B24[r] + sigma for r in cert if r + 2 in cert
    )  # ride-append
checker.check(
    'on-cycle contrast: dual-window (budgets 24 vs 20) certified '
    'tables pin to B_5 = 2, 3, 5, 6, 8, ... and B_7 = 1, 3, 4, '
    '6, 7, ... at (3, -1) with alternating dB (1, 2) resp. '
    '(2, 1) of period sum 3 = Sigma from onset 0, and B_1 = 4, '
    '5, 9, 10, 14, 15, 19, 20 at (5, +1) with dB (1, 4) of '
    'period sum 5 = Sigma; ride-append B_u(r + 2) <= B_u(r) + '
    'Sigma holds on every certified cell',
    ride_ok,
)

# 16. the block law as spine arithmetic at (5, +1)
blk_ok = replay_rho(5, 1, (4, 1)) == (True, 5, 7)  # 7 = 25*0 + 7*1
n_blk = 0
for w, (_r, E, rho, _deep) in enum_words(5, 1, 5, 14, anchor=1).items():
    n_blk += 1
    ok, E2, rho2 = replay_rho(5, 1, (4, 1, *w))
    blk_ok &= ok and E2 == E + 5 and rho2 == 25 * rho + 7 * (1 << E)
checker.check(
    f'block law as spine arithmetic: prepending the anchor-ride '
    f'prefix (4, 1) to every enumerated (5, +1) INTO-1 word '
    f'(E <= 14; {n_blk} words) keeps it realized, adds depth 2 '
    "and budget 5, and transforms rho'' = 25 rho + 7 2^E "
    'exactly (empty-word base included)',
    blk_ok and n_blk > 0,
)

sys.exit(checker.finish())
