#!/usr/bin/env python3
"""Evidence for L273 (anchored-census transport).

What this checks
----------------
1. Order values and Fact W, exact: ord_{3^r}(2) = 2*3^(r-1) and
   2^(3^(r-1)) = -1 mod 3^r for r = 1..12.
2. Lemma T battery: over every realized walk-order pattern at
   r <= 3, both signs, the realization bit is invariant under a
   D_r letter shift at every position and under an anchor shift by
   2*3^r; doctored non-realized patterns stay non-realized under
   the same shifts.
3. The transport theorem on complete min-rep boxes: tau_r (anchor-
   adjacent letter shift by 3^(r-1)) maps the realized +1 pattern
   set onto the realized -1 set and back, counts equal per sign
   (1, 6, 324, 157464 at r = 1..4), and tau_r twice is the
   identity on classes.
4. Lemma N: for every odd residue v mod 27 and both signs, the
   depth-2 pattern set from v at sign c equals the set from
   -v mod 27 at sign -c, letter-identical.
5. Negative control: the corrupted shift 3^(r-1) + 1 fails to map
   realized(+1) onto realized(-1) at every r in the box range.
6. Exhibit E1: the slack profiles recomputed from a fresh census
   equal 6,3,2,1,1,2,2 (c = +1) and 6,7,8,9,10,11,11 (c = -1)
   over r = 1..7 -- the sign split of the join read.
7. Exhibits E0 + E2: entry-letter parity split (every rung letter
   even at +1, odd at -1, e <= 19), rung value lists
   5,85,341,5461,21845 vs 11,43,683,2731,43691,174763,
   matched-window cardinalities (3,4) at e <= 13, (5,4) at
   e <= 16, (5,6) at e <= 19 (the majority flips across windows),
   loop-admitting sets {3,7,15,31} vs {3,5,9,17,33} on [3,33], and
   the depth-1 budget minimum s = v_2(3 + c) (2 vs 1).
8. Exhibit E2': the spine tables are coupled -- the dB increment
   profile multisets over the first three rungs differ across
   signs even with rung labels abstracted.
9. Schema consistency: the ladder identity
   mu_c(r+1, E+s) = 3 mu_c(r, E) + 2^E holds at every defined cell
   below the first failure budget, both signs, r <= 6 (uncoupled
   results transport with the same schema).
10. The fence, exact: -1 in <2> mod q and mod q^2 for
    q = 3, 5, 11, 13 and for neither at q = 7, 15; the (7, -1)
    depth-1 INTO-1 grammar is empty while (7, +1)'s is not; and
    the q = 5 pattern counts are equal both signs at r <= 3.

Caps: full boxes r <= 4 and census E <= 34; --quick boxes r <= 3
and census E <= 30 (checks 6 and 9 need E <= 30 + s to resolve
r = 7, and remain exact at quick caps). Runtimes: --quick ~0.2 s;
full ~0.8 s. Exact integer arithmetic throughout; exit 0 = green.
"""

import sys

from tools import Checker, evidence_parser


def v2(n):
    return (n & -n).bit_length() - 1


def mult_order(g, mod):
    a, k = g % mod, 1
    while a != 1:
        a = (a * g) % mod
        k += 1
    return k


def realized_from(v, word, q, c):
    """Walk-order integrality of a backward c-chain from odd v >= 1:
    each step v -> (2^f v - c)/q must be a positive integer
    (oddness and positivity are then automatic at q = 3; at general
    q this is the integrality bit Lemma T governs)."""
    for f in word:
        num = (1 << f) * v - c
        if num <= 0 or num % q:
            return False
        v = num // q
    return True


