---
name: research/models_computation/ordered_phase_cover/integer_covers
desc: "Common integer cylinders, residue lifts and full-conductor level covers with finite certificates and the uniform consumer still open."
tags: []
sources: []
created: 2026-10-29T08:10:00Z
updated: 2026-10-29T08:10:00Z
---

# research/models_computation/ordered_phase_cover/integer_covers

***

The target remains exclusion of every nonterminal positive ordinary 3x+1
cycle. The source is one vector x_i=C_i/D with positive odd integer
coordinates, original input one, and D=2^A-3^r. An auxiliary count,
residue or label does not replace that vector. This construction keeps
one common h and all choices that determine every phase.

## The actual cover and its consumer

[[theory/models_computation/ordered_phase_cover/L11017_common_level_covers/_index|L11017]] proves a complete
cover for one common band lift set J. Its coefficients have strictly
increasing two-adic and decreasing three-adic valuations. A partial node
retains fixed bits, the entire remaining numerator, an integer interval
and one congruence for the same h modulo the full common coefficient gcd.
After the interval has at most one candidate, the remaining three-adic
digits force every binary choice or give an exact conflict. A successful
leaf reconstructs every original positive odd phase and the complete
unit return. The full conductor is used throughout.

The left-end strategy has at most 2^(d+1)-1 states, with

    d=min(t-1,floor((t/A)ceil(log_2(H+1)))), t=A-r,

where H is the initial integer interval width. This is
O((H+1)^(t/A)), with t/A tending to about 0.36907, and does not bound
bit cost independently of r or prove the tree empty. The streamed
construction retains its complete polynomial while allocating only the
coefficients actually needed.

| Cell | Binary choices | Cover states | Completed ordinary cycles | Unresolved leaves |
| --- | ---: | ---: | ---: | ---: |
| (41,65), alternating ends | 2^23 | 7 | 0 | 0 |
| (306,485), alternating ends | 2^178 | 33 | 0 | 0 |
| (15601,24727), left end | 2^9125 | 1023 | 0 | 0 |
| (190537,301994), left end | 2^111456 | 28241 | 0 | 0 |

The same complete polynomial method covers one-level perturbations of any
positive native word. Around the two exact 306-phase source words it
excludes all 2^116 and 2^118 perturbations using seven and three states.
Their original gcds remain 1 and 929; every original numerator and all
larger dyadic levels are reconstructed. These two neighborhoods do not
exhaust arbitrary-height sources. The native 3x-1 cycles through 5 and
17 and 5x+1 cycles through 13 and 17 survive the general consumer with
their actual multipliers, offsets and integer phases.

## A finite band result and an all-height criterion

[[theory/models_computation/ordered_phase_cover/L11014_native_prefix_language_bounds/_index|L11014]] gives an
ordinary prefix-separation consumer, a correlated language bound and an
improved height factor. [[theory/models_computation/ordered_phase_cover/L11015_finite_band_exclusion/_index|L11015]]
combines them with certified logarithms, exact floor sums and whole
integer-cylinder exclusions to prove absence of ordinary M<=3h+1
cycles through q_35227, the indicated convergent denominator of log_2(3).
The computation is finite and uses no unverified irrationality measure.
All upper convergents beyond it remain subject to the explicit necessary
count; they are not excluded uniformly.

[[theory/models_computation/ordered_phase_cover/L11016_common_residue_lifts/_index|L11016]] works at arbitrary
height and without fixed successor order. At a sufficiently large dyadic
modulus, a common short circular lift of all original C_i/D residues is
equivalent to original-unit integrality. It rejects both long witnesses,
which defeat the prefix-pair condition. A proof that every nonterminal
positive profile fails this common lift is still absent. Successful
lifting reconstructs the same cycle, never a strict descent.

[[theory/models_computation/ordered_phase_cover/L11019_positive_native_label_counts/_index|L11019]] retains
positive native edges as a correlation in several-level prefix languages.
The [[research/models_computation/ordered_phase_cover/languages|language argument]] derives stronger necessary
convergent behavior for fixed ratios below about 3.8363, and a weaker
constraint for every fixed finite ratio. None is uniform as M/h grows
with the source, and none decides the complete numerator divisibility.

## Failed shortcuts and the tested repair

An interval and the full coefficient gcd are insufficient: at (5,8),
D=13,C_*=319,coefficients=(36,32) allow relaxed h=23, but the target
20 is not a binary subset sum. The forced-digit consumer rejects it.
A shallow common-residue span is also insufficient: the complete
19/5 profile passes at modulus eight. Enlarging the modulus and using
one common affine anchor proves the L11016 equivalence.

[[theory/models_computation/ordered_phase_cover/L11018_uniform_depth_obstructions/_index|L11018]] refutes two
fixed-depth shortcuts. Ordinary prefixes can remain in [h,3h+1] for
arbitrarily many steps, and all choices of finitely many common end
bits can retain two or more ordinary candidates. Exact finite tests
realize both ends with the same h, not independent integers. These
partial vectors need not complete; the growing-depth cover still closes
the tested cells. Its full completion conflicts are the next live input.

## Exact remaining obligations

1. **Uniform band completion: unknown.** For all remaining upper
   convergents and every candidate integer h, force a forbidden binary
   digit, a missing native divisibility, or a nonzero final remainder.
   Alternatively construct a cheap nonzero signed quotient as in
   [[theory/models_computation/ordered_phase_cover/L11009_nonzero_filter_consumers/_index|L11009]]. The adaptive
   conflicts above depend on C_*-Dh-S and do not yet give a height-free
   coefficient bound for that separate consumer.
2. **All-source coverage: unknown.** Arbitrary dyadic heights, exact
   nonidentity successor permutations and noncoprime words retain their
   full data but have no universal empty cover. The one-level neighbors
   of two words and any fixed-ratio entropy estimate do not cover them.
3. **Final unit consumer: unknown.** Combine every source class or
   construct a strictly smaller ordinary unit cycle, verifying every
   target positive odd phase. No such smaller-cycle construction is
   available. The full remaining obligation is the cycle target;
   no independently confirmed weaker keystone standing is asserted.

The next construction is the growing common-level cover with joint signed
phase constraints and exact forced digits. Its first tests above survive;
a universal completion obstruction, rather than a larger census, is the
missing link. The separate prescribed nonzero-lift and signed-fiber routes
retain their cost gap in [[research/models_computation/ordered_phase_cover/nonzero_lifts|the nonzero-lift account]].

Full Collatz implies this no-cycle target, while no-cycle alone leaves
nonperiodic divergence. The published reference for the trajectory
alternatives is [[../library/lagarias_1985_generalizations/_index|Lagarias
(1985)]], pp. 4--5, [DOI](https://doi.org/10.2307/2322189).
No implication from these restricted results to a different recognized
open problem is known. GE_bin and the two additional positive block
languages remain unexcluded.
