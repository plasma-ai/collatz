#!/usr/bin/env python3
"""Evidence for L94 (entry chaining and height rigidity).

What this checks
----------------
1. Chaining + sharp horizon (i) at w = 10 (x_w = -1) and w = 10100
   (x_w = -5): for every depth d in the sweep and two exact-depth
   positive entries per depth, the per-step ledger
   v_2(C^t(y) - z_t) = d - e_w(t) holds at every horizon time, the
   itinerary agrees with w^inf there, and the first disagreement
   falls exactly at the first t* with e_w(t*) = d.
2. Two-germ decomposition (ii) for the ordered germ pairs
   (10, 10100) and (10100, 10): at every horizon step, the min
   formula at non-ties and the >= lead + 1 bound at ties, exactly.
3. Forbidden region is empty (iii): entries at -1 of exact depths
   8..20 (two odd multipliers each) swept through their horizons
   against all five -5-cycle points: every arrival strictly beyond
   the local height H_t happens at a tie (lead = H_t), and ZERO
   deep (>= 3) non-tie beyond-height arrivals exist; the tie
   channel itself is realized (nonzero tie count -- the scanner
   can find things).
4. Same-cycle clause (iv): entries at -5 of exact depth d = 4..29
   arrive at the next phase point -14 at full residual depth d
   (lead(1) = d, no halvings consumed yet).
5. Height table: exhaustive necklace enumeration of golden-mean
   words of period <= 9 (cyclic no-11, primitive, expanding,
   realizable) yields exactly 4 cycles (those of -1 and -5 plus
   the period-7 and period-9 rational necklaces); all 12 ordered
   cycle pairs have finite height, the all-phases maximum is 8,
   attained exactly at the phase pair (-38/11, -146/49), and the
   height H(w=10 -> -5) = max phase valuation is exactly 2.
6. The 27-orbit anchor: v_2(31 + 1) = 5, and within 31's depth-5
   horizon at -1 the arrival sequence against the target -5 obeys
   (ii) at every step with EXACTLY ONE tie step, realized at value
   107 (t = 6, lead = H = 2, arrival depth v_2(112) = 4) -- the
   real handoff into the -5 episode.
7. Corrected run decomposition (v) with the -5-cycle germ system:
   B = 2 recomputed as the exact max over non-matching phase pairs;
   every consecutive pair of deep (> B) arrivals along the orbits
   of 27, 15099, and exact-depth entries near -5 (depths 5..12)
   classifies as exactly one of phase-match (exact ledger) / tie
   (lead = H_t <= B, next depth >= H_t + 1) / exhaustion
   (>= d_i halvings spent), with all three classes realized; the
   two same-cycle tie witnesses are pinned (27: value 94 against
   -10 at depth 3 = H + 1 while the phase stands at -14; 15099:
   entry depth 8, value 57334 at offset 11 arriving at -10 at
   depth 13 from ledger 2).
8. 5x+1 falsifier control: the identical chaining ledger at 5n+1's
   germ -1 (word 100), the decomposition toward the second 5n+1
   germ -1/3 (word 10) at every horizon step, and the finite cross
   height H(100 -> -1/3) = 1 -- the page is map-generic
   bookkeeping; impossibility content must come from elsewhere.

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.2 s in both --quick and full modes (the modes differ
only in the depth of the chaining and 5x+1 sweeps).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser, v2

# ------------------------------------------------------------- charter map


def c_rat(x, m=3):
    """One charter step on a rational with odd denominator."""
    if x.numerator % 2 == 0:
        return x / 2
    return m * x + 1


def c_int(n, m=3):
    """One charter step on an integer."""
    return n // 2 if n % 2 == 0 else m * n + 1


def v2x(x):
    """2-adic valuation of a nonzero int or Fraction (odd denom)."""
    if isinstance(x, Fraction):
        return v2(x.numerator)
    return v2(x)


def period_map(word, m=3):
    """(M, c) of the affine period map of a 01-word in word order."""
    M, c = Fraction(1), Fraction(0)
    for symbol in word:
        if symbol == '1':
            M, c = m * M, m * c + 1
        else:
            M, c = M / 2, c / 2
    return M, c


def fixed_point(word, m=3):
    M, c = period_map(word, m)
    return c / (1 - M)


def cycle_points(word, m=3):
    """The rational cycle z_0, ..., z_{p-1} through the word's germ."""
    z = fixed_point(word, m)
    points = [z]
    for _ in range(len(word) - 1):
        z = c_rat(z, m)
        points.append(z)
    return points


