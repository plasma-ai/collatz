"""Machine evidence for L372 (area-1 shell theorem).

Verifies, in exact integer and rational arithmetic throughout (no
floats; every threshold backed by an exact enclosure or an exact
power comparison):

1. The convergent table of log2(3): certified CF terms from an exact
   rational enclosure, unimodularity, exact D_j sign alternation
   through j = 13, and the corner cell (q_43, p_43).
2. The Wronskian ladder identity (4) exactly at j = 2..13.
3. Exhaustive necklace area-1 scan at j = 3..8 (every rotation x
   every interior position x both signs, letter validity NOT
   required -- a superset): zero hits. Settles {3, 4, 6} and 7, 8
   outright. Positive control: the full cell (7, 11) has exactly 7
   hits = the rotations of the 3n-1 twin 17-cycle word, with the
   cycle elements recomputed from x* = c rho / D.
4. Reduced-form validation: the base form (R) and wrap form (R')
   match the direct divisibility verdict at every rotation triple
   (i, m, d) for j = 5..6 and every base pair at j = 5..7.
5. Certified regime sweeps at j = 9..13: per level, the exact size
   facts (S), the balance fact behind (V), and the H/T/W (base) and
   H'/T'/W' (wrap) thresholds are verified by exact big-integer
   comparisons; every position is classified and its regime's
   structural exclusion checked. Zero unclassified positions.
6. Small-prime certificates independent of every scan: j = 13 joint
   certificate (15661 and 714517: survivor counts 15 / 2 / 0 joint
   over the 222,914 valid cyclic moves -- the saturation law's
   marquee instance), and subgroup exclusions at j = 15 (2281,
   both sides), j = 18 (55439, raise side), j = 19 (431 and 5233,
   both sides).
7. The Cond+ table j = 3..40 by exact power comparison (failures
   exactly {3, 4, 6}), the corrected EIM closure chain
   (76.791, 3297.415 < 3297.5, margin >= 28,000 at q_12, monotone
   threshold), and the independent C2-chain table.
8. Theorem U legs: the letter-valid corridor census (zero area-1
   hits at every corridor cell 3 <= k <= 140 with |D| > 1) with the
   cyclic criterion validated against brute-force perturbed words at
   k <= 10, and the exact size leg |D|^2 > 81^2 3^k at every
   corridor cell, both signs, 141 <= k <= 2000.
9. Theorem K legs: the j = 7 raise-side kill end-to-end (Jacobi),
   and the (q_j even, j odd) level list -- first eight kills
   {7, 15, 21, 23, 31, 33, 37, 43}; in --full, the counts to CF
   depth 2997 (1005 q-even levels, 491 kills).
10. Theorem CG leg: the cross-level gcd table from scratch, all
    pairs i < j <= 12 (--quick) or i < j <= 16 (--full): the unique
    nontrivial gcd is gcd(D_4, D_11) = 23.
11. Theorem M legs: the surplus identity and exchange inequality
    exhaustively at cells (4,7), (5,8), (6,10), (7,11), on sampled
    words at (306, 485), and sharpness by (2,2) -> (3,1) merges on
    s_9 (t = 1, 2, 5 attain equality).
12. The fence-cell prime: 17218217 is prime, divides D_43,
    ell - 1 = 2^3 * 53 * 40609 with ord(2) = 40609 and
    ord(3) = ell - 1 (full 2-3 rank), rho(s_43) mod ell != 0 via the
    concatenation ladder (validated against direct evaluation at
    j <= 10 and against the Wronskian identity mod ell at j = 43),
    and 5 | D_42, 109 | D_44.

Runtime: ~2 s with --quick; the default full run (exhaustive j = 8,
direct big-modulus sweeps j = 9..11, gcd table to j = 16, U census
to k = 140, K counts to CF depth 2997) takes about 30 seconds.
"""

import random
import sys
from fractions import Fraction
from math import gcd

from tools import Checker, evidence_parser

sys.path.insert(0, f'{__file__.rsplit("/", 1)[0]}/util')

from necklace import (  # noqa: E402
    alpha_bounds,
    cf_data,
    is_prime,
    mech,
    min_pow3_exponent_geq,
    prefix_heights,
    rho_exact,
    rho_ladder_mod,
    rho_mod,
    standard_word,
    subgroup_23,
    valid_cyclic_moves,
)

Q43 = 205632218873398596256
P43 = 325919355854421968365
ELL = 17218217
FIRST_KILLS = (7, 15, 21, 23, 31, 33, 37, 43)


def d_conductor(p, q):
    return (1 << p) - 3**q


def defect_term(d, e_m):
    """(d', v_m) for height deviation d at a position of height E_m."""
    return (1, e_m) if d == 1 else (-1, e_m - 1)


