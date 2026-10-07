#!/usr/bin/env python3
"""Evidence for L234 (the wall datum is a point).

Family M_{q,c}: odd x -> (qx + c)/2^{v_2(qx+c)}, q odd >= 3,
c in {+1, -1}. The point is p_{q,c} = -c/q in Z_2, computed below
as an exact residue mod 2^K (K = 200). Everything is exact integer
or Fraction arithmetic; nothing is pinned that the run does not
recompute.

What this checks
----------------
1. COORDINATE IDENTITY: v_2(x - p_{q,c}) = v_2(qx + c) on a grid of
   odd x (positive and negative), q in {3, 5, 7, 9, 11, 13}, both
   signs, at 2-adic precision 2^200.
2. SIGMA-RAY: sigma(x) = 4x + 1 satisfies the exact closed form
   sigma^N(x) = 4^N x + (4^N - 1)/3 (Fraction) and the exact rate
   v_2(sigma^N(x) + 1/3) = 2N + v_2(x + 1/3) (as v_2(3y + 1),
   multiplying by the unit 3).
3. POLE SEPARATION + FORCED FLIP: |p_{q,+1} - p_{q,-1}|_2 = 1/2 at
   every q; the shell S_q = {odd x : v_2(qx+1) = 1} (at q = 3:
   x == 3 mod 4) satisfies e_{q,-1} >= 2 everywhere -- the letter
   flip from geometry alone.
4. K1 TRUTH TABLE: on S_q, B1(+1) holds and B1(-1) fails at every
   q; ALLUP(+1) holds at every q; ALLDN(-1) holds at q = 3 and
   FAILS at every q >= 5 with an explicit e = 2 ascent witness
   (and a descent witness: q >= 5 shells are order-mixed at
   c = -1). Sharp two-sided flip iff q < 4.
5. K2 ANCHORING: the mirror shell (1/2-sphere of p_{q,-1}) carries
   the mirror flip at q = 3 for x > 1 (c = -1 owns e = 1/ascent,
   c = +1 forced e >= 2/descent); x = 1 lies on the mirror shell
   and is the trivial fixed point of both odd steps (fence); the
   conjugated anchoring is covariant: -T_{q,c}(-x) = T_{q,-c}(x)
   on the grid -- no flip.
6. K3 PORT DEPTH ZERO: the letter leg as a static congruence
   (v_2(qx+1) = 1 => v_2(qx-1) >= 2, no dynamics), and the order
   leg as pure arithmetic: (qx+c)/2 > x <=> (q-2)x + c > 0
   (letter-1 ascent, both signs, x >= 3); "(qx-1)/4 < x for all
   x >= 1" <=> q < 4, witnesses both ways.
7. K4 BLIND RECONSTRUCTION: for x = 2^v u - 1 on S_3 (u odd,
   v >= 2), the (3,+1) first exit off the shell equals the closed
   form 3^{v-1} 2 u - 1 (s = v - 1 in-shell letter-1 steps,
   computed WITHOUT running the map) and exceeds the entry; the
   (3,-1) first step has letter >= 2 and descends (x > 1). Both
   confirmed against the dynamics.
8. CALIBRATION: ord_{2^j}(3) = 1, 2, 2, 4, 8, 16 for j = 1..6
   (the first-cell law's depth sequence), and the sigma-phase
   closed form: least N with |sigma^N(x) - p|_2 <= 2^{-j} equals
   max(0, ceil((j - v_0)/2)), v_0 = v_2(x + 1/3).
9. TWIN INVOLUTION: -T_{q,c}(-x) = T_{q,-c}(x) on the grid, and
   the four instance poles p_{3,+-1}, p_{5,+-1} are pairwise
   distinct mod 2^200.
10. ANCHORS ON THE SHELL: every x = 2^t(2w+1) - 1, t >= 2, is odd,
    == 3 mod 4, and has e_{3,+1}(x) = 1 (lies on S_3).
11. TOWER IDENTITY + POINT = CHANNEL: along forward segments of
    M_{q,c}, q in {3, 5, 9}, both signs, q^r y_0 = 2^E y_r - c R(w)
    with R(w) = sum_i q^i 2^{S_i}; R(w) = q^{r-1} P_w(1/q)
    (Fraction), and the alternating form sum_i (-1)^{r-1-i} q^i
    2^{S_i} = q^{r-1} P_w(-1/q) up to the sign (-1)^{r-1} -- the
    X -> -X convention bridge.
12. CLOSED-CHAIN SPECIALIZATION: (2^E - q^r) y_0 = c R(w) on the
    three small cycles: (3,+1) 1 -> 1 (word (2), R = 1), (3,-1)
    1 -> 1 (word (1), R = 1), (5,+1) 1 -> 3 -> 1 (word (1,4),
    R = 7), each replayed from the dynamics.

FENCES, LOUD: nothing 3-adic is checked anywhere (the 3-adic pole
face of the same rational is charted elsewhere); face F2 is checked
only in its pointwise congruence form -- the omega-limit dynamical
context belongs to L29 and is cited, not re-proved; the family-fixed
anchoring of K2 is definitional bookkeeping with no numeric content
(prose only); check 8 verifies the two closed forms in point
coordinates, not the sign-deviation cell data they calibrate
against (that data is L50's clause (2), open there).

--quick shrinks the odd-x grids (~500 vs ~4000 points), the sigma
depth (N <= 8 vs 12), and the segment length (r <= 6 vs 8); every
identity is still checked exactly. Runtime: ~0.2 s quick, ~0.5 s full.
Exit 0 iff all checks pass.
"""

