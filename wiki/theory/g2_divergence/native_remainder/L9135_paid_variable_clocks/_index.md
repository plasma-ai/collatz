---
name: theory/g2_divergence/native_remainder/L9135_paid_variable_clocks
title: L9135 One paid temporal remainder admits two actual variable clocks
desc: Exact coefficient and intercept transport on two legal output clocks, with a conditional growth and full-future depth cone.
tags: []
sources: []
id: L9135
statement: |
  Let one positive ordinary shifted shortcut orbit have successive native
  blocks M_0=1101110 or M_1=1110110, with block states z_i and labels s_i.
  Put R_i=2z_i-z_{i+1}, D_i=172-36(2s_i-s_{i+1}), and Z(t)=S^t(R_0),
  where S(z)=3z/2 for even z and (z+1)/2 for odd z. Then 3<=R_0<z_0,
  and 128 R_{i+1}=243 R_i+D_i. The output clocks tau_i and sigma_i
  immediately after its 5i-th one and 2i-th zero exist for every i,
  with tau_0=sigma_0=0. Writing Z(t_i)=a_i R_i+b_i with a_0=1,b_0=0,
  an actual return word of length ell_i, one count o_i and deposit E_i
  gives a_{i+1}=a_i 3^(o_i-5)2^(7-ell_i) and
  b_{i+1}=(3^o_i b_i+E_i)/2^ell_i-a_{i+1}D_i/128.
  On tau, a_i=2^(7i-tau_i); on sigma, a_i=(3/2)^(sigma_i-7i).
  If B,C>=0, 0<=beta<5log2(3)-7 and a cofinal set I satisfy
  -B<=eta_{i+k}-eta_i<=beta*k+C for every i in I,k>=0,
  where eta_i=tau_i-7i, then the literal positive orbit of R_0-1
  diverges and has cofinal bounded-depth pd times.
status: proved
tier: 0
depends_on: [L9134]
created: 2026-10-28T04:18:10Z
updated: 2026-10-28T04:18:10Z
---

# L9135 One paid temporal remainder admits two actual variable clocks

[[theory/g2_divergence/native_remainder/_index|..]]

[[theory/g2_divergence/native_remainder/L9135_paid_variable_clocks/_proof|_proof]]: Native deposits give the exact carry recurrence; positive forcing and a two-sided future delay bound give divergence and bounded discounted depth.

***

A word's deposit $E$ is defined by $S^\ell(z)=(3^o z+E)/2^\ell$
on its actual parity class. Equivalently,
$E=\sum_{j:\ e_j=0}2^j3^{\#\{h>j:e_h=1\}}$.
Letter 1 is an odd step of the original shortcut map.
The pd convention is the discounted depth of
[[theory/g2_divergence/native_remainder/L9134_zero_event_dilation/_index|L9134]].

**Standing.** Author-recorded conditional theorem, tier 0, without independent
review or formal verification. The source, clocks and affine identities
are constructed. The cone hypothesis is not supplied. A rational affine
coefficient is a description of an actual state, not a new ordinary source.

The [[theory/g2_divergence/native_remainder/L9135_paid_variable_clocks/_proof|proof]]
includes the original price and intercept bound. The
[[research/g2_native_remainder/evidence/_index|finite evidence]] checks both
switch directions and a cycle whose actual lengths are 8, 7 and 6.

## Roadmap

The stated conditional implication is proved. The
[[research/g2_native_remainder/_index|source-specific clock estimate]]
remains open. The
[[theory/g2_divergence/native_remainder/L9136_original_height_zero_budget/_index|original-height zero budget]]
is a different, first-tested supplier for the zero-event consumer.