def evens_prefix(word, t):
    """e_w(t): even symbols among the first t symbols of word^inf."""
    p = len(word)
    full, rest = divmod(t, p)
    return full * word.count('0') + word[:rest].count('0')


def exact_depth_entries(x_w, d, count=2):
    """The `count` smallest positive integers with v_2(n - x_w) = d."""
    q, r = x_w.denominator, x_w.numerator
    base = (r * pow(q, -1, 2 ** (d + 1))) % 2 ** (d + 1)
    found = []
    n = base % 2 ** d
    while len(found) < count:
        if n > 0 and v2x(n - x_w) == d:
            found.append(n)
        n += 2 ** d
    return found


# ------------------------------------------------------------------- main

arguments = evidence_parser(
    'Verify L94: chaining/sharp horizon, two-germ decomposition, '
    'height obstruction, same-cycle clause, run decomposition, and '
    'the 5x+1 map-genericity control.').parse_args()
checker = Checker()

deep_max = 20 if arguments.quick else 34

# 1. chaining + sharp horizon
for word, m in (('10', 3), ('10100', 3)):
    x_w = fixed_point(word)
    zs = cycle_points(word)
    p = len(word)
    ok, entries = True, 0
    for d in range(word.count('0') + 1, deep_max + 1):
        for y in exact_depth_entries(x_w, d):
            entries += 1
            value, t = y, 0
            # walk to exhaustion, checking ledger + symbols in-horizon
            while evens_prefix(word, t) <= d - 1:
                lead = d - evens_prefix(word, t)
                if v2x(value - zs[t % p]) != lead:
                    ok = checker.check(
                        f'ledger {word} d={d} t={t}', False)
                symbol = '1' if value % 2 else '0'
                if symbol != word[t % p]:
                    ok = checker.check(
                        f'symbol {word} d={d} t={t}', False)
                value = c_int(value)
                t += 1
            # t is now the first time with e_w(t) = d: parity differs
            if (value % 2) == (zs[t % p].numerator % 2):
                ok = checker.check(f'sharpness {word} d={d}', False)
    checker.check(f'(i) chaining + per-step ledger + sharp horizon at '
                  f'w={word}, {entries} exact-depth entries', ok)

# 2. two-germ decomposition on ordered germ pairs
for word, target_word in (('10', '10100'), ('10100', '10')):
    x_w, xi = fixed_point(word), fixed_point(target_word)
    zs = cycle_points(word)
    p = len(word)
    ok, ties = True, 0
    for d in range(word.count('0') + 1, min(deep_max, 25) + 1):
        for y in exact_depth_entries(x_w, d):
            value, t = y, 0
            while evens_prefix(word, t) <= d - 1:
                lead = d - evens_prefix(word, t)
                H = v2x(zs[t % p] - xi)
                got = v2x(value - xi)
                if lead != H:
                    if got != min(lead, H):
                        ok = checker.check(
                            f'min formula {word}->{target_word} d={d} '
                            f't={t}', False)
                else:
                    ties += 1
                    if got < lead + 1:
                        ok = checker.check(
                            f'tie bound {word}->{target_word} d={d} '
                            f't={t}', False)
                value = c_int(value)
                t += 1
    checker.check(f'(ii) decomposition at ({word} -> {target_word}): min '
                  f'at non-ties, >= lead + 1 at {ties} ties', ok and ties > 0)