import sys
from fractions import Fraction
from math import ceil

from tools import Checker, evidence_parser

K = 200                       # 2-adic working precision
MOD = 1 << K
QS = (3, 5, 7, 9, 11, 13)     # selector truth-table q range


def v2(n):
    """2-adic valuation of a nonzero integer (any sign)."""
    return ((n & -n).bit_length() - 1)


def pole(q, c):
    """p_{q,c} = -c/q as a residue mod 2^K."""
    return (-c * pow(q, -1, MOD)) % MOD


def letter(q, c, x):
    return v2(q * x + c)


def step(q, c, x):
    y = q * x + c
    return y >> v2(y)


def orbit_word(q, c, x, r):
    """Word and endpoint of r block steps from x."""
    word = []
    for _ in range(r):
        e = letter(q, c, x)
        word.append(e)
        x = step(q, c, x)
    return word, x


def channel(q, word):
    """R(w) = sum_i q^i 2^{S_i}, S_i = e_0 + ... + e_{r-2-i}."""
    r = len(word)
    return sum(q ** i * (1 << sum(word[:r - 1 - i])) for i in range(r))


def main():
    arguments = evidence_parser(
        'L234: the wall datum is a point').parse_args()
    quick = arguments.quick
    checker = Checker()

    xmax = 1001 if quick else 8001       # odd |x| grid bound
    nmax = 8 if quick else 12            # sigma depth
    rmax = 6 if quick else 8             # segment length
    odds = list(range(1, xmax, 2))
    signed_odds = odds + [-x for x in odds]

    # 1. coordinate identity ------------------------------------------
    bad = 0
    for q in QS:
        for c in (1, -1):
            p = pole(q, c)
            for x in signed_odds:
                if v2((x - p) % MOD) != v2(q * x + c):
                    bad += 1
    checker.check(
        f'coordinate identity v_2(x - p) = v_2(qx + c) on '
        f'{len(signed_odds)} odd x, {len(QS)} q, both signs, '
        f'precision 2^{K}', bad == 0)

    # 2. sigma-ray closed form + exact rate ---------------------------
    bad = 0
    for x in odds[:400 if quick else 2000]:
        y, fy = x, Fraction(x)
        for n in range(1, nmax + 1):
            y = 4 * y + 1
            if Fraction(y) != (4 ** n) * fy + Fraction(4 ** n - 1, 3):
                bad += 1
            if v2(3 * y + 1) != 2 * n + v2(3 * x + 1):
                bad += 1
    checker.check(
        f'sigma-ray: sigma^N(x) = 4^N x + (4^N - 1)/3 and '
        f'v_2(sigma^N(x) + 1/3) = 2N + v_2(x + 1/3), N <= {nmax}',
        bad == 0)

    # 3. pole separation + forced letter flip -------------------------
    bad_sep = sum(1 for q in QS
                  if v2((pole(q, 1) - pole(q, -1)) % MOD) != 1)
    bad_flip = 0
    for q in QS:
        for x in odds:
            if letter(q, 1, x) == 1 and letter(q, -1, x) < 2:
                bad_flip += 1
    shell_ok = all((letter(3, 1, x) == 1) == (x % 4 == 3)
                   for x in odds)
    checker.check(
        'pole separation |p+ - p-|_2 = 1/2 at every q; on S_q the '
        'twin letter is >= 2 everywhere; S_3 = odds == 3 mod 4',
        bad_sep == 0 and bad_flip == 0 and shell_ok)

    # 4. K1 truth table ------------------------------------------------
    ok = True
    for q in QS:
        shell = [x for x in odds if letter(q, 1, x) == 1]
        b1_plus = all(letter(q, 1, x) == 1 for x in shell)
        b1_minus_fails = all(letter(q, -1, x) != 1 for x in shell)
        allup_plus = all(step(q, 1, x) > x for x in shell)
        down = [x for x in shell if step(q, -1, x) < x]
        up2 = [x for x in shell
               if letter(q, -1, x) == 2 and step(q, -1, x) > x]
        alldn_minus = len(down) == len(shell)
        if q == 3:
            ok = ok and b1_plus and b1_minus_fails and allup_plus \
                and alldn_minus
        else:
            # q >= 5: order-mixed at c = -1, with an e = 2 ascent
            ok = ok and b1_plus and b1_minus_fails and allup_plus \
                and (not alldn_minus) and len(up2) > 0 and len(down) > 0
    checker.check(
        'K1 table: B1/ALLUP flip at every q, ALLDN(-1) iff q < 4 '
        '(e = 2 ascent + descent witnesses at every q >= 5); sharp '
        'two-sided flip = [q < 4]', ok)

    # 5. K2 anchoring: mirror flip + conjugated covariance -------------
    mirror = [x for x in odds if letter(3, -1, x) == 1 and x > 1]
    mirror_ok = all(
        step(3, -1, x) > x and letter(3, 1, x) >= 2
        and step(3, 1, x) < x for x in mirror if x >= 3)
    fixed_ok = (letter(3, -1, 1) == 1 and step(3, 1, 1) == 1
                and step(3, -1, 1) == 1)
    conj_bad = 0
    for q in QS:
        for c in (1, -1):
            for x in signed_odds[:600 if quick else 4000]:
                if -step(q, c, -x) != step(q, -c, x):
                    conj_bad += 1
    checker.check(
        f'K2: mirror shell carries the mirror flip at q = 3 '
        f'({len(mirror)} points, x > 1), x = 1 is the fixed-point '
        f'fence, and the conjugated anchoring is covariant (no flip)',
        mirror_ok and fixed_ok and conj_bad == 0 and len(mirror) > 0)

    # 6. K3 port depth zero ---------------------------------------------
    static_ok = all(v2(q * x - 1) >= 2
                    for q in QS for x in odds if v2(q * x + 1) == 1)
    order1_ok = all(((q * x + c) // 2 > x) == ((q - 2) * x + c > 0)
                    for q in QS for c in (1, -1) for x in odds
                    if letter(q, c, x) == 1)
    q3_desc = all(4 * x > 3 * x - 1 for x in odds)          # q = 3 side
    wit_ok = all(any((q * x - 1) % 4 == 0 and (q * x - 1) // 4 > x
                     for x in odds) for q in QS if q >= 5)
    checker.check(
        'K3: letter leg is a static congruence, order legs are pure '
        'arithmetic ((q-2)x + c > 0; e = 2 descent iff q < 4, ascent '
        'witnesses at q >= 5) -- no orbit iteration used',
        static_ok and order1_ok and q3_desc and wit_ok)

    # 7. K4 blind reconstruction ---------------------------------------
    bad = 0
    for x in odds:
        if x % 4 != 3:
            continue
        v = v2(x + 1)
        u = (x + 1) >> v
        blind_exit = 3 ** (v - 1) * 2 * u - 1     # no map executed
        y = x
        while y % 4 == 3:                          # now run the map
            y = step(3, 1, y)
        if y != blind_exit or not blind_exit > x:
            bad += 1
        if not (letter(3, -1, x) >= 2 and step(3, -1, x) < x):
            bad += 1
    checker.check(
        'K4: (3,+1) first exit = blind closed form 3^(v-1) 2u - 1 > '
        'entry, (3,-1) first step descends -- flip reproduced from '
        'letters + sign-blind order law, confirmed against dynamics',
        bad == 0)

    # 8. calibration: ord law + sigma-phase ----------------------------
    def ord2j(a, j):
        m, k, t = 1 << j, 1, a % (1 << j)
        while t != 1:
            t = (t * a) % m
            k += 1
        return k
    ord_ok = [ord2j(3, j) for j in range(1, 7)] == [1, 2, 2, 4, 8, 16]
    phase_bad = 0
    for x in odds[:300 if quick else 1500]:
        v0 = v2(3 * x + 1)
        y, n = x, 0
        depth = {0: v0}
        for n in range(1, nmax + 1):
            y = 4 * y + 1 if n > 0 else y
            depth[n] = v2(3 * y + 1)
        for j in range(1, 2 * nmax + 1):
            want = max(0, ceil((j - v0) / 2))
            if want > nmax:
                continue
            got = min(n for n in range(nmax + 1) if depth[n] >= j) \
                if any(depth[n] >= j for n in range(nmax + 1)) else None
            if got != want:
                phase_bad += 1
    checker.check(
        'calibration: ord_{2^j}(3) = 1,2,2,4,8,16 (j = 1..6) and '
        'sigma-phase = max(0, ceil((j - v_0)/2)) exactly',
        ord_ok and phase_bad == 0)

    # 9. twin involution + instance distinctness ------------------------
    conj_ok = all(-step(q, c, -x) == step(q, -c, x)
                  for q in QS for c in (1, -1)
                  for x in signed_odds[:600 if quick else 4000])
    inst = [pole(3, 1), pole(3, -1), pole(5, 1), pole(5, -1)]
    dist_ok = len(set(inst)) == 4
    neg_ok = all((pole(q, 1) + pole(q, -1)) % MOD == 0 for q in QS)
    checker.check(
        'twin: -T_{q,c}(-x) = T_{q,-c}(x) on the grid; p_{q,-c} = '
        '-p_{q,c}; the four instance poles pairwise distinct mod 2^200',
        conj_ok and dist_ok and neg_ok)

    # 10. anchors on the shell ------------------------------------------
    anchor_ok = all(
        (x := (1 << t) * (2 * w + 1) - 1) % 2 == 1 and x % 4 == 3
        and letter(3, 1, x) == 1
        for t in range(2, 9 if quick else 13)
        for w in range(0, 30 if quick else 80))
    checker.check(
        'anchors 2^t(2w+1) - 1, t >= 2, all lie on S_3 (odd, == 3 '
        'mod 4, first letter 1)', anchor_ok)

    # 11. tower identity + point = channel ------------------------------
    bad = 0
    n_seg = 0
    for q in (3, 5, 9):
        for c in (1, -1):
            for y0 in odds[:80 if quick else 300]:
                for r in range(1, rmax + 1):
                    word, yr = orbit_word(q, c, y0, r)
                    E = sum(word)
                    R = channel(q, word)
                    n_seg += 1
                    if q ** r * y0 != (1 << E) * yr - c * R:
                        bad += 1
                    pw = sum(Fraction(1 << sum(word[:r - 1 - i]))
                             * Fraction(1, q) ** (r - 1 - i)
                             for i in range(r))
                    if Fraction(q) ** (r - 1) * pw != R:
                        bad += 1
                    r_alt = sum((-1) ** (r - 1 - i) * q ** i
                                * (1 << sum(word[:r - 1 - i]))
                                for i in range(r))
                    pw_neg = sum(Fraction(1 << sum(word[:r - 1 - i]))
                                 * Fraction(-1, q) ** (r - 1 - i)
                                 for i in range(r))
                    if Fraction(q) ** (r - 1) * pw_neg != r_alt:
                        bad += 1
    checker.check(
        f'tower identity q^r y_0 = 2^E y_r - c R(w), R(w) = q^(r-1) '
        f'P_w(1/q), alternating bridge X -> -X, on {n_seg} segments, '
        f'q in (3, 5, 9), both signs', bad == 0)

    # 12. closed-chain specialization -----------------------------------
    cyc_ok = True
    for (q, c, y0, r, want_R) in ((3, 1, 1, 1, 1), (3, -1, 1, 1, 1),
                                  (5, 1, 1, 2, 7)):
        word, yr = orbit_word(q, c, y0, r)
        E = sum(word)
        R = channel(q, word)
        cyc_ok = cyc_ok and yr == y0 and R == want_R \
            and ((1 << E) - q ** r) * y0 == c * R
    checker.check(
        'closed chains: (2^E - q^r) y_0 = c R(w) on the three small '
        'cycles (R = 1, 1, 7), replayed from the dynamics', cyc_ok)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
