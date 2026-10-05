#!/usr/bin/env python3
"""Evidence for L147 (first consumption witnesses).

What this checks
----------------
1. (a) window, c = +1: exhaustive backward-chain enumeration over a
   stated box INCLUDING even roots and sigma_0 = 0 (partial
   extraction at the root), maps (3,+1), (5,+1) plus spot boxes at
   q in {7, 9, 17}: every chain satisfies 2^E v_0 > q^r.
2. (b) window failure, c = -1: the family witness
   (oddpart(q-1), 1) is a backward M_{q,-1}-chain violating the
   window, for every odd q in the sweep; the any-root
   distinct-valued witness (q-1, 1) with sigma_0 = 0 likewise, plus
   the explicit instances (2, 1) at q = 3, (4, 1) at q = 5 and the
   odd-root distinct witness (3, 1) at q = 7.
3. Odd-root distinct-value violation search over M_{q,-1}: on the
   open fiber q in {3, 5, 9, 17} the search box is clean (zero
   violations); at q = 7 the search finds (3, 1).
4. (c) cycle side law: bounded minima scans (drop-below-seed rule,
   step cap, undecided seeds counted) find the known cycles --
   minima {1} for (3,+1), {1, 5, 17} for (3,-1), {1, 13, 17} for
   (5,+1), {1} for (5,-1) -- and on EVERY cycle found the exact
   identity x_0 (2^E - q^r) = c*rho holds with word-determined
   rho > 0, 2^E != q^r, and the side equal to c; no wrong-side
   cycle exists in any scan.
5. q = 7 fence: the r = 1 cycle case of M_{7,-1} is empty (exact,
   all E <= 64), and the bounded scan detects no M_{7,-1}-cycle.
6. (d) swap flips: W true on the plus-side boxes and false at
   every swept q on the minus side (flip at every q); S_cyc flip
   witnessed by the existing minus-side cycles at q = 3 (2 < 3)
   and q = 5 (4 < 5).
7. (e) pad: exact per-factor facts -- (1+x)^3 (1-x)^2 >= 1 on a
   Fraction grid of [0, 1/3] with equality only at 0; the cleared
   form (1-x)^{-1} <= 1 + (3/2)x holds at x = 1/3 and fails just
   above; the unpadded bound fails at the real floor
   w = 3 - 10^-4 (q = 3, v = 3) while the padded bound holds; and
   the whole-chain form P_F^{-1} <= (1 + (3/2)/(qw))^r on every
   enumerated minus-side chain above floors w = 1, 2.

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.2 s (--quick), ~2 s (default = full).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser


def oddpart(n):
    while n % 2 == 0:
        n //= 2
    return n


def v2(n):
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


# ------------------------------------------------------ chain enumeration

def children(v, q, c, smax):
    """All (u, s) with u odd >= 1, q*u + c = 2^s * v, 0 <= s <= smax.
    s = 0 arises only for even v (q*u + c is even for odd u)."""
    out = []
    z = v
    for s in range(0, smax + 1):
        if (z - c) % q == 0:
            u = (z - c) // q
            if u >= 1 and u % 2 == 1:
                out.append((u, s))
        z = z * 2
    return out


def enumerate_chains(q, c, v0max, rmax, smax, odd_roots_only=False):
    """Yield (values [v0..vr], exponents [s0..s_{r-1}]), r >= 1: roots
    v_0 <= v0max (both parities unless odd_roots_only), r <= rmax,
    sigma_j <= smax, sigma_j >= 0 (>= 1 forced at odd nodes)."""
    step = 2 if odd_roots_only else 1
    stack = [([v0], []) for v0 in range(1, v0max + 1, step)]
    while stack:
        vals, sigs = stack.pop()
        if len(vals) - 1 >= 1:
            yield vals, sigs
        if len(vals) - 1 < rmax:
            for (u, s) in children(vals[-1], q, c, smax):
                stack.append((vals + [u], sigs + [s]))


def is_chain(vals, sigs, q, c):
    """Exact chain-condition check."""
    for j in range(len(vals) - 1):
        u = vals[j + 1]
        if u % 2 != 1 or q * u + c != 2 ** sigs[j] * vals[j]:
            return False
    return True


def window_holds(vals, sigs, q):
    return 2 ** sum(sigs) * vals[0] > q ** (len(vals) - 1)


# --------------------------------------------------------------- cycles

def cycle_from(x0, q, c, cap):
    """Forward orbit from x0: return the cycle values if the orbit
    returns to x0, None if it drops below x0 (x0 is no cycle
    minimum), 'cap' if undecided within cap steps."""
    vals = [x0]
    x = x0
    for _ in range(cap):
        x = x // 2 if x % 2 == 0 else q * x + c
        if x < x0:
            return None
        if x == x0:
            return vals
        vals.append(x)
    return 'cap'


def scan_cycles(q, c, bound, cap):
    """All cycles with minimum <= bound detected within the cap,
    plus the count of undecided (capped) seeds."""
    found, capped = [], 0
    for x0 in range(1, bound + 1):
        res = cycle_from(x0, q, c, cap)
        if res == 'cap':
            capped += 1
        elif res is not None:
            found.append(res)
    return found, capped


def cycle_data(cyc, q):
    """(r, E, rho) of a cycle read from its first element: rho by the
    orbit-affine recursion along the cycle word (word-determined)."""
    r = E = 0
    a = e = rho = 0
    for v in cyc:
        if v % 2 == 1:
            rho = q * rho + 2 ** e
            a += 1
            r += 1
        else:
            e += 1
            E += 1
    return r, E, rho


# --------------------------------------------------------------- legs

def check_window(checker, boxes):
    """Leg 1: (a) on plus-side boxes, even roots and sigma_0 = 0
    included."""
    for (q, v0max, rmax, smax) in boxes:
        n, ok = 0, True
        for vals, sigs in enumerate_chains(q, 1, v0max, rmax, smax):
            n += 1
            if not window_holds(vals, sigs, q):
                ok = False
        checker.check(f'(a) window on M_({q},+1): 2^E v0 > q^r on all '
                      f'{n} chains (box v0 <= {v0max} both parities, '
                      f'r <= {rmax}, 0 <= s <= {smax})', ok and n > 0)


def check_failure_witnesses(checker, qmax):
    """Leg 2: (b) family witness and the refinement witnesses."""
    fam = anyroot = True
    for q in range(3, qmax + 1, 2):
        m, k = oddpart(q - 1), v2(q - 1)
        if not (is_chain([m, 1], [k], q, -1) and k >= 1
                and 2 ** k * m == q - 1 < q):
            fam = False
        # any-root distinct witness: (q-1, 1), sigma_0 = 0, root even
        if not (is_chain([q - 1, 1], [0], q, -1) and q - 1 != 1
                and 2 ** 0 * (q - 1) < q):
            anyroot = False
    checker.check(f'(b) family witness (oddpart(q-1), 1) violates the '
                  f'window in M_(q,-1), all odd q <= {qmax}', fam)
    checker.check(f'(b) any-root distinct witness (q-1, 1) with '
                  f'sigma_0 = 0, all odd q <= {qmax}', anyroot)
    checker.check('(b) explicit instances: (2,1) at q = 3 (E = 0), '
                  '(4,1) at q = 5 (E = 0), odd-root distinct (3,1) at '
                  'q = 7 (6 < 7)',
                  is_chain([2, 1], [0], 3, -1) and 2 < 3
                  and is_chain([4, 1], [0], 5, -1) and 4 < 5
                  and is_chain([3, 1], [1], 7, -1) and 6 < 7
                  and 3 % 2 == 1 and 3 != 1)


def check_distinct_search(checker, v0max, rmax, smax):
    """Leg 3: odd-root distinct-value violation search."""
    for q in (3, 5, 9, 17):
        viol = 0
        for vals, sigs in enumerate_chains(q, -1, v0max, rmax, smax,
                                           odd_roots_only=True):
            if (len(set(vals)) == len(vals)
                    and not window_holds(vals, sigs, q)):
                viol += 1
        checker.check(f'(b)(ii) odd-root distinct search clean at '
                      f'q = {q} (box v0 <= {v0max}, r <= {rmax}, '
                      f's <= {smax}): 0 violations', viol == 0)
    found = False
    for vals, sigs in enumerate_chains(7, -1, 101, 3, 6,
                                       odd_roots_only=True):
        if (vals, sigs) == ([3, 1], [1]):
            found = True
    checker.check('(b)(ii) the q = 7 odd-root distinct violation '
                  '(3, 1) is found by the same search', found)


def check_side_law(checker, q3bound, q5bound, cap):
    """Legs 4-5: cycle scans, side law + rho identity on every cycle
    found, q = 7 fence."""
    expected = {(3, 1): [1], (3, -1): [1, 5, 17],
                (5, 1): [1, 13, 17], (5, -1): [1]}
    for (q, c), minima in expected.items():
        bound = q3bound if q == 3 else q5bound
        found, capped = scan_cycles(q, c, bound, cap)
        checker.check(f'(c) ({q},{c:+d}) cycle minima <= {bound} '
                      f'(cap {cap}, {capped} undecided seeds): '
                      f'{[f[0] for f in found]}',
                      [f[0] for f in found] == minima)
        ok = True
        for cyc in found:
            r, E, rho = cycle_data(cyc, q)
            if not (r >= 1 and E >= 1 and rho > 0
                    and cyc[0] * (2 ** E - q ** r) == c * rho
                    and 2 ** E != q ** r
                    and (2 ** E > q ** r) == (c > 0)):
                ok = False
        checker.check(f'(c) ({q},{c:+d}) exact identity '
                      f'x0 (2^E - q^r) = c rho, rho > 0, side = c on '
                      f'every cycle found; no wrong-side cycle', ok)
    # q = 7 fence: x (2^E - 7) = -1 with x >= 1 forces 2^E - 7 = -1
    r1_empty = all(2 ** E - 7 != -1 for E in range(1, 65))
    checker.check('(d) q = 7: the r = 1 cycle case of M_(7,-1) is '
                  'empty (x (2^E - 7) = -1 insoluble, E <= 64)',
                  r1_empty)
    found7, capped7 = scan_cycles(7, -1, q5bound, cap)
    checker.check(f'(d) q = 7: no M_(7,-1)-cycle detected, minima '
                  f'<= {q5bound}, cap {cap} ({capped7} undecided '
                  f'seeds counted, openness honest)', found7 == [])


def check_flips(checker):
    """Leg 6: the certified swap flips."""
    wflip = True
    for q in (3, 5, 7, 9, 17):
        plus_ok = all(window_holds(vals, sigs, q)
                      for vals, sigs in enumerate_chains(q, 1, 21, 3, 5))
        m, k = oddpart(q - 1), v2(q - 1)
        minus_fails = not window_holds([m, 1], [k], q)
        wflip = wflip and plus_ok and minus_fails
    checker.check('(d)1 W flips under the swap: true on plus-side '
                  'boxes, false on the minus side, q in '
                  '{3, 5, 7, 9, 17} (and (b) proves every odd q)',
                  wflip)
    c3 = cycle_from(1, 3, -1, 10)
    c5 = cycle_from(1, 5, -1, 10)
    scyc = (c3 not in (None, 'cap') and c5 not in (None, 'cap'))
    if scyc:
        r3, E3, _ = cycle_data(c3, 3)
        r5, E5, _ = cycle_data(c5, 5)
        scyc = 2 ** E3 < 3 ** r3 and 2 ** E5 < 5 ** r5
    checker.check('(d)2 S_cyc flips at q in {3, 5}: the minus-side '
                  'cycles (1, 2) and (1, 4, 2) exist and sit on the '
                  '2^E < q^r side', scyc)


def check_pad(checker, v0max, rmax, smax):
    """Leg 7: (e) exact pad facts and the whole-chain bound."""
    third = Fraction(1, 3)
    grid_ok = all((1 + x) ** 3 * (1 - x) ** 2 >= 1
                  for x in (Fraction(k, 300) for k in range(0, 101)))
    checker.check('(e) (1+x)^3 (1-x)^2 >= 1 on the Fraction grid '
                  'k/300 of [0, 1/3]; value 256/243 at 1/3',
                  grid_ok
                  and (1 + third) ** 3 * (1 - third) ** 2
                  == Fraction(256, 243))
    x_over = third + Fraction(1, 300)
    cleared_tight = ((1 - third) * (1 + Fraction(3, 2) * third) >= 1
                     and (1 - x_over) * (1 + Fraction(3, 2) * x_over)
                     < 1)
    checker.check('(e) cleared form (1-x)^{-1} <= 1 + (3/2)x holds at '
                  'x = 1/3 and fails just above: the pad constant is '
                  'tied to the floor qw >= 3', cleared_tight)
    w = Fraction(29999, 10000)  # 3 - 10^-4
    x, y = Fraction(1, 9), 1 / (3 * w)
    checker.check('(e) real-floor probe q = 3, v = 3, w = 3 - 10^-4: '
                  'unpadded per-factor bound fails, padded holds',
                  (1 - x) * (1 + y) < 1
                  and (1 - x) * (1 + Fraction(3, 2) * y) > 1)
    for wfloor in (1, 2):
        ok, n = True, 0
        for vals, _ in enumerate_chains(3, -1, v0max, rmax, smax,
                                        odd_roots_only=True):
            if all(v > wfloor for v in vals[1:]):
                n += 1
                pinv = 1
                for vj in vals[1:]:
                    pinv *= Fraction(3 * vj, 3 * vj - 1)
                r = len(vals) - 1
                bound = (1 + Fraction(3, 2) / (3 * wfloor)) ** r
                if pinv > bound:
                    ok = False
        checker.check(f'(e) whole-chain bound P^-1 <= (1 + (3/2)/(qw))^r '
                      f'on {n} M_(3,-1)-chains above floor w = {wfloor}',
                      ok and n > 0)


# --------------------------------------------------------------- main

def main():
    arguments = evidence_parser(
        'Verify L147 (first consumption witnesses): window both '
        'sides, refinement searches, cycle side law, swap flips, '
        'footprint pad.').parse_args()
    quick = arguments.quick
    checker = Checker()
    check_window(checker, boxes=(
        ((3, 21, 4, 5) if quick else (3, 41, 5, 6)),
        ((5, 21, 4, 5) if quick else (5, 41, 5, 6)),
        (7, 15, 3, 5), (9, 15, 3, 5), (17, 15, 3, 5)))
    check_failure_witnesses(checker, qmax=51 if quick else 201)
    check_distinct_search(checker,
                          v0max=101 if quick else 501,
                          rmax=5 if quick else 7,
                          smax=7 if quick else 9)
    check_side_law(checker,
                   q3bound=2000 if quick else 20000,
                   q5bound=500 if quick else 5000,
                   cap=1000 if quick else 2000)
    check_flips(checker)
    check_pad(checker,
              v0max=41 if quick else 101,
              rmax=4 if quick else 5,
              smax=5 if quick else 6)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
