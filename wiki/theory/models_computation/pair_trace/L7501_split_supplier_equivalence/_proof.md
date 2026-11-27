---
name: theory/models_computation/pair_trace/L7501_split_supplier_equivalence/_proof
desc: "Reference decay turns each proposed signed bound into its exact integer extinction condition; finite stopping times give the converses."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/models_computation/pair_trace/L7501_split_supplier_equivalence/_proof

***

Fix N and t=h_N. All notation is defined in
[[theory/models_computation/pair_trace/L7500_source_cylinder_boundary_identity/_proof|L7500's proof]].
By [[theory/models_computation/pair_trace/L7000_quarter_horizon_reference_decay/_index|L7000]],
mu_A tends to zero as H tends to infinity, even though the allowed cuts
depend on H. Since 0<=mu0<=mu_A, mu0 and mu_A-mu0 also tend to zero.

Suppose C_N(H)-mu0<=K_N sqrt(mu0) for all H>h_N. If one original start
has sigma_m=infinity, C_N(H)>=1 for every H, contradicting mu0->0.
Conversely, if all sigma_m are finite, C_N(H)=0 beyond their finite
maximum. At each earlier H with C_N(H)>0, a surviving actual coefficient
suffix is one fair reference word from its cut. Thus mu0>0. The maximum
of max(0,(C_N(H)-mu0)/sqrt(mu0)) over these finitely many H, or zero if
there are none, is a valid K_N. This proves the first equivalence.

For the second, sigma_m<=tau_m implies

```text
S_N(H)-C_N(H)=#{m in I_N:sigma_m<=H<tau_m}.
```

As H increases this count eventually equals the number of original starts
with sigma_m finite and tau_m infinite: each of the finitely many starts
has an eventually constant indicator. If that number is positive, the
left side of the second proposed bound tends to a positive integer, while
K'_N sqrt(mu_A) tends to zero. If the number is zero, S_N(H)-C_N(H) is
eventually zero and the conductor term is nonpositive. At every remaining
H where that term is positive, S_N(H)>0. An actual surviving suffix from
its cut is one fair word, so mu_A>0. Taking the finite maximum of the
positive ratios gives K'_N. This proves the second equivalence.

Adding the two bounds in L7500's exact split and using sqrt(mu0)<=sqrt(mu_A)
gives the full supplier with kappa_N=K_N+K'_N. Conversely, that full
supplier and mu_A->0 give

```text
0<=S_N(H)<=mu_A+kappa_N sqrt(mu_A) -> 0.
```

Integer-valued S_N(H) must eventually vanish, so every original start
has finite first descent. This implies both obligations: sigma_m<=tau_m
and no tau_m is infinite. The converse construction of finite constants
above then applies. It uses no assumed bound on the actual descent times.

Every integer m>=3 belongs to an interval I_N with N a power of two, and
2 descends immediately. If every such interval has finite first descent,
strong induction on m proves convergence to 1. Convergence conversely
gives finite first descent for every m>1.

The same finite-maximum argument works if a bound is required separately
for each original start. It does not make aggregation useless as a possible
proof technique. Nor is the square-root shape refuted: any fixed constant
times sqrt(mu_A) tends to zero and is sufficient for integer extinction.
The open task is to establish such a bound without assuming extinction.
