---
name: theory/models_computation/annular_gluing/L9314_finite_binary_source_height/_proof
title: "Exact finite source minimization"
desc: "Reduction of all native phase-labelled prefixes to a complete cyclic half-sum search, with independent cylinder cross-checks."
tags: []
sources: []
created: 2026-10-28T15:00:00Z
updated: 2026-10-28T15:00:00Z
---

# Exact finite source minimization

***

Put P=243,Q=128,R=115 and y_i=Qk_i-delta_i. The signed recurrence is
equivalent to Qy_(i+1)=Py_i+R delta_i. The endpoint y_t already has a
legal residue 0 or-1 modulo Q, so t signed steps determine N=t+1 legal
y steps; the final y step needs no further signed endpoint.

Conversely a word delta_0,...,delta_(N-1) determines the integral path
precisely when

\[
 y_0\equiv-R\sum_{i<N}\delta_i Q^iP^{-i-1}\pmod{Q^N}.
\]

This congruence implies each lower-order one, hence successive division
by Q gives integral y states. Reducing the step equation modulo Q forces
y_i=0 or-1 modulo Q with the indicated delta. Positivity is preserved
by the step, as is the coset 106 modulo R. Thus no extra branch of the
stated finite domain is omitted.

Every positive member of that coset is y_0=106+Rz with z>=0. Writing
M=Q^N, the congruence becomes

\[
 z\equiv c+\sum_{i<N}\delta_i b_i\pmod M,\qquad
 c=-106R^{-1},\quad b_i=-Q^iP^{-i-1}.
\]

All inverses exist because P and R are odd. For a fixed word, the least
nonnegative residue z gives its least positive y. The corresponding
k=(y+delta_0)/Q is nondecreasing with y on the legal source residues,
so a least y also gives a least k over the two phases.

Split the b_i into halves of sizes floor(N/2) and ceil(N/2). Enumerate
every subset sum in each half, modulo M. For a first-half sum a, let
q=(-c-a) modM. Among second-half residues b, the least (c+a+b) modM
is attained at the least b>=q, or at the smallest b if none is>=q.
Sorting the second half and taking this cyclic successor is therefore an
exact minimum query. Enumerating every first-half word gives the global
minimum, with the associated complete binary word as witness.

The retained program recomputes this minimum for every 1<=N<=42 and
checks k>=64^(N-1). Required witnesses are in the shared evidence assets;
the computation does not infer minimality from their stored values.
All 42 comparisons pass. At the largest length the two tables have at
most 2^21 entries each; all arithmetic is integral.

A second algorithm checks every phase cylinder through t=16. If a
current cylinder has k_0=r+Q^t a and k_t=u+P^t a, choosing the next phase
sets d=delta_(t+1)-delta_t and uniquely determines

\[
 a\equiv-(Pu+d)P^{-t-1}\pmod Q.
\]

The source residue becomes r+Q^t a modulo Q^(t+1). ModuloR, choose the
least positive lift satisfying Qk_0-delta_0=106. Starting with the two
phases gives exactly 2^(t+1) labelled cylinders. Their computed minima
agree with the half-sum method at every tested depth. Direct source scans
also check the first two minima. These cross-checks do not enlarge the
theorem's finite range.

## Limits and integrality

Each witness is one ordinary positive integer for its entire prefix.
Different words may require different integers; they cannot be spliced
into an infinite source. Neither the finite computation nor the counting
argument proves a uniform lower bound. Native controls are outside the
stated affine recurrence; their cycles are not excluded by this theorem.
