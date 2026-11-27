---
name: theory/g0_cycles/L1097_noncoprime_grouped_coordinate_loss/_proof
title: "Noncoprime grouped coordinates lose integrality: proof"
desc: "Proof of the stated claim, with its exact scope and inputs."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# Noncoprime grouped coordinates lose integrality: proof

***

The word numerator is 3^6-2^6=665, giving n=665/295=133/59.
For successive odd entries, `3y_i+1=2^(q_(i+1)-q_i)y_(i+1)` with
cyclic indices. Multiplication by alpha^e_i and summation proves
`xi=(alpha^10-3)eta`. Reducing each alpha^e_i by alpha^6=2 and using
the actual odd entries gives the six displayed coordinates. These
exact equalities and the whole rational itinerary are recomputed by
the checker.

Because gcd(10,6)=2, several e_i have the same residue modulo six.
Their coordinates are sums of different odd orbit entries multiplied
by powers of two. Integrality of those sums does not recover the
integrality of the summands. Also Delta is already in the ideal
(beta), since

    Delta=(alpha^A-3) sum_(j=0)^(K-1) 3^(K-1-j)alpha^(Aj).

Thus replacing (beta) by (beta,Delta) does not repair the lost data.
