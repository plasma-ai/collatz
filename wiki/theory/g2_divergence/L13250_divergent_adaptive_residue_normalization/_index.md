---
name: theory/g2_divergence/L13250_divergent_adaptive_residue_normalization
title: "Adaptive residue normalization under divergence"
desc: "Archimedean ternary residue levels give bounded integer quotients, full source weights below four and an exact aligned transport on one integer seed; under divergence they give sublinear spread, aperiodic quotient parity and cofinal same-seed odd-next selectors."
tags: []
sources: []
id: L13250
statement: |
  Let x_t be one positive integer shortcut 3x+1 orbit, z_t=x_t+1,
  epsilon_t=x_t mod 2, O(t)=sum_(j<t)epsilon_j, P_t=3^O(t),
  and 2^t z_t=P_t z_0+E_t.
  Set w_t=(P_t+E_t)/2^t, a_t=floor(log_3 w_t), M_t=3^a_t,
  r_t=E_t 2^(-t) mod M_t in [0,M_t), and u_t=(z_t-r_t)/M_t.
  Then 0<=a_t<=O(t), 1<=u_t<3z_0, and the full source weight
  omega_t=(P_t+|E_t-2^t r_t|)/(M_t 2^t) is less than four.
  There are e_t in {0,1} and integral d_t in {-1,0,1,2,3} with
  2u_(t+1)=3^e_t u_t+d_t, e_t=epsilon_t+a_t-a_(t+1),
  d_t mod 2=u_t mod 2. Put c_t=E_t/P_t, rho=log_3 2,
  Q_t=log_3(1+c_t), O'_t=O(t)-a_t=ceil(rho*t-Q_t),
  D(T)=sup_(v>=0)(Q_(v+T)-Q_v), R_t=z_t/w_t and
  theta_t=log_3 w_t-a_t. Then R_t is nonincreasing with a limit R
  in [1,z_0], and theta_(t+1)=theta_t-rho+b_t mod 1 with
  b_t=Q_(t+1)-Q_t>=0.
  For starts t_0<...<t_n in [0,T] put O'_i(s)=O'_(t_i+s)-O'_(t_i),
  Omega_s=max_i O'_i(s), lambda_(i,s)=3^(Omega_s-O'_i(s)) and
  K_s=3^(Omega_(s+1)-Omega_s). For every s the O'_i(s) differ by
  at most D(T)+2, and Omega_s<rho*s+1. For integral gamma_i and mu
  put N_s=sum_i gamma_i lambda_(i,s)u_(t_i+s)+mu and
  delta_s=sum_i gamma_i lambda_(i,s+1)d_(t_i+s)+mu(2-K_s).
  Then K_s is 1 or 3, 2N_(s+1)=K_s N_s+delta_s, and the integers
  A=sum_i gamma_i 2^(T-t_i)P_(t_i)/M_(t_i) and B=2^T N_0-A z_0
  satisfy |A|+|B|<=2^T W, where
  W=sum_i |gamma_i|omega_(t_i)+|mu|. An odd-next selector of order m
  is an integral (gamma,mu) with delta_s=0 for s<m and delta_m odd;
  it has v_2(N_0)=m, so A z_0+B is nonzero on the same fixed seed.
  If x_t diverges, then w_t tends to infinity, b_t tends to zero,
  D(T)=o(T), and u_t mod 2 is not eventually periodic: both parities
  occur infinitely often on every arithmetic progression of times.
  Consequently, if x_t diverges, then for every t_0 the determinant
  det(u_(t_0+i+j) mod 2)_(0<=i,j<=m) is odd for cofinally many m,
  and at each such m the consecutive starts t_i=t_0+i with n>=m+1
  carry an odd-next selector of order m.
  No selected-vector height estimate follows from these conclusions.
status: proved
tier: 0
lean: Collatz.L13250.claim
depends_on: []
created: 2026-10-31T20:26:15Z
updated: 2026-11-24T18:27:42Z
---

# Adaptive residue normalization under divergence

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13250_divergent_adaptive_residue_normalization/_proof|_proof]]: Archimedean ternary residue levels give bounded integer quotients, full source weights below four and an exact aligned transport on one integer seed; under divergence they give sublinear spread, aperiodic quotient parity and cofinal same-seed odd-next selectors.

***

**Standing.** Author-recorded proof, tier 0. The declaration named in the
`lean:` field, `Collatz.L13250.claim`, exists in the Lean corpus and passes
the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and no independent
examination is retained, so the card stays at tier 0. The whole L528
statement remains open.

[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358 states the same normalization with its divergence hypothesis on D(T)=o(T) alone and is refuted as stated]].
This statement places divergence on each conclusion that needs it and
defines the aligned forms and odd-next selectors it speaks of.

The [proof](_proof.md) gives the argument and its scope. It carries out
the normal-order and odd-minor selector mechanism of
[[theory/g2_divergence/L4350_arbitrary_profile_integral_alignment/_index|L4350's proof, which applies it to the parity tape of x_t]],
for the quotients u_t; no result of L4350 is consumed.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/_index|weighted-completion sketch records the role of this result and the remaining selected-height gap]].

**How to verify.** Read the proof. Run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`
from the repository root. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|evidence page specifies the finite inputs and controls]];
the infinite assertions depend on the written proof.

## Roadmap

The stated proposition is proved at author standing. It supplies no uniform
selected-height bound on a hypothetical divergent positive H2 orbit.
