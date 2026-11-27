---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/qualifying_blocks
desc: "Exact H1-forced qualifying blocks, control counterexamples and the missing arithmetic inputs in local charging, slack and double-convergence attempts."
tags: []
sources: []
created: 2026-10-27T20:31:04Z
updated: 2026-10-27T23:34:58Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/qualifying_blocks

***

## Exact qualifying predicate

Fix D0>=1. An anchor (r,d) qualifies when d>=D0 and a later anchor (rho,d')
has 3d'-2(rho-r-d)>3D0. The witness is finite. Under tending H1, infinitely
many late pd anchors qualify, by
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577's exact clearance form of H1 and recurrence of pd anchors]].
A count of merely nearby deep anchors does not count this predicate.

The finite author check takes every odd seed below 2^15 and its full orbit to
the one/two cycle. A suffix-maximum of 3d-2r computes the exact future
clearance; the terminal cycle cannot introduce a later larger score. For
D0=3 the maximum count/log2Y is 2/log2(28), approximately 0.416029, at seed27.
Its two counted anchors are (r,d,Q)=(14,3,10),(26,3,10). This is finite data
only. In particular it does not prove any absolute logarithmic bound.

The unqualified assertion that the signed cycles have bounded counts also
needs a threshold. In the signed17 cycle, word11110111000, the depth-four
anchor followed one even step later by depth three has clearance seven.
For D0=2 it qualifies once every period, so the count is infinite on this
positive cycle. D0=3 excludes that example. The pinning and telescoping
algebra transport, but a proposed UBC theorem must state its threshold and
map-specific hypotheses. Non-H1 of a cycle alone does not bound a fixed
finite-threshold qualifier count.

A first attempt to charge each qualifying block to a decrease of its local
odd part also fails. Seed751 has d=4,g=1,d'=4 and m=47 -> m'=119:

    3^4*47+1=2^5*119.

For D0=3 this block qualifies, since 3*4-2=10>9. Its odd part and chart
both grow; a potential log R-c*d grows for every constant c. The repair must account for signed changes and longer dependencies.
[[theory/g1_tower/L3369_full_block_content/_index|L3369 retains the exact signed changing-fixed-point term]].

## Arithmetic replacements and their exact missing input

### Baker/slack

No unexamined linear-forms theorem is used. The proposed application requires
a bound on the actual odd parts m,m' in
3^d m+1=2^(d'+1)m'. Formal H1 does not supply that hypothesis.
On P9=(11 0)^8(111 0)^8..., beginning at the one real bankY=8, the start
of stage D satisfies

    log2(R_D/2^D)
      >= log2Y-D+8 sum_(d=2..D-1)[d log2(3/2)-1]
       =4 log2(3/2) D^2+O(D).

This follows by discarding only the positive half-unit in each block map.
The envelope and tending H1 are supplied by
[[theory/g1_tower/L3362_formal_word_continuations/_index|L3362's full-word continuation]], and the evidence computes the
exact rational slack through D=18. The resulting growing odd parts are
formal real values, not integer-orbit counterexamples. A new theorem forcing
sufficiently tight anchors specifically on an actual H1 orbit remains
unknown. The linear-forms proposal therefore has not closed the target gap, but this test is
not an exclusion of all arithmetic uses of the gap-one relation.

### Double convergence

If the odd density has a strict eventual surplus above 1/log2(3), then
J_m<=(log2(3)-1-epsilon)m eventually, and the full real source series is
absolutely convergent by a geometric bound. Its dyadic convergence follows
from the increasing odd ordinal and the integral coefficient valuations.
These are two evaluations in different completions. They do not identify
the real sum with the dyadic bank. Slow or critical-density H1 words are
not covered by the real geometric bound, and the P9 slack above refutes
calling all deep-run approximations envelope-tight. The needed simultaneous
arithmetic approximation estimate is unproved here. L3361's analytic
countermodels and the full word-allocation restriction remain relevant.

### Partial gap-one map

For an actual anchor write R=2^d m. The next even gap is exactly one iff
3^d m=3 mod4. Only on this domain does

    Phi(d,m)=(v2(3^d m+1)-1, odd_part(3^d m+1))

give the next anchor. Writing odd_part((3^d m+1)/2) gives the same second
coordinate. At (d,m)=(2,1), the actual gap is three and the next anchor is
(1,1), whereas the unrestricted displayed formula gives (0,5). The corrected
partial map agrees with all 240 checked (d,m) pairs on its domain. Iteration
must stop when the domain condition fails. A finite gap-one chain does not
supply an infinite one, and no strictly weaker K/B verdict is claimed.


The qualifier census compares count/log2(Y) using exact integer powers;
displayed logarithms do not choose its maximizer. The finite orbit replay
must reach a repeated state within its explicit cap or fail. It verifies
the terminal cycle before using its decreasing future anchor scores.
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/evidence/_index|The exact input ranges and limitations are retained with the checks]].

The available replacements include the common projected-current identity
and the primitive mixed-block selector. The latter has causal freshness
and explicit cumulative rounding loss by
[[theory/g1_tower/L3372_causal_primitive_transport/_index|L3372's fixed-root primitive transport]], but its positive H1 size margin remains open.
Local completed-witness bonuses are false even for pd anchors, by
[[theory/g1_tower/L3373_completed_witness_plateau/_index|L3373's all-depth integer counterfamily]] and
[[theory/g1_tower/L3374_unit_value_gain_failure/_index|L3374's primitive unit-value counterexample]].
The needed arithmetic input cannot be inferred from formal real slack,
two completions or a partial gap-one recurrence.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/causal_selection/word_series|The exact P9 word-series equation has order fifteen, or eight first-order components; its arithmetic conversion remains unproved]].
