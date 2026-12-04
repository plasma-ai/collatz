---
name: theory/models_computation/pair_trace/L7838_signed_original_birth_boundary
desc: "The complete dual resolves into signed original births with uniform absolute tail at most 69/(64R)."
tags: []
sources: []
id: L7838
statement: |
  In the FULL cap-64 noncyclic model of L7829, the complementary
  tail-completed objective is D_N=sum_y B_y^(N), where each coefficient
  refers to one original integer birth and B_y^(N)=d_y^circ-Delta_y.
  The physical-column reduced cost satisfies 0<=d_y^circ<=y^-2.
  For active z and x_z=(2z-1)/3, the additional birth-only debit is
  Delta_y=sum_(k>=7,y=2^k z)4^-k p_z
  +sum_(k>=7,y=2^k x_z)(9/4)(1-a_z)4^-k p_z, summed over active z.
  For every positive integer R, sum_(y>R)Delta_y<=5/(64R) and
  sum_(y>R)|B_y^(N)|<=69/(64R), uniformly in N.
  The formula also holds componentwise; cyclic components keep their
  original columns. No sign of B_y or fixed-source limit is asserted.
status: proved
tier: 0
depends_on: [L7826, L7828, L7829, L7836]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T19:59:47Z
---

# theory/models_computation/pair_trace/L7838_signed_original_birth_boundary

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7838_signed_original_birth_boundary/_proof|_proof]]: Complete argument and precise limits for L7838.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent review or formal verification is claimed.

**Dependency roles.** [[theory/models_computation/pair_trace/L7826_coupled_paid_allocations/_index|L7826 defines the original-source columns and separate birth-only dyadic tails]]; [[theory/models_computation/pair_trace/L7828_paid_escape_characterization/_index|L7828 defines the tail-completed objective]]; [[theory/models_computation/pair_trace/L7829_causal_escape_optimality/_index|L7829 supplies the nonnegative adjoint and excursion resource bound]]; [[theory/models_computation/pair_trace/L7836_positive_birth_price_tail/_index|L7836 bounds every price by the original inverse-square weight]].

## Verification

Read the full proof and the
[[research/spine_potential/reachable_pair_potential/evidence/_index|shared exact evidence and its declared scope]].
From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/reachable_pair_potential/evidence/main.py
```

The analytic proof supplies the infinite quantifiers; finite checks do not
establish any unproved source limit or no-divergence conclusion.

## Roadmap

The stated claim is closed at author standing. Its role and the remaining
fixed-source limit are explained in the
[[research/spine_potential/reachable_pair_potential/proof_sketch|complete conditional sketch]].
