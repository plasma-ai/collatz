---
name: theory/spine_potential/L8968_transported_image_resolution/_proof
desc: "High-resolution transported birth laws concentrate near zero while exact residue transfer consumes its input resolution. Complete argument and scope."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/L8968_transported_image_resolution/_proof

***

Use positive shortcut T, lambda_t(m)=3^o_t(m)/2^t, s=1/4,
alpha=5/4, a(m)=2^v_3(m+1), v(m)=a(m)/(m+1)^alpha,
h(m)=floor(log_2 m), and B_K=[2^K,2^(K+1)) intersect positive integers.
Write phi_p=(2^(-p)+(3/2)^p)/2 and A=(3/2)^s. All extended identities
are nonnegative sums. The source-transfer notation is defined below.

Let nu_K be the normalized measure of the actual endpoints T^K(m),
m in B_K, with weights v(m)lambda_K(m)^s. The product and endpoint
bounds used below are supplied by
[[theory/spine_potential/L8963_transported_seed_moment/_index|L8963]].

Normalize the transported band
measure proportional to v(m)lambda_K(m)^s. For sufficiently small
eta>0, apply (CRT) with exponent s+eta and use (Z) to obtain

    E[(z/2^(cK))^eta]
      <= 2^(alpha+eta) C_(s+eta)
          [2^((1-c)eta) phi_(s+eta)/phi_s]^K.            (RES)

Here N=2^K. The lower denominator bound is
sum_B v lambda_K^s >= 2^(-alpha)N^(-s)phi_s^K.
The derivative at eta=0 shows that the bracket in (RES) is below one
whenever c exceeds

    c_* = log_2(3) * 3^s/(1+3^s)
          approximately 0.9006309587.

For any such c, the actual transported endpoints divided by
2^floor(cK) tend to zero in probability. Their first binary Fourier
character tends to 1, and their total variation distance from the uniform
law modulo 2^floor(cK) tends to 1. This assertion concerns the transported
weight, including its coefficient.
For a non-optimized concrete choice eta=1/4, the threshold supplied by
(RES) is c>1+4 log_2(phi_(1/2)/phi_(1/4)).

This refutes a TOTAL-VARIATION or all-character Haar approximation at those
resolutions. It does not refute a bound tested only against lambda_j^s.
A Fourier obstruction alone does not refute a full-resolution single-moment
law. A single moment can agree with
Haar even when a Fourier character does not. Low-resolution c<c_* and
single-test estimates have no refutation here.

For the asserted total-variation limit, choose epsilon>0. The probability
of 0<=z<epsilon*2^floor(cK) tends to one by (RES). The corresponding
initial residue arc has uniform mass at most epsilon+2^(-floor(cK)).
Thus the liminf of total variation is at least 1-epsilon; let epsilon
decrease to zero. Bounded convergence in probability proves the first
character limit. No assumption that every residue occurs is needed.

## The exact resolution-consuming rule

If a measure is uniform modulo
2^(J+k), then its weighted k-step image is uniform modulo 2^J with total
mass multiplied by phi_s^k. Conditional on a first-k word, the remaining
J input digits are sent by an odd affine bijection to the J output digits.
For the unnormalized residue vectors, write U_j for the uniform probability
vector on residues modulo 2^j, M0 for the mass of mu, and P_(J,k) for the
exact weighted k-step kernel from residues modulo 2^(J+k) to those modulo
2^J. Then

    ||P_(J,k)mu - M0 phi_s^k U_J||_1
       <= A^k ||mu-M0 U_(J+k)||_1.

The inequality follows by pushing the signed discrepancy through the
nonnegative finite residue kernel. Centering instead at the actual output
mass times U_J costs at most another factor two. It provides no free restoration of the
lost k digits. Establishing new higher-resolution information from actual
linked integer endpoints is the missing input, not a consequence of the
currently known marginal.
