---
name: theory/g0_cycles/L8570_normalized_primitive_gluing/_proof
desc: "Actual normalized cancellation with at most three active labels gives an original strict member."
tags: []
sources: []
created: "2026-10-28T02:15:00Z"
updated: 2026-10-28T02:20:58Z
---

# theory/g0_cycles/L8570_normalized_primitive_gluing/_proof

***

The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/conventions|source law, original members and recipe conventions]] apply throughout. Evidence filenames below are relative to [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/_index|the shared evidence owner]]. All arithmetic and probability arguments have author standing only.

**Proved, author, exact.** Let T_1,T_2 be original canonical forms on the same
literal rational source, with distinct norms at distance less than two. Put
s_i=v2(DT_i), t_i=v3(DT_i), and

    u_i=sign(T_i)2^(-s_i)3^(-t_i),
    Z=u_1 T_1-u_2 T_2=sum_j w_j x_j.

If the nonzero combined vector w has two active labels, or has three active
labels whose heights are not all equal, an original canonical form or
original ordinary pair is strict.

Proof. The positive integers m_i=strip23(DT_i) are odd and prime to three.
Thus Z=(m_1-m_2)/D is nonzero, |Z|<2 and v2(Z)>=1, v3(Z)>=0. Hence N(Z)<1.
The coefficients w_j lie in R_0=Z[1/6]. Both original vectors annihilate
(1,...,1) and the common annular weights l_j=2^(H-h_j), so w does too.

Write w=lambda gamma, with gamma a primitive nonzero integer vector. Bezout
on the entries of gamma shows lambda is in R_0: if sum a_j gamma_j=1, then
lambda=sum a_j w_j. Hence N(lambda)>=1. If there are two active labels,
annular cancellation forces their heights equal and gamma is the ordinary
pair vector up to sign. If there are three active labels and the weights
are not constant, the matrix with rows 1 and l has rank two. Its primitive
kernel vector is the original canonical vector up to sign. In fact, two
but not three equal weights would force an inactive coefficient, so the
three-active case has three distinct heights. In either case

    N(sum gamma_j x_j)=N(Z)/N(lambda)<1.

This includes unequal actual normalizers; equality of branches is unnecessary.
It does not claim that an arbitrary three-label vector at a single common
height is the canonical fallback. That separate case is excluded by the
hypothesis. For two genuine three-height triangles sharing two labels,
cancellation of one common coefficient leaves this lemma applicable; if a
second cancels, the result is a pair.

The positive close witness is UOD seed 2472, K=15601,E=24727,
T_1=can(12113,12082,110), T_2=can(12113,12082,124). Their branches are both
(11,9), their norm gap is about 1.52331745836, and the primitive remainder is
the strict pair on 110,124. The exact test is evidence/util/gluing.py. An
unequal-unit example is retained in the fresh repunit replay output: seed 2472,
can(733,711,706) and can(733,706,705), with branches (1,4),(2,4). Their
normalized top coefficients cancel and the three-label remainder is canonical;
their gap is not close. No finite observation is used in the proof of G.
