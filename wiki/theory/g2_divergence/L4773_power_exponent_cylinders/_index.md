---
name: theory/g2_divergence/L4773_power_exponent_cylinders
title: "Exact exponent cylinders and inverse coding"
desc: "Literal power-family prefixes give nested exponent progressions; bounded least exponents characterize one ordinary infinite source."
tags: []
sources: []
id: L4773
statement: |
  Let Z_N=7(3^N-1)/22 for positive ordinary N congruent to 5 modulo 15,
  and f_d(z)=(3^d z+2^d)/2^(d+1). For a nonempty word w over {2,3},
  put T=sum(d+1), O=sum d, E(empty)=0 and
  E(vd)=3^d E(v)+2^(T(v)+d), and xi_w=-E*3^(-O) modulo 2^T.
  There is a unique nu_w modulo 2^(T-1) satisfying
  3^nu_w=(22xi_w+7)/7 modulo 2^(T+1). The ordinary exponents whose
  sources realize all the literal departures of w are exactly
  N=N_w modulo P_w, where P_w=15*2^(T-1) and N_w is the least
  positive exponent in that class. Prescribing terminal depth f in {2,3}
  uses the class of wf, of period 15*2^(T+f). For an extension wd,
  N_(wd)=N_w+b P_w with 0<=b<2^(d+1). An infinite word is realized
  by one such ordinary source if and only if its prefix values N_w
  remain bounded, equivalently are eventually constant. On even two-adic
  exponents H(N)=7(3^N-1)/22 is a bijection onto 4 Z_2 with
  v_2(H(N)-H(M))=v_2(N-M)+1 for N!=M. The inverse branches conjugate to
  2^d(2z-1)/3^d are Phi_2(N)=log_3((56*3^N-81)/63) and
  Phi_3(N)=log_3((112*3^N-99)/189), where log_3 denotes the unique
  even exponent on 1+8 Z_2. They satisfy v_2(Phi_d(N))=d-1 and
  v_2(Phi_d(N)-Phi_d(M))=d+1+v_2(N-M).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T22:00:00Z
updated: 2026-10-27T22:06:33Z
---

# Exact exponent cylinders and inverse coding

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4773_power_exponent_cylinders/_proof|_proof]]: Parity cylinders, the exact order of three, CRT nesting and affine inverse conjugacy give the transfer without a separation estimate.

***

**Standing.** Elementary author proof, tier 0. This is an exact transfer,
not an exclusion of an infinite positive history. The [proof](_proof.md)
distinguishes departure-valid words from accepted words with a final anchor
in Dset={z>=4:v_2(z) in {2,3}}. The positive original exponent is fixed
throughout an actual-source certificate.

## Roadmap and verification

The stated transfer and conjugacy are proved. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/exponent_cylinders/zero_lifts|remaining global zero-lift problem]] asks whether an
infinite path can have eventually constant N_w. No lower bound uniform in
word length is asserted. A bound for this family would not establish
[[theory/g2_divergence/L4764_relaxed_envelope_bound/_index|general HG]]
or unrestricted H2 coverage.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/exponent_cylinders/periodic_transfer|fixed-period extension]] displays losses from
v_2(C), v_2(o) and terminal guards. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/exponent_cylinders/evidence/_index|exact finite checks]] test both initial depths,
both original power fixtures, native map controls and the distinct
nonpower fixtures, without treating them as infinite ordinary realizers.
