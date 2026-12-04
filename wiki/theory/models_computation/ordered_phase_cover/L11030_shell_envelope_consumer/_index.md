---
name: theory/models_computation/ordered_phase_cover/L11030_shell_envelope_consumer
desc: "An original-anchor per-class shell envelope implies an explicit sixteenth-root bound; the envelope premise remains open."
tags: []
sources: []
id: L11030
statement: |
  Let r,A be a coprime cell with r<A<7r/4, D=2^A-3^r>0 and
  nonempty minimum interval [h_lo,h_hi] from the native common-J cover.
  Use the distinct common-class cubes, first native powers above
  B=3h_hi+1, positive kernel E and shell certificate U of L11027.
  Put W=B-h_lo>0, Q=2^M 3^n, P_c=|F_c||G_c| and
  T_j=min(Q,2^j W). If every class c and shell j satisfies
  N_c,j<=8(1+P_c(T_j+1)/Q), where N_c,j counts its CRT pairs at
  doubled circular distance at most T_j from h_lo+B, then
  |J(r,A)|<=E<=U<2^20 B^(1/16). This is a conditional implication;
  the uniform shell envelope is not asserted.
status: proved
tier: 0
depends_on: ["L11027"]
created: 2026-10-29T14:25:53Z
updated: 2026-10-29T14:25:53Z
---

# theory/models_computation/ordered_phase_cover/L11030_shell_envelope_consumer

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11030_shell_envelope_consumer/_proof|_proof]]: Telescoping eligible-site counts and positive shell summation give the explicit conditional bound.

***

The per-class native shell envelope H8 in the statement is an open
sufficient premise. The [proof](_proof.md) establishes its explicit
consequence. It retains one original anchor and the literal native
coefficients, with no bound on the support span as the height grows.

**Verification record.** Author-recorded proof, tier 0. Finite checks
supplement the elementary cardinality and shell-weight arguments but
do not prove H8. No independent examination or Lean proof is claimed.

**Dependency roles.**
[[theory/models_computation/ordered_phase_cover/L11027_positive_crt_majorant/_index|L11027]]
defines the common-class native cubes, original height anchor, positive
majorant and exact shell certificate used here.

The conclusion is stronger than the proposed count in
[[theory/models_computation/ordered_phase_cover/L11024_uniform_native_joint_count/_index|L11024]],
so H8 would supply that count on its stated domain. The subsequent
full-band consumer retains its qualified L328 premise. Neither H8 nor
an arbitrary-height, noncoprime or ordinary-descent consumer is proved.

The [[research/models_computation/ordered_phase_cover/shell_envelopes|shell-envelope account]]
records the first tests and exact limitations. Reproduce the declared
finite evidence from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/shell_envelope.py
```

The default covers all 16 stated cells. Its quick mode omits the three
largest shell evaluations and does not warrant their finite assertions.

## Roadmap

The conditional proposition is closed at author standing. Proving H8,
or a different adequate native estimate, remains the missing input in
the [[research/models_computation/ordered_phase_cover/sketch|complete exclusion sketch]].
