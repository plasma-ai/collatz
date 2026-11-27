---
name: research/g0_cycles/nonaffine_words/quotient_images
desc: "A source-only changed-count residue constructor, complete scale controls and the open ordinary nontrivial-output theorem."
tags: []
sources: []
created: 2026-10-27T18:26:12Z
updated: 2026-10-27T19:33:11Z
---

# research/g0_cycles/nonaffine_words/quotient_images

[[research/g0_cycles/nonaffine_words/_index|..]]

[[research/g0_cycles/nonaffine_words/quotient_images/closure_components|closure_components]]: Full ordinary closure gives a strict component on an explicit word language; arbitrary-source recognition remains open.

[[research/g0_cycles/nonaffine_words/quotient_images/component_repairs|component_repairs]]: Seven-normalizer failure, the pointwise product obstruction and the finite context-state repair with exact rejected words.

[[research/g0_cycles/nonaffine_words/quotient_images/evidence/_index|evidence/]]: Exact literal certificates, all-scale threshold, complete denominator minimum and tested content normalization.

[[research/g0_cycles/nonaffine_words/quotient_images/scope_limits|scope_limits]]: Exact failures of local scale continuation and broad count/congruence inferences, without a universal ban on non-affine selection.

[[research/g0_cycles/nonaffine_words/quotient_images/terminal_anchors|terminal_anchors]]: Trivial block closure, exact boundary-window costs, source-only ratio failures and an instance-specific adaptive repair.

***

The target remains
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|exclusion of nontrivial positive shortcut cycles]].
All results here are author-recorded at tier 0. A changed-count conditional
consumer exists. [[theory/g0_cycles/L2801_four_state_closure_component/_index|A four-state rewrite supplies a strict component on an explicit source language]];
the ordinary uniform supplier remains open.

## End-to-end sketch

Fix a hypothetical least nontrivial positive ordinary source by its original
rank (primitive odd period K, odd maximum M). Its primitive word w has total
A, positive determinant D=2^A-3^K and literal fixed-point equation
D X_0=C_w. Ordinary closure means D divides C_w. Multiplying its rows gives
A<2K. No even-even, coprime-count or near-convergent condition is assumed.

1. Normalize the source by h_i=K S_i-Ai, P_i=2^floor((h_i-min h)/K),
   Q_i=P_i X_i. Choose odd p>0, q>=2 and integer radius R>=0.
2. Compute centered integer residues of pQ_i modulo q and their lifts
   r_i=r_i^0+qz, |z|<=R. Form V_i=(pQ_i-r_i)/q and its oddpart Y_i.
   Extract graph cycles using actual 3x+1 edges, with a cyclic subsequence
   embedding into the source. This uses no target word or target values.
3. [[theory/g0_cycles/L2798_changed_count_quotient_images/_index|L2798 proves whole integer transport, full prime-power cancellation and the admitted inverse]].
   Distinct graph vertices measure the actual primitive target period.
   Test positivity, exclusion of 1, and the original rank decrease.
4. **[GAP: ordinary selection.]** Prove that the full positive unit source
   equations force an accepted component for some source-conditioned
   parameters, or exclude the source if all such components are absent.
   This is unknown. Parameter completeness does not supply the component.
5. Any accepted target contradicts leastness. Uniform step 4 would prove
   L526; conversely L526 makes its source domain empty. No strictly weaker
   keystone or independent ruling is claimed.

The cyclic subsequence is the changed clock: it need not preserve the
number of odd rows or their exponent total. The
[[research/g0_cycles/nonaffine_words/residue_transducer/_index|same-count residue construction]]
and [[research/g0_cycles/nonaffine_words/positive_convolution/_index|positive convolution]]
remain alternate certificate languages with their own supplier gaps.

## Literal controls

The [[research/g0_cycles/nonaffine_words/quotient_images/evidence/_index|evidence retains every selected row and checks full closure]].
These are conditional successes, not an ordinary coverage theorem.

| Source | Parameters (p,q,R) | Actual output |
| --- | --- | --- |
| 5x+1 through 13, word (1,1,5) | (1,16,0), also (1,27,0) | (1,3), period 3 to 2 |
| 5x+1 through 17, word (1,3,3) | (1,8,0), also (1,9,0) | (1,3), period 3 to 2 |
| 3x-1 through 17 | (1,8,0) | (5,7), period 7 to 2 |
| Negative unit cycle through -17 | (1,8,0) | (-7,-5), period 7 to 2 |
| 3x+5 high period-17 control | (1,64,1) | Both period-three integer mates |
| Unit-rational high forcing-five normalization | (1,64,0) | Both period-three denominator-five mates |
| Unit-rational word (1^12,2,3,7) | (186793,8388608,1) | 1/13, period 15 to 1; denominator 2428309 to 13 |
| 3x+295 word (1,1,2,2,1,3) | (9,8,16), source-only adaptive search | (1121,1829,2891), period 6 to 3 |

For the long rational source, selected index 5 has P=16,
Q=2012518064/2428309 and residue -10381968. Then V=256/13 and
Y=1/13, with exact exponent four. The centered choice gives 243/13;
one residue lift supplies the required binary numerator. A rational
fixed point 1/13 does not certify an ordinary target different from 1.

The true denominator-1631 source (1,1,2,2,1,2,2,2) has no accepted output
in the declared finite boxes. The separate local-index word
(1,1,1,1,1,1,5,2) has denominator 233 and a same-period improvement at
R=3. No general failure is inferred from those finite negative tests.

## Exact obstructions and repairs

[[theory/g0_cycles/L2799_quotient_window_threshold/_index|L2799 replaces finite parameter boxes by an all-scale interval test]].
For the forcing-295 control every lower-rank nonconstant target requires
radius at least eleven, even over all scales. A separate source-only
adaptive search reaches one; common-content normalization repairs its
forcing-scaled family. These results do not prove a bound for unit sources.

[[theory/g0_cycles/L2800_denominator_14303_minimum/_index|L2800 excludes all lower-rank positive targets with exact denominator 14303]]
for its saved source, at every exponent total. L2798 therefore cannot lower
it when p is coprime to 14303. Cancellation of that factor lies outside the
obstruction. A rational counterexample is not a positive integer source.

The [[research/g0_cycles/nonaffine_words/quotient_images/scope_limits|scope analysis]]
keeps the local-continuation, primitive-period and congruence failures exact.
The next missing input is positive ordinary divisibility in the global
interval/graph selection. Changing only the modulus label, allowing arbitrary
windows, or retaining the trivial component does not discharge it.


The [closure construction](closure_components.md) uses full ordinary
integrality and contextual source peaks to discharge the target conditions
on cyclic U_r=(1^r,2,3,7), r>=3. Its [repair analysis](component_repairs.md)
records the failed seven-normalizer, pointwise contraction and finite
recognition hypotheses. [Terminal and anchoring controls](terminal_anchors.md)
include [[theory/g0_cycles/L2802_terminal_circuit_inference/_index|the exact forcing-five refutation of terminality implying a single block]].
These results leave source recognition as the exact open link.
