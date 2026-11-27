---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/coupled_blocks
desc: "Coupled changes of a constant-height sum loop: exact conductor identities, completed family exclusions, and the missing source theorem."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T15:20:05Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/coupled_blocks

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/coupled_blocks/evidence/_index|evidence/]]: Exact arithmetic for the normal-one theorem, corrected arc bound, sum-grid family, and full-conductor surgery controls.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/coupled_blocks/normal_defects|normal_defects]]: The uniform all-normal-one descent, its ordinary-integer controls, and a finite first test with one normal exponent two.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/coupled_blocks/source_operations|source_operations]]: Full-conductor cut and exchange interfaces, an augmented sum-residue repair, and exact height-37 return constraints.

***

The scoped target in the
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/_index|sum-fold complement]]
remains open. The results here concern one positive ordinary integer
source with constant nonzero half-height, not an independently chosen
pair of rational sum and difference loops. The target's strength
relative to whole cycle exclusion is unknown; no strictly weaker
keystone has been independently confirmed.

## The argument

Use $B=2^H$, a positive half-word $\alpha$ of length $t$ and total
$a$, and an odd reversal set supported on letters greater than $H$.
Put $D=2^a-3^t>0$ and $M=2^a+3^t$. The source coordinates obey

$$
2^{\alpha_i}z_{i+1}=3z_i+1,\qquad
2^{\alpha_i}w_{i+1}=\epsilon_i(3w_i-1).
$$

With the signed and positive numerators $\rho_s,\rho$, the full
forcing-one conductor conditions are

$$
N_D\mid\rho,\qquad N_M\mid\rho_s,\qquad
N_D=\frac D{\gcd(D,B+1)},\quad N_M=\frac M{\gcd(M,B-1)}.       \tag{1}
$$

The inverse values
$l=((B+1)z+(B-1)w)/2$ and
$\sigma=((B+1)z-(B-1)w)/(2B)$
are phases of the same full source. Equations (1) are equivalent to
all those phases being positive odd ordinary integers, as shown in
[[theory/g0_cycles/L2012_closed_twisted_loop_surgery/_index|the complete surgery criterion]].

The live sketch has these links:

1. The held coprime fold, small-height exclusions, small-return theorem
   and normalized return ring reduce the surrounding constant-height
   problem to its stated residual class. Their qualifications remain
   those of the parent research page, including L328 wherever consumed.
2. A fixed sum loop can have full order $2H$ in its denominator and
   admit no lower-height lift. Changing the sum loop is therefore a
   substantive operation, not a free relabeling.
3. [[theory/g0_cycles/L2008_constant_height_normal_one_exclusion/_index|The all-normal-one theorem]]
   excludes every odd-reversal word whose nonreversal exponents equal
   one, at every height and reversal count. Arbitrary reversal
   placements and arbitrary extra divisions at reversals are covered.
4. Allowing extras at normal positions escapes that theorem.
   [[theory/g0_cycles/L2011_sum_grid_block_obstruction/_index|The sum-grid obstruction]]
   excludes all redistributions of the 37 extras on the explicit
   height-37 mechanical skeleton, including normal positions. It also
   treats the stated larger bounded-profile reversal-only family.
5. [[theory/g0_cycles/L2012_closed_twisted_loop_surgery/_index|Cuts and paired exchanges]]
   have complete conductor tests. An actual nonunit-forcing example
   preserves every integer phase and decreases the maximum, so no
   universal impossibility of surgery is asserted.
   [[theory/g0_cycles/L2013_nested_exchange_conductor_bound/_index|Nested coupling]]
   has a finite-depth obstruction at a fixed base pair.
6. **[GAP]** Supply a useful operation for every remaining forcing-one
   source, or a normal-defect/profile theorem excluding those sources
   directly. A proper return and its complete conductor divisibility,
   or a valid profile bound, are not supplied by the formulas alone.

Every completed link is author-recorded. A period-preserving change
must decrease the maximum after choosing a minimum-maximum
representative in the globally least nontrivial-period class.
A proper cut lowers period if its full test passes. Changed totals
require renewed residual guards and positivity checks.

## Exact failures and tested repairs

| Proposed link | Standing | What would supply the missing implication |
| --- | --- | --- |
| A signed numerator determines letters and reversal flags jointly | False: distinct admissible blocks have signed numerator $-31$ | Keep positive-sum injectivity, or explicitly require nonzero signed difference |
| Any common signed divisor obeys an unchanged-arc bound | False: $423367>288$ in L2009 | L2010's corrected positive or conditional signed bound |
| Real descent with unchanged twisted data preserves integers | False at nonunit forcing; denominator eleven remains | Both full conditions (1), not selected primes |
| An even closed twisted return can always be deleted | False as automatic transport; the cut leaves denominator $8211461$ | The complete phase-gap divisibility of L2012 |
| Returning the sum residue repairs deletion | Insufficient even for a nontrivial sum guard; denominator $52283$ remains | Divisibility by the whole new $D_J$ |
| Repeated commutator coupling eventually repairs a fixed base | Excluded beyond the bound in L2013 | Change the base or middle word and prove the new full identity |
| Every all-normal-one word is impossible at forcing one | Proved by L2008 | No further input for that family |
| A single normal exponent two still gives seed descent at every height | Open; all bounded first tests decrease | A uniform argument covering its new valuation pattern |
| Positivity and parameter gcd guards bound the sum profile | False on a clustered rational control | A theorem using actual forcing-one integrality |

The unrestricted signed claim and its corrected replacement are filed as
[[theory/g0_cycles/L2009_unrestricted_signed_arc_bound/_index|L2009's explicit refutation]]
and
[[theory/g0_cycles/L2010_positive_arc_bound/_index|L2010's nonzero-difference bound]].
No failed broad claim is used downstream.

## Remaining input

The precise alternatives are a forcing-one theorem supplying a proper
even twisted return $P$ with $D_J>0$ and $D_J\mid l_1-l_0$, or a
nontrivial paired exchange with $N_D\mid dD_{XV}$ and strict original-rank
descent. Where totals change, all phases and both residual guards
must survive. A twisted cycle could be simple, so a suitable proper
return cannot be presumed.

Alternatively, an arithmetic restriction on nonunit normal exponents
could give a uniform seed-return bound or a small enough sum profile
for block counting. The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/coupled_blocks/normal_defects|single-normal-two first test]]
and
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/coupled_blocks/source_operations|augmented-state return constraints]]
state those interfaces precisely. Neither is proved or refuted for
all forcing-one residual sources.

The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/_index|full-return analysis]]
retains both ordinary inverse phases to strengthen the adjacent-word grid.
Its exact H37 local family still has an unbounded sum quotient. A global
graph ceiling is conditional on contraction, and normal-cycle delays
prevent a finite vertex set from automatically giving finitely many run
words. These tests locate the missing ordinary closed-return input;
they do not disprove a global full-conductor operation supplier.

The pure-track identity alone is not an additional supplier. With
$u=(z+w)/2$, $v=(z-w)/2$, a pure transition is
$v'=\mu(v+w)$; unrolling gives a weighted sum of the $w$ phases.
This is the existing affine recurrence. Real return ratios can lie
on both sides of one at nonunit forcing, so no monotonicity follows
without further ordinary-integer input.
