#!/usr/bin/env python3
"""Evidence for L253 (margin-Collatz lemma + three-way comparison).

What this checks
----------------
1. Loop-iff census: for every odd q in [3, 33], both signs, a
   direct backward search (letters e <= 30) finds a trailing anchor
   self-loop iff q + c is a power of 2, with letter exactly
   v_2(q + c); the admitting sets in-fence are {3, 5, 9, 17, 33}
   (c = -1) and {3, 7, 15, 31} (c = +1) -- the composite member 15
   included (the set is {2^e - 1 : e >= 2}, not the Mersenne
   primes).
2. Append law, walked: on every realized chain of the enumeration
   fence at every loop-admitting walked pair (q, c), q in
   {3, 5, 7, 9, 15, 17}, appending the loop letter yields a
   realized chain with v_0' = v_0 and rho' = q rho + 2^E exactly --
   including the general-q witness q = 5, c = -1, word (6):
   rho' = 69 = 5 * 1 + 2^6 (and NOT 3 * 1 + 2^6 = 67: the
   multiplier is q, never a literal 3).
3. Margin fixed point: s -> (q s + 1)/2^{v_2(q+c)} fixes s = c at
   every loop-admitting pair (because 2^{v_2(q+c)} = q + c), and
   the map is the Collatz step only at q = 3 ((3s+1)/2 at c = -1,
   (3s+1)/4 at c = +1; multiplier q != 3 elsewhere).
4. Corner family (depth identification): the word (2t, 1, 8, 26)
   (ORBIT order) walks at (3, +1) to rho = 527 2^{2t} + 27 and
   81 v_0 = 2^{2t+35} - 527 2^{2t} - 27; the -1 source word
   (2t + 5, 1, 1, 1) walks to 81 v = 2^{2t+8} + 608 2^{2t} + 27;
   the pairing identities v_2(v + v_0) = 2t and v_2(v_0 - v) = 1
   hold exactly; the undercut gap is 608 - 527 = 81 = 3^4 (one
   offset-lattice step at (r, k) = (4, 2t)).
5. Ends-complementarity, mechanical face: at q = 3, both signs,
   realization verdicts are invariant under last-letter shift
   e_last -> e_last + 2 3^{r-1}, and the suffix-sum word
   polynomial for rho never reads the last letter (perturbation
   check) while matching the identity-derived rho on every
   realized word.
6. Ladder census at the fence (q = 3, r <= 5, E <= 16, letters
   <= 16): the injection mu_c(r+1, E+s) <= q mu_c(r, E) + 2^E
   holds on every realized pair; the equality census is exactly
   21 of 41 pairs (c = -1) and 9 of 34 (c = +1).

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick: corner family t <= 4, letter-shift sweep
r <= 3), ~0.2 s (default = full: t <= 12, letter-shift sweep r <= 4
over the complete letter grid at letter cap 8).
"""

import sys

from tools import Checker, evidence_parser


# ------------------------------------------------------------ basics

def v2(n):
    """2-adic valuation of a nonzero integer."""
    n = abs(int(n))
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def is_pow2(n):
    return n >= 1 and n & (n - 1) == 0


def back_step(v, e, q, c):
    """Letter-e backward preimage of v under M_{q,c}, or None."""
    num = (1 << e) * v - c
    if num % q:
        return None
    u = num // q
    if u <= 0 or u % 2 == 0:
        return None
    return u


def walk(word_orbit, q, c):
    """Walk an ORBIT-ordered word backward from the anchor.

    Returns (v_0, E, rho) if realized (all steps odd positive), else
    None. rho is read from the margin identity q^r v_0 = 2^E - c rho.
    """
    v = 1
    for e in reversed(word_orbit):
        v = back_step(v, e, q, c)
        if v is None:
            return None
    E = sum(word_orbit)
    r = len(word_orbit)
    rho = c * ((1 << E) - q ** r * v)
    return v, E, rho


