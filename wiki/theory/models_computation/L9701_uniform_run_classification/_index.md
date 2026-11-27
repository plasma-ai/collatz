---
name: theory/models_computation/L9701_uniform_run_classification
title: "L9701: simultaneous uniform run states are exactly classified"
desc: "The A and B recurrence requirements leave seven maps with denominators supported on six; none supplies strict whole-height descent."
tags: []
sources: []
id: L9701
statement: "Let A=(1,2), B=(1,2,4), H(x)=a(x+5)/48+b with a>0 and a,b in Z[1/6]. If H F_A^p H^(-1) and H F_B^q H^(-1) are positive exponent-word maps for some integers p,q>=1, then (a,b) is exactly one of (48,-5),(52,-5),(54,-5),(70,-5),(66,-7),(72,-7),(78,-7); each listed map does satisfy the hypothesis. No resulting closed constant-run substitution strictly decreases the complete height of a positive ordinary A/B source. More generally the A recurrence alone forces b=-5 or -7. If only the ring for a is enlarged to (1/11)Z[1/6], while b remains in Z[1/6], there are exactly 54 simultaneous maps; the additional ones have denominator eleven in a and take an ordinary cut x=48w-5 to an integer exactly when 11 divides w. These statements do not cover arbitrary other odd denominators or transient states."
status: proved
tier: 0
depends_on: [L9697]
created: 2026-10-28T15:47:34Z
updated: 2026-10-28T15:47:34Z
---

# L9701: simultaneous uniform run states are exactly classified

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9701_uniform_run_classification/_proof|_proof]]: Minimum bounds classify the recurring A and rational B states, and explicit peak productions exclude a uniform descent.

***

The [_proof.md](_proof.md) reduces the rational B recurrence to seventeen
possible minima and verifies every resulting finite path. It also gives
a counterexample to requiring an integer fixed point of the source run.

**Dependency role.**
[[theory/models_computation/L9697_neighbor_predecessor_obstruction/_index|L9697 provides the ordinary cut lattice used in the height and residue conclusions]].
The recurrence classification itself uses exact affine word algebra and
the two elementary minimum bounds in the proof.

**Standing.** Author-recorded tier 0. No independent or formal review.

## Verification

Run the
[[research/models_computation/native_offset_descent/closed_decoders/transient_states/evidence/_index|complete finite recurrence checks after the proved minimum bound]].
A cutoff is a failure, never a nonreturn conclusion.

## Roadmap

The stated restricted classification is complete. It leaves
[[theory/models_computation/L9700_transient_state_descent/_index|transient-state descents]]
available and supplies no obstruction to arbitrary source-dependent maps.
