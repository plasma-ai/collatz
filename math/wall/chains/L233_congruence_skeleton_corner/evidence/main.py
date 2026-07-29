#!/usr/bin/env python3
"""Evidence for L233 (the blocked corner is congruence-skeleton-forced).

Domain: q = 3 (addendum at general odd q), INTO-1 odd chains, full
extraction, ORBIT words, rho = sum_i 3^(r-1-i) 2^(E_{i-1}), margin
identity 2^E - 3^r v_0 = c rho. Backward realization: from the
anchor 1, v_j = (2^{e_j} v_{j+1} - c)/3 must be an odd positive
integer at every step (integrality = the mod-3 parity demand;
oddness is automatic at q = 3). All arithmetic exact integers.

What this checks
----------------
1. FAMILY (t = 1..10): source word (2t+5, 1, 1, 1) at c = -1 has
   rho = 608 2^(2t) + 27; partner word (2t, 1, 8, 26) at c = +1
   has R* = 527 2^(2t) + 27; gap = 81 2^(2t) = 3^4 2^(2t), one
   offset-lattice step; 81 v = 2^(2t+8) + 608 2^(2t) + 27 and
   81 v_0 = 2^(2t+35) - 527 2^(2t) - 27 are odd positive integers;
   both chains replay forward to 1 with their stated words.
2. PARITY LAW: over a grid of odd v and e = 1..12, both signs,
   integrality of (2^e v - c)/3 matches the mod-3 parity table
   (c = +1: v == 1 forces e even, v == 2 forces e odd, v == 0
   leaf; c = -1: parities swapped), and the backward value is
   automatically odd.
3. CLASS CLOSURE (t-FREE): the undercut region is finite -- e_0 =
   2t + d needs 2^d (2^{e1+e2} + 3 2^{e1} + 9) < 527, so d <= 4
   (minimum tail cost 19) -- and over EVERY d in 0..4 and every
   tail of sum 35 - d in the region, the cascade plus the terminal
   parity demand (e_0 parity = d mod 2) kills ALL words: zero
   survivors below R*, at every t simultaneously.
4. FRONTIER: of all 561 tails (e_1, e_2, e_3) of sum 35, under the
   cascade plus the terminal demand e_0 EVEN, the minimum-cost
   survivor is exactly (1, 8, 26) at cost 527, every strictly
   cheaper tail dies, and its terminal demand (e_0 even) matches
   e_0 = 2t for every t.
5. PAIRING LAW (t = 1..12): v_2(v + v_0) = 2t exactly and
   v_2(v_0 - v) = 1; 81 v == +27 and 81 v_0 == -27 mod 2^(2t),
   equivalently v == +3^{-1} and v_0 == -3^{-1} mod 2^(2t); the
   symbolic forms 81(v + v_0) = 2^(2t)(337 + 2^35) with 337 odd
   and 81(v_0 - v) = 2^(2t)(2^35 - 1391) - 54.
6. ENUMERATION CROSS-CHECK (t = 1..3): over all compositions of
   2t + 35 into 4 positive parts, no realized INTO-1 word at
   (4, 2t+35, +1) has rho < R* within the partner's y_0 residue
   class mod 2^(2t); the partner itself is realized at rho = R*.
7. MARGIN-COLLATZ IFF (q odd 3..31, both signs): a trailing anchor
   self-loop exists iff q + c is a 2-power, letter v_2(q + c);
   admitting sets {3, 7, 15, 31} (c = +1, composite 15 included)
   and {3, 5, 9, 17} (c = -1) in range; |1 - p_{q,c}|_2 =
   |q + c|_2 at precision 2^64.
8. APPEND LAW (walked): for realized chains at every
   loop-admitting (q, c) with q in {3, 5, 9, 17}, appending the
   loop letter yields a realized chain with v_0' = v_0 and
   rho' = q rho + 2^E exactly; the margin fixed point
   (q c + 1)/(q + c) = c; the general-q witness (5, -1), word
   (6,): rho' = 69 = 5 rho + 2^6 (not 67).
9. LADDER CENSUS (q = 3, r <= 5, E <= 16, letters <= 16): the mu
   table built by backward search; on every pair with both classes
   realized, mu_-(r+1, E+1) <= 3 mu_-(r, E) + 2^E and
   mu_+(r+1, E+2) <= 3 mu_+(r, E) + 2^E (the proved direction);
   the two-sided equality census reproduces c = -1: 41 pairs / 21
   exact, c = +1: 34 pairs / 9 exact.

FENCES, LOUD: source-side per-residue minimality is checked only
at t <= 3 (check 6) -- known nowhere beyond; the ladder counts of
check 9 are fence-bounded data (r <= 5, E <= 16, letters <= 16),
never a limit claim; check 7's census walks q <= 31 -- the iff law
itself is proved at every odd q by one line of algebra.

--quick trims the family range (t <= 6), the enumeration
cross-check (t <= 2), the parity grid, and the census range
(q <= 19); the class closure, frontier, pairing law, and the full
ladder census (the load-bearing counts) run identically in both
modes. Runtime: ~0.1 s quick, ~0.1 s full. Exit 0 iff all checks pass.
"""

