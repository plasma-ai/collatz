---
name: theory/g0_cycles/L13116_two_rotation_envelope_bound
desc: "Two signed rotation envelopes cannot lower the minimum of a primitive ordinary binary source."
tags: []
sources: []
id: L13116
statement: |
  Let x be a primitive positive odd integer cycle with exponents
  e_i in {1,2}, length K, and minimum m, satisfying
  2^e_i x_(i+1)=3x_i+1. Set (MZ)_i=2^e_i Z_(i+1)-3Z_i.
  For any two rotations r,s modulo K, choose integer height profiles
  a,b with e_(i+r)=e_i+a_(i+1)-a_i and
  e_(i+s)=e_i+b_(i+1)-b_i. Their additive constants are arbitrary.
  Let A_i=2^a_i x_(i+r), B_i=2^b_i x_(i+s),
  U_i=max(A_i,B_i), V_i=min(A_i,B_i).
  If real alpha,beta and integer heights h give Z=alpha U+beta V>0,
  MZ=2^h, and e_i+h_(i+1)-h_i>=1 at every phase, then
  Z_i/2^h_i>=m at every phase. Thus this constructor cannot supply
  a strict minimum reduction. It does not exclude such source cycles.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T07:50:00Z
updated: 2026-10-30T08:02:20Z
---

# theory/g0_cycles/L13116_two_rotation_envelope_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13116_two_rotation_envelope_bound/_proof|_proof]]: Ordinary crossing gaps force three consecutive dyadic charge levels and collapse the signed envelope span.

***

**Standing.** Complete author argument, tier 0; no independent examination.
The [proof](_proof.md) covers every real coefficient and relative dyadic
shift under the stated ordinary binary hypotheses. It is a method
obstruction, not a claim of binary-cycle exclusion or a weaker keystone.

The [[research/g0_cycles/source_context_carries/carry_firing/_index|profile
sketch]] gives its target-selection context. Separate
[finite experiments](../../../research/g0_cycles/source_context_carries/carry_firing/finite_experiments.md)
test native rational envelopes and consecutive triples without extending
the theorem's quantifiers. The [evidence](../../../research/g0_cycles/source_context_carries/carry_firing/evidence/_index.md)
checks those finite domains and the elementary crossing calculations.

## Roadmap

The two-envelope bound is complete. Arbitrary signed constructions with
three or more profiles and nonbinary ordinary sources remain outside it.