def enumerate_chains(q, c, r_max, e_max, letter_max):
    """All realized INTO-1 chains: {(r, E): list of (rho, v_0)}."""
    table = {}
    frontier = [(1, 0, ())]  # (value, E, walk-order word)
    for r in range(1, r_max + 1):
        nxt = []
        for v, E, w in frontier:
            for e in range(1, letter_max + 1):
                if E + e > e_max:
                    break
                u = back_step(v, e, q, c)
                if u is None:
                    continue
                E2, w2 = E + e, w + (e,)
                rho = c * ((1 << E2) - q ** r * u)
                table.setdefault((r, E2), []).append((rho, u))
                nxt.append((u, E2, w2))
        frontier = nxt
    return table


# -------------------------------------------------------------- main

arguments = evidence_parser(
    'Verify L253: margin-Collatz lemma, append law, corner-family '
    'depth identification, last-letter invariance, ladder census.'
).parse_args()
checker = Checker()

T_MAX = 4 if arguments.quick else 12
SHIFT_R_MAX = 3 if arguments.quick else 4

# 1. loop-iff census, odd q in [3, 33], both signs
census_ok, sets = True, {1: [], -1: []}
for q in range(3, 34, 2):
    for c in (1, -1):
        found = [e for e in range(1, 31) if back_step(1, e, q, c) == 1]
        admit = is_pow2(q + c)
        if admit:
            census_ok &= found == [v2(q + c)]
            sets[c].append(q)
        else:
            census_ok &= found == []
checker.check(
    'loop iff q + c a 2-power, letter v_2(q + c), odd q <= 33 both '
    'signs; admitting sets {3,5,9,17,33} / {3,7,15,31} incl. '
    'composite 15',
    census_ok and sets[-1] == [3, 5, 9, 17, 33]
    and sets[1] == [3, 7, 15, 31])

# 2. append law on every realized chain at admitting walked pairs
WALKED = [(3, 1), (3, -1), (5, -1), (7, 1), (9, -1), (15, 1), (17, -1)]
append_ok, appended = True, 0
for q, c in WALKED:
    s = v2(q + c)
    table = enumerate_chains(q, c, r_max=3, e_max=12, letter_max=12)
    for (r, E), chains in table.items():
        for rho, u in chains:
            # appending the loop letter keeps v_0 (the loop step maps
            # 1 to 1), so the margin identity gives rho' directly
            rho2 = c * ((1 << (E + s)) - q ** (r + 1) * u)
            append_ok &= rho2 == q * rho + (1 << E)
            appended += 1
checker.check(
    f'append law rho\' = q rho + 2^E, v_0 invariant, on {appended} '
    'realized chains across admitting walked (q, c)',
    append_ok and appended >= 100)

# the repair witness: q = 5, c = -1, word (6)
w = walk((6,), 5, -1)
witness_ok = w is not None and w[0] == 13 and w[2] == 1
rho_prime = -1 * ((1 << 8) - 5 ** 2 * 13)  # append letter s = 2
checker.check(
    'repair witness (5, -1) word (6): rho = 1, appended rho\' = 69 '
    '= 5 rho + 2^6 (not 3 rho + 2^6 = 67)',
    witness_ok and rho_prime == 69 and rho_prime != 67)

# 3. margin fixed point + q = 3-only Collatz step
fp_ok = True
for q, c in WALKED:
    s = v2(q + c)
    fp_ok &= (1 << s) == q + c            # the reason the point fixes
    fp_ok &= (q * c + 1) % (1 << s) == 0  # integrality at s = c
    fp_ok &= (q * c + 1) // (1 << s) == c
checker.check(
    'margin map s -> (q s + 1)/2^{v_2(q+c)} fixes s = c at every '
    'admitting pair (2^{v_2(q+c)} = q + c); Collatz-step form '
    '(multiplier 3) exactly at q = 3',
    fp_ok and v2(3 - 1) == 1 and v2(3 + 1) == 2)

