#!/usr/bin/env python3
"""L333 attack leg A: independent reproduction of the battery core.

Own machinery (backward BFS, forward letter reader, chain enumerator,
shortcut map); nothing from the evidence estate.

What this checks (exit 0 iff all pass):
  1. P1: the loop identity 2^{v_2(3+c)} = 3 + c at both signs, its
     swapped failures (3+1 != 2^1, 3-1 != 2^2), and the fresh-BFS
     diagonals B_1^+(r) = 2r, B_1^-(r) = r at every r <= 8 under
     budget 3r + 4.
  2. P2: theorem W1's three clauses under the true germ read
     d = v_2(v_0 + c) on the full forward sweep (r = 6, odd
     v_0 <= 2001, both signs, letters/rho recomputed from scratch),
     and the two pole-crossing swap witnesses: c = +1, v_0 = 1 has
     rho = 3367 against the swapped-(a) prediction 665; c = -1,
     v_0 = 1 rides at rho = 665 = bar_3(6) while the swapped read
     demands the clause-(b) floor 1087.
  3. P3: (2x - c)/3 = x exactly at x = -c and not at x = +c (exact
     rationals); the anchor letter-1 self-ride exists at c = -1 (12
     steps) and has no letter-1 preimage at c = +1; the backward
     letter-1 ray 377 -> 251 -> 167 -> 111 (c = +1) with mod-3 death
     at 111 (no preimage at any letter e < 30).
  4. P4: the three W2/W3 displays hold on EVERY enumerated INTO-1
     chain of M_+ (r <= 5, E <= 2r + 6); verbatim transport to M_-
     fails first at r = 2, v_0 = 1, word (1, 1) with 18 > 8; the
     own-shift version fails at r = 2, v_0 = 11 (90 > 68); B = 1
     sharpness re-attained at the (2, 4) root chain (rho = 7); the
     twin diagonal 1^r violates the positivity cap at r = 2..5.
  5. N1: the depth-k parity-word map is a bijection on residues mod
     2^k for k <= 10 at both signs, and the conclusion object is
     sign-identical (BLIND).
  6. Cleaning shifts: b(q, c) = c/(q - 2) linearizes the halved odd
     branch exactly (q in {3, 5}, both signs, odd x < 400), the four
     values are distinct, and no shift cleans both branches.

Runtime ~5 s. Deterministic, stdlib only.
"""

import sys
from fractions import Fraction


def v2(n):
    return (n & -n).bit_length() - 1


def bar3(r):
    return 3 ** r - 2 ** r


