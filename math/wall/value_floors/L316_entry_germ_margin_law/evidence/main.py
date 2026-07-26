"""Machine evidence for L316 (entry-germ margin law).

Checks, in exact integer arithmetic throughout:

  A  exhaustive census -- all odd v_0 < 2^14, r = 2..10, both signs
     (147,456 prefix-chains; quick: v_0 < 2^11, r = 2..8, 14,336):
     margin law (a)/(b)/(c), first-slack law, any-root identity.
  B  negative control: a perturbed floor (premium + 1) is refuted
     by the tight corner 113.
  C  spectrum gap: 2^d bar_3(r-d) strictly decreasing in d with
     minimum 2^(r-1) at d = r - 1, for r <= 64.
  D  scoped attainment: all 30 cells (c, r <= 6, d) -- attainer word
     rho equals the floor exactly; ord(2 mod 3^r) = 2*3^(r-1)
     (r <= 12); the first three inhabited class solutions per cell
     forward-verified INTO-1 with germ exactly d; every inhabited E
     respects the truncation (E >= r+1; on +1 also 2^E > rho_d);
     class spacing 2*3^(r-1).
  E  truncation probes: on +1, no class member below the truncation
     exists at any cell with r <= 14 (quick: r <= 8); on -1, every
     sub-threshold class solution (E <= r) carries no chain of the
     cell's germ, r <= 10; the two edge instances (+1,3,1) E=1 and
     (-1,3,2) E=2 behave exactly as stated.
  F  bar-riders: v_0 = 2^m - 1 (c = +1), m <= 40 plus m = 180
     (quick: m <= 20), windows r <= min(m, 12): rho = bar_3(r)
     exactly on the all-ones prefix.
  G  funded-arrival family 8t + 3: germ exactly 2; at r = 10 the
     premium floor 2^2 bar_3(8) and first-slack valuation 2 hold on
     2,000 members (quick: 200).
  H  corner values: mu_+/-(2,4) = 7/11, mu_+/-(2,10) = 7/11,
     mu_+/-(3,10) = 79/29 by word-complete cell enumeration; the
     tight corner 113 -> 85 -> 1 walked (word (2,8), germ 1,
     rho = 7 = bar_3(2) + 2 bar_3(1)).

Runtime: --quick ~1 s; default (full) ~5 s. Exit 0 = all pass.
"""

import sys
from itertools import product

from tools import Checker, evidence_parser, v2
from tools.core.maps import syr_step

INF = float('inf')


def bar3(k):
    return 3**k - 2**k


def germ(v0, c):
    return INF if v0 + c == 0 else v2(v0 + c)


def chain(v0, c, r):
    """Walk r full-extraction odd steps; return (letters, rho, E, v_r)."""
    letters, rho, e_total, v = [], 0, 0, v0
    for _ in range(r):
        rho = 3 * rho + 2**e_total  # adds 3^(r-1-j) 2^(E_j) in Horner form
        v, e = syr_step(v, b=c)
        letters.append(e)
        e_total += e
    return letters, rho, e_total, v


def floor_value(r, d):
    return bar3(r) + 2**d * bar3(r - d)


def attainer_word_rho(r, d):
    """rho of the word (1^(d-1), 2, 1^(r-1-d), e_r); e_r never enters rho."""
    rho, e_total = 0, 0
    for j in range(r):
        rho = 3 * rho + 2**e_total
        e_total += 2 if j == d - 1 else 1
    return rho


def class_solutions(c, rho_d, r, e_max):
    """All E in [1, e_max] with 2^E == c * rho_d (mod 3^r)."""
    m = 3**r
    target = (c * rho_d) % m
    return [e for e in range(1, e_max + 1) if pow(2, e, m) == target]


arguments = evidence_parser('Verify L316, the entry-germ margin law.').parse_args()
checker = Checker()

