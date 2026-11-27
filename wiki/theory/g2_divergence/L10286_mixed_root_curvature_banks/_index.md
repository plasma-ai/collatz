---
name: theory/g2_divergence/L10286_mixed_root_curvature_banks
title: "Dyadic packet and mixed-root curvature banks"
desc: "Exact dyadic packet and two-root likelihood telescopes retain endpoints, original weights and every new cell; certified controls isolate the missing cumulative payment."
tags: []
sources: []
id: L10286
statement: |
  Use Phi and B_Phi from L4848, and normalized torus integration.
  For a fixed positive integer orbit x_t of T_(a,c), odd integer a>=3,
  c in {-1,1}, remaining positive, where T_(a,c)(x)=x/2 for even x
  and (ax+c)/2 for odd x, define F_N=sum_(t<N)s^t u^(x_t),
  Q_N=F_N+s^N u^(x_N)-u^(x_0), and C_m as root rotation average in u.
  Put V_(q,N)=integral Phi(C_(2^q)|F_N|^2), P_N=V_(0,N),
  and Cflux_(q,N)=V_(q,N+1)-V_(q+1,N).
  Then P_B=sum_(N=0)^(B-1) Cflux_(B-1-N,N) for every B>=1.
  Each flux has the exact original parity joining, cross curvature and
  source-reinsertion decomposition proved below; no terminal is omitted.
  If states through K_B are distinct, where K_B is the largest k<=B
  with (x_0+1)a^k<2^B (or zero if none), its initial contribution is
  exactly Phi(K_B). Thus P_B=Phi(K_B)+sum_(K_B<=N<B)Cflux_(B-1-N,N).
  For any integer sequence, not necessarily an orbit, set
  g_(q,r,N)=1+C_(2^q 3^r)|F_N|^2,
  rho_(q,r,N)=g_(q,r,N)g_(q+1,r+1,N)/(g_(q+1,r,N)g_(q,r+1,N)),
  h(z)=z-1-log z, and Tcal_N=sum_(q,r>=0)integral[h(rho)-(rho-1)].
  This sum has finite support for every finite N. With
  Z_N(s)=sum_x|sum_(t<N,x_t=x)s^t|^2 and L_infinity,N=integral log(1+Z_N),
  exactly M_N=integral log(1+|F_N|^2)=L_infinity,N-Tcal_N.
  Resolved old edges pad by zero; time differences retain all new cells.
  For distinct states L_infinity,N=log(N+1). At B=2m a fixed ternary
  source has both axes Q=B,R=m resolved whenever (x_0+1)(3/4)^m<1;
  the analogous quinary height bound contains5/4 and does not decay.
  On source9 at cut6, V_(0,6)-V_(1,5)>1/30 and, at q=r=0,
  integral(rho-1)>1/200 while integral log rho<-1/20; the Phi rectangle
  is also <-1/20. This cut is full pd, depth1 and strict-count.
  For the non-orbit product tape1,3,4,6, integral(rho-1)=1/9,
  the log rectangle is >1/50 and the Phi rectangle is >1/100.
  An all-shallow fixed formal tape33,41,45,53,57,61,... has the same
  positive rectangle at q=2,r=0 and satisfies the ternary height envelope,
  but fails exact forcing at33->41. On the fixed1,2 cycle,
  the sole mixed cell T_(0,0,2K)>=1/54 for every K>=1;
  its resolved boundary is bounded, not log(2K+1).
  All numerical signs have the analytic and binary64 certificates below.
  These identities and controls do not prove the cumulative supplier.
status: proved
tier: 0
depends_on: [L4848, L4841, L4849]
created: 2026-10-28T06:54:34Z
updated: 2026-10-28T07:07:30Z
---

# Dyadic packet and mixed-root curvature banks

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10286_mixed_root_curvature_banks/_proof|_proof]]: All-level packet transport, finite product cancellation, arithmetic resolution fronts and the exact scope of the local controls.

***

**Standing.** Author-recorded proof, tier 0; no independent examination
or formal verification. Numerical signs have explicit certified errors
under the declared binary64 model.

[[theory/g2_divergence/L4848_endpoint_phase_curvature_corrector/_index|L4848 supplies the bounded Phi corrector and its exact scalar curvature]].
[[theory/g2_divergence/L4841_nonlinear_reset_and_packet_transport/_index|L4841 supplies the ternary halving-chain packet labels used in the all-level decomposition]].
The root likelihood bank is an exact identity for each original prefix.
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/construction|The sufficient cumulative lower bound, including its unresolved arithmetic input, is stated in the research sketch]].

## How to verify

Read [_proof.md](_proof.md), then run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/evidence/main.py
```

The general telescopes, resolution bounds and infinite cycle obstruction
are proved algebraically. Exact finite controls and every numerical
sign are recomputed; a point check does not replace the general proof.

## Roadmap

The identities and stated controls are proved at author standing. The
required source-dependent logarithmic payment remains open and is not
known to be a weaker keystone than L528.
