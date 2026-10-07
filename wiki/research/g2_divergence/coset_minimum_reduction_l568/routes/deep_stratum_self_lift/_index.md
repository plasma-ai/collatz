---
name: research/g2_divergence/coset_minimum_reduction_l568/routes/deep_stratum_self_lift
desc: |
  Deep-stratum self-lift: an offset-carried window event at deep
  threshold (2^v at least the fiber length) has backward fiber at
  most one through the keyhole reading, so L568's inventory
  integer-lift clause is theorem-shaped on the deep stratum, while
  the shallow stratum is depth-2-ambiguous on every probed local
  fiber and forces the master-ladder reading.  Exhaustive finite
  probe record with exact sharpness controls; the general-rung
  statement is the posed sub-problem.  Lead language throughout.
tags: []
sources: []
status: open
created: 2026-07-31T13:10:00Z
updated: 2026-10-07T21:06:25Z
---

# research/g2_divergence/coset_minimum_reduction_l568/routes/deep_stratum_self_lift

[[research/g2_divergence/coset_minimum_reduction_l568/routes/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/routes/deep_stratum_self_lift/evidence/_index|evidence/]]: One exact exhaustive driver over the 2^8, 2^19, and joint
spine-prefix state spaces, pinning fiber structure, the self-lift
threshold, and the sharpness counts; an independent
histogram/transition verifier re-runs from util/.

***

**Status: open.**  A route on the INTEGER-LIFT leg of
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]]'s
conditional-inventory clause: on the deep stratum the lift clause is a
theorem-shaped statement, not a hypothesis that must be assumed.

**The self-lift mechanism.**  Fix a rung (A, K) with D = |2^A - 3^K|
and Q = floor(2^A / D).  The keyhole reading fibers the 2^A residue
states over the D window residues; every fiber is a run of at most
Q + 1 CONSECUTIVE states (cyclically), so a window event carries at
most ell_k = Q + 1 candidate lifts.  A depth-v event (v_2(x + 1) >= v)
selects states 2^v-separated inside that run: when 2^v >= ell_k — the
DEEP threshold — at most one candidate survives, and the backward
fiber through the reading is at most 1.  The deep regime of the
statement of record
([[research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement/_index|zone_ii_statement]])
clears this threshold with growing margin along the ladder, so on the
deep stratum the inventory's lift clause self-discharges: the event
determines its own integer lift.

**Probe record (exhaustive at the probed spaces, exact integers).**
Over all 2^8 states at (8,5) and all 2^19 states at (19,12): every
fiber is cyclically consecutive with maximum lengths 20 and 74 (both
<= Q + 1), and at the deep threshold the worst per-fiber depth
multiplicity is exactly 1.  Over the full 2^19-state JOINT prefix on
the spine rungs (5,3), (8,5), (19,12): maximum joint fiber exactly 7,
depth-3 multiplicity exactly 1.  Sharpness controls fire exactly below
threshold: lowering the depth by one produces exactly 3 double fibers
at (8,5), 1,039 at (19,12), and 36,788 in the joint space — the
threshold is boundary-exact, not slack.  The window-observable
identity holds on every (19,12) state.  An independent
histogram/transition implementation reproduces every serialized field.

**The two-stratum reading.**  The enemy events of
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]] sit at
bounded depth V.  For V <= 2 the spine reading is ambiguous: every
one of the 7,153 local fibers at (19,12) holds at least two depth-2
states, and the joint prefix reading (fibers of at most 7 states)
still leaves 36,788 depth-2-ambiguous fibers — so the shallow stratum
FORCES the tight-interleave/master-ladder reading by the enemy's own
event class, where the lift is unconditional up to a {0,1} ambiguity.  Deep stratum self-lifts;
shallow stratum forces the master ladder: the inventory question
splits into two strata with different, named mechanisms.

**Consumer uniqueness.**  On the filed record exactly one consumer
of subsequence-faithfulness exists: L568's
conditional-inventory integer-lift leg (with the windowed demand's
dominance interface).  With the self-lift the deep-stratum consumer is
already fed; no new consumer statement is needed, and none is posed.

**Posed sub-problem.**  Prove the self-lift at general rungs: the
residue fiber is always a cyclic run of at most Q + 1 consecutive
states (the reading-map shape), and depth-v events are 2^v-separated
within any such run, so 2^v >= Q + 1 forces multiplicity <= 1 — the
candidate argument is elementary; what is owed is the general-rung
statement of the reading map itself, stated and checked beyond the
probed prefix, and its composition with the two-stratum split into a
partial-inventory hypothesis the windowed-demand door can consume
(the shallow half's master-ladder obligation stated, never absorbed).

**Lens.**  The +1 enters through the decoder's carry (the reading
map's affine constant); the shallow-stratum scope is declared — no
sign decision is taken there beyond the recorded ambiguity data.

**What is not claimed.**  Finite evidence plus an elementary candidate
argument, not an all-rung audit of the imported fiber stack; nothing
about the shallow stratum beyond the recorded depth-2 ambiguity
census; no inventory theorem, no windowed-minimum bound, no claim on
L528's statement itself.
