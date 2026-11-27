---
name: theory/spine_potential/paid_excursion/L11405_sparse_rational_power_isolation/_proof
title: "L11405: Proof"
desc: "A nonzero integer polynomial value at a positive rational greater than one has a degree-independent lower bound in its coefficient mass."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L11405: Proof

***

Fix rho=p/q>1 in lowest terms. Choose an integer A>=2 with rho^A>=p.
For each integer L>=1 choose B_L with rho^B_L>=2L, and put

    G_L=B_L (A^(L-1)-1)/(A-1).

For every integer polynomial P with ||P||_1<=L, if P(rho)!=0 then

    |P(rho)| >= (1/2) p^(-G_L).                          (I1)

Proof: order the nonzero monomials by decreasing exponent. Start a
cluster at leading exponent n and divide that cluster by rho^n. If
its current span is D, a nonzero partial sum has denominator dividing
p^D, so its absolute value is at least p^-D. If the next term lies
at gap g>=A D+B_L from n, the entire remaining tail is at most
L rho^-g <= (1/2)p^-D. The whole value is then at least
(1/2)p^-D, since rho^n>=1. Otherwise adjoin the term and the
new span is at most A D+B_L. If a cluster sums exactly to zero,
discard it and restart with the remaining terms. There are at most L
terms, hence at most L-1 extensions of a surviving cluster; starting
from D0=0 gives D<=G_L. If the final cluster is nonzero its value
has the stronger lower bound p^-D. If all clusters disappear then
P(rho)=0, which was excluded. This proves (I1), independently of degree.
