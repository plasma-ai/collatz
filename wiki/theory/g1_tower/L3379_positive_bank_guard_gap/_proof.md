---
name: theory/g1_tower/L3379_positive_bank_guard_gap/_proof
desc: "Gauss reduction computes the bank-specific nonroot minimum; an explicit source packet forces an exponential prime-guard penalty."
tags: []
sources: []
created: 2026-10-28T01:20:00Z
updated: 2026-10-28T01:20:00Z
---

# theory/g1_tower/L3379_positive_bank_guard_gap/_proof

***

This is the author-recorded proof of
[[theory/g1_tower/L3379_positive_bank_guard_gap/_index|L3379]].

## Exact nonroot selection

Write \(L_Y(u,v)=Yu+v\). A rank-two lattice in a positive definite
metric has a nonzero shortest vector, and its nonroot subset is
nonempty and discrete. Let \(b_1,b_2\) be a Gauss-reduced basis:

\[
 \|b_1\|\le\|b_2\|,\qquad
 |\langle b_1,b_2\rangle|\le\|b_1\|^2/2.
\]

The first vector is shortest and the second is shortest among vectors
independent of the first. One direct verification writes
\(b_2=tb_1+h\), with \(h\) perpendicular to \(b_1\),
\(|t|\le1/2\), and \(\|h\|^2\ge3\|b_1\|^2/4\).
For \(mb_1+kb_2\), \(k=\pm1\) is minimized at \(m=0\),
up to ties; \(|k|\ge2\) already has perpendicular length
larger than \(\|b_2\|\). Multiples of \(b_1\) cannot be
shorter than it.

If \(L_Y(b_1)\ne0\), it therefore achieves \(\nu(Y)\).
If \(L_Y(b_1)=0\), every nonroot is independent of \(b_1\),
and \(b_2\) is a nonroot because \(L_Y\) has a one-dimensional
kernel. Thus

\[
 \nu(Y)=
 \begin{cases}\|b_1\|,&L_Y(b_1)\ne0,\\
               \|b_2\|,&L_Y(b_1)=0.\end{cases}
\]

Every prime-guard vector is a nonroot at an integer \(Y\), since
\(L_Y(u,v)\equiv v\ne0\pmod a\); hence \(\nu(Y)\le\mu\).
If \(\Lambda\) is fully odd saturated, a minimizer has no odd
common divisor: dividing such a divisor preserves lattice membership
and the nonroot property, and reduces its norm. Even content is still
present and must be paid along with precision.

When the first vector is a root, put \(\lambda_1=\|b_1\|\)
and let \(d\) be the metric area of the unrestricted lattice.
The Gram determinant gives the useful exact identity

\[
 \nu(Y)^2=\frac{d^2+\langle b_1,b_2\rangle^2}{\lambda_1^2}.
                                                               \tag{1}
\]

The area here is not the area of the slope-divisible sublattice.

## An exponential separation on a complete source family

Use [[theory/g1_tower/L3378_prefix_contact_cancellation/_index|L3378]]
with \(a=3,\eta=1,e=2,g=1,n\ge6\). Thus
\(A=3,B=4,z=-2\), and the metric is the Euclidean coefficient
norm with weights \(2^j3^{n-j}\). Dividing its explicit lift by
three is permitted in the odd saturation and gives image
\(2^{n+2}(1,2)\). This is a nonroot for every \(Y\ge2\).
Its Euclidean norm is at most its one-norm, so

\[
 \nu_n(Y)\le\frac{51\cdot4}{3}2^n=68\,2^n.        \tag{2}
\]

For the lower bound, completeness of the kernel lets us write any
odd-saturated lift uniquely as \(P=c_0T_0+c_1T_1\), with
\(c_0,c_1\in\mathbb Z_{(2)}\). Its integer image \((u,v)\)
satisfies, by evaluation of the two geometric sums,

\[
 v-2u=2^{n+2}(c_0+2c_1).
\]

Put \(s=c_0+2c_1\). Since \(s\) has odd denominator and a
power-of-two multiple is integral, \(s\) is an integer. The guard
\(3\mid u,3\nmid v\) implies \(3\nmid s\), so \(|s|\ge1\).
The constant and degree-\((n-1)\) coefficients of \(P\) are

\[
 p_0=c_0,\qquad
 p_{n-1}=\frac{(-2)^{n-2}}2(3s-7c_0).
\]

Their two weighted squares alone yield

\[
 \|P\|^2\ge A_0c_0^2+B_0(3s-7c_0)^2,
 \quad A_0=9^n,\quad B_0=9\,2^{4n-8}.
\]

For \(n\ge6\), \(B_0\ge A_0\). Minimizing this real
quadratic over \(c_0\) gives

\[
 \|P\|^2\ge\frac{9s^2A_0B_0}{A_0+49B_0}
             \ge\frac9{50}9^n.
\]

Taking the infimum proves
\(\mu_n\ge(3/\sqrt{50})3^n\). Together with (2), this
makes \(\mu_n/\nu_n(Y)\) unbounded, uniformly over positive
banks \(Y\ge2\). No data extrapolation is used.

## Controls and scope

Changing to \(\eta=-1\) changes the short direction to
\((1,-2)\), whose root \(Y=2\) is positive. It cannot exclude
that bank; the signed control therefore prevents a sign-blind use
of (2). For \(a=5,e=2\), the primitive direction is \((5,6)\),
which already satisfies the five-prime guard. That guard has no
corresponding artificial rejection of this direction. Actual five
chart banks satisfy \(Y=3x+1\equiv1\pmod3\).

These are finite-prefix sources varying with \(n\). Even when a
positive integer realizes each tested prefix, no one bank realizing
their cofinal continuation is supplied. The theorem removes an
unnecessary guard cost, but makes no H1 upper estimate.
