---
name: theory/spine_potential/L8937_strict_comparison_cycle_threshold/_proof
desc: "Proof of L8937: A strict half-factor comparison at depth 16 also excludes nontrivial positive cycles."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/L8937_strict_comparison_cycle_threshold/_proof

***

By [[theory/spine_potential/L8933_exact_size_renewal_kernel/_index|L8933's positive-carry estimate]],
lambda_tau(x)(x)>=(6/7)R(x)/x for every x>=2. A positive T-cycle
outside {1,2} is a finite R-invariant set and contains a cycle of
F=R^16. Let z_0,...,z_(p-1) be such an F-cycle. Each actual source term
is included in D^16 h, so

```text
h(z_i)L_16(z_i) <= q h(z_(i+1)),
```

with indices modulo p. Multiplication cancels the strictly positive
finite h-values. Multiplying the carry inequality over the underlying
16p renewal segments cancels their endpoint ratios and gives

```text
q^p >= product_i L_16(z_i) >= (6/7)^(16sp).
```

Since s=1/4, q>=(6/7)^4=1296/2401>1/2. No conjectural cycle
classification enters this inequality. A proof of D^16v_E<=v_E/2,
combined with the conditional no-divergence consumer, would therefore
settle the entire conjecture at that consumer's qualifications. This
explains the extra strength of the half factor; it does not refute it.
The non-strict comparison with q=1 is not excluded by this cycle test.
