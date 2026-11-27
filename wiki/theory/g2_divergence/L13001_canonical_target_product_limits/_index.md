---
name: theory/g2_divergence/L13001_canonical_target_product_limits
title: "Canonical three-place products and rational-target limits"
desc: "Reduced real, dyadic and ternary products give exact birth-row floors and a height-versus-smallness obstruction for lagged canonical targets."
tags: []
sources: []
id: L13001
statement: |
  For positive reduced q=E/A=2^e3^f U/V, with e,f integers and U,V positive, coprime
  to each other and to6, and f<0, put b=E-nA for a fixed positive
  integer n. Set H(q)=max(E,A) and normalize |p|_p=1/p. For any real k,
  |E-kA| A |EA|_2 |bA|_3=UV|k/q-1|.
  Now suppose one infinite positive ordinary shortcut-three source has
  P_t=3^s_t/2^t tending to infinity and X_t/P_t tending to finite kappa.
  Put R_t=kappa P_t-X_t. For Q_t^0=X_t/P_t after the first odd step,
  the product with k=kappa is R_t/2^v2(X_t)>=1.
  For Q_t^+=(X_t+1)/P_t with v3(X_t+1)<s_t it is
  (R_t-1)/(2^d_t3^b_t)>=3^(-d_t-b_t), where
  d_t=v2(X_t+1), b_t=v3(X_t+1). The orientation holds eventually.
  Both canonical heights satisfy2^t<=H(Q_t)<= (n+1)3^t.
  For s<t after the first active injection, Q_t^0-Q_s^0>=(2/3)^s/3,
  and Q_t^+-Q_s^+>=(2/3)^(s+d_s). If logarithmic canonical target height at s
  is o(logarithmic canonical point height at t), then s=o(t), and replacing kappa
  by Q_s in the same product cannot give H(Q_t)^(-epsilon) smallness
  for any fixed epsilon>0 at sufficiently large t.
  For two rows paying the complete B=3/2 body at the same cut, logarithmic
  target height is not o(logarithmic point height), by the bound of L13000.
status: proved
tier: 0
depends_on: ['L13000']
created: 2026-10-30T09:59:31Z
updated: 2026-10-30T09:59:31Z
---

# Canonical three-place products and rational-target limits

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13001_canonical_target_product_limits/_proof|_proof]]: Primitive reduction, positive real-tail recurrences and monotone birth increments prove the scoped target limits.

[[theory/g2_divergence/L13001_canonical_target_product_limits/evidence/_index|evidence/]]: Exact rational products, finite formal-tail controls, body-height inequalities and lagged-target comparisons, with their asymptotic scope stated.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is
elementary and conditional on the explicitly stated real completion.
No algebraicity of kappa or Subspace-Theorem conclusion is imported.

**Dependency roles.** [[theory/g2_divergence/L13000_paid_original_height_bounds/_index|L13000 supplies the same-cut paid-height comparison in the final clause]].
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000's ordinary-source reciprocal bound]]
is one source of the real-completion hypothesis in the broader research
sketch; it is not needed to prove this conditional statement.

The ternary content in the plus-one product is essential. The proof
gives an ordinary prefix331 ending at35, followed by an explicitly
formal continuation, for which the product is35/891<1/9. It does not
claim that continuation is the future of331.

## How to verify

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L13001_canonical_target_product_limits/evidence/main.py
```

The [evidence account](evidence/_index.md) states the exact rational and
finite-prefix domains. The infinite height and tail assertions rest on
the proof, not on those samples.

## Roadmap

[[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/canonical_targets|The canonical-target attempt]]
records the unresolved algebraicity and source-sensitive forcing inputs.
The result rules out only the stated prerequisite combinations; it is
not a barrier to every moving-target or collective AF argument.
