---
name: research/models_computation/nonlinear_divisibility_reserves/source_ordered/continuation_accounting/original_clock
title: "Compatible original-clock returns"
desc: "Two proved descent domains and exact retracing failures leave aggregate original-source coverage open."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# Compatible original-clock returns

***

[[theory/models_computation/L12016_power_family_retracing/_index|L12016 proves the two descent domains, original-clock bound and infinite retracing construction]].
Its proof defines O1--O4. All statements here remain author-recorded.
The target is compatible earlier-unit coverage for the original source,
not only descent relative to a later, larger root.

## Literal continuation tests

 evidence/util/original_clock.py checks each
all-height word on five exponent lifts including a lift of size 4096
periods, using exact arithmetic. It replays O1--O2 on the retained
exponents 1,5,9,13,17,21,25,29,33,45,65,129,257. It constructs O3
at K=2,3,4,5,7,11, obtaining D=13,37,53,21,469,15573, and checks
O4 and every interior B head. This is a targeted test of the symbolic
construction, not a census of sources.

The complete two-odd-run decoder at the first-return endpoint finds
no smaller unit head for (D,K)=(13,2),(37,3),(53,4). Moving along the
SAME source next repairs D=13 at time 14 with head 2553799 and
endpoint 3830699, but no two-run head appears for the tested later
intervals through times 16 and 17 at D=37 and D=53. Continuing the
original-clock search, rather than stopping at that failure, finds:

- D=37: direct descent at time 24 to 770220981744131246, word
  111011101001111101010100, within window 7200.
- D=53: merger at time 36 with head 35405786924143188465368237,
  incoming word 1, endpoint 53108680386214782698052356, original word
  111011110111111111010110010011010000, within window 14792.

Both literal paths and comparisons are replayed. These are surviving
first tests of moving compatible endpoints beyond the retracing branch.
They do not prove an all-K return count or aggregate cost bound.

## Exact remaining gap O1 bounds one later run using the
ORIGINAL height. Its unbounded iteration cannot reuse that height: later
roots may be larger, and the geometric height growth bound alone does
not keep the sum of run costs within 2h(n)^2. O4 says precisely why the
simple nonlinear loop can keep refunding the wrong, already larger
root. The repair must find a different smaller original head or show
that this retracing chain has bounded aggregate original-clock cost,
using actual interleavings. The moving examples above survive; no
uniform symbolic merger or summed cost inequality is proved here.
This is an open mathematical link; the native block exclusions do not supply it.


## A restricted root-profile failure

On the weighted root edge 187 -> 211 of cost 3, the actual even-state
path is 422 -> 211 -> 317 -> 476. Both roots have
(H,b_0,b_1,b_10)=(8,0,2,0). Thus every function of just this root profile,
polynomial or guarded, fails to pay the edge. This does not exclude
q-dependent, complete adjacent/Q2 or growing-history constructions,
or using those features under a different normalization.

The [full sketch](../_index.md) and [separate block interfaces](../block_interfaces.md)
retain COV_U, unrestricted weighted-root F, the variable-head window,
GC_W, SP*, F_2 extra-tail domination, S_N height capture and cycle exclusion,
moving-offset uniformity and all complete signed adjacent/Q2 gaps.
The native controls and infinite creation domains remain unchanged.
