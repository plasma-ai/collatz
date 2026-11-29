---
name: theory/g0_cycles/L2123_dyadic_strip_target_consumer
desc: "An exact finite strip graph consumes an integral target; a primitive ordinary source supplies a two-cycle, not yet a fixed point."
tags: []
sources: []
id: L2123
statement: |
  Let d be a positive odd integer, alpha a positive t-periodic word of
  total a with D=2^a-3^t>0, and H a nonnegative integer t-periodic
  sequence such that beta_i=alpha_i+H_(i+1)-H_i is positive.
  Let S be the positive periodic solution of
  2^alpha_i S_(i+1)=3S_i+d(1+2^H_i). For a periodic integer sequence
  0<=q_i<=H_i with v_i=alpha_i+q_(i+1)-q_i>=1, put
  A_j=sum_(i<j)alpha_i and c_j=3^(t-1-j)2^A_j.
  The positive periodic literal forcing-d target with exponent word v
  is ordinary integral if and only if D divides d*sum_j c_j*2^q_j.
  Its normalized values R_i=2^q_i*y_i satisfy 0<R_i<S_i.
  If S is integral, let I_i={R in Z: 0<R<S_i, v2(R)<=H_i}, and define
  F_i(R)=(3R+d*2^v2(R))/2^alpha_i when this is in I_(i+1).
  Fixed points of the partial t-step return G correspond exactly to
  ordinary closed strip targets. A primitive ordinary forcing-d source
  of length 2t inducing alpha,H,S gives a two-cycle of G.
  At d=1, F_i is nondecreasing on its domain whenever alpha_i>=H_i;
  consequently a primitive ordinary source cannot have this inequality
  at every phase. No fixed-point existence is asserted.
status: proved
tier: 0
lean: Collatz.L2123.claim
depends_on: []
created: 2026-10-26T22:36:06Z
updated: 2026-11-24T18:27:42Z
---

# theory/g0_cycles/L2123_dyadic_strip_target_consumer

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2123_dyadic_strip_target_consumer/_proof|_proof]]: Exact numerator transport, odd-denominator integrality, strip bounds, source recurrence and a local unit-order lemma.

***

The [proof](_proof.md) separates the exact target consumer from the
unknown fixed-point supplier. The construction uses the full height
profile, with no unit-excursion decomposition or zero-height cut.

**Standing.** Author-recorded, tier 0. The source-to-two-cycle implication
uses both ordinary coordinates of one source. Ordinary S alone supplies
neither a recurrent strip orbit nor a target. The declaration named in the
`lean:` field, `Collatz.L2123.claim`, exists in the Lean corpus and passes
the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and the tier stays as
recorded.

The retained [evidence](../../../research/g0_cycles/coupled_height_excursions/height_strip/evidence/_index.md)
checks a forcing-47 target, the padded L1077 family, rational controls,
the forcing-59 obstruction and the exact order counterexamples.

## Roadmap

Supply a fixed point from an actual primitive ordinary unit source, or
prove the stronger
[[theory/g0_cycles/L2126_ordinary_boundary_pair_orientation/_index|boundary-pair orientation inequality]].
If a unit target is supplied, [[theory/g0_cycles/L2111_half_cell_target_equivalence/_index|L2111]]
gives changed values, a primitive-period decrease and exclusion of 1.