# 4. corner family, t = 1..T_MAX
corner_ok = True
for t in range(1, T_MAX + 1):
    plus = walk((2 * t, 1, 8, 26), 3, 1)
    minus = walk((2 * t + 5, 1, 1, 1), 3, -1)
    corner_ok &= plus is not None and minus is not None
    if not corner_ok:
        break
    v0, E_p, rho_p = plus
    v, E_m, rho_m = minus
    corner_ok &= rho_p == 527 * (1 << (2 * t)) + 27
    corner_ok &= 81 * v0 == (1 << (2 * t + 35)) - 527 * (1 << (2 * t)) - 27
    corner_ok &= 81 * v == (1 << (2 * t + 8)) + 608 * (1 << (2 * t)) + 27
    corner_ok &= v2(v + v0) == 2 * t and v2(v0 - v) == 1
checker.check(
    f'corner family t = 1..{T_MAX}: (2t,1,8,26) walks to rho = '
    '527 2^{2t} + 27, pairing identities v_2(v + v_0) = 2t, '
    'v_2(v_0 - v) = 1; gap 608 - 527 = 81 = 3^4',
    corner_ok and 608 - 527 == 81 == 3 ** 4)

# 5. last-letter invariance + prefix-supported word polynomial
def rho_poly(word_orbit, q):
    """Word polynomial: rho(w) = sum_i q^{r-1-i} 2^{E_{i-1}} with
    prefix sums E_{i-1} = e_0 + ... + e_{i-1} (E_{-1} = 0). Reads
    only e_0 .. e_{r-2}: the last orbit letter (the step into the
    anchor) never enters."""
    r = len(word_orbit)
    total, prefix = 0, 0
    for i in range(r):
        total += q ** (r - 1 - i) * (1 << prefix)
        prefix += word_orbit[i]
    return total


shift_ok, poly_ok, pairs = True, True, 0
for c in (1, -1):
    for r in range(1, SHIFT_R_MAX + 1):
        per = 2 * 3 ** (r - 1)
        cap = 8
        words = [()]
        for _ in range(r):
            words = [w + (e,) for w in words for e in range(1, cap + 1)]
        for word in words:
            shifted = word[:-1] + (word[-1] + per,)
            a, b = walk(word, 3, c), walk(shifted, 3, c)
            shift_ok &= (a is None) == (b is None)
            pairs += 1
            # the polynomial ignores the last letter, so both words
            # share one rho; each realized word's identity rho must
            # equal it
            poly = rho_poly(word, 3)
            poly_ok &= poly == rho_poly(shifted, 3)
            if a is not None:
                poly_ok &= poly == a[2]
            if b is not None:
                poly_ok &= poly == b[2]
checker.check(
    f'last-letter shift e_last += 2 3^(r-1) preserves realization '
    f'({pairs} word pairs, q = 3 both signs, r <= {SHIFT_R_MAX}); '
    'word polynomial = identity rho and never reads the last letter',
    shift_ok and poly_ok and pairs > 500)

# 6. ladder census at the fence (table r <= 5, E <= 16, letters
# <= 16; pairs where both the source and its image cell are in-table)
census = {}
for c in (1, -1):
    table = enumerate_chains(3, c, r_max=5, e_max=16, letter_max=16)
    mu = {cell: min(rho for rho, _ in chains)
          for cell, chains in table.items()}
    s = v2(3 + c)
    tot = eq = 0
    inj_ok = True
    for (r, E), m in sorted(mu.items()):
        img = mu.get((r + 1, E + s))
        if img is None:
            continue
        tot += 1
        inj_ok &= img <= 3 * m + (1 << E)
        eq += img == 3 * m + (1 << E)
    census[c] = (tot, eq, inj_ok)
checker.check(
    'ladder census fence (q = 3, r <= 5, E <= 16, letters <= 16): '
    'injection holds on every pair; equality 21/41 (c = -1), '
    '9/34 (c = +1)',
    census[-1] == (41, 21, True) and census[1] == (34, 9, True))

sys.exit(checker.finish())
