---
name: theory/spine_potential/paid_excursion/L12958_critical_energy_divergence/_proof
title: "L12958: Nonrational carries force critical energy divergence"
desc: "Nonrational carries force critical energy divergence."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# L12958: Nonrational carries force critical energy divergence

***

## Data and source retention

Write t_n=sum_(k>=n) h_k, so Gamma_j=Gamma-t_j. Finite energy means
sum_j (j+1)^2 beta_j^2<infinity. Cauchy--Schwarz gives

    sum_(j>=J)|beta_j|
      <=sqrt(E) (sum_(j>=J)(j+1)^(-2))^(1/2).             (1)

Suppose minima at row heights tending to infinity have a bounded
subsequence. Extend every finite vector by zero. Coordinatewise
compactness and (1) give a subsequence converging strongly in l1.
The bounded source sequence and each fixed bounded carry row therefore
pass to the limit. The resulting beta has source one and kills all
forward rows. Telescoping finitely many rows gives

    sum_j beta_j Gamma_(n+j)=1 for every n>=0.

Taking n to infinity yields sum beta_j=1/Gamma>0. No source is replaced
by an unnormalized or projected source during this passage.

## Linear rationality without a literal alphabet

Put F(z)=sum beta_j z^j. Then F(1)=1/Gamma and F(L)t=0, where L is
the forward shift. If t eventually vanishes, h already is rational.
Otherwise t is positive and nonincreasing. Let A=F(1)>0 and
M=sum |beta_j|. Choose K with sum_(j>K)|beta_j|<A/8 and
delta=A/(8M). If t_(n+K)>=(1-delta)t_n, then

    |F(L)t_n-A t_n|
      <=(delta M+sum_(j>K)|beta_j|)t_n < A t_n/4,

contradicting F(L)t_n=0. Hence t_(n+K)<(1-delta)t_n. There is r<1
with t_n=O(r^n). Choose r<s<1 with no zero of F on |z|=s, and factor
F=P H, where P contains all its finitely many zeros inside that circle.
Both H and 1/H are analytic on a neighborhood of the closed disk.
Their Taylor series give inverse operators on the sequence space with
norm sup_n |v_n|r^(-n), where ||L||<=r. Thus P(L)t=0 and P(L)h=0.
This finite constant-coefficient recurrence makes the generating series
rational. The same argument is the linear specialization of
[[theory/spine_potential/paid_excursion/L12949_conserved_polynomial_rationality/_index|L12949's conserved-polynomial consumer]],
but here no finite local-ratio alphabet is needed.

It follows that nonrational h forbids the bounded subsequence above.
Conversely, rational summable h has a finite eventual annihilator P
with P(1)!=0: its nonremovable poles are outside the closed unit disk.
Multiplying P by a power of L absorbs the finite prefix. Then
P(L)Gamma_n is constant, and its limit is Gamma P(1). Dividing the
coefficients of P by this nonzero constant gives a finite source-one
functional killing every carry row.

## The closed span and the exact infinite energy

The partial sums of sum_(i>=0)L^i h converge in l2(w) to t: their
remaining vector has coordinates t_(N+j), with norm at most
t_N sqrt(sum w_j). Therefore t belongs to V and

    dist(Gamma_.,V)=Gamma dist(1,V).                     (2)

If d=dist(Gamma_.,V)^2>0, let q be the orthogonal residual of Gamma_.
Then beta_j=w_j q_j/d has source one, kills all rows, and has energy
1/d. Cauchy--Schwarz proves this is the minimum. It belongs to l1 by
(1), so the preceding argument forces rationality. Conversely the
finite functional for rational h separates 1 from V, since its total
mass is 1/Gamma. This proves both directions and the distance formula,
including h=0. If d=0 there is no finite-energy source-one functional.

## Consequence for the proposed native upper bound

For nondecreasing finite widths,
[[theory/spine_potential/paid_excursion/L12953_hilbert_energy_and_carry_accounting/_index|L12953 supplies the complete energy increment and summable overlap budget]].
Write P_h=(E_(h+1,K_(h+1))-E_(h,K_h))_+. Divergence of E forces
sum P_h=infinity. Since sum I_h<infinity, P_h>C I_h infinitely often
for every finite C. No monotonicity of the widths was needed for the
earlier divergence statement itself.

This excludes a general upper theorem using only summable positive
carries and a nonzero limiting source. It does not exhibit an ordinary
positive integer surviving forever. On such a hypothetical integer,
divergence is the conditional conclusion that an independently proved
native upper supplier would contradict. L12956 remains open.
Negative expanding cycles have limiting Gamma=0 and are outside these
hypotheses. Native multiplier five gains no upper supplier from this
real functional argument either.
