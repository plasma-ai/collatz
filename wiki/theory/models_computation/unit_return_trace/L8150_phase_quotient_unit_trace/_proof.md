---
name: theory/models_computation/unit_return_trace/L8150_phase_quotient_unit_trace/_proof
title: "A moving unit phase restores quotient commutation — proof"
desc: "Exact argument, hypotheses, and limitations."
created: "2026-10-28T02:56:41Z"
updated: 2026-10-28T02:56:41Z
---

# A moving unit phase restores quotient commutation — proof

***

Both compositions F_a U and U F_a send (p,g) to
(a^(-1)p,a^(-1)(g+p)). Thus U commutes with the two differentials
of the Koszul complex, acting diagonally in every degree.

For each p use the Fourier basis of G. Translation by p has eigenvalues
exp(2*pi*i*t*p/D). Summing these characters gives D at p=0 and zero
otherwise. The orbit O contains zero exactly when u=0, in which case
O={0}. This derives the degree-zero trace from character orthogonality,
before comparison with fixed basis vectors. The degrees have copies
V, V direct-sum V, V, so their alternating trace is Tr(U)-2Tr(U)+Tr(U)=0.
Replacing it by the degree-zero trace would be false even for D=1.

For a cyclic outgoing matrix (Ly)_i=q_i*y_(i+1)-m*y_i, weights
w_0=1, w_(i+1)=q_i*m^(-1)w_i modulo |product(q_i)-m^r|
annihilate the columns of L. The original input c has class u=c*sum w_i.
The exact fixture table is:

| q | m | c | absolute determinant | degree-zero trace |
| --- | ---: | ---: | ---: | ---: |
| (4) | 3 | 1 | 1 | 1 |
| (2,2,8) | 3 | 1 | 5 | 0 |
| (2,8) | 3 | 1 | 7 | 0 |
| (2,2,32) | 5 | 1 | 3 | 3 |
| (2,8,8) | 5 | 1 | 3 | 3 |
| (2) | 3 | -1 | 1 | 1 |
| (2,4) | 3 | -1 | 1 | 1 |
| (2,2,2,4,2,2,16) | 3 | -1 | 139 | 139 |
| (2,2,2,2,4,4,2,4,10) | 3 | 1 | 797 | 797 |

The first two nonintegral fixtures have original unit orders five and
seven. Their traces do not change by replacing the original unit with
a multiple. The threshold-ten edge is retained literally. The quotient
has no ordinary-height coordinate; neither the formula nor this table
supplies the missing relative-height boundary or a general separator.