# --- A: exhaustive census + any-root identity -------------------------------
v0_cap = 2**11 if arguments.quick else 2**14
r_max = 8 if arguments.quick else 10
expected = (v0_cap // 2) * (r_max - 1) * 2  # odd roots x r values x signs
count, violations = 0, 0
for v0 in range(1, v0_cap, 2):
    for c in (1, -1):
        d = germ(v0, c)
        letters, rho, e_total, v = [], 0, 0, v0
        for j in range(r_max):
            rho = 3 * rho + 2**e_total
            v, e = syr_step(v, b=c)
            letters.append(e)
            e_total += e
            r = j + 1
            if r < 2:
                continue
            count += 1
            ok = 2**e_total * v == 3**r * v0 + c * rho  # any-root identity
            if d >= r:
                ok = ok and rho == bar3(r)
            else:
                ok = (ok and rho >= floor_value(r, d)
                      and v2(rho - bar3(r)) == d)
            ok = ok and (rho == bar3(r)) == (d >= r)
            if not ok:
                violations += 1
checker.check('A census size = %d' % expected, count == expected,
              'walked %d' % count)
checker.check('A margin law + first-slack + any-root identity, 0 violations',
              violations == 0, '%d violations' % violations)
if not arguments.quick:
    checker.check('A census is the 147,456-chain box', count == 147456)

# --- B: negative control ----------------------------------------------------
_, rho_113, _, v_113 = chain(113, 1, 2)
d_113 = germ(113, 1)
checker.check('B perturbed floor refuted by 113',
              rho_113 < floor_value(2, d_113) + 1 and v_113 == 1,
              'rho = %d, floor+1 = %d' % (rho_113, floor_value(2, d_113) + 1))

# --- C: spectrum gap --------------------------------------------------------
gap_ok = True
for r in range(2, 65):
    premiums = [2**d * bar3(r - d) for d in range(1, r)]
    if any(premiums[i] <= premiums[i + 1] for i in range(len(premiums) - 1)):
        gap_ok = False
    if premiums[-1] != 2**(r - 1):
        gap_ok = False
checker.check('C premium strictly decreasing, min = 2^(r-1), r <= 64', gap_ok)

# --- D: scoped attainment at all 30 cells -----------------------------------
ord_ok = all(pow(2, 2 * 3**(r - 1), 3**r) == 1
             and all(pow(2, k, 3**r) != 1
                     for k in range(1, 2 * 3**(r - 1))
                     if (2 * 3**(r - 1)) % k == 0)
             for r in range(2, 13))
checker.check('D ord(2 mod 3^r) = 2*3^(r-1), r = 2..12', ord_ok)

cells_ok, spacing_ok, trunc_ok = True, True, True
for c, r in product((1, -1), range(2, 7)):
    for d in range(1, r):
        rho_d = attainer_word_rho(r, d)
        if rho_d != floor_value(r, d):
            cells_ok = False
            continue
        sols = class_solutions(c, rho_d, r, 10 * 3**(r - 1) + r + 30)
        if len(sols) >= 2:
            spacing_ok = spacing_ok and all(
                b - a == 2 * 3**(r - 1) for a, b in zip(sols, sols[1:]))
        realized = 0
        for e_val in sols:
            above = e_val >= r + 1 and (c == -1 or 2**e_val > rho_d)
            v0, rem = divmod(2**e_val - c * rho_d, 3**r)
            if rem or v0 < 1:
                if above:
                    trunc_ok = False  # above the truncation must inhabit
                continue
            letters, rho, e_total, v = chain(v0, c, r)
            good = (v == 1 and rho == rho_d and germ(v0, c) == d
                    and letters[:r - 1] == [1] * (d - 1) + [2] + [1] * (r - 1 - d)
                    and e_total == e_val)
            if good != above:
                trunc_ok = False  # attainers live exactly above the truncation
            if good:
                realized += 1
                if realized == 3:
                    break
        if realized < 3:
            cells_ok = False
checker.check('D all 30 cells attained exactly as scoped (3 class members each)',
              cells_ok)
checker.check('D class spacing exactly 2*3^(r-1)', spacing_ok)
checker.check('D attainers = class members above the truncation, exactly',
              trunc_ok)

# --- E: sub-threshold structure of the truncation ---------------------------
# Sub-threshold class solutions live at E <= max(r, log2(rho_d)) < 2r, so a
# scan of E in [1, 2r] is complete. In range they are exactly two algebraic
# families: (+1, d = r-2) at E = r-2 with root v_0 = -1, and (-1, d = r-1)
# at E = r-1 with root the pole v_0 = 1 (infinite germ). Neither carries a
# chain of the cell's germ.
sub_r_max = 12 if arguments.quick else 20
pattern_ok, family_ok = True, True
for c in (1, -1):
    for r in range(2, sub_r_max + 1):
        m = 3**r
        for d in range(1, r):
            rho_d = attainer_word_rho(r, d)
            target = (c * rho_d) % m
            sub = [e for e in range(1, 2 * r + 1)
                   if pow(2, e, m) == target and (e <= r or 2**e <= rho_d)]
            if c == 1 and d == r - 2 and r >= 3:
                expected = [r - 2]
            elif c == -1 and d == r - 1:
                expected = [r - 1]
            else:
                expected = []
            if sub != expected:
                pattern_ok = False
for r in range(3, sub_r_max + 1):
    plus_rho = attainer_word_rho(r, r - 2)
    minus_rho = attainer_word_rho(r, r - 1)
    if plus_rho != 3**r + 2**(r - 2) or 2**(r - 2) - plus_rho != -(3**r):
        family_ok = False  # plus family: root exactly v_0 = -1
    if minus_rho != 3**r - 2**(r - 1):
        family_ok = False  # minus family: root exactly the pole v_0 = 1
checker.check('E sub-threshold class solutions = the two families exactly, '
              'r <= %d' % sub_r_max, pattern_ok)
checker.check('E family algebra: rho = 3^r + 2^(r-2) (root -1) and '
              '3^r - 2^(r-1) (root the pole)', family_ok)
checker.check('E edge instances at r = 3: (+1,3,1) E=1 and (-1,3,2) E=2',
              1 in class_solutions(1, attainer_word_rho(3, 1), 3, 5)
              and 2 in class_solutions(-1, attainer_word_rho(3, 2), 3, 5)
              and (4 + attainer_word_rho(3, 2)) // 27 == 1
              and germ(1, -1) == INF)

# --- F: bar-riders ----------------------------------------------------------
m_values = list(range(2, 21 if arguments.quick else 41)) + \
    ([] if arguments.quick else [180])
riders_ok = True
for m in m_values:
    v0 = 2**m - 1
    if germ(v0, 1) != m:
        riders_ok = False
    r = min(m, 12)
    letters, rho, _, _ = chain(v0, 1, r)
    if rho != bar3(r) or letters[:r - 1] != [1] * (r - 1):
        riders_ok = False
checker.check('F bar-riders 2^m - 1: germ m, zero premium, all-ones prefix',
              riders_ok)

# --- G: funded-arrival family 8t + 3 ----------------------------------------
members = 200 if arguments.quick else 2000
funded_ok = True
for t in list(range(members)) + [2**165]:  # one ~2^168 member
    v0 = 8 * t + 3
    if germ(v0, 1) != 2:
        funded_ok = False
    _, rho, _, _ = chain(v0, 1, 10)
    if rho < floor_value(10, 2) or v2(rho - bar3(10)) != 2:
        funded_ok = False
checker.check('G family 8t + 3: germ 2 exactly, r = 10 floor + first-slack 2',
              funded_ok)

# --- H: corner values by word-complete cell enumeration ---------------------
def cell_min_rho(c, r, e_total):
    """Minimum rho over INTO-1 c-chains with profile (r, E), word-complete."""
    best = None
    for word in product(range(1, e_total - r + 2), repeat=r):
        if sum(word) != e_total:
            continue
        rho, acc = 0, 0
        for e in word:
            rho = 3 * rho + 2**acc
            acc += e
        v0, rem = divmod(2**e_total - c * rho, 3**r)
        if rem or v0 < 1 or v0 % 2 == 0:
            continue
        letters, rho_fwd, _, v = chain(v0, c, r)
        if v == 1 and tuple(letters) == word and rho_fwd == rho:
            best = rho if best is None else min(best, rho)
    return best

corners = {(1, 2, 4): 7, (-1, 2, 4): 11, (1, 2, 10): 7, (-1, 2, 10): 11,
           (1, 3, 10): 79, (-1, 3, 10): 29}
corners_ok = all(cell_min_rho(c, r, e) == mu
                 for (c, r, e), mu in corners.items())
checker.check('H corners mu_+/-(2,4) = 7/11, (2,10) = 7/11, (3,10) = 79/29',
              corners_ok)

letters_113, rho_113, e_113, v_113 = chain(113, 1, 2)
checker.check('H tight corner 113 -> 85 -> 1: word (2,8), germ 1, rho = 7',
              letters_113 == [2, 8] and e_113 == 10 and v_113 == 1
              and germ(113, 1) == 1 and rho_113 == 7 == bar3(2) + 2 * bar3(1))

sys.exit(checker.finish())
