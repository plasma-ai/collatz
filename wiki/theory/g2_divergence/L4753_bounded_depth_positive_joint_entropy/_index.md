---
name: theory/g2_divergence/L4753_bounded_depth_positive_joint_entropy
title: A bounded-depth H2 alphabet with positive joint entropy
desc: An explicit expanding depth-three return alphabet requires more than polynomial distortion relative to its past-word and Haar marginals.
tags: []
sources: []
id: L4753
statement: |
  Let A consist of all parity words O^d_1 E ... O^d_25 E with
  d_i in {1,2,3} and sum d_i=43, for the shortcut map in z=x+1.
  Every codeword has length 68 and multiplier alpha=3^43/2^68 in
  (1,2). Its cardinality is m=19331110150. Any ordinary positive
  infinite concatenation of these codewords would diverge and satisfy
  H2 with bound V=3: cofinally many times t have depth v_2(z_t)<=3
  and 3*v_2(z_(t+s))-2*s<=3*v_2(z_t) for every s>=0.
  No such infinite ordinary concatenation is asserted to exist.
  There are m^n formal n-codeword pasts and exact Haar future mass
  (m/2^68)^n. Their joint height exponent
  delta=log(m)/(43*log(3))+log_2(m)/68-1 is greater than
  937/289850>0. Consequently a bound by these marginal factors times
  a fixed polynomial in dyadic height does not tend to zero and
  cannot by itself force cofinal empty full-joint bands.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:01:43Z
updated: 2026-10-27T09:11:49Z
---

# A bounded-depth H2 alphabet with positive joint entropy

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4753_bounded_depth_positive_joint_entropy/_proof|_proof]]: The exact alphabet count, ordinary-orbit conditional coverage and a rational positive exponent certificate.

***

**Standing.** Author-recorded proof and exact finite calculations, tier 0.
No infinite ordinary realizer of this alphabet is claimed. The obstruction
is to an automatic entropy extension of a particular counting argument,
not to Collatz, L528, or all stronger joint estimates.

The [proof](_proof.md) charges the complete fixed alphabet and shows why
polynomial distortion relative to these marginals cannot force cofinal
empty bands. Already depths one through three suffice: an unbounded-depth
assumption is not needed for this obstruction.

## Roadmap

The stated obstruction is complete at author standing. A useful joint
estimate for this alphabet must supply an additional exponential saving
beyond delta, or use another consumer. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/h2_coverage|two-codeword finite instance]]
provides an exact first arithmetic test. Its 68/43 interior remains open.
The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/evidence/_index|evidence]]
recomputes the cardinality, rational exponent certificate and a literal
four-codeword realization at one positive root.