import sys
from itertools import combinations

from tools import Checker, evidence_parser

RSTAR_COEF = 527
SRC_COEF = 608
TAIL = (1, 8, 26)
LADDER_EXPECTED = {-1: (41, 21), 1: (34, 9)}


def v2(n):
    return (n & -n).bit_length() - 1


def rho_of_word(word, q=3):
    rho, acc, r = 0, 0, len(word)
    for i, e in enumerate(word):
        rho += q ** (r - 1 - i) * (1 << acc)
        acc += e
    return rho


def backward_value(word, q, c):
    """v_0 of the INTO-1 chain with the given ORBIT word, or None."""
    v = 1
    for e in reversed(word):
        num = (1 << e) * v - c
        if num % q:
            return None
        v = num // q
        if v <= 0 or v % 2 == 0:
            return None
    return v


def replay(word, q, c, v0):
    """Forward replay: exact letters and terminal value 1."""
    x = v0
    for e in word:
        y = q * x + c
        if v2(y) != e:
            return False
        x = y >> e
    return x == 1


def compositions(total, parts):
    for cuts in combinations(range(1, total), parts - 1):
        prev, out = 0, []
        for cut in cuts:
            out.append(cut - prev)
            prev = cut
        out.append(total - prev)
        yield tuple(out)


def cascade_survives(tail, d):
    """Cascade on tail letters (backward from 1, c = +1) plus the
    terminal parity demand on e_0 = 2t + d (parity d mod 2)."""
    v = 1
    for e in reversed(tail):
        num = (1 << e) * v - 1
        if num % 3:
            return False
        v = num // 3
    if v % 3 == 0:
        return False                       # leaf: no odd preimage
    forced_even = (v % 3 == 1)             # v == 1 mod 3: e_0 even
    return forced_even == (d % 2 == 0)


def tail_cost(tail):
    e1, e2, _ = tail
    return (1 << (e1 + e2)) + 3 * (1 << e1) + 9


