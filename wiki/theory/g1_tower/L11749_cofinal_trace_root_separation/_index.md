---
name: theory/g1_tower/L11749_cofinal_trace_root_separation
desc: Cofinal small complete pairs with independent prescribed-clock evaluations remain an open calibrated barrier.
tags: []
sources: []
id: L11749
statement: |
  Use the prescribed one-flip source of L10760, with the character signs
  of L11743. For
   k>=3 let T=4^k-1, c=(T-1)/2, h=c+2k+21 and
   w_k=2^(2k+25)/3^(2k+18). Let K_h contain all integer pairs (Q,R)
   of grade max(deg Q,deg R+1)<=h with QG-R divisible by X^T.
   There is an unbounded set S of k and U_k,V_k in K_h such that
   det(U_k,V_k)(w_k)!=0 and
   max(log2||U_k||_2,log2||V_k||_2)/(kT) tends to zero along S,
   where every coefficient of both pair components is included.
   The source is prescribed; acquisition from an arbitrary ordinary
   positive integer H1 orbit is a separate implication.
status: open
depends_on: []
created: 2026-10-29T06:20:51Z
updated: 2026-10-29T16:01:14Z
---

# theory/g1_tower/L11749_cofinal_trace_root_separation

[[theory/g1_tower/_index|..]]

***

**Standing.** Open. The auxiliary theorems below do not supply the prescribed-clock condition.

**How to verify.** Read the exact target and gap below and the [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evidence/_index|finite evidence and its declared limitations]]. Run `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evidence/main.py` from the repository root. Finite evidence does not establish a cofinal assertion.

## Roadmap

This is the calibrated barrier target, with no claim of equivalence to the Collatz conjecture. [[theory/g1_tower/L11744_cheap_trace_contact_space/_index|The proved short-space theorem]] supplies polynomial rank two and complete log height O(T), but its common residual can still contain 3^(2k+18)X-2^(2k+25). [[theory/g1_tower/L11748_parity_coset_transference/_index|A dual-coset estimate]] or a trace-specific, fully paid exact quotient could give the missing escape. [[theory/g1_tower/L11747_expensive_contact_escape/_index|The generic many-vector inference is false]].

The full argument and repairs are in [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/_index|the trace-contact balance sketch]]. Through [[theory/g1_tower/L10760_one_flip_paid_space/_index|the complete original-prefix accounting]], an affirmative answer supplies a positive ternary margin ((8-5log2(3))/3)kT-o(kT) and irrationality of that prescribed source. The reverse implication from the Collatz conjecture, and the arbitrary-H1 supplier needed for L527, are not proved. This target is not any of the distinct uniform-floor, L9913, cofinal b_h<a_h, or R7 GAP M assertions.

[[theory/g1_tower/L11751_triple_content_confluent_quotient/_index|The complete evaluated-content estimate]]
pays a confluent direct quotient. [[theory/g1_tower/L11752_weighted_anchor_separation_supplier/_index|The resulting conditional supplier]]
reduces this target to a sublinear logarithmic loss for one cheap anchor's
primitive evaluated direction. [[theory/g1_tower/L11753_trace_weighted_image_height/_index|The stronger weighted-image hypothesis]]
is open. Neither that hypothesis nor a cofinal anchor selection follows from
the finite tests.

The [[theory/g1_tower/L11755_pade_contact_metric_transport/_index|full Padé metric transport]] gives another conditional supplier.
Its [[theory/g1_tower/L11760_trace_pencil_arithmetic_estimates/_index|cofinal distortion and complete dual bounds remain open]].
The [[theory/g1_tower/L11759_signed_reciprocal_low_grade_reduction/_index|fixed-scalar reciprocal construction reduces to low-grade separation]],
while variable-scalar primitive outputs remain unexcluded. These reductions
leave this target open and do not acquire an arbitrary H1 source.

[[theory/g1_tower/L11761_cheap_trace_root_families/_index|Saturated cheap families on the actual trace source]]
can still have rank-one evaluation, so an existential selection theorem is
needed. [[theory/g1_tower/L11764_fixed_top_contact_supplier/_index|Two fixed top fibers]]
give a different sufficient supplier, with their individual costs characterized
by [[theory/g1_tower/L11763_pointwise_dual_price/_index|the complete pointwise dual phase theorem]].
[[theory/g1_tower/L11765_cofinal_trace_fiber_price/_index|The cofinal top image and two fiber prices]]
remain open. Exact finite lower and upper certificates do not settle that
asymptotic estimate or this target.
