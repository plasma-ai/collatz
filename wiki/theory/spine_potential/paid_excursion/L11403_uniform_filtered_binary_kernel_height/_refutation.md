---
name: theory/spine_potential/paid_excursion/L11403_uniform_filtered_binary_kernel_height/_refutation
title: "L11403: Refutation"
desc: "For each fixed native cutoff, absence of small coefficient-sign relations does not give any uniform exponential spanning bound."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L11403: Refutation

***

Fix any one of Q=8,128,2048. Apply L11402 with that cutoff.
If delta(c)<Q, both coefficient-sign sums are integers at most Q-1,
so ||c||_1<=2Q-2, excluded by its construction. Thus every word in
that sequence satisfies the entire hypothesis of this claim.

For any proposed constants C_Q>0 and finite a_Q,
log(h_k)/M_k tends to infinity, whereas
log(C_Q exp(a_Q M_k))/M_k tends to a_Q. The required bound
therefore fails for all sufficiently large k. The argument applies
separately at each listed Q. Its lower bound concerns every integer
rational-spanning set, not just a selected reduced lattice basis.

The normal-index and fixed relation-cutoff conditions imply, in
particular, that all columns are distinct. Thus dropping the cutoff or
keeping only distinct columns does not repair a uniform exponential
supplier. The retained antiperiodic comparison in L11402 gives a smaller
explicit family for the latter assertion as well.

The counterexamples are finite words. Their positive native realizers
have growing originals with the full source price shown in L11402;
they are not one infinite positive native source.