def main():
    arguments = evidence_parser(
        'L233: the blocked corner is congruence-skeleton-forced'
    ).parse_args()
    quick = arguments.quick
    checker = Checker()

    tmax_family = 6 if quick else 10
    tmax_enum = 2 if quick else 3
    qmax_census = 19 if quick else 31
    parity_grid = 400 if quick else 2000

    # 1. the family ----------------------------------------------------
    ok = True
    for t in range(1, tmax_family + 1):
        src_word = (2 * t + 5, 1, 1, 1)
        par_word = (2 * t, 1, 8, 26)
        rho_src = rho_of_word(src_word)
        rho_par = rho_of_word(par_word)
        ok = ok and rho_src == SRC_COEF * (1 << (2 * t)) + 27
        ok = ok and rho_par == RSTAR_COEF * (1 << (2 * t)) + 27
        ok = ok and rho_src - rho_par == 81 * (1 << (2 * t))
        num_v = (1 << (2 * t + 8)) + rho_src        # 81 v (c = -1)
        num_v0 = (1 << (2 * t + 35)) - rho_par      # 81 v_0 (c = +1)
        ok = ok and num_v % 81 == 0 and num_v0 % 81 == 0
        v, v0 = num_v // 81, num_v0 // 81
        ok = ok and v % 2 == 1 and v0 % 2 == 1 and v > 0 and v0 > 0
        ok = ok and backward_value(src_word, 3, -1) == v
        ok = ok and backward_value(par_word, 3, 1) == v0
        ok = ok and replay(src_word, 3, -1, v)
        ok = ok and replay(par_word, 3, 1, v0)
    checker.check(
        f'family t = 1..{tmax_family}: rho = 608/527 2^(2t) + 27, gap '
        f'3^4 2^(2t), 81v/81v_0 exact odd, both chains replay to 1',
        ok)

    # 2. parity law ------------------------------------------------------
    bad = 0
    for c in (1, -1):
        for v in range(1, parity_grid, 2):
            for e in range(1, 13):
                num = (1 << e) * v - c
                integral = num % 3 == 0
                m = v % 3
                if m == 0:
                    want = False
                elif (m == 1) == (c == 1):
                    want = e % 2 == 0
                else:
                    want = e % 2 == 1
                if integral != want:
                    bad += 1
                if integral and (num // 3) % 2 == 0:
                    bad += 1
    checker.check(
        'parity law: backward integrality = the mod-3 parity table '
        '(both signs), backward values automatically odd', bad == 0)

    # 3. class closure, t-free -------------------------------------------
    min_cost_ok = tail_cost((1, 1, 33)) == 19 and \
        32 * 19 > RSTAR_COEF and 16 * 19 < RSTAR_COEF
    survivors = 0
    region = 0
    for d in range(0, 5):
        for tail in compositions(35 - d, 3):
            if (1 << d) * tail_cost(tail) >= RSTAR_COEF:
                continue
            region += 1
            if cascade_survives(tail, d):
                survivors += 1
    checker.check(
        f'class closure t-free: undercut region finite (d <= 4, min '
        f'tail cost 19), all {region} in-region words killed by the '
        f'cascade + terminal parity -- zero survivors below R*',
        min_cost_ok and survivors == 0 and region > 0)

    # 4. frontier ---------------------------------------------------------
    tails = list(compositions(35, 3))
    surv = [tl for tl in tails if cascade_survives(tl, 0)]
    cheapest = min(surv, key=tail_cost)
    cheaper_all_die = all(cascade_survives(tl, 0) is False
                          for tl in tails
                          if tail_cost(tl) < RSTAR_COEF)
    checker.check(
        f'frontier: {len(tails)} tails of sum 35; minimum-cost cascade '
        f'survivor (terminal e_0 even) is exactly {TAIL} at cost 527; '
        f'every strictly cheaper tail dies',
        len(tails) == 561 and cheapest == TAIL
        and tail_cost(cheapest) == RSTAR_COEF and cheaper_all_die
        and TAIL in surv)

    # 5. pairing law -------------------------------------------------------
    ok = 337 % 2 == 1 and 527 + 256 + 608 == 1391
    for t in range(1, 13):
        m = 1 << (2 * t)
        v = ((1 << (2 * t + 8)) + SRC_COEF * (1 << (2 * t)) + 27) // 81
        v0 = ((1 << (2 * t + 35)) - RSTAR_COEF * (1 << (2 * t)) - 27) // 81
        ok = ok and v2(v + v0) == 2 * t and v2(v0 - v) == 1
        ok = ok and 81 * (v + v0) == (1 << (2 * t)) * (337 + (1 << 35))
        ok = ok and 81 * (v0 - v) == (1 << (2 * t)) * ((1 << 35) - 1391) - 54
        ok = ok and (81 * v) % m == 27 % m and (81 * v0) % m == (-27) % m
        inv3 = pow(3, -1, m)
        ok = ok and v % m == inv3 and v0 % m == (-inv3) % m
    checker.check(
        'pairing law t = 1..12: v_2(v + v_0) = 2t exact, v_2(v_0 - v) '
        '= 1, v == +3^{-1} and v_0 == -3^{-1} mod 2^(2t) (pole '
        'reflection), symbolic forms exact', ok)

    # 6. enumeration cross-check -------------------------------------------
    ok = True
    for t in range(1, tmax_enum + 1):
        E = 2 * t + 35
        m = 1 << (2 * t)
        rstar = RSTAR_COEF * (1 << (2 * t)) + 27
        v0_par = backward_value((2 * t, 1, 8, 26), 3, 1)
        if v0_par is None:
            ok = False
            continue
        found_partner = False
        for word in compositions(E, 4):
            v0 = backward_value(word, 3, 1)
            if v0 is None:
                continue
            rho = rho_of_word(word)
            if v0 % m == v0_par % m:
                if rho < rstar:
                    ok = False
                if rho == rstar and word == (2 * t, 1, 8, 26):
                    found_partner = True
        ok = ok and found_partner
    checker.check(
        f'enumeration t = 1..{tmax_enum}: no realized word at '
        f'(4, 2t+35, +1) undercuts R* inside the partner residue class '
        f'mod 2^(2t); the partner attains R*', ok)

    # 7. margin-Collatz iff census -------------------------------------------
    ok = True
    admit = {1: [], -1: []}
    for q in range(3, qmax_census + 1, 2):
        for c in (1, -1):
            s = q + c
            is_pow2 = s & (s - 1) == 0
            loop = any((1 << e) == s for e in range(1, 40))
            ok = ok and loop == is_pow2
            if loop:
                admit[c].append(q)
                e = v2(s)
                ok = ok and (1 << e) == s
                ok = ok and backward_value((e,), q, c) == 1
                pmod = (-c * pow(q, -1, 1 << 64)) % (1 << 64)
                ok = ok and v2((1 - pmod) % (1 << 64)) == e
    want_plus = [x for x in (3, 7, 15, 31) if x <= qmax_census]
    want_minus = [x for x in (3, 5, 9, 17) if x <= qmax_census]
    checker.check(
        f'margin-Collatz iff (q <= {qmax_census}): loop iff q + c is a '
        f'2-power, letter v_2(q+c) = |1 - p|_2 exponent; admitting '
        f'sets {want_plus} (+1, composite 15 in) and {want_minus} (-1)',
        ok and admit[1] == want_plus and admit[-1] == want_minus)

    # 8. append law (walked) ----------------------------------------------
    ok = True
    n_app = 0
    for q in (3, 5, 9, 17):
        for c in (1, -1):
            s = q + c
            if s & (s - 1):
                continue
            loop_e = v2(s)
            ok = ok and (q * c + 1) // s == c and (q * c + 1) % s == 0
            for r in (1, 2, 3):
                for total in range(r, 11):
                    for word in compositions(total, r):
                        v0 = backward_value(word, q, c)
                        if v0 is None:
                            continue
                        E = sum(word)
                        new = word + (loop_e,)
                        v0n = backward_value(new, q, c)
                        if v0n != v0:
                            ok = False
                            continue
                        if rho_of_word(new, q) != \
                                q * rho_of_word(word, q) + (1 << E):
                            ok = False
                        n_app += 1
    wit = backward_value((6,), 5, -1)
    wit_ok = wit == 13 and rho_of_word((6, 2), 5) == 69 \
        and 5 * rho_of_word((6,), 5) + (1 << 6) == 69 \
        and backward_value((6, 2), 5, -1) == 13
    checker.check(
        f'append law on {n_app} walked chains at loop-admitting (q, c): '
        f'rho\' = q rho + 2^E, v_0 invariant, margin fixed point; '
        f'general-q witness (5,-1,(6,)): rho\' = 69', ok and wit_ok
        and n_app > 0)

    # 9. ladder census -------------------------------------------------------
    mu = {}

    def dfs(v, c, walk, E):
        if walk:
            word = tuple(reversed(walk))
            key = (c, len(word), E)
            rho = rho_of_word(word)
            if key not in mu or rho < mu[key]:
                mu[key] = rho
        if len(walk) == 5:
            return
        m = v % 3
        if m == 0:
            return
        start = 2 if (m == 1) == (c == 1) else 1
        for e in range(start, 17, 2):
            if E + e > 16:
                break
            num = (1 << e) * v - c
            nv = num // 3
            if nv % 2:
                dfs(nv, c, walk + [e], E + e)

    for c in (1, -1):
        dfs(1, c, [], 0)
    ok = True
    counts = {}
    for c, shift in ((-1, 1), (1, 2)):
        pairs = eq = 0
        for (cc, r, E), m in sorted(mu.items()):
            if cc != c:
                continue
            key2 = (c, r + 1, E + shift)
            if key2 not in mu:
                continue
            pairs += 1
            lhs, rhs = mu[key2], 3 * m + (1 << E)
            if lhs > rhs:
                ok = False
            if lhs == rhs:
                eq += 1
        counts[c] = (pairs, eq)
    checker.check(
        f'ladder census (r <= 5, E <= 16, letters <= 16): <= direction '
        f'on every pair; counts c=-1: {counts[-1][0]} pairs / '
        f'{counts[-1][1]} exact, c=+1: {counts[1][0]} / {counts[1][1]} '
        f'(expected 41/21 and 34/9)',
        ok and counts[-1] == LADDER_EXPECTED[-1]
        and counts[1] == LADDER_EXPECTED[1])

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
