---
name: theory/models_computation/pair_trace/L7001_adaptive_signed_supplier_equivalence
desc: "The exact asynchronous-cut identity retains selection and killing; its uniform square-root supplier is convergence-equivalent."
tags: []
sources: []
id: L7001
statement: |
  Use T, I_N, x_u, tau_m and p_l as defined in L7000, with h_N=log_2(N)+2.
  For H>t>=h_N put L=H-t and J=floor(L/4). For each tau_m>t let
  j_m=min({j in {1,...,J}:x_(t+j)(m)<=x_t(m)} union {J}),
  with j_m=0 when J=0, and q_m=t+j_m. Define
  mu_A=sum_(m in I_N,tau_m>t) 1_(tau_m>q_m)*p_(H-q_m)(x_(q_m)(m),m)
  and S_N(H)=#{m in I_N:tau_m>H}. With
  D_(u,H)(m)=p_(H-u-1)((3*x_u(m)+1)/2,m)-p_(H-u-1)(x_u(m)/2,m),
  one has S_N(H)-mu_A=sum_(u=t)^(H-1)
  sum_(m in I_N,tau_m>u,q_m<=u)(1_(x_u(m) odd)-1/2)*D_(u,H)(m).
  The assertion that for every N there exists finite kappa_N>=0 with
  S_N(H)-mu_A<=kappa_N*sqrt(mu_A) for every H>t>=h_N is equivalent
  to convergence of every positive integer to 1 under T.
  The identity and equivalence are proved; the supplier itself remains open.
status: proved
tier: 0
depends_on: [L7000]
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T07:43:06Z
---

# theory/models_computation/pair_trace/L7001_adaptive_signed_supplier_equivalence

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7001_adaptive_signed_supplier_equivalence/_proof|_proof]]: Pathwise telescoping at unequal cuts exposes the remaining selected parity sum and proves its exact strength.

***

The cut mask is part of the signed sum. It cannot be replaced by an
unconditioned fair-parity average.

**Dependency role.**
[[theory/models_computation/pair_trace/L7000_quarter_horizon_reference_decay/_index|L7000 supplies the decay needed to pass from the proposed supplier to integer extinction]].
The converse uses only the finiteness of first-descent times on each
original interval under convergence.

## Verification

Author-recorded, tier 0. Read [_proof.md](_proof.md). The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/adaptive_revelation/evidence/_index|finite checks]]
include unequal cuts, zero-length revelation, killing at the cut, both
control maps, and comparison with the correctly weighted fair stopping
tree. They do not prove the open supplier.

## Roadmap

The exact identity and equivalence are proved at author standing. The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/adaptive_revelation/_index|adaptive comparison]]
states the unresolved arithmetic input and the tested limits of stopping
alone.
