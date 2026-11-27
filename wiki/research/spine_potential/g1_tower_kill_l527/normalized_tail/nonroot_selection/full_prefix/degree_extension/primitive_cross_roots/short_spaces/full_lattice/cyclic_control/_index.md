---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/full_lattice/cyclic_control
desc: "Cyclic autocorrelation and norm identities for the trace partner first test, distinct from full truncated contact."
tags: []
sources: []
created: 2026-10-29T05:00:00Z
updated: 2026-10-29T05:11:45Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/full_lattice/cyclic_control

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/full_lattice/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/full_lattice/cyclic_control/evidence/_index|evidence/]]: Exact finite cyclic trace autocorrelation, one-flip and zero-sum norm checks.

***

The target is a paid independent partner in the full integer contact
lattice, as defined by [[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/full_lattice/_index|the full-lattice interface]]. This note retains
only its elementary cyclic starting identities. It does not construct
that partner or bound the full contact lattice's successive minima.

For a sign sequence s of odd period T, write
r_s(a)=sum_i s_i s_(i+a), with indices taken modulo T. Suppose
r_s(0)=T and r_s(a)=-1 for nonzero a. Then its circulant convolution
operator S satisfies

    ||S q||_2^2=(T+1)||q||_2^2-(sum_i q_i)^2.

In particular, zero-sum q has exact squared norm multiplier T+1. The
identity follows by expanding the square and using every cyclic
correlation. It includes wrap terms; discarding them changes the operator.

If epsilon differs from s at the single position c, direct expansion gives

    r_epsilon(a)=r_s(a)-2s_c(s_(c-a)+s_(c+a))+4*1_(a=0).

The finite evidence uses the prescribed trace sequence over fields of
sizes 2^6 and 2^8, hence T=63,255, with c=(T-1)/2. It regenerates the
source using the adjacent short-space source constructor, verifies every
cyclic correlation before and after the flip, and checks the norm identity
on q=(1,-1,0,...) and q=(1,0,-3,0,2,0,...). This is the complete stated
finite domain; no stored success output is an input.

**Current verification record.** Author-recorded identities and finite
checks only. The next required calculation must include the one-flip
correction and every boundary/wrap term, produce integral Q,R in the
original truncated contact space, and pay their full Euclidean norm.
A well-conditioned cyclic convolution alone does not supply these facts.
The fixed-source-to-arbitrary-H1 acquisition gap also remains separate.
