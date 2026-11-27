---
name: theory/g2_divergence/L4363_aligned_residue_correction/_proof
title: "Proof: Complete residue correction between aligned forms"
desc: "Raw and adaptively aligned forms differ by an explicit residue constant; matching levels preserves the full pair, while shallow pd cuts need not cancel the correction."
tags: []
sources: []
created: 2026-10-26T19:00:00Z
updated: 2026-10-26T19:00:00Z
---

# Proof: Complete residue correction between aligned forms

***

Substitute the affine identity `u_t=(z_t-r_t)/3^a_t` in the
normalized sum. Its coefficient on z_(t_i+s) is

```text
c_i 3^(a_(t_i)+Omega'_s-C'_i(s)-a_(t_i+s))
  =c_i 3^(Omega'_s-C_i(s)).
```

Factoring `3^(Omega'_s-Omega_s)` leaves the original aligned form;
the remaining constant is exactly K_s. This substitution is an
identity of affine polynomials in the original seed variable, so it
proves equality of both coefficients, not only actual evaluations.
Their integrality follows from the canonical full prefix division.
If their source coefficients are nonzero, proportionality fixes the
factor uniquely, leaving K_s=0 necessary and sufficient.

At each new time, using gamma_i(s)=c_i 3^a_(t_i+s) and
mu(s)=sum_i c_i r_(t_i+s) gives the unaligned raw sum exactly.
The same statement holds on changing to an adjacent available level.
This rematching changes no primitive image or content.

For a concrete failure of automatic correction cancellation, use the
ordinary Collatz seed x_0=27, hence z_0=28, cuts (37,43,46), and
c=(-257,689,-432). The cuts are globally pd with depths (2,2,0):
the literal finite orbit reaches the terminal z-cycle (2,3), whose
future depth scores decrease. Initial levels are (4,4,4), residues
(0,27,41), and mu=891. At shift one the comparison factor is one
and K_1=28107. The original aligned value is -648 and full content
648, with precision 47; the adaptive aligned value is 27459 and
full content 1944, with precision 44. The evidence reconstructs the
entire orbit and all pairs. Thus pd membership alone does not identify
the primitive images. This convergent example makes no assertion
against a divergence-conditioned height estimate.

The additional exact fixture x_0=77671, cuts (3,4,20),
c=(-85962370,85831299,131071) has K_1=0 but K_2=-47840915.
At shift one its raw primitive pair is (27,8), while both aligned
pairs are (-27,-8), all with precision 21. Indeed
`8z_3=27z_0` and `z_3+1=2^18`, so `27z_0+8=2^21`.
This is ordinary prefix reconstruction on that seed, not a supplier
at increasing precision on a fixed divergent orbit.
