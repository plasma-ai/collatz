---
name: theory/g0_cycles/L11655_corank_one_admission_image/_proof
desc: "Exact argument and scope of L11655."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11655_corank_one_admission_image/_proof

***

The [[theory/g0_cycles/L11650_carry_lap_image_criterion/_index|whole-lap carry construction]]
uses the prefix matrix and the following reindexing identity. Modulo p^s,
2^A=3^K and p^s|C(w). Shifting column indices through one lap gives
vM=0. For its target labels b_j=3^c_j 2^H_(j-c_j), where j-c_j runs
through all target phases modulo K, the same reindexing gives vb=C(f).

The rational entries of M have only powers of two as denominators, so M
is a matrix over the p-adic integers. Rank K-1 modulo p yields K-1 unit
Smith factors. Its last factor has valuation at least s: after invertible
row and column operations, the unit row v annihilating M modulo p^s has
its first K-1 coordinates zero and last coordinate a unit. Thus the image
modulo p^s has p^(s(K-1)) elements. The kernel of v has the same size,
since v has a unit entry. Containment proves equality and the target claim.

For p not dividing K one can diagonalize the twisted circulant: with
Q(x)=sum_j 2^S_j x^j its eigenvalues are Q(zeta/3), zeta^K=1. This
description is used only in the separable case. The displayed image proof
needs no diagonalization and applies also when p divides K.

For finite rank calculations in either case, let J be the shift with
J^K=2^(-A)I. The prefix matrix is Q(J), equivalently multiplication by Q
on F_p[x]/(x^K-2^(-A)). If g is the polynomial gcd of Q and
F=x^K-2^(-A), then F divides Qh exactly when F/g divides h. The kernel
therefore has dimension deg(g), even when F has repeated roots. This
justifies using polynomial gcd degree for the finite corank census without
counting distinct roots in the inseparable case.

L11650's separate rational nonsingularity hypothesis is still needed when
constructing inverse coefficients and whole laps. An image certificate at
corank one is equivalent to target admission; this does not rule out a
constructive way to select a new target in that image. At higher corank,
the admission hyperplane can strictly contain the image.

The [[theory/g0_cycles/L11661_twisted_roots_do_not_force_fold/_index|explicit twisted-root counterexample]]
separates extra source characters from positive shorter-word membership.