def scan_level_exhaustive(word, dj):
    """Count area-1 hits over all rotations x interior m x both d."""
    k = len(word)
    mdj = abs(dj)
    pow3 = [1] * k
    for i in range(1, k):
        pow3[i] = pow3[i - 1] * 3 % mdj
    hits = 0
    tested = 0
    for i in range(k):
        rot = word[i:] + word[:i]
        heights = prefix_heights(rot)
        rho_r = rho_mod(rot, mdj)
        for m in range(1, k):
            for d in (1, -1):
                dp, vm = defect_term(d, heights[m])
                term = dp * pow(2, vm, mdj) * pow3[k - 1 - m]
                tested += 1
                if (rho_r + term) % mdj == 0:
                    hits += 1
    return hits, tested


def base_form_holds(dj, dprev, b, a, sigma):
    """(R): D_j | 3^b D_{j-1} - sigma 2^a, exact."""
    return (pow(3, b, abs(dj)) * (dprev % abs(dj))
            - sigma * pow(2, a, abs(dj))) % abs(dj) == 0


def wrap_form_holds(dj, dprev, n, big_p, pj, vn, sigmap):
    """(R'): D_j | 3^{n+1} 2^{P-2} + sigma' 2^{p_j + v_n} D_{j-1}."""
    mdj = abs(dj)
    return (pow(3, n + 1, mdj) * pow(2, big_p - 2, mdj)
            + sigmap * pow(2, pj + vn, mdj) * (dprev % mdj)) % mdj == 0


def leg_convergents(checker, convs):
    table = [(1, 1), (2, 1), (3, 2), (8, 5), (19, 12), (65, 41),
             (84, 53), (485, 306), (1054, 665), (24727, 15601),
             (50508, 31867), (125743, 79335), (176251, 111202),
             (301994, 190537), (16785921, 10590737)]
    checker.check('convergent table j <= 14 matches the certified CF',
                  [convs[j] for j in range(15)] == table)
    checker.check('corner cell is the 43rd convergent',
                  convs[43] == (P43, Q43))
    ok = True
    for j in range(1, len(convs)):
        p, q = convs[j]
        pp, qp = convs[j - 1]
        ok = ok and (p * qp - pp * q == (-1) ** (j - 1))
    checker.check('unimodularity p_j q_{j-1} - p_{j-1} q_j = (-1)^{j-1}',
                  ok)
    ok = True
    for j in range(14):
        p, q = convs[j]
        sign = 1 if j % 2 == 1 else -1
        ok = ok and (sign * d_conductor(p, q) > 0)
    checker.check('exact D_j sign alternation through j = 13 '
                  '(theta_j > 0 iff j odd)', ok)


def leg_wronskian(checker, terms, convs):
    # exact rho_j via the concatenation ladder (a letter-by-letter
    # build is quadratic in memory traffic at j = 13); validate the
    # ladder against the direct definition at j <= 8
    rhos = {0: 1, 1: 1}
    state = [(1, 1, 1), (1, 1, 2)]  # (rho, q, p) at levels 0, 1
    for j in range(2, 14):
        (r0, q0, p0), (r1, q1, p1) = state
        ru, qu, pu = r1, q1, p1
        for _ in range(terms[j] - 1):
            ru = 3**q1 * ru + (1 << pu) * r1
            qu, pu = qu + q1, pu + p1
        r = 3**q0 * ru + (1 << pu) * r0
        rhos[j] = r
        state = [(r1, q1, p1), (r, qu + q0, pu + p0)]
    checker.check('exact rho ladder == direct rho at j <= 8',
                  all(rhos[j] == rho_exact(standard_word(j, terms))
                      for j in range(2, 9)))
    ok = True
    for j in range(2, 14):
        p, q = convs[j]
        pp, qp = convs[j - 1]
        lhs = rhos[j] * d_conductor(pp, qp) - rhos[j - 1] * d_conductor(p, q)
        ok = ok and lhs == (-1) ** j * (1 << (p + pp - 2))
    checker.check('Wronskian identity (4) exact at j = 2..13', ok)


