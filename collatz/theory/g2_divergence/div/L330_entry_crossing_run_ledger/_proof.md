---
name: theory/g2_divergence/div/L330_entry_crossing_run_ledger/_proof
title: Proof of L330 (entry/crossing ledger and the run reformulation)
desc: |
  Proof of L330: the dyadic bracket summed run by run, the up-entry
  lemma by exact integer bracketing plus a band count with the mod-3
  lemma, crossing finiteness and never-skip ascents from distinct
  values, landing parity mod 3, and the conditional hover kill as a
  geometric sum with the 49/50 < 1 exponent certificate.
tags: []
sources: []
created: 2026-07-23T23:41:07Z
updated: 2026-09-18T13:45:00Z
---

# Proof of L330 (entry/crossing ledger and the run reformulation)

***

Setting as in
[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index|L329]]: T(x)
= (3x+1)/2 for odd x, x/2 for even; Syracuse step x -> (3x+1)/2^v,
v = v_2(3x+1); B_j = [2^j, 2^{j+1}); j-runs and dwell per L329.
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]]
supplies the equivalence package (its clause (c): the floor in
dyadic form) and the mod-3 lemma (its clause (b)).

## (a) Run-mass identity

Every odd point x of a j-run satisfies 2^j <= x < 2^{j+1}, so
2^{-(j+1)} < 1/x <= 2^{-j}. Every odd point lies in exactly one
run; summing over the points of each run and then over runs,

    (1/2) sum_runs dwell 2^{-j(run)} < sum_{odd points} 1/x
        <= sum_runs dwell 2^{-j(run)},

the left inequality strict because x < 2^{j+1} strictly. No value
floor or distinctness is used: the bracket is universal on positive
orbits. Hence sum 1/x and the run mass sum dwell 2^{-j} converge or
diverge together: the reciprocal-sum floor is EQUIVALENT to
run-mass convergence, orbit by orbit. QED (a)

## (b) Up-entry lemma and the supply cap

Let x_1 be a j-run entry whose previous odd point x_0 is < 2^j.

**Forced v = 1.** If v(x_0) >= 2 then the next odd point is
<= (3x_0 + 1)/4 <= (3(2^j - 1) + 1)/4 < 2^j (since
3 2^j - 2 < 2^{j+2}), still below the block: no entry. So
v(x_0) = 1 and x_1 = (3x_0 + 1)/2.

**Source band.** x_1 >= 2^j iff 3x_0 + 1 >= 2^{j+1} iff
x_0 >= (2^{j+1} - 1)/3; with x_0 < 2^j this is the band
[(2^{j+1}-1)/3, 2^j).

**Landing band.** x_1 = (3x_0+1)/2 < (3 2^j + 1)/2: the entry lands
in the bottom band [2^j, (3 2^j + 1)/2), of log2-width
log2(3/2) = 0.585 of the block. QED (lemma)

**Corollary (supply cap U_j).** Distinct runs have distinct entries
(pairwise distinct values), and every entry-from-below lands in the
bottom band, an interval of 2^{j-1} + 1 integers. Its odd members
not divisible by 3 number at most (2^j + 1)/6 + 2 (two per six
consecutive integers, plus boundary), and by the mod-3 lemma
(L325(b)) at most ONE odd point of the whole orbit is divisible by
3. Hence

    U_j <= (2^j + 1)/6 + 2 + 1 <= 2^{j-1}/3 + 4.

The block's coprime-3 odd capacity is elementary: B_j has 2^{j-1}
odd integers, every third of them a multiple of 3, so its odd
integers coprime to 3 number within 2/3 of 2^j/3. Against that
capacity this is density ~1/6 of the block's 2^j integers versus
capacity ~1/3 of them: up-entries can carry at most about HALF of a
full block. QED (b)

## (c) Crossing calculus

