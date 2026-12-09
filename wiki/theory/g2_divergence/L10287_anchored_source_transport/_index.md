---
name: theory/g2_divergence/L10287_anchored_source_transport
title: "Anchored source transport and bounded mixed corrections"
desc: "Fixed-point anchoring exposes shallow residue rows and exact successor transport; certified local losses survive at unit scale, while the complete anchor correction is bounded."
tags: []
sources: []
id: L10287
statement: |
  Let x_t be one positive integer orbit of the shortcut ternary map,
  y_t=x_t+1, F_N=sum_(t<N)s^t u^(x_t), P_N=uF_N,
  D_N=sum_(t<N)s^t, and H_N=P_N-D_N. Integrals are normalized on T^2,
  and C_m is root rotation average in u. For every N>=1,
  |integral log(1+|H_N|^2)-integral log(1+|F_N|^2)|<=log8.
  Write H_N=E_N(s,u^2)+uO_N(s,u^2), where E_N contains the entire
  negative row -D_N. Then Q^H_N=s[E_N(s,u^3)+uO_N(s,u)],
  H_(N+1)=Q^H_N+(u^(y_0)-1)=H_N+s^N(u^(y_N)-1).
  The four actual root densities obey the successor flux identity
  I^H_(m,N+1)-I^H_(2m,N)=K^H_(m,N)+K^H_(6m,N)
  -K^H_(2m,N)-K^H_(3m,N), where I is the mixed logarithmic rectangle
  and K^H_(m,N)=L^H_(m,N+1)-L^H_(2m,N). The explicit decomposition
  into joining, signed cross term, full h(z)=z-1-log z and source
  reinsertion is given in the proof; every original row and endpoint remains.
  Set A_(m,N)=sum_(t<N,m divides y_t)s^t u^(y_t),
  U=C_m|P_N|^2, b=1+U+|D_N|^2, c=conjugate(D_N)A_(m,N),
  beta=(b+sqrt(b^2-4|c|^2))/2, J=integral log(b/beta),
  R=2Re integral log(1-c/beta), and
  B=integral log(1+C_m|H_N|^2)-integral log b.
  Then B=-J+R, -log12<=B<=log2, 0<=J<=log2, and
  -log12<=R<=log4. If U=N and A is one positive monomial,
  R=0 and J<=1/(2(N+1)).
  With Z_N(s)=sum_x|sum_(t<N,x_t=x)s^t|^2 and
  Lambda_N=integral log(1+Z_N+|D_N|^2), the complete anchored bank is
  T^H_N=Lambda_N-L^W_(1,N)+J_(1,N)-R_(1,N),
  where L^W_(m,N)=integral log(1+C_m|P_N|^2+|D_N|^2).
  Thus the complete anchor correction has bounded signed endpoint cost,
  but no bound on L^W_(1,N) is asserted.
  At a full-pd time k of depth d, for N>=k and q>d,
  A_(2^q,N)-A_(2^q,k) has no time coefficient at offsets
  0<=h<ceil(3(q-d)/2).
  The exact incoming zero row satisfies
  A_(m,N+1)(s,u^2)=1_(m divides y_0)u^(2y_0)
  +s A_(2m/gcd(3,m),N)(s,u^3)
  +s u sum_(t<N,y_t=-1 mod 2m)s^t u^(y_t).
  At lambda=1, source10,N5,m2 has B<-1/100 and R>1/350.
  The non-orbit states2,4,1,6,8 have B<-1/50 at N5,m2.
  Source3,N2,m2 has I^H-I^U>3/40 at its full-pd terminal cut.
  Source27, full-pd cuts4 to6, has I^H_(32,6)-I^H_(32,4)>1/200
  despite an empty incoming zero row in the forced depth cone.
  These signs have explicit certified quadrature and arithmetic errors.
  At lambda=2^-24 the source10 comparison is negative and the stated
  non-orbit comparison is positive, by exact rational Taylor bounds.
  For odd a>=3 and c in {-1,1}, on a positive integer orbit,
  the analogous anchored and zero-row identities for T_(a,c) use
  y=(a-2)x+c, replace3 by a and uO by u^((c+1)/2)O, and retain
  the zero-exponent resolved boundary when y=0 on a signed cycle.
status: proved
tier: 0
depends_on: [L10286]
created: 2026-10-28T09:20:54Z
updated: 2026-12-09T08:08:24Z
---

# Anchored source transport and bounded mixed corrections

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10287_anchored_source_transport/_proof|_proof]]: Exact source and reset equations, bounded complete anchor corrections, and certified failures of local phase and empty-cone payments.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or
formal verification is asserted. The finite signs use rational analytic
bounds and the declared binary64 rounding model.

**Dependency role.**
[[theory/g2_divergence/L10286_mixed_root_curvature_banks/_index|L10286 supplies the original mixed-root bank and its resolved boundary]].
The proof below derives the anchored extension and its complete boundary
terms. The original source-dependent supplier remains open.

## How to verify

Read [_proof.md](_proof.md). From the repository root run:

    uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/evidence/main.py

The driver recomputes all source rows, both endpoints, exact weak-scale
signs and the five useful-scale certificates. It reads no saved success
output. General identities and bounded amortization have separate proofs.

## Remaining link

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/anchored_source|The research argument states the joint weighted-window estimate still needed]].
Local failures do not refute that estimate, and bounded anchor corrections
do not supply its required logarithmic magnitude.

## Roadmap

The stated fixed-point anchoring transport and bounded anchor correction are closed at author standing (tier 0; no independent review or Lean formalization). Proving the joint weighted-window logarithmic estimate in [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/anchored_source|the anchored-source sketch]] remains open.