def leg_exhaustive(checker, terms, convs, quick):
    jmax = 7 if quick else 8
    expected = {3: 40, 4: 264, 5: 3280, 6: 5512, 7: 186660, 8: 883120}
    for j in range(3, jmax + 1):
        p, q = convs[j]
        word = standard_word(j, terms)
        hits, tested = scan_level_exhaustive(word, d_conductor(p, q))
        checker.check(
            f'exhaustive shell scan j = {j}: {tested} words, zero hits',
            hits == 0 and tested == expected[j])
    # positive control: full cell (7, 11) -- the 3n-1 twin cycle
    k, e_tot = 7, 11
    d_ctl = d_conductor(e_tot, k)  # 2^11 - 3^7 = -139
    hits = []

    def compositions(total, parts):
        if parts == 1:
            yield (total,)
            return
        for first in range(1, total - parts + 2):
            for rest in compositions(total - first, parts - 1):
                yield (first,) + rest

    for word in compositions(e_tot, k):
        r = rho_exact(list(word))
        if r % abs(d_ctl) == 0:
            hits.append((word, r))
    twin = [1, 1, 1, 2, 1, 1, 4]
    rots = {tuple(twin[i:] + twin[:i]) for i in range(7)}
    checker.check('control cell (7,11): exactly 7 hits, the twin rotations',
                  len(hits) == 7 and {h[0] for h in hits} == rots)
    elements = set()
    for word, r in hits:
        x = -r // d_ctl  # c = -1: x* = c rho / D integer
        elements.add(x)
    checker.check('control hits realize the twin cycle elements',
                  elements == {17, 25, 37, 41, 55, 61, 91})


def leg_reduction_equivalence(checker, terms, convs):
    for j in (5, 6):
        p, q = convs[j]
        pp, qp = convs[j - 1]
        dj, dprev = d_conductor(p, q), d_conductor(pp, qp)
        mdj = abs(dj)
        big_p = p + pp
        word = standard_word(j, terms)
        heights_base = prefix_heights(word)
        ok = True
        for i in range(q):
            rot = word[i:] + word[:i]
            heights = prefix_heights(rot)
            rho_r = rho_mod(rot, mdj)
            for m in range(1, q):
                for d in (1, -1):
                    dp, vm = defect_term(d, heights[m])
                    direct = (rho_r + dp * pow(2, vm, mdj)
                              * pow(3, q - 1 - m, mdj)) % mdj == 0
                    if i + m <= q - 1:
                        big_m = i + m
                        dpb, vmb = defect_term(d, heights_base[big_m])
                        reduced = base_form_holds(
                            dj, dprev, q - 1 - big_m,
                            big_p - 2 - vmb, -((-1) ** j) * dpb)
                    else:
                        n = i + m - q
                        vn = heights_base[n] if d == 1 \
                            else heights_base[n] - 1
                        reduced = wrap_form_holds(
                            dj, dprev, n, big_p, p, vn, ((-1) ** j) * dp)
                    ok = ok and (direct == reduced)
        checker.check(f'reduced forms == direct verdict at every '
                      f'(i, m, d), j = {j}', ok)
    # base form vs direct on s_j itself at j = 7
    j = 7
    p, q = convs[j]
    pp, qp = convs[j - 1]
    dj, dprev = d_conductor(p, q), d_conductor(pp, qp)
    mdj = abs(dj)
    word = standard_word(j, terms)
    heights = prefix_heights(word)
    rho_j = rho_mod(word, mdj)
    ok = True
    for m in range(1, q):
        for d in (1, -1):
            dp, vm = defect_term(d, heights[m])
            direct = (rho_j + dp * pow(2, vm, mdj)
                      * pow(3, q - 1 - m, mdj)) % mdj == 0
            reduced = base_form_holds(dj, dprev, q - 1 - m,
                                      p + pp - 2 - vm, -((-1) ** j) * dp)
            ok = ok and (direct == reduced)
    checker.check('base form (R) == direct verdict at j = 7', ok)


