---
name: theory/models_computation/moving_scale_hubs/L5412_selected_leaf_floor
title: "Selected return leaves alone carry predecessor pressure"
desc: "A bounded inverse construction transfers the boxed floor to two adjacent selected-leaf energies, removing the separate transport hypothesis."
id: L5412
statement: "Use the shortcut map T and the selected leaves and transport of L5405. Put U(A)=sum_a (K_A eta_A)(a)^2, C0=2^40, B0=9330, theta=41/64 and c=236623599/222935164968095780060 (the constant of L5400). For dyadic A>=4, b=2 mod 3, and X=(A-1)/C0>=64b, if the orbit of b reaches 4A, then U(A)+U(2A)>=(c^2/(2 B0^2 (2+floor(log_2 X))^2)) * (X/b)^(41/32). Consequently U(A)<=D A^(5/4) for some fixed finite D at every sufficiently large dyadic A implies boundedness of every positive integer orbit and M(m)<8m^42 for every sufficiently large m, where M(m)=sup_j T^j(m)."
status: proved
tier: 0
lean: Collatz.L5412.claim
depends_on: ["L5400", "L5405"]
created: 2026-10-26T18:10:28Z
updated: 2026-11-23T20:33:20Z
---

# Selected return leaves alone carry predecessor pressure

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5412_selected_leaf_floor/_proof|_proof]]: A finite inverse code, its bounded multiplicity, and a two-height selected-leaf consumer.

***

The energy is **unweighted**. Every selected leaf and every starting
integer is counted once. Upper exit labels are retained only when their
actual finite graph paths exit; cycle components contribute zero.

**Dependency roles.**
[[theory/models_computation/moving_scale_hubs/L5400_boxed_predecessor_exit_floor/_index|L5400 supplies the boxed floor with its author-recorded source standing]].
[[theory/models_computation/moving_scale_hubs/L5405_primitive_return_leaf_recurrence/_index|L5405 supplies the selected leaves and their exact transport]].

For the weights in
[[theory/models_computation/moving_scale_hubs/L5406_weighted_odd_cohort_criterion/_index|the weighted criterion]],
every output weight is at least one, so \(U(A)\le Q(A)\).
Thus the hypothesis of
[[theory/models_computation/moving_scale_hubs/L5408_selected_leaf_energy_bound/_index|the open selected-leaf estimate]]
already suffices by itself. The separate actual-cohort transport bound is
unnecessary for this implication. Neither upper estimate is proved here.

The lower bound also rules out
\((U(A)+U(2A))(\log A)^2/A^{41/32}\to0\) along any unbounded sequence
of dyadic heights on an unbounded orbit. A cofinal adjacent-pair upper
estimate therefore suffices; an arbitrary cofinal set of individual
heights need not supply both members of a pair.

**Standing.** Proved by the argument in [_proof.md](_proof.md). The
declaration named in the `lean:` field, `Collatz.L5412.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide); its proof uses the Lean
declarations of L5400 and L5405. No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the card stays author-recorded (tier 0). The argument gives
a conditional boundedness criterion, not a proof of boundedness.

## How to verify

Read the inverse construction, collision bound and two-height routing
in the proof. The
[[research/models_computation/moving_scale_hubs/evidence/_index|finite evidence]]
checks the construction and the exact two-band identity. From the
repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

## Roadmap

The stated conditional result has no remaining author-proof gap.
An eventual bound \(U(A)\le DA^{5/4}\), or a cofinal adjacent-pair
bound on \(U(A)+U(2A)\) of smaller order than \(A^{41/32}/(\log A)^2\),
would prove boundedness. The open
[[theory/models_computation/moving_scale_hubs/L5408_selected_leaf_energy_bound/_index|selected-leaf estimate]]
would supply the first through \(U\le Q\). Neither bound is proved. The
[[research/models_computation/moving_scale_hubs/_index|whole-target sketch]]
identifies the upper estimates still needed for boundedness.