def preds(u, c, max_e):
    out = []
    for e in range(1, max_e + 1):
        t = u * (1 << e) - c
        if t % 3 == 0 and t // 3 >= 1 and (t // 3) % 2 == 1:
            out.append((t // 3, e))
    return out


def b1(r, c, budget):
    frontier = {1: 0}
    for _ in range(r):
        nxt = {}
        for u, E in frontier.items():
            for v, e in preds(u, c, budget - E):
                if v not in nxt or E + e < nxt[v]:
                    nxt[v] = E + e
        frontier = nxt
    return min(frontier.values())


def letters_fw(v0, r, c):
    """first r full-extraction letters of v0 under M_{3,c}."""
    out, v = [], v0
    for _ in range(r):
        e = v2(3 * v + c)
        out.append(e)
        v = (3 * v + c) >> e
    return out


def rho_of(word):
    total, E = 0, 0
    r = len(word)
    for j in range(r):
        total += 3 ** (r - 1 - j) * (1 << E)
        E += word[j]
    return total


def into1(r_max, e_slack, c):
    """all INTO-1 chains of M_c with r <= r_max, E <= 2r + e_slack:
    (v0, word, E, rho), loop edges included via the backward walk."""
    out = []

    def rec(u, word_rev, E, r):
        if r > 0:
            w = list(reversed(word_rev))
            out.append((u, w, E, rho_of(w)))
        if r == r_max:
            return
        for v, e in preds(u, c, 2 * (r + 1) + e_slack - E):
            rec(v, word_rev + [e], E + e, r + 1)

    rec(1, [], 0, 0)
    return out


def main():
    failures = 0

    def check(label, ok):
        nonlocal failures
        print(('PASS' if ok else 'FAIL'), label)
        if not ok:
            failures += 1

    # 1. P1
    check('P1 loop identity + swapped failures: 2^v2(3+c) = 3+c both '
          'signs; 3+1 != 2^v2(3-1), 3-1 != 2^v2(3+1)',
          (1 << v2(4)) == 4 and (1 << v2(2)) == 2
          and 4 != (1 << v2(2)) and 2 != (1 << v2(4)))
    check('P1 fresh BFS diagonals at budget 3r+4: B_1^+(r) = 2r and '
          'B_1^-(r) = r, every r <= 8',
          all(b1(r, 1, 3 * r + 4) == 2 * r for r in range(1, 9))
          and all(b1(r, -1, 3 * r + 4) == r for r in range(1, 9)))

    # 2. P2
    ok = True
    for c in (1, -1):
        for v0 in range(1, 2002, 2):
            w = letters_fw(v0, 6, c)
            rh = rho_of(w)
            dv = v0 + c
            d = 99 if dv == 0 else v2(dv)     # pole -> treat as inf
            if d >= 6:
                ok &= rh == bar3(6)
            elif d >= 1:
                floor = bar3(6) + (1 << d) * bar3(6 - d)
                ok &= rh >= floor and v2(rh - bar3(6)) == d
            if rh == bar3(6):
                ok &= d >= 6
    check('P2 W1 clauses (a)/(b)/(c) under the true germ read, '
          'forward sweep r = 6, odd v_0 <= 2001, both signs', ok)
    rho_p1 = rho_of(letters_fw(1, 6, 1))
    rho_m1 = rho_of(letters_fw(1, 6, -1))
    check('P2 pole witnesses: c = +1, v_0 = 1 rho = 3367 vs '
          'swapped-(a) prediction 665; c = -1, v_0 = 1 rho = 665 vs '
          'swapped-(b) floor 1087',
          rho_p1 == 3367 and rho_m1 == 665 == bar3(6)
          and bar3(6) + 2 * bar3(5) == 1087 and 665 < 1087)

    # 3. P3
    for c in (1, -1):
        fx = Fraction(2 * (-c) - c, 3)
        fs = Fraction(2 * c - c, 3)
        check('P3 fixed point x* = -c exact, swapped +c fails '
              '(c = %+d)' % c, fx == -c and fs != c)
    ride, v = True, 1
    for _ in range(12):
        nxt = (v * 2 + 1)
        ride &= nxt % 3 == 0 and (nxt // 3) == v == 1
        v = nxt // 3
    check('P3 letter-1 anchor self-ride at c = -1 (12 steps at 1); '
          'no letter-1 preimage of 1 at c = +1 ((2-1)/3 not integral)',
          ride and (2 - 1) % 3 != 0)
    ray_ok = True
    for a, b in ((377, 251), (251, 167), (167, 111)):
        # backward letter-1 step at c = +1: b = (2a - 1)/3, and the
        # forward step from b is letter-1 back to a
        ray_ok &= 3 * b == 2 * a - 1
        ray_ok &= v2(3 * b + 1) == 1 and (3 * b + 1) >> 1 == a
    check('P3 ray 377 <- 251 <- 167 <- 111 (backward letter-1 ray at '
          'c = +1, forward letter-1 steps re-verified) with mod-3 '
          'death: 111 == 0 mod 3, so 111 2^e - 1 == 2 mod 3 has NO '
          'preimage at any letter e < 30',
          ray_ok and 111 % 3 == 0
          and all((111 * (1 << e) - 1) % 3 != 0 for e in range(1, 30)))

    # 4. P4
    plus = into1(5, 6, 1)
    sharp = False
    # the three displays, exact forms:
    ok1 = ok2 = ok3 = True
    for v0, w, E, rh in plus:
        r = len(w)
        ok1 &= 3 ** r * (v0 + 1) <= (1 << E) + 2 ** r
        ok2 &= (1 << E) >= 2 * 3 ** r - 2 ** r
        for B in (1, 2):
            if (1 << E) <= (1 << B) * 3 ** r:
                ok3 &= rh >= bar3(r) + (1 << B) * bar3(r - B)
        if (r, E) == (2, 4) and rh == 7:
            sharp = True
    check('P4 W2/W3 displays on every enumerated INTO-1 chain of M_+ '
          '(r <= 5, E <= 2r+6): positivity cap, cell nonemptiness, '
          'band floor (B in {1,2}); B = 1 sharpness at the (2,4) '
          'root chain rho = 7', ok1 and ok2 and ok3 and sharp)
    minus = into1(5, 6, -1)
    wit = next(((v0, w, E) for v0, w, E, _ in minus
                if len(w) == 2 and v0 == 1 and w == [1, 1]), None)
    check('P4 transport witness: M_- chain r = 2, v_0 = 1, word '
          '(1, 1) violates the verbatim plus cap: 3^2 (1+1) = 18 > '
          '8 = 2^E + 2^r (E = 2)',
          wit is not None and wit[2] == 2 and 9 * 2 > (1 << 2) + 4)
    v11 = next(((v0, w, E) for v0, w, E, _ in minus
                if len(w) == 2 and v0 == 11), None)
    check('P4 own-shift witness at r = 2, v_0 = 11: 3^2 (11 - 1) = '
          '90 > 68 = 2^E + 2^r (E = 6)',
          v11 is not None and v11[2] == 6 and 9 * 10 > (1 << 6) + 4)
    ok_twin = True
    for r in range(2, 6):
        E = r
        # the twin diagonal 1^r: walk its root backward on M_-
        v = 1
        good = True
        for _ in range(r):
            t = v * 2 + 1
            good &= t % 3 == 0
            if not good:
                break
            v = t // 3
        if good:
            ok_twin &= 3 ** r * (v + 1) > (1 << E) + (1 << r)
    check('P4 twin diagonal 1^r violates the positivity cap at '
          'r = 2..5 (where realized on M_-)', ok_twin)

    # 5. N1
    ok_bij = True
    tables = {}
    for c in (1, -1):
        counts = []
        for k in range(1, 11):
            seen = set()
            for x in range(1 << k):
                w, y = 0, x
                for j in range(k):
                    w |= (y & 1) << j
                    y = (3 * y + c) // 2 if y & 1 else y // 2
                seen.add(w)
            counts.append(len(seen))
            ok_bij &= len(seen) == 1 << k
        tables[c] = counts
    check('N1 parity-word map bijective on residues mod 2^k, '
          'k <= 10, both signs; conclusion object sign-identical '
          '(BLIND)', ok_bij and tables[1] == tables[-1])

    # 6. cleaning shifts
    ok_shift = True
    vals = set()
    for q in (3, 5):
        for c in (1, -1):
            b = Fraction(c, q - 2)
            vals.add(b)
            for x in range(1, 400, 2):
                y = x + b
                ok_shift &= Fraction(q * x + c, 2) + b == Fraction(q, 2) * y
            ok_shift &= Fraction(b, 2) != 0   # even branch residual
    check('cleaning shifts b(q, c) = c/(q-2): the halved odd branch '
          'linearizes exactly (q in {3,5}, both signs, odd x < 400), '
          'four distinct values, even-branch residual b/2 != 0',
          ok_shift and len(vals) == 4)

    print('leg A verdict:',
          'BATTERY CORE REPRODUCED' if failures == 0
          else '%d failed' % failures)
    return 0 if failures == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
