---
name: theory/models_computation/pair_trace/L6004_signed_survival_transport
desc: "An exact signed comparison with rational branch survival identifies a quantitative supplier equivalent to convergence."
tags: []
sources: []
id: L6004
statement: |
  For shortcut T, N=2^k with k>=1, I_N={N+1,...,2N}, and h_N=k+2,
   let x_u(m)=T^u(m), tau_m=min{u>=1:x_u(m)<m}, S_N(u)=#{m in I_N:tau_m>u}.
   Define p_0(x,m)=1_(x>=m) and p_(l+1)(x,m)=1_(x>=m)*
   (p_l(x/2,m)+p_l((3x+1)/2,m))/2. Put mu_N(t,L)=
   sum_(m in I_N,tau_m>t) p_L(x_t(m),m). For H>t>=h_N, set
   D_(u,H)(m)=p_(H-u-1)((3*x_u(m)+1)/2,m)-p_(H-u-1)(x_u(m)/2,m),
   and J_N(t,H)=sum_(u=t)^(H-1) sum_(m in I_N,tau_m>u)
   (1_(x_u(m) odd)-1/2)*D_(u,H)(m). Then 0<=D<=1 and
   S_N(H)=mu_N(t,H-t)+J_N(t,H). The assertion that for each N there
   is a finite kappa_N>=0 with J_N(t,H)<=kappa_N*sqrt(mu_N(t,H-t))
   for every H>t>=h_N is equivalent to convergence of every positive
   integer to 1. The identity is unconditional; that bound remains open.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T06:07:30Z
---

# theory/models_computation/pair_trace/L6004_signed_survival_transport

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6004_signed_survival_transport/_proof|_proof]]: Proof of L6004: An exact signed comparison with rational branch survival identifies a quantitative supplier equivalent to convergence.

[[theory/models_computation/pair_trace/L6004_signed_survival_transport/evidence/_index|evidence/]]: Exact small-horizon rational comparisons verify the signed survival identity and its control instances.

***

The signed summand keeps the terminal horizon, actual parity, and
original threshold. It specifies a quantitative obligation rather than
calling a word average a same-seed survival probability. The equivalence
does not supply the estimate or classify it as a weaker keystone.

## Verification

Author-recorded; no independent tier is asserted. Read [the complete argument](_proof.md). From the repository root run
`uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6004_signed_survival_transport/evidence/main.py`.

## Roadmap

The stated result is proved at author standing. [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/literal_survival_transport|The survival-transport sketch]] states the remaining all-horizon obligations.
