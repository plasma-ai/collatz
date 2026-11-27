---
name: research/spine_potential/late_source_green/source_moments
desc: "Fixed-source head moments separate an initial priced estimate from the open uniform two-window defect budget."
tags: []
sources: []
created: 2026-10-29T00:04:10Z
updated: 2026-10-29T01:33:51Z
---

# research/spine_potential/late_source_green/source_moments

[[research/spine_potential/late_source_green/_index|..]]

[[research/spine_potential/late_source_green/source_moments/evidence/_index|evidence/]]: Exact original-band signs, head-moment expansions, boundary and cycle controls, with separately scoped finite diagnostics.

[[research/spine_potential/late_source_green/source_moments/failures|failures]]: The surviving fixed-source estimate needs signed compensation; polynomial age and initial Holder pricing do not propagate it automatically.

***

The target is L529 through a complete original-source Green estimate.
All held results here are author tier 0; the target remains open.
The [[research/spine_potential/late_source_green/sampled_heads/_index|sampled half-reset construction]]
supplies the incoming law b and its exact renewal. Put

```text
sigma=7/20, w(z)=2^((7/5)v_3(z+1))/(z+1)^(7/4), B_H=[2^H,2^(H+1)),
ell(x)=max(1,floor(log_2 x)), R(x)=T^ell(x)(x),
gamma(z)=min{g>=1:R^g(z)<=z/2}, infinity allowed,
p_g(z)=1_(g<gamma(z))lambda_tau_g(z)^sigma,
a(z)=sum_(g>=3)p_g(z), W_H=sum_(B_H)w(z).
```

The same positive integer z, original price, half threshold and entire
actual future appear at every age. A terminal or cycle head stays in the sum.

## Complete sketch and its gap

1. The author-recorded renewal pays ages 0,1,2 and gives
   D=sum_z b(z)A(z); the remaining cost is J_late=sum_z b(z)a(z).
   D finite implies L529 through the held sampled diagonal consumer.
2. [[theory/spine_potential/L10851_head_moment_decoupling/_index|Incoming-law Holder decoupling]]
   bounds each late band by C*2^((1/q-3/4)H)*M_(H,q), where
   M_(H,q)=(sum_(B_H)w*a^q/W_H)^(1/q). The sufficient HEAD_q bound
   is M_(H,q)<=C*2^((3/4-1/q-delta)H), q>4/3, delta>0.
   Its existential form is exactly a(z)<=C(z+1)^kappa for some kappa<3/4.
   This has not weakened the known pointwise polynomial obligation.
3. [[theory/spine_potential/L10854_polynomial_age_head_reduction/_index|The polynomial-age reduction]]
   retains the two outgoing boundary terms. With q=7/4, r=49/80,
   V_g=sum_(B_H)w*p_g^q and theta_g=(1+g/64)^2, it pays the head
   moment from W_H, V_1 and Q_H=sum_g theta_g[V_(g+2)-(4/5)V_g]_+.
   Holder exponents 9/8 and 9 prove V_1<=C W_H 2^(H/4), with no
   independence of valuations and first-window parity.
4. **Gap:** [[theory/spine_potential/L10855_polynomial_age_defect_budget/_index|the uniform original-band defect estimate]]
   Q_H<=C W_H 2^(beta H), beta<5/16, for every H>=12 remains open.
   If true it gives HEAD_(7/4), with decay
   delta=(4/7)[5/16-max(1/4,beta)]>0, and hence the full consumer.
   The finite test covers complete original bands through H=24;
   it does not prove the uniform estimate.

A different consumer is the [[research/spine_potential/late_source_green/finite_horizon/_index|finite original-source horizon construction]].
It only needs the defect through 2^ceil(5H/8), with exponent below 7/8,
and pays the g=0 defect unconditionally at 55/64. It proves L529 by
integer half-descent, rather than proving D finite. Its uniform tail
estimate remains open, and it does not change L10855's statement.

The original complete-b contraction L10849 remains an alternative.
[[theory/spine_potential/L10852_original_band_adjoint_sign/_index|Exact positive original-band adjoint contributions]]
rule out paying it by a nonpositive sign for each incoming band separately.
The explicit omitted-source bound in L10851 can support finite certificates,
but supplies no uniform late coefficient bound or negative margin.

## What the attempted repairs establish

[[theory/spine_potential/L10853_one_age_head_moment_nonexpansion/_index|One-age moment nonexpansion fails]]
at the low-moment cutoff and asymptotically at q=8. Two-window positive
defects retain those bursts. Fixed geometric age is an additional demand:
[[theory/spine_potential/L10856_geometric_age_forces_convergence/_index|its finiteness would imply full Collatz]],
by a positive-integer minimum and carry argument, not only eventual periodicity.
Polynomial age permits every fixed contracting periodic tail.

The q=7/4 odd-predecessor coefficient contracts, but
[[theory/spine_potential/L10857_guarded_moment_profile_contraction/_index|the complete scalar-profile transfer fails at 13 and 20]].
[[theory/spine_potential/L10858_survivor_residue_support_barrier/_index|Survivor support obstructs full next-window total-variation uniformity]].
Neither failure refutes a direct estimate of the actual signed source law.
The [[research/spine_potential/late_source_green/source_moments/failures|failure analysis]]
states precisely what is missing and which stronger assertions were rejected.

Native minus retains its expanding 10 head. Native five loses the initial
moment margin. The three aligned-block growth families with multipliers
243/128, 9/8 and 2187/2048 remain unexcluded; a successful supplier would
exclude them through L529. No unexamined external bridge is a premise.

The [[research/spine_potential/late_source_green/source_moments/evidence/_index|replayable evidence]]
separates exact witnesses from finite floating diagnostics. The next useful
step is an arithmetic bound on the joint original-source law displayed in
the failure analysis, or an exact counterexample to its proposed budget.
A larger finite census alone does not provide that input.
