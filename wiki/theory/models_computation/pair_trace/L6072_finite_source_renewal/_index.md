---
name: theory/models_computation/pair_trace/L6072_finite_source_renewal
desc: "Finite original sources suffice for the occupation consumer; shallow counts and unpropagated wrap entries admit explicit bounds."
tags: []
sources: []
id: L6072
statement: |
  For the positive shortcut 3x+1 map, put x_t(m)=T^t(m),
  A_t(m)=3^O_t(m)/2^t and L_t(m)=x_t(m)/A_t(m), where O_t
  counts odd inputs. Fix 1<s<2 and an integer B>=1.
  Let S_le(B)=sum_{1<=m<=B,t>=0:x_t(m)<=B} A_t(m)^s,
  rho=3^s/(2^s-1), a_s=2^s/(2^s-1), kappa=log_3(rho)<1,
  and K=floor(log_3 B). For every word w of length t, odd count P,
  carry C, canonical positive source r and endpoint q, its contribution
  has multiplicity max(0,floor((Y_w-q)/3^P)+1), where
  Y_w=min(B,(3^P*B+C)/2^t); this differs from Y_w/3^P by less
  than one. The part with P<=K is O_s(B), with total absolute
  rounding error at most a_s*rho/(rho-1)*B^kappa. For B>=2 the
  part with K<P<ceil(log_rho B) is O_s(B). In the canonical
  geometric-gap law, define a wrap at count P by
  q'=(3q+1+j*3^P)/2^(1+e), 1<=j<2^(1+e), e>=0,
  with q from count P-1. For every P>=1 and real Y>0,
  its all-word entry weight J_P([1,Y]), including leading even runs,
  is at most a_s*2^s*Y^s*(2^s-1)^(-P). Hence
  sum_{P>K} J_P([1,B])=O_s(B^kappa); descendants of these entries
  are not included. For each positive integer m the first t with
  x_t(m)<3^O_t(m) is bit_length(m). Finally, S_le(B)=o(B^s)
  excludes divergent positive orbits, and S_le(B)=O(B) implies
  maximum height O_s(m^(s/(s-1))) on nonrepeating prefixes.
status: proved
tier: 0
depends_on: [L6000, L6070]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T17:08:37Z
---

# theory/models_computation/pair_trace/L6072_finite_source_renewal

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6072_finite_source_renewal/_proof|_proof]]: Canonical integer progressions, count thresholds, wrap arrivals, and the finite-source occupation consumer.

[[theory/models_computation/pair_trace/L6072_finite_source_renewal/evidence/_index|evidence/]]: Exact finite source counts, renewal pieces, cutoff comparisons and integer guard controls.

[[theory/models_computation/pair_trace/L6072_finite_source_renewal/limits|limits]]: Exact positive renewal increments, the failed scalar resolvent bound, and the unpaid source-dependent propagation.

***

The [proof](_proof.md) retains the original source restriction throughout.
It pays shallow counts and wrap arrivals, leaving subsequent actual-orbit
occupation open. An auxiliary endpoint distribution is not a closed
renewal law for the restricted sum.

**Dependency roles.**
[[theory/models_computation/pair_trace/L6070_deep_occupation_split/_index|L6070 supplies the canonical endpoint range and all-length count law]].
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies the uniform completion bound on nonrepeating prefixes]],
used only for the stated consumer consequences. No convergence theorem is
assumed. [Limits of propagation](limits.md) gives the exact failed scalar
repair and the unpaid source-weighted term.

## Verification

Author-recorded, tier 0. The [executable evidence](evidence/_index.md)
checks finite source multiplicities, canonical crossings, exact renewal
increments and the displayed counterfamilies. The universal estimates
are proved in prose; finite checks do not supply the missing occupation bound.

## Roadmap

The stated estimates are established at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/finite_source_incidence|remaining incidence sketch]]
asks for the same-source contribution after wrap entry, or an actual
improving head. Positive cycle exclusion is separate from this
no-divergence consumer.