On a divergent orbit the values are pairwise distinct positive
integers, so only finitely many odd points lie below any threshold
2^j; in particular the orbit's odd points are eventually above 2^j
and both crossing counts are finite. Upward and downward crossings
alternate; if the initial odd point is below 2^j the sequence
starts below and ends above, so #upward = #downward + 1; if it
starts at or above 2^j the two counts are equal.

**Never-skip ascents.** From odd x < 2^j the next odd point is
<= (3x + 1)/2 <= (3(2^j - 1) + 1)/2 < (3 2^j + 1)/2 < 2^{j+1}. So
if the next odd point is >= 2^j (an upward crossing of 2^j) it lies
in B_j: every upward crossing of 2^j lands in B_j, and its landing
starts a j-run whose previous odd point is below 2^j -- an
entry-from-below. Conversely every entry-from-below is an upward
crossing. Hence U_j = #upward crossings of 2^j = #excursions of the
odd points below 2^j (a maximal segment of odd points < 2^j ends in
exactly one upward crossing), up to the initial position as above.
Descents CAN skip blocks: a single odd step with v large drops
through arbitrarily many blocks. QED (c)

## (d) Landing parity rigidity mod 3

Let x_1 in B_j be an entry-from-above with drop v >= 2: its
predecessor is the odd x_0 with (3x_0 + 1)/2^v = x_1, i.e.
x_0 = (2^v x_1 - 1)/3. Integrality requires 2^v x_1 == 1 (mod 3);
since 2 == -1 (mod 3), this is (-1)^v x_1 == 1 (mod 3). So:
x_1 == 1 (mod 3) forces v even; x_1 == 2 (mod 3) forces v odd; and
x_1 == 0 (mod 3) is impossible -- a multiple of 3 has NO predecessor
of this form (nor of the v = 1 form, by the same congruence), so it
can occur only as the orbit's initial odd point, at most once
(L325(b)). Half of all (landing residue, drop parity) pairs are
arithmetically impossible. (When x_0 exists it is odd -- an odd
number divided by 3 stays odd -- and v_2(3x_0 + 1) = v_2(2^v x_1)
= v exactly, so the drop is consistent.) QED (d)

## (e) Conditional hover kill

Suppose the orbit's hover runs (L329(e): dwell >= L*(j) in B_j)
satisfy dwell <= 2^{beta j} for all j >= j_1, with fixed
beta < 18/25. By L329(e) the number of hover runs in B_j is
H_j < 6 2^{(7/25)(j+1)}. Hence the total hover mass obeys

    sum_{hover runs} dwell 2^{-j}
        <= sum_{j >= j_1} 6 2^{(7/25)(j+1)} 2^{beta j} 2^{-j}
        =  6 2^{7/25} sum_{j >= j_1} 2^{(7/25 + beta - 1) j},

a geometric series with ratio 2^{7/25 + beta - 1} < 1 exactly when
beta < 18/25. For the displayed instance beta = 7/10 the exponent
certificate is 7/25 + 7/10 = 49/50 < 1, and the evidence certifies
the tail sum by the integer inequality 2 79^50 > 80^50 (i.e.
2^{-1/50} < 79/80, so the ratio is bounded away from 1 by at least
1/80). The finitely many blocks j < j_1 and the exceptional prefix
B_0, B_1 contribute finitely. So the hover channel's total mass is
finite under any such cap: hover is one exponent gap from dead.
LOUD FENCE: no such cap is proved within this claim, and L329(f)
proves it cannot come from word combinatorics alone. QED (e)

## Consumption ledger

- [[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]]:
  the floor's dyadic/reciprocal form behind "DIV-CLOSE" in (a); the
  mod-3 lemma in (b)'s supply count and (d)'s at-most-once clause.
- [[theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index|L329]]:
  the hover definition and the hover count cap (e) consumes; the
  block/run/dwell setting throughout.
- The dwell-cap theorem
  [[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]] that
  later DISCHARGED (e)'s antecedent on distinct-values orbits is
  cited in the standing prose only; nothing in this proof consumes
  it.