# 3. forbidden region empty + armed tie channel
x_w = Fraction(-1)
zs10 = cycle_points('10')
targets = cycle_points('10100')
forbidden, tie_hits, ok = 0, 0, True
for d1 in range(8, 21):
    for mult in range(1, 40, 2):
        y = mult * 2 ** d1 - 1
        if v2x(y - x_w) != d1:
            continue
        value, t = y, 0
        while evens_prefix('10', t) <= d1 - 1:
            lead = d1 - evens_prefix('10', t)
            z = zs10[t % 2]
            for xi in targets:
                H = v2x(z - xi)
                got = v2x(value - xi) if Fraction(value) != xi else None
                if got is not None and got > H:
                    if lead != H:
                        forbidden += 1
                    elif got >= 3:
                        tie_hits += 1
            value = c_int(value)
            t += 1
checker.check('(iii) forbidden region: zero deep non-tie beyond-height '
              f'in-horizon arrivals at -1 -> -5-cycle sweeps '
              f'(ties realized: {tie_hits})',
              forbidden == 0 and tie_hits > 0)

# 4. same-cycle phase-match at full residual depth
x_w5 = Fraction(-5)
ok = True
for d in range(4, 30):
    for y in exact_depth_entries(x_w5, d):
        if v2x(c_int(y) - Fraction(-14)) != d:
            ok = checker.check(f'(iv) phase match d={d}', False)
checker.check('(iv) same-cycle arrivals at the matching phase -14 at '
              'full residual depth, d = 4..29', ok)

# 5. height table over realizable expanding cycles of period <= 9


def necklaces(max_p):
    """Primitive cyclic-no-11 binary necklaces with >= 1 odd symbol,
    canonical (lexicographically minimal rotation), period <= max_p."""
    seen = set()
    for p in range(2, max_p + 1):
        for bits in range(1, 2 ** p):
            word = format(bits, f'0{p}b')
            if '11' in word + word[0]:
                continue
            rotations = {word[i:] + word[:i] for i in range(p)}
            canon = min(rotations)
            if canon in seen or len(rotations) < p:
                continue
            seen.add(canon)
            yield canon


cycles = []
for word in necklaces(9):
    M, _ = period_map(word)
    if M <= 1:
        continue
    x = fixed_point(word)
    orbit_pts = cycle_points(word)
    # realizability: the germ's own itinerary spells the word
    if all(('1' if pt.numerator % 2 else '0') == word[i]
           for i, pt in enumerate(orbit_pts)):
        cycles.append((word, frozenset(orbit_pts)))
pairs = {}
for w1, pts1 in cycles:
    for w2, pts2 in cycles:
        if pts1 != pts2:
            pairs[w1, w2] = max((v2x(z - xi), z, xi)
                                for z in pts1 for xi in pts2)
all_phase_max = max(pairs.values())
h_10_to_minus5 = max(v2x(z - Fraction(-5)) for z in cycle_points('10'))
checker.check('height table: exactly 4 realizable expanding cycles of '
              'period <= 9, all 12 ordered cycle pairs of finite height, '
              'all-phases maximum 8 at the pair (-38/11, -146/49), '
              'H(10 -> -5) = 2',
              len(cycles) == 4 and len(pairs) == 12
              and all_phase_max[0] == 8
              and {all_phase_max[1], all_phase_max[2]}
              == {Fraction(-38, 11), Fraction(-146, 49)}
              and h_10_to_minus5 == 2)

# 6. the 27-orbit anchor: 31's horizon at -1 against the target -5
value, t, ties_seen, ok = 31, 0, [], v2(31 + 1) == 5
while evens_prefix('10', t) <= 4:
    lead = 5 - evens_prefix('10', t)
    z = zs10[t % 2]
    H = v2x(z - Fraction(-5))
    got = v2x(value - Fraction(-5))
    if lead != H:
        ok = ok and got == min(lead, H)
    else:
        ties_seen.append((t, value, got))
    value = c_int(value)
    t += 1
