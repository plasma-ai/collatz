---
name: theory/spine_potential/L8942_maximum_envelope_source_consumer
desc: "A summable maximum envelope of individual source contributions suffices to pay every source's complete sampled Green series."
tags: []
sources: []
id: L8942
statement: |
  Use R, v and L_j from L8933. For N>=1 put S=R^N and H_N(y)=sup{v(m)L_(Nj)(m): m>=1, j>=0, S^j(m)=y}. Then H_N is pointwise finite and is the least h>=v satisfying L_N(m)h(m)<=h(S(m)) for every positive integer m. If sum_y H_N(y)<infinity, every positive integer m has sum_(j>=0)L_(Nj)(m)<infinity; the qualified bridge L6001 therefore gives L529. If sigma_N(m)=min{j>=1:v(S^j(m))>=v(m)L_(Nj)(m)}, with infinity allowed, and Gamma_N=sum_m v(m)sum_(0<=j<sigma_N(m))L_(Nj)(m), then sum_y H_N(y)<=Gamma_N as extended nonnegative sums. No finiteness of either global sum is asserted.
status: proved
tier: 0
lean: Collatz.L8942.claim
depends_on: [L8933, L6001]
created: 2026-10-28T00:00:00Z
updated: 2026-11-25T01:24:40Z
---

# theory/spine_potential/L8942_maximum_envelope_source_consumer

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8942_maximum_envelope_source_consumer/_proof|_proof]]: Pointwise finiteness, least-envelope construction, window domination, and the complete fixed-source consumer.

***

The [proof](_proof.md) replaces incoming row sums by the maximum of the
individual source contributions that the consumer uses. A summable linear
supersolution majorizing v also majorizes H_N; a finite Gamma_N does so
in total mass. These implications do not assert a converse or a strictly
weaker keystone.

**Dependency roles.**
[[theory/spine_potential/L8933_exact_size_renewal_kernel/_index|L8933]]
supplies the exact renewal and multiplicative coefficients.
[[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|L6001]]
supplies only the final no-divergence implication, including its provisional
L6000 premise. That standing is unchanged.

## Verification

Author-recorded, tier 0. The argument is analytic. The
[[research/spine_potential/late_source_green/maximum_envelope|finite construction and its limits]]
explain how sparse corrections can be paid without adding contributions
that meet at the same endpoint. Finite constructions do not certify the
global norm.

**Standing.** Proved by the argument in [_proof.md](_proof.md). The
declaration named in the `lean:` field, `Collatz.L8942.claim`, exists in the
Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide); its proof uses the Lean modules of
L8933 and L6001, the second for the final no-divergence implication. No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, and no independent review record is
retained, so the card is author-recorded (tier 0).

## Roadmap

The stated conditional theorem is proved. The unresolved obligation for
L529 is a summable bound on H_N for some fixed N. The source-paid pulse
construction and its exact unfinished boundary are stated in the linked
research page.
