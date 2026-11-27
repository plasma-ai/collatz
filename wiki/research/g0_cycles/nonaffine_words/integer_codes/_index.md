---
name: research/g0_cycles/nonaffine_words/integer_codes
desc: "Global commutant rigidity, positive integer source-only codes, and the remaining ordinary weighted-return selector."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T01:38:48Z
---

# research/g0_cycles/nonaffine_words/integer_codes

[[research/g0_cycles/nonaffine_words/_index|..]]

[[research/g0_cycles/nonaffine_words/integer_codes/controls|controls]]: Exact scope of exponent relabeling, finite residue filters, and the distinction between global and source-only commutation.

[[research/g0_cycles/nonaffine_words/integer_codes/evidence/_index|evidence/]]: Exact replay of bounded graph completeness, delayed codes, seven weighted returns, residue controls and basin witnesses.

***

The target remains
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, exclusion of nontrivial positive shortcut cycles]].
All results here are author-recorded, tier 0. The supplied-row compiler is
complete; uniform ordinary target selection is open. Neither a globally
integer-preserving operation nor a rational control descent supplies that
selection by itself.

## End-to-end sketch

Assume a nontrivial positive ordinary odd cycle exists. Choose a least one
by lexicographic rank (K,M), its actual primitive odd period and maximum.
Its primitive exponent word w has total A, determinant D=2^A-3^K>0 and
carry C_w=sum_i 3^(K-1-i)2^S_i, where S_i=sum_(j<i)e_j. Full ordinary
closure is D|C_w, and all literal phases are distinct positive odd integers
greater than 1. Multiplying 3+1/X_i<4 gives A<2K. No balance, count parity,
or coprimality of the counts is assumed.

The [[theory/g0_cycles/L2803_multiplier_power_returns/_index|multiplier-power clearing theorem]]
allows a seed s=(cX_i+(3^h-c)X_j)/3^h, 0<c<3^h, and gives an ordinary
integer after h odd steps. An actually periodic tail is wholly integer
with unit forcing. The exact rows, nontriviality and rank still need checking.
The [[theory/g0_cycles/L2805_weighted_inverse_range/_index|unrestricted inverse range theorem]]
can route such weights to any supplied positive ordinary target. This solves
reachability conditional on the target, not its existence.

**Open selection step.** Use the complete ordinary source equations to find
a weight whose actual periodic tail is nontrivial and lower in the original
(K,M), or directly construct target rows with those properties. A source
maximum or transient cap is a sufficient search restriction only. The
[[theory/g0_cycles/L2807_relaxed_return_cap/_index|actual eighteen-state return]]
shows why a K-state cap cannot be made a universal premise.

For a tail whose primitive period k divides K, align its phases against the
whole source. The finite compiler of
[[theory/g0_cycles/L2809_delayed_integer_cycle_compiler/_index|L2809 extends these supplied rows to a globally positive integer map]].
Its required delay is computed from all source/target pair differences.
The extension commutes on the given source cycle and preserves the native
forcing there. A general lower-rank target with k not dividing K still
belongs to the weighted-return route; it cannot be forced into a synchronous
phasewise commuting table. This divisibility is an admission condition for
the code, not an assumption about all lower-rank targets.

Reverse the actual transient and then the original source arc using the
literal inverse in L2809. This recovers the whole original primitive source
from the target anchor, weights, arc and source word. The phase decoration
is retained; a finite machine alone does not give finite inverse fibres.
If all target guards hold, leastness yields a contradiction. The open
selection step prevents this sketch from proving L526.

## The global alternative and its boundary

[[theory/g0_cycles/L2808_global_odd_commutant_rigidity/_index|L2808 rules out a nontrivial globally commuting finite synchronous binary map]]
preserving positive integers: only identity and constant 1 occur. Its proof
uses the 2-adic singularity -1/3 and arbitrarily long positive integer inverse
chains. Every rational polynomial globally commuting on positive odd
integers is also identity or 1. These are exact class results, not a barrier
for all source-dependent non-affine operations.

The [[theory/g0_cycles/L2810_prime_monotone_image_obstruction/_index|complete native prime-control obstruction]]
also rules out arbitrary aligned exponent increases on that source, and
nonconstant p-cancelling nonexpansive images below its maximum. The delayed
source-only compiler avoids both global commutation and nonexpansion.
Another search for a machine realizing an already supplied target would
repeat a solved interface; useful work must address the selection step.

## Joining actual weighted returns to the code

Let p=186793,d=13p,w=(1^12,2,3,7), and let X be its native integer cycle,
starting at X_0=14455403. For the following retained inputs use
s=(cX_i+(3^h-c)X_j)/3^h. Each actual trajectory has ten transient odd steps
and a primitive five-cycle. Every visited value is positive and below
max(X)=2188171493. Every tail is native integer with normalized conductor
exactly 13, so the factor p has fully cancelled without claiming denominator
one. All seven tails pass the original rank guard before any code is chosen.

| Pair (i,j) | h | c | Native target maximum / p | Delay with controls |
| --- | --- | --- | --- | --- |
| (1,11) | 13 | 1140100 | 797 | 9 |
| (2,5) | 12 | 352126 | 905 | 9 |
| (2,6) | 13 | 1049933 | 665 | 10 |
| (3,9) | 15 | 940624 | 1121 | 8 |
| (4,6) | 14 | 3491216 | 761 | 10 |
| (4,9) | 16 | 3538184 | 557 | 10 |
| (4,11) | 16 | 25719950 | 653 | 10 |

Including all 50 identity control rows from L2809, preference by admitted
target period, then delay, then maximum chooses (3,9,15,940624). Its target
is a rotation of p*(211,323,491,743,1121), and its compiler has delay 8
and 480 reachable output states after the initial prefix tree. This
preference is applied only after original-rank admission.

The [[research/g0_cycles/nonaffine_words/integer_codes/evidence/_index|evidence]]
replays these seven inputs, all actual edges and inverse coefficients. It
does not repeat the much larger bounded-weight completeness search. The
result tests compatibility of weighted selection and source-only coding on
one rational control; it proves no uniform ordinary coverage.

## Exact remaining obligation

The target must be selected from D_source|C_source and the whole ordinary
source, with its own D_target|C_target, literal positivity and closure,
noncollapse and actual smaller primitive rank. A finite residue filter or
an arbitrary supplied target does not discharge this obligation. The
[[research/g0_cycles/nonaffine_words/integer_codes/controls|failed repairs and forcing controls]]
state what their first tests exclude. Source-dependent delayed maps remain
outside the global rigidity theorem, but no theorem forces a useful target
row choice. L526 remains open.
