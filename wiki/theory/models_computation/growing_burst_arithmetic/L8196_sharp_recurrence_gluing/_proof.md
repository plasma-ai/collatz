---
name: theory/models_computation/growing_burst_arithmetic/L8196_sharp_recurrence_gluing/_proof
title: "Proof of L8196"
desc: "Sharp gluing of local recurrences at its stated scope."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: "2026-10-28T00:00:00Z"
---

# Proof of L8196

***

A polynomial with nonzero constant and leading coefficient determines
a bi-infinite sequence from any d consecutive entries. The stated
local recurrence therefore extends uniquely from I_t. Degree zero
means the zero sequence.

Consider consecutive intervals with parameters (N,L,d,s) and
(N',L',d',s'). If s<=s', their overlap length is at least the minimum
of

    s+N+d-s' >= N-L'+d+d',       N'+d'.

Under N>=L' and N'>=L, each expression is at least d+d'. The case
s'<s with the roles reversed is identical. Endpoints are inclusive;
the displayed expressions already count that extra endpoint.

The difference of the two extended sequences is annihilated by the
product of their recurrence polynomials. This product has degree
d+d' and nonzero end coefficients. A block of d+d' consecutive zeros
forces the difference to vanish everywhere, by both forward and
backward recurrence. When both degrees are zero both extensions are
already zero. Thus all extensions are one fixed sequence.

Their intervals overlap (except that two zero sequences need no
overlap), and their right endpoints tend to infinity since N_t does.
Even if a zero-order interval occurs, its extension is that same zero
sequence and the adjacent nonzero-order overlap argument applies.
The union contains a tail in the nonzero-order case; in the all-zero
case s_t<=L_t+1 and the overlap inequalities similarly prevent a gap
between successive zero intervals. Hence v agrees with the fixed
extension on a tail.

If v has finite range, the eventual d-entry state takes finitely many
values and determines its successor. Repetition makes its tail
periodic. This last step alone uses the finite-range hypothesis.

For the stated dense-scale condition, N_(t+1)>=N_t>=L_t and
L_(t+1)<=theta(1+delta)N_t<N_t. This proves both overlap conditions.
The strict range theta<1 is material. At L=N, an N by (L+1) matrix
of local recurrence equations has a nonzero kernel for every
sequence, including an aperiodic binary sequence. Rank deficiency
alone at that aspect cannot imply eventual recurrence.