def leg_certified_sweeps(checker, terms, convs, quick):
    for j in range(9, 14):
        p, q = convs[j]
        pp, qp = convs[j - 1]
        qn = convs[j + 1][1]
        dj = abs(d_conductor(p, q))
        dprev = abs(d_conductor(pp, qp))
        big_p = p + pp
        # exact size facts (S), both levels
        s_ok = (10 * dj * qn > 3 * 3**q and 10 * dj * qn < 8 * 3**q
                and 10 * dprev * q > 3 * 3**qp and 10 * dprev * q < 8 * 3**qp)
        checker.check(f'(S) size facts exact at j = {j}', s_ok)
        # H-uniform bound: |H|, |K| <= |D_{j-1}| + 2^{a'} 3^{m+1} with
        # exponent bound q_{j-1} + 1.19 => |H| <= 3^{q_{j-1}+2} < |D_j|
        checker.check(f'uniform head bound 3^(q_(j-1)+2) < |D_j|, j = {j}',
                      3 ** (qp + 2) < dj)
        word = standard_word(j, terms)
        heights = prefix_heights(word)
        # balance behind (V): |q E_m - m p| <= q for all m
        bal = max(abs(q * heights[m] - m * p) for m in range(1, q))
        checker.check(f'balance |q E_m - m p| <= q at every m, j = {j}',
                      bal <= q)
        # regime thresholds, exact power comparisons
        m_t = qp + min_pow3_exponent_geq(-(-454 * qn // 100))  # log3(4.54q)
        b_w = min_pow3_exponent_geq(122 * qn * qn + 1)
        n_t = q - min_pow3_exponent_geq(qn) - 4
        checker.check(f'window pin 3^b > 122 q_(j+1)^2 possible: '
                      f'q - q_(j-1) > threshold, j = {j}',
                      q - qp - 1 > b_w)
        counts = {'H': 0, 'T': 0, 'W': 0}
        ok = True
        for m in range(1, q):
            for d in (1, -1):
                dp_, vm = defect_term(d, heights[m])
                a = big_p - 2 - vm
                b = q - 1 - m
                if vm <= pp - 2:
                    counts['H'] += 1  # uniform bound + H != 0 (m >= 1)
                elif m >= m_t:
                    counts['T'] += 1
                    ok = ok and (b >= 1 or a >= 2)  # G != 0 structurally
                else:
                    counts['W'] += 1
                    # 3-adic pin needs b >= b_w and parity kill p - a >= 1
                    ok = ok and b >= max(1, b_w) and p - a >= 1
        total = sum(counts.values())
        checker.check(
            f'base sweep certified j = {j}: H/T/W = '
            f"{counts['H']}/{counts['T']}/{counts['W']} -> {total}",
            ok and total == 2 * (q - 1))
        # wrap family
        counts = {'H': 0, 'T': 0, 'W': 0}
        ok = True
        for n in range(q - 1):
            for d in (1, -1):
                vn = heights[n] if d == 1 else heights[n] - 1
                app = vn - pp + 2
                if vn <= pp - 2:
                    counts['H'] += 1
                elif n <= n_t:
                    counts['T'] += 1  # G' != 0 mod 3; size by n <= N_T
                else:
                    counts['W'] += 1
                    # 2-adic pin: 2^{a''} > 15 q_{j+1}
                    ok = ok and app >= 1 and 2**app > 15 * qn
        total = sum(counts.values())
        checker.check(
            f'wrap sweep certified j = {j}: H\'/T\'/W\' = '
            f"{counts['H']}/{counts['T']}/{counts['W']} -> {total}",
            ok and total == 2 * (q - 1))
    if not quick:
        # independent direct big-modulus base + wrap sweeps, j = 9..11
        for j in range(9, 12):
            p, q = convs[j]
            pp, qp = convs[j - 1]
            dj = abs(d_conductor(p, q))
            dprev = d_conductor(pp, qp) % dj
            big_p = p + pp
            word = standard_word(j, terms)
            heights = prefix_heights(word)
            hits = 0
            # base: G = 3^b D' - sigma 2^a over m desc (b asc); the
            # residues 3^b D' and 2^{P-2-heights[m]} evolve stepwise
            # (a = P - 2 - v_m, v_m = heights[m] - [d = -1])
            for d in (1, -1):
                sigma = -((-1) ** j) * (1 if d == 1 else -1)
                pow3b = dprev  # 3^b D' at b = 0 (m = q-1)
                pow2a = pow(2, big_p - 2 - heights[q - 1], dj)
                for m in range(q - 1, 0, -1):
                    pa = pow2a if d == 1 else pow2a * 2 % dj
                    if (pow3b - sigma * pa) % dj == 0:
                        hits += 1
                    pow3b = pow3b * 3 % dj
                    pow2a = pow2a * (1 << word[m - 1]) % dj
            # wrap: R' = 3^{n+1} 2^{P-2} + sigma' 2^{p_j + v_n} D_{j-1}
            # over n; both products are carried as residues mod D_j and
            # advanced by a small factor per step (3, and 2^{word[n]}), with
            # 2^{-1} folded in once for d = -1 (v_n = heights[n] - 1)
            c_head = pow(2, big_p - 2, dj)
            inv2 = pow(2, -1, dj)
            for d in (1, -1):
                sigmap = ((-1) ** j) * (1 if d == 1 else -1)
                head = 3 * c_head % dj  # 3^{n+1} 2^{P-2}, n = 0
                tail = pow(2, p, dj) * dprev % dj  # 2^{p_j + heights[n]} D_{j-1}
                if d == -1:
                    tail = tail * inv2 % dj
                for n in range(q - 1):
                    if (head + sigmap * tail) % dj == 0:
                        hits += 1
                    head = head * 3 % dj
                    tail = tail * (1 << word[n]) % dj
            checker.check(f'direct big-modulus base+wrap sweep j = {j}: '
                          f'zero hits', hits == 0)


def leg_prime_certificates(checker, terms, convs):
    # j = 13 joint certificate over the valid cyclic moves
    j = 13
    p, q = convs[j]
    checker.check('divisor certificates: 15661 and 714517 divide D_13',
                  all(pow(2, p, ell) == pow(3, q, ell) % ell
                      for ell in (15661, 714517)))
    word = standard_word(j, terms)
    moves = list(valid_cyclic_moves(word))
    checker.check('j = 13 valid cyclic move census = 222,914 '
                  '(incl. both seam moves)', len(moves) == 222914)
    survivors = {}
    for ell in (15661, 714517):
        heights = prefix_heights(word)
        rho13 = rho_mod(word, ell)
        pow3 = [1] * q
        for i in range(1, q):
            pow3[i] = pow3[i - 1] * 3 % ell
        inv2 = pow(2, -1, ell)
        surv = set()
        for m, d in moves:
            if m == 0:
                w2 = word[:]
                w2[-1] += d
                w2[0] -= d
                r = rho_mod(w2, ell)
            else:
                dp_, vm = defect_term(d, heights[m])
                t = pow(2, vm, ell) if vm >= 0 else inv2
                r = (rho13 + dp_ * t * pow3[q - 1 - m]) % ell
            if r == 0:
                surv.add((m, d))
        survivors[ell] = surv
    joint = len(survivors[15661] & survivors[714517])
    checker.check(
        'j = 13 joint certificate: survivors 15 / 2 / 0 joint '
        '(saturation-law instance: 222914/15661 ~ 14.2)',
        (len(survivors[15661]), len(survivors[714517]), joint)
        == (15, 2, 0))
    # subgroup exclusions beyond scan range: level, prime, sides
    # (|D_{j-1}| has ~10^7 digits at these levels, so reduce mod ell
    # with modular pows; the sign of D_{j-1} = 2^{p'} - 3^{q'} is
    # certified exactly by the rational log2(3) enclosure)
    alo, ahi = alpha_bounds()
    for j_lvl, ell, sides in ((15, 2281, (1, -1)), (18, 55439, (-1,)),
                              (19, 431, (1, -1)), (19, 5233, (1, -1))):
        p, q = convs[j_lvl]
        pp, qp = convs[j_lvl - 1]
        checker.check(f'{ell} divides D_{j_lvl}',
                      pow(2, p, ell) == pow(3, q, ell) % ell)
        group = subgroup_23(ell)
        lo_side, hi_side = Fraction(pp, qp) < alo, Fraction(pp, qp) > ahi
        checker.check(f'level {j_lvl}: sign of D_{j_lvl - 1} certified '
                      'by the log2(3) enclosure', lo_side != hi_side)
        sgn = 1 if hi_side else -1
        m_prev = (sgn * (pow(2, pp, ell) - pow(3, qp, ell))) % ell
        excluded = all((s * m_prev) % ell not in group for s in sides)
        side_txt = 'both sides' if len(sides) == 2 else 'raise side'
        checker.check(
            f'level {j_lvl}: target(s) outside <2,3> mod {ell} '
            f'(order {len(group)}) -- {side_txt} excluded', excluded)


def leg_cond_eim(checker, terms, convs):
    # Cond+(j): q_j - q_{j-1} >= 3.2 log3 q_{j+1} + 12, exact:
    # <=> 3^{10(q_j - q_{j-1}) - 120} >= q_{j+1}^{32}
    failures = []
    for j in range(3, 41):
        _, q = convs[j]
        _, qp = convs[j - 1]
        _, qn = convs[j + 1]
        # Cond+ <=> 3^{10(q - qp) - 120} >= q_{j+1}^32, exact
        need = min_pow3_exponent_geq(qn**32)
        if not 10 * (q - qp) - 120 >= need:
            failures.append(j)
    checker.check('Cond+ table j = 3..40: failures exactly {3, 4, 6}',
                  failures == [3, 4, 6])
    # corrected EIM chain constants, exact rational arithmetic
    f = Fraction
    checker.check('corrected intermediate constant: 13.3*5.37 + 5.37 '
                  '= 76.791 (not 76.79)',
                  f(133, 10) * f(537, 100) + f(537, 100) == f(76791, 1000)
                  and f(76791, 1000) > f(7679, 100))
    checker.check('final chain: 42.56 * 76.791 + 29.19 < 3297.5',
                  f(4256, 100) * f(76791, 1000) + f(2919, 100)
                  < f(65950, 20))
    # margin at q_12: q - 7528.5 log3 q - 3297.5 >= 28000, via the
    # exact upper bound 32 log3 q <= t where 3^t >= q^32
    q12 = convs[12][1]
    t = min_pow3_exponent_geq(q12**32)
    margin_ok = f(q12) - f(75285, 10) * f(t, 32) - f(65950, 20) \
        >= f(28000)
    checker.check('EIM closure margin >= 28,000 at q_12 = 111202',
                  q12 == 111202 and margin_ok)
    # monotone threshold: 7528.5 / ln 3 < 6853 (true value ~6852.73,
    # so the ln 3 lower bound must be tight to ~4e-5). Certified
    # lower bound on ln 3 = log2(3) * ln 2: ln 2 = 2 atanh(1/3) =
    # 2 sum 1/((2i+1) 3^{2i+1}), truncated to five positive terms
    # (every partial sum is a strict lower bound), and log2(3) >
    # alpha_lo from the enclosure
    alo, _ = alpha_bounds()
    ln2_lo = 2 * sum(f(1, (2 * i + 1) * 3 ** (2 * i + 1))
                     for i in range(5))
    ln3_lo = alo * ln2_lo
    checker.check('monotonicity threshold 7528.5/ln3 < 6853',
                  f(75285, 10) / ln3_lo < 6853)
    # independent C2 chain (alpha (q_j - q_{j-1}) >= 2 log2 q_{j+1} + 8.5)
    alo, ahi = alpha_bounds()
    failures = []
    for j in range(3, 41):
        _, q = convs[j]
        _, qp = convs[j - 1]
        _, qn = convs[j + 1]
        # 2 log2 q_{j+1} <= 2 bit_length(q_{j+1})
        lhs = alo * (q - qp)
        rhs = 2 * Fraction(qn.bit_length()) + Fraction(17, 2)
        rhs_tight = 2 * Fraction(qn.bit_length() - 1) + Fraction(17, 2)
        if lhs < rhs_tight:
            failures.append(j)
        elif lhs < rhs:
            # refine: exact check 2^{(lhs - 8.5)/2} >= q_{j+1} via powers
            expo = (lhs - Fraction(17, 2)) / 2
            if 2 ** int(expo) < qn:
                failures.append(j)
    checker.check('independent C2 table j = 3..40: failures exactly '
                  '{3, 4, 6}', failures == [3, 4, 6])


def leg_theorem_u(checker, alo, ahi, quick):
    # exact size leg: at every corridor cell, both signs, M^2 > 81^2 3^k
    ok = True
    for k in range(141, 2001):
        e_lo = int(k * alo) - 3
        e_hi = int(k * ahi) + 4
        for e_tot in range(max(e_lo, k + 1), min(e_hi, 2 * k) + 1):
            m_val = abs((1 << e_tot) - 3**k)
            ok = ok and m_val * m_val > 6561 * 3**k
    checker.check('Theorem U size leg: |D|^2 > 81^2 3^k at every '
                  'corridor cell, 141 <= k <= 2000', ok)
    # letter-valid corridor census
    kmax = 60 if quick else 140
    hits = 0
    cells = 0
    for k in range(3, kmax + 1):
        e_lo = max(int(k * alo) - 2, k + 1)
        e_hi = min(int(k * ahi) + 3, 2 * k - 1)
        for e_tot in range(e_lo, e_hi + 1):
            m_val = abs((1 << e_tot) - 3**k)
            if m_val == 1:
                continue
            cells += 1
            word = mech(e_tot, k)
            heights = prefix_heights(word)
            rho_w = rho_mod(word, m_val)
            pow3 = [1] * k
            for i in range(1, k):
                pow3[i] = pow3[i - 1] * 3 % m_val
            inv2 = pow(2, -1, m_val)
            for m, d in valid_cyclic_moves(word):
                if m == 0:
                    w2 = word[:]
                    w2[-1] += d
                    w2[0] -= d
                    r = rho_mod(w2, m_val)
                else:
                    dp_, vm = defect_term(d, heights[m])
                    t = pow(2, vm, m_val) if vm >= 0 else inv2
                    r = (rho_w + dp_ * t * pow3[k - 1 - m]) % m_val
                if r == 0:
                    hits += 1
    checker.check(f'Theorem U census: zero valid area-1 hits at all '
                  f'{cells} corridor cells, 3 <= k <= {kmax}', hits == 0)
    # validate the cyclic criterion against brute-force perturbed words
    ok = True
    for k in range(3, 11):
        for e_tot in range(k + 1, 2 * k):
            m_val = abs((1 << e_tot) - 3**k)
            if m_val == 1:
                continue
            word = mech(e_tot, k)
            heights = prefix_heights(word)
            rho_w = rho_mod(word, m_val)
            inv2 = pow(2, -1, m_val)
            for m, d in valid_cyclic_moves(word):
                w2 = word[:]
                w2[(m - 1) % k] += d
                w2[m] -= d
                if m == 0:
                    direct = rho_mod(w2, m_val) == 0
                    fast = direct  # seam handled by direct path above
                else:
                    dp_, vm = defect_term(d, heights[m])
                    t = pow(2, vm, m_val) if vm >= 0 else inv2
                    fast = (rho_w + dp_ * t
                            * pow(3, k - 1 - m, m_val)) % m_val == 0
                    direct = rho_mod(w2, m_val) == 0
                ok = ok and (fast == direct)
    checker.check('cyclic move criterion == brute-force perturbed word, '
                  'k <= 10', ok)


def jacobi(a, n):
    a %= n
    result = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                result = -result
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            result = -result
        a %= n
    return result if n == 1 else 0


def leg_theorem_k(checker, terms, convs, quick):
    # j = 7 end-to-end: q_7 = 306 even, j odd; raise side killed
    p, q = convs[7]
    pp, qp = convs[6]
    m7 = abs(d_conductor(p, q))
    checker.check('j = 7: chi(2) = chi(3) = +1 mod M_7',
                  jacobi(2, m7) == 1 and jacobi(3, m7) == 1)
    target = abs(d_conductor(pp, qp)) % m7
    checker.check('j = 7: chi(-M_6) = -1 mod M_7 -- raise side killed',
                  jacobi(m7 - target, m7) == -1)
    kills = [j for j in range(3, len(convs) - 1)
             if convs[j][1] % 2 == 0 and j % 2 == 1]
    checker.check('first eight (q even, j odd) kill levels are '
                  f'{FIRST_KILLS}', tuple(kills[:8]) == FIRST_KILLS)
    if not quick:
        terms_deep, convs_deep = cf_data(3005, 16000)
        checker.check('certified CF reaches depth 2998',
                      len(convs_deep) >= 2998)
        q_even = sum(1 for j in range(3, 2998)
                     if convs_deep[j][1] % 2 == 0)
        kills_deep = sum(1 for j in range(3, 2998)
                         if convs_deep[j][1] % 2 == 0 and j % 2 == 1)
        checker.check('counts to CF depth 2997: 1005 q-even levels, '
                      '491 raise kills',
                      (q_even, kills_deep) == (1005, 491))


def leg_theorem_cg(checker, terms, convs, quick):
    # exact cross-level gcd table. Two exact routes, no big-int gcd
    # on the deep conductors (|D_15|, |D_16| have ~10^7 digits):
    # for i <= 13 reduce D_j mod |D_i| by modular pows; for pairs
    # inside {14, 15, 16} every common divisor g | D_i, D_j gives
    # 2^{p_i} == 3^{q_i} and 2^{p_j} == 3^{q_j} (mod g), hence
    # 2^d == 1 and 3^d == 1 (mod g) for the cross determinant
    # d = |p_i q_j - p_j q_i|, so g | gcd(2^d - 1, 3^d - 1) with d
    # tiny (1 for consecutive levels, a_16 = 4 for (14, 16))
    jmax = 12 if quick else 16
    small = min(jmax, 13)
    ds = {}
    for j in range(small + 1):
        p, q = convs[j]
        ds[j] = abs(d_conductor(p, q))
    nontrivial = {}
    for i in range(jmax + 1):
        for j in range(i + 1, jmax + 1):
            pj, qj = convs[j]
            if i <= 13:
                dj_mod = (pow(2, pj, ds[i]) - pow(3, qj, ds[i])) % ds[i]
                g = gcd(ds[i], dj_mod)
            else:
                pi, qi = convs[i]
                d = abs(pi * qj - pj * qi)
                g = gcd(2**d - 1, 3**d - 1)
                for pk, qk in ((pi, qi), (pj, qj)):
                    if g > 1:
                        g = gcd(g, (pow(2, pk, g) - pow(3, qk, g)) % g)
            if g > 1:
                nontrivial[(i, j)] = g
    checker.check(
        f'cross-level gcd table i < j <= {jmax}: unique nontrivial gcd '
        'is gcd(D_4, D_11) = 23', nontrivial == {(4, 11): 23})


def leg_theorem_m(checker, terms, convs):
    def m_count(word):
        return sum(1 for e in word if e >= 2)

    def surplus(word):
        return sum(e - 2 for e in word if e >= 2)

    def area(word, base):
        hw, hb = prefix_heights(word), prefix_heights(base)
        return sum(abs(hw[t] - hb[t]) for t in range(1, len(word)))

    def compositions(total, parts):
        if parts == 1:
            yield (total,)
            return
        for first in range(1, total - parts + 2):
            for rest in compositions(total - first, parts - 1):
                yield (first,) + rest

    ok_identity = True
    ok_exchange = True
    for k, e_tot in ((4, 7), (5, 8), (6, 10), (7, 11)):
        base = mech(e_tot, k)
        for word in compositions(e_tot, k):
            w = list(word)
            ok_identity = ok_identity and (
                (e_tot - k) - m_count(w) == surplus(w))
            bound = (e_tot - k) - m_count(w)
            ok_exchange = ok_exchange and area(w, base) >= bound
            ok_exchange = ok_exchange and min(
                area(w, base[i:] + base[:i]) for i in range(k)) >= bound
    checker.check('Lemma 2 surplus identity exhaustively at 4 cells',
                  ok_identity)
    checker.check('Theorem M exchange inequality exhaustively at 4 '
                  'cells (incl. necklace min)', ok_exchange)
    # sampled words at the (306, 485) cell
    rng = random.Random(372)
    base = mech(485, 306)
    ok = True
    for _ in range(200):
        word = [1] * 306
        extra = 485 - 306
        for _ in range(extra):
            word[rng.randrange(306)] += 1
        ok = ok and area(word, base) >= (485 - 306) - m_count(word)
    checker.check('Theorem M on 200 sampled words at (306, 485)', ok)
    # sharpness: t disjoint (2,2) -> (3,1) merges on s_9
    s9 = standard_word(9, terms)
    sites = []
    i = 0
    while i < len(s9) - 1:
        if s9[i] == 2 and s9[i + 1] == 2:
            sites.append(i)
            i += 2
        else:
            i += 1
    surplus_bound = (sum(s9) - len(s9))  # E - k; m(s9) = E - k, bound 0
    ok = surplus_bound - m_count(s9) == 0
    for t in (1, 2, 5):
        w = s9[:]
        for site in sites[:t]:
            w[site], w[site + 1] = 3, 1
        ok = ok and area(w, s9) == t \
            and surplus_bound - m_count(w) == t
    checker.check('Theorem M sharpness: t = 1, 2, 5 merges on s_9 '
                  'attain equality', ok)


def leg_fence_prime(checker, terms, convs):
    checker.check('17218217 is prime', is_prime(ELL))
    checker.check('17218217 divides D_43 (corner cell integers)',
                  pow(2, P43, ELL) == pow(3, Q43, ELL))
    checker.check('ell - 1 = 2^3 * 53 * 40609, 40609 prime',
                  ELL - 1 == 8 * 53 * 40609 and is_prime(40609))
    checker.check('ord(2) = 40609 mod ell',
                  pow(2, 40609, ELL) == 1 and pow(2, 1, ELL) != 1)
    checker.check('ord(3) = ell - 1 mod ell (full rank with 2)',
                  all(pow(3, (ELL - 1) // f, ELL) != 1
                      for f in (2, 53, 40609)))
    # ladder validation at j = 9, 10 against direct evaluation
    ok = True
    for j in (9, 10):
        word = standard_word(j, terms)
        ok = ok and rho_ladder_mod(j, terms, convs, ELL) == \
            rho_mod(word, ELL)
    checker.check('rho ladder == direct evaluation at j = 9, 10 mod ell',
                  ok)
    r43 = rho_ladder_mod(43, terms, convs, ELL)
    checker.check(f'rho(s_43) mod ell = {r43} != 0 -- coprimality at '
                  'the fence cell', r43 != 0)
    # Wronskian identity mod ell at j = 43 (D_43 == 0 mod ell)
    r42 = rho_ladder_mod(42, terms, convs, ELL)
    p42, q42 = convs[42]
    d42 = (pow(2, p42, ELL) - pow(3, q42, ELL)) % ELL
    lhs = (r43 * d42 - r42 * 0) % ELL
    rhs = (-pow(2, P43 + p42 - 2, ELL)) % ELL  # (-1)^43 = -1
    checker.check('Wronskian identity (4) holds mod ell at j = 43',
                  lhs == rhs)
    checker.check('neighbors: 5 | D_42 and 109 | D_44',
                  pow(2, p42, 5) == pow(3, q42, 5)
                  and pow(2, convs[44][0], 109) == pow(3, convs[44][1],
                                                       109))


def main():
    args = evidence_parser(__doc__).parse_args()
    quick = args.quick
    checker = Checker()
    terms, convs = cf_data(50, 512)
    alo, ahi = alpha_bounds()
    leg_convergents(checker, convs)
    leg_wronskian(checker, terms, convs)
    leg_exhaustive(checker, terms, convs, quick)
    leg_reduction_equivalence(checker, terms, convs)
    leg_certified_sweeps(checker, terms, convs, quick)
    leg_prime_certificates(checker, terms, convs)
    leg_cond_eim(checker, terms, convs)
    leg_theorem_u(checker, alo, ahi, quick)
    leg_theorem_k(checker, terms, convs, quick)
    leg_theorem_cg(checker, terms, convs, quick)
    leg_theorem_m(checker, terms, convs)
    leg_fence_prime(checker, terms, convs)
    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
