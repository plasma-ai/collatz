---
name: theory/models_computation/ordered_phase_cover/L11008_linear_norm_filter_consumer/_proof
desc: "Proof with full original conductor, exact hypotheses and control scope."
tags: []
sources: []
created: 2026-10-29T01:37:55Z
updated: 2026-10-29T01:37:55Z
---

# theory/models_computation/ordered_phase_cover/L11008_linear_norm_filter_consumer/_proof

***

## Fixed input and integer compression

By [[theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets/_index|L10996]], the source has gcd(r,A)=1 and one polynomial
P_q=1-1_J(q)/2, retaining all original C_i and D. Let n=floor(log_2 r)
and L=10(n+1). For r>=2^25, L<r. Put H=4PQ, which has integer
coefficients because the only coefficient factors in twisted
multiplication are 1, 1/2 and 1/4. Write B=l1(Q). Then
|H_q|<=4B at every coordinate, so l1(H)<=4rB.

The first L temporal coordinates vanish. Use the containing arc starting
at L with padded span ell=r-L; the padded endpoint is another zero.
The Green identity [[theory/models_computation/ordered_phase_cover/L11007_green_numerator_nonvanishing/_index|L11007]] gives N>0. The original ordinary unit
condition is D|C_0, and it gives D|N. This is the sole integrality
consumer; no new filtered vector is claimed to be an ordinary cycle.

## Exact sufficient norm bound

The floor estimate and qualified [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] lower bound give

\[
\frac ND<\frac{4184 B r^{143/10}}{3^L}
 \le\frac{4184 r^{153/10}}{3^L}.
\]

The source input is Rhin (1987), unnumbered Proposition, display (7),
p. 160, [DOI](https://doi.org/10.1007/978-1-4757-4267-1_11), as
normalized in L328. Its source statement is claims checked, proof not
verified. The analytic proof is not reconstructed and that qualification
is retained. The elementary normalization is given in
[[theory/models_computation/ordered_phase_cover/L11003_sparse_endpoint_exclusion/_index|the sparse endpoint argument]].

The exact inequality 3^50>2^79 implies
3^L>2^((79/5)(n+1))>r^(79/5), since r<2^(n+1). Therefore

\[
0<\frac ND<\frac{4184}{\sqrt r}<1,
\qquad 4184^2<2^{25}\le r.
\]

This contradicts D|N and proves the conditional consumer.

## What is still missing

A sign-compatible linear-norm vector is always available separately:
F_J=2(1-Y)P has l1 norm 2m+1<=r, where m is the number of lift
runs, and the complete identity TP=DU gives

\[
TF_J=2D(1-Y)U>0.
\]

It need not cancel the desired window. Conversely, a short vector from
a cancellation kernel need not satisfy the Green sign condition. A
proof must construct one integer Q satisfying both requirements; choosing
one vector for each separately is insufficient. Generic counting, real
positive feasibility and a selected lattice-reduction row do not prove
the necessary intersection with the linear norm ball.

The retained dense (r,A)=(306,485) profile has an exact 90-time filter
with l1 norm 255<=306 and TQ>0. Thus it tests the full norm/window
specification L=10*(floor(log_2 r)+1). Its strict certificate is checked
directly, without applying this theorem below r=2^25. The filter has
sum one and coefficients from -7 to 6, so it does not settle the
restricted equal-size signed-subset question.

Even uniform existence in this large-period band would leave smaller
periods and the all-height, noncoprime and ordinary-unit descent
obligations of the complete cycle-exclusion sketch. No weaker keystone
standing or full cycle theorem is claimed.