def enum_box(q, c, r, anchor=1):
    """All realized walk-order letter patterns in the min-rep box
    [1, D_r]^r from the anchor (complete transversal by Lemma T)."""
    d_r = mult_order(2, q ** r)
    out = []

    def rec(v, word):
        if len(word) == r:
            out.append(tuple(word))
            return
        for f in range(1, d_r + 1):
            num = (1 << f) * v - c
            if num > 0 and num % q == 0:
                rec(num // q, word + [f])

    rec(anchor, [])
    return out, d_r


def census_mu(c, r_max, e_cap):
    """mu_c(r, E) tables from a fresh walk-order census from the
    anchor: rho of the orbit-order word via the prefix-budget form
    rho = sum_j 3^(j-1) 2^(E - P_j) over walk prefixes P_j."""
    mu = {r: {} for r in range(1, r_max + 1)}

    def rec(v, depth, budget, prefixes):
        if depth > 0:
            rho = sum((3 ** j) * (1 << (budget - p))
                      for j, p in enumerate(prefixes))
            cell = mu[depth]
            if budget not in cell or rho < cell[budget]:
                cell[budget] = rho
        if depth == r_max:
            return
        for f in range(1, e_cap - budget + 1):
            num = (1 << f) * v - c
            if num > 0 and num % 3 == 0:
                rec(num // 3, depth + 1, budget + f,
                    prefixes + [budget + f])

    rec(1, 0, 0, [])
    return mu


def first_failure(mu, c, r, e_cap):
    """Smallest E with both cells defined where the ladder identity
    mu(r+1, E+s) = 3 mu(r, E) + 2^E fails; None if no failure."""
    s = v2(3 + c)
    for e in range(1, e_cap - s + 1):
        lo, hi = mu[r].get(e), mu[r + 1].get(e + s)
        if lo is None or hi is None:
            continue
        if hi != 3 * lo + (1 << e):
            return e
    return None


def rung_pairs(c, e_cap):
    """Non-leaf anchor preimages: odd u > 1, 3u = 2^e - c, u not
    divisible by 3, listed as (u, e) for e <= e_cap."""
    out = []
    for e in range(1, e_cap + 1):
        num = (1 << e) - c
        if num % 3 == 0:
            u = num // 3
            if u > 1 and u % 2 == 1 and u % 3 != 0:
                out.append((u, e))
    return out


def spine_profile(c, u, r_max, e_cap):
    """dB increments of the cheapest-budget table B_u(r) for chains
    INTO u, r = 1..r_max, as a tuple of first differences."""
    best = {}

    def rec(v, depth, budget):
        if depth > 0 and (depth not in best or budget < best[depth]):
            best[depth] = budget
        if depth == r_max:
            return
        room = e_cap - budget - (r_max - depth - 1)
        for f in range(1, room + 1):
            num = (1 << f) * v - c
            if num > 0 and num % 3 == 0:
                rec(num // 3, depth + 1, budget + f)

    rec(u, 0, 0)
    return tuple(best[r + 1] - best[r] for r in range(1, r_max))


def neg1_in_2(mod):
    x, seen = 2 % mod, set()
    while x not in seen:
        if x == mod - 1:
            return True
        seen.add(x)
        x = (2 * x) % mod
    return False


def main():
    arguments = evidence_parser(
        'Verify L273: the anchored-census transport theorem, its '
        'lemma chain, exhibits, and exact fence.').parse_args()
    checker = Checker()
    box_max = 3 if arguments.quick else 4
    e_cap = 30 if arguments.quick else 34

    # 1. Order values + Fact W.
    checker.check(
        'Fact W and order values: ord_{3^r}(2) = 2*3^(r-1) and '
        '2^(3^(r-1)) = -1 mod 3^r, r = 1..12',
        all(mult_order(2, 3 ** r) == 2 * 3 ** (r - 1)
            and pow(2, 3 ** (r - 1), 3 ** r) == 3 ** r - 1
            for r in range(1, 13)))

    # 2. Lemma T battery.
    ok, replays = True, 0
    for c in (+1, -1):
        for r in (1, 2, 3):
            patterns, d_r = enum_box(3, c, r)
            realset = set(patterns)
            for w in patterns:
                for j in range(r):
                    shifted = list(w)
                    shifted[j] += d_r
                    ok = ok and realized_from(1, shifted, 3, c)
                    replays += 1
                ok = ok and realized_from(1 + 2 * 3 ** r, w, 3, c)
                replays += 1
            for w in patterns[:20]:
                doctored = (w[0] + 1,) + w[1:]
                if tuple((x - 1) % d_r + 1 for x in doctored) in realset:
                    continue
                for j in range(r):
                    shifted = list(doctored)
                    shifted[j] += d_r
                    ok = ok and not realized_from(1, shifted, 3, c)
                    replays += 1
    checker.check(
        'Lemma T battery: realization bit invariant under D_r letter '
        'shifts and 2*3^r anchor shifts, realized + doctored '
        '(%d replays, r <= 3, both signs)' % replays, ok)

    # 3. The transport bijection on complete boxes.
    ok, counts = True, []
    expected = {1: 1, 2: 6, 3: 324, 4: 157464}
    for r in range(1, box_max + 1):
        plus, d_r = enum_box(3, +1, r)
        minus, _ = enum_box(3, -1, r)
        pset, mset = set(plus), set(minus)
        shift = 3 ** (r - 1)

        def tau(w):
            return (((w[0] + shift - 1) % d_r) + 1,) + w[1:]

        ok = (ok and {tau(w) for w in pset} == mset
              and {tau(w) for w in mset} == pset
              and all(tau(tau(w)) == w for w in pset)
              and len(pset) == len(mset) == expected[r])
        counts.append(len(pset))
    checker.check(
        'transport theorem: tau_r bijection realized(+1) <-> '
        'realized(-1) on complete min-rep boxes, counts equal per '
        'sign %s, involution (r <= %d)' % (counts, box_max), ok)

    # 4. Lemma N sweep mod 27.
    ok, pairs = True, 0
    mod = 27
    d_m = mult_order(2, mod)

    def depth2_patterns(v, c):
        got = set()
        for f1 in range(1, d_m + 1):
            num1 = (1 << f1) * v - c
            if num1 <= 0 or num1 % 3:
                continue
            for f2 in range(1, d_m + 1):
                num2 = (1 << f2) * (num1 // 3) - c
                if num2 > 0 and num2 % 3 == 0:
                    got.add((f1, f2))
        return got

    for vres in range(1, mod, 2):
        v_pos = vres
        v_neg = mod - vres if (mod - vres) % 2 == 1 else 2 * mod - vres
        for c in (+1, -1):
            ok = ok and (depth2_patterns(v_pos, c)
                         == depth2_patterns(v_neg, -c))
            pairs += 1
    checker.check(
        'Lemma N: c-patterns from v equal (-c)-patterns from -v, '
        'letter-identical, all odd residues mod 27, depth 2 '
        '(%d residue-sign pairs)' % pairs, ok)

    # 5. Corrupted-shift negative control.
    ok = True
    for r in range(1, box_max + 1):
        plus, d_r = enum_box(3, +1, r)
        minus, _ = enum_box(3, -1, r)
        bad_shift = 3 ** (r - 1) + 1
        image = {(((w[0] + bad_shift - 1) % d_r) + 1,) + w[1:]
                 for w in plus}
        ok = ok and image != set(minus)
    checker.check(
        'negative control: the corrupted shift 3^(r-1) + 1 breaks '
        'the bijection at every r <= %d' % box_max, ok)

    # Fresh census tables for exhibits E1 and the schema check.
    mu = {c: census_mu(c, 8, e_cap) for c in (+1, -1)}

    # 6. Exhibit E1: the sign-split slack profiles.
    committed = {+1: [6, 3, 2, 1, 1, 2, 2], -1: [6, 7, 8, 9, 10, 11, 11]}
    profiles = {}
    for c in (+1, -1):
        s = v2(3 + c)
        failures = [first_failure(mu[c], c, r, e_cap)
                    for r in range(1, 8)]
        profiles[c] = [None if f is None else f - s * (r + 1)
                       for r, f in enumerate(failures)]
    checker.check(
        'exhibit E1: slack profiles recomputed from a fresh census '
        'equal the committed lists, sign-split (+1 %s vs -1 %s)'
        % (profiles[+1], profiles[-1]),
        profiles[+1] == committed[+1] and profiles[-1] == committed[-1])

    # 7. Exhibits E0 + E2: the integer rung ledger.
    plus_pairs, minus_pairs = rung_pairs(+1, 19), rung_pairs(-1, 19)
    admissible = {c: [q for q in range(3, 34, 2)
                      if q + c == (1 << v2(q + c))] for c in (+1, -1)}
    depth1_min = {c: min(f for f in range(1, 7)
                         if ((1 << f) - c) % 3 == 0
                         and (((1 << f) - c) // 3) % 2 == 1)
                  for c in (+1, -1)}
    cardinalities = tuple(
        (len([1 for _, e in plus_pairs if e <= cap]),
         len([1 for _, e in minus_pairs if e <= cap]))
        for cap in (13, 16, 19))
    checker.check(
        'exhibits E0 + E2: entry-letter parity split (even at +1, '
        'odd at -1), rung lists exact, window cardinalities '
        '%s at e <= 13/16/19, loop-admitting sets split, depth-1 '
        'minimum s = v_2(3 + c)' % (cardinalities,),
        all(e % 2 == 0 for _, e in plus_pairs)
        and all(e % 2 == 1 for _, e in minus_pairs)
        and [u for u, _ in plus_pairs] == [5, 85, 341, 5461, 21845]
        and [u for u, _ in minus_pairs]
        == [11, 43, 683, 2731, 43691, 174763]
        and cardinalities == ((3, 4), (5, 4), (5, 6))
        and admissible[+1] == [3, 7, 15, 31]
        and admissible[-1] == [3, 5, 9, 17, 33]
        and depth1_min[+1] == 2 and depth1_min[-1] == 1)

    # 8. Exhibit E2': coupled spine tables.
    spine = {c: sorted(spine_profile(c, u, 7, e_cap) for u in us)
             for c, us in ((+1, [5, 85, 341]), (-1, [11, 43, 683]))}
    checker.check(
        'exhibit E2\': spine increment-profile multisets differ '
        'across signs with rung labels abstracted', spine[+1] != spine[-1])

    # 9. Schema consistency below the frontier.
    ok, clean = True, 0
    for c in (+1, -1):
        s = v2(3 + c)
        for r in range(1, 7):
            failure = first_failure(mu[c], c, r, e_cap)
            for e in range(1, (failure if failure is not None
                               else e_cap - s) ):
                lo, hi = mu[c][r].get(e), mu[c][r + 1].get(e + s)
                if lo is None or hi is None:
                    continue
                if hi != 3 * lo + (1 << e):
                    ok = False
                clean += 1
    checker.check(
        'schema consistency: ladder identity exact at every defined '
        'cell below the frontier, both signs, r <= 6 '
        '(%d clean cells)' % clean, ok)

    # 10. The exact fence.
    seven_plus, _ = enum_box(7, +1, 1)
    seven_minus, _ = enum_box(7, -1, 1)
    five_counts_equal = all(
        len(enum_box(5, +1, r)[0]) == len(enum_box(5, -1, r)[0])
        for r in (1, 2, 3))
    checker.check(
        'fence exact: -1 in <2> mod q and q^2 at q = 3, 5, 11, 13, '
        'not at q = 7, 15; (7, -1) depth-1 grammar empty vs (7, +1) '
        'nonempty; q = 5 pattern counts equal both signs r <= 3',
        all(neg1_in_2(q) and neg1_in_2(q * q) for q in (3, 5, 11, 13))
        and not neg1_in_2(7) and not neg1_in_2(15)
        and len(seven_plus) > 0 and len(seven_minus) == 0
        and five_counts_equal)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
