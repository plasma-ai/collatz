---
name: theory/models_computation/pair_trace/L7836_positive_birth_price_tail
desc: "Positive endpoint birth charges have a uniform inverse-linear tail; fixed complementary prices remain unestimated."
tags: []
sources: []
id: L7836
statement: |
  In the complete cap-64 noncyclic LP or FULL model of L7829,
  every reverse selector satisfies 0<=p_r<=e_r<=1/r^2. Put
  b_z^0=sum_(S(n)=z)kappa_n^2 and m_R=floor((2R-1)/3).
  For R>=3, sum_(z>R)p_z(k_z)_+ <= sum_(z>R)b_z^0/z^2 <= 1/m_R.
  For the complementary optimum and N>=R,
  D_N<=1/m_N+sum_(z<=R)p_z b_z^0+1/m_R.
  Consequently vanishing of every fixed price on cycle-free components
  is sufficient for L529, using the vanishing unaged escape on cyclic
  components and L7828. Fixed-price vanishing itself is not proved.
status: proved
tier: 0
depends_on: [L7829, L7828]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T19:59:47Z
---

# theory/models_computation/pair_trace/L7836_positive_birth_price_tail

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7836_positive_birth_price_tail/_proof|_proof]]: Complete argument and precise limits for L7836.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent review or formal verification is claimed.

**Dependency roles.** [[theory/models_computation/pair_trace/L7829_causal_escape_optimality/_index|L7829 supplies the physical columns and nonnegative reverse adjoint]]; [[theory/models_computation/pair_trace/L7828_paid_escape_characterization/_index|L7828 supplies the complete escape objective, tail and zero-limit consumer]].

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
