---
name: theory/models_computation/unit_return_trace/L8154_character_triangle_barrier/_proof
title: "The character triangle bound cannot certify an empty zero fiber — proof"
desc: "Exact argument, hypotheses, and limitations."
created: "2026-10-28T02:56:41Z"
updated: 2026-10-28T02:56:41Z
---

# The character triangle bound cannot certify an empty zero fiber — proof

***

Character orthogonality gives D*N=M+sum_(t!=0)S(t), where N is
the zero multiplicity. Parseval gives sum_t|S(t)|^2>=D*M, because
the squared multiplicities sum to at least M. Since |S(t)|<=M,
for M<=D we obtain

    M*sum_(t!=0)|S(t)| >= D*M-M^2,
    sum_(t!=0)|S(t)| >= D-M.

Thus the triangle bound is at least one. If M>D its zero-frequency
term M/D already exceeds one. D=1 is immediate as well.

For the two stated five-point sets, summing a geometric progression
gives S(t)=0 for t=1,2,3,4 and their negatives. Both have S(0)=5.
Only the first set contains zero. Consequently any degree-four
trigonometric majorant of the indicator of zero, required to dominate
that indicator on the entire residue group, has the same sum over
both sets. That sum is at least one on the first set and cannot certify
zero mass on the second. The nonnegative polynomial

    F_5(t)=|sum_(j=0)^4 exp(2*pi*i*j*t)|^2/25

attains sum one on both. Exact reduction modulo the cyclotomic
polynomial Phi_125 reproduces the moments. These are abstract measures;
no assertion identifies them with the exponent-word numerators at
(r,A)=(1,7). Growing frequencies and additional word arithmetic are
outside the obstruction's scope.