checker.check('27-orbit anchor: within 31\'s depth-5 horizon the -5 '
              'target obeys (ii) with exactly one tie, at value 107 '
              '(lead = H = 2, arrival depth 4)',
              ok and ties_seen == [(6, 107, 4)])

# 7. corrected run decomposition with the -5-cycle germ system
germ_points = cycle_points('10100')
words_by_point = {}
for i, pt in enumerate(germ_points):
    words_by_point[pt] = '10100'[i:] + '10100'[:i]
B = max(v2x(z - xi) for z in germ_points for xi in germ_points if z != xi)


def deep_arrivals(n0, max_steps):
    """Deep (> B) arrivals (t, germ point, depth) along the orbit."""
    events, value = [], n0
    for t in range(max_steps):
        for pt in germ_points:
            if Fraction(value) != pt and v2x(value - pt) > B:
                events.append((t, pt, v2x(value - pt)))
        if value == 1:
            break
        value = c_int(value)
    return events


def orbit_evens(n0, t_from, t_to):
    value, evens = n0, 0
    for t in range(t_to):
        if t >= t_from and value % 2 == 0:
            evens += 1
        value = c_int(value)
    return evens


def phase_after(pt, steps):
    for _ in range(steps):
        pt = c_rat(pt)
    return pt


counts = {'match': 0, 'tie': 0, 'exhaustion': 0}
ok = B == 2
seeds = [27, 15099] + [2 ** d - 5 for d in range(5, 13)]
witnessed = set()
for n0 in seeds:
    events = deep_arrivals(n0, 3000)
    for (t1, pt1, d1), (t2, pt2, d2) in zip(events, events[1:]):
        halvings = orbit_evens(n0, t1, t2)
        if halvings >= d1:
            counts['exhaustion'] += 1
            continue
        z = phase_after(pt1, t2 - t1)
        if z == pt2:
            counts['match'] += 1
            if d2 != d1 - halvings:
                ok = checker.check(f'(v) ledger {n0} t={t2}', False)
        else:
            counts['tie'] += 1
            lead = d1 - halvings
            H = v2x(z - pt2)
            if lead != H or H > B or d2 < H + 1:
                ok = checker.check(f'(v) tie {n0} t={t2}', False)
            if (n0, pt2, d2) in ((27, Fraction(-10), 3),
                                 (15099, Fraction(-10), 13)):
                witnessed.add((n0, d2))
checker.check('(v) corrected trichotomy: B = 2, every consecutive deep '
              f'pair classifies (match/tie/exhaustion = '
              f'{counts["match"]}/{counts["tie"]}/{counts["exhaustion"]}), '
              'witnesses 27 (depth 3 tie at -10) and 15099 (depth 13 '
              'from ledger 2) pinned',
              ok and all(counts.values())
              and witnessed == {(27, 3), (15099, 13)})

# 8. 5x+1 falsifier control
x100 = fixed_point('100', m=5)
x10_5 = fixed_point('10', m=5)
zs100 = cycle_points('100', m=5)
ok = x100 == -1 and x10_5 == Fraction(-1, 3)
for d in range(3, (14 if arguments.quick else 24) + 1):
    for y in exact_depth_entries(Fraction(-1), d):
        value, t = y, 0
        while evens_prefix('100', t) <= d - 1:
            lead = d - evens_prefix('100', t)
            if v2x(value - zs100[t % 3]) != lead:
                ok = checker.check(f'5x+1 ledger d={d} t={t}', False)
            H = v2x(zs100[t % 3] - x10_5)
            got = v2x(value - x10_5)
            if lead != H:
                ok = ok and got == min(lead, H)
            elif got < lead + 1:
                ok = checker.check(f'5x+1 tie d={d} t={t}', False)
            value = c_int(value, m=5)
            t += 1
H_cross = max(v2x(z - x10_5) for z in zs100)
checker.check('5x+1 control: chaining ledger + decomposition toward '
              '-1/3 under 5n+1, cross height H(100 -> -1/3) = 1',
              ok and H_cross == 1)

sys.exit(checker.finish())
