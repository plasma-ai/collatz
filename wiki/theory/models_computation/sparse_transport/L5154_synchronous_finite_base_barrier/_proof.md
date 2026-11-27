---
name: theory/models_computation/sparse_transport/L5154_synchronous_finite_base_barrier/_proof
title: "Proof of the synchronous finite-base barrier"
desc: "A preserved first hitting time and the universal one-half step bound force a finite source range."
tags: []
sources: []
created: 2026-10-26T12:31:46Z
updated: 2026-10-26T12:31:46Z
---

# Proof of the synchronous finite-base barrier

***

This is an author-recorded proof of
[[theory/models_computation/sparse_transport/L5154_synchronous_finite_base_barrier/_index|L5154]].
If n and m meet at the same time t before either has visited 1, then
both first hitting times equal t plus the hitting time of the common
endpoint. Thus they agree, including the possibility of infinity.
Along a finite chain to a terminating base b, tau(n)=tau(b).

Let K be the maximum of the finitely many base hitting times. Since
T(z)>=z/2 for every positive integer z, termination implies
1=T^tau(n)(n)>=n/2^tau(n). Therefore every integer connected to a
base satisfies n<=2^K. The empty base set gives the empty covered set.
The family (3^r-1)/2 is unbounded, proving the final assertion.

For the exact scope of the killing condition, f(3)=13 and f(5)=121
have first hitting times 7 and 61. If the orbit is continued after 1,
both equal 1 at time 61. That later meeting is excluded by the
statement and cannot be used to assert equal first hitting times.
