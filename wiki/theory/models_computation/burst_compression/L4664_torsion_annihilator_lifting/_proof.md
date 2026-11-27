---
name: theory/models_computation/burst_compression/L4664_torsion_annihilator_lifting/_proof
title: "Integral lifting with the torsion annihilator retained: proof"
desc: "Bundle base change, annihilator degree and exact finite tests."
tags: []
sources: []
created: 2026-10-28T21:10:00Z
updated: 2026-10-28T21:10:00Z
---

# Integral lifting with the torsion annihilator retained: proof

***

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/notation|Use the terminal matrix and free-coordinate fiber]].

Let $R_2=\mathbb Z_{(2)}$. Homogenize $A$ to

$$
 \alpha:\mathcal O^m\longrightarrow\bigoplus_i\mathcal O(\delta_i),
 \quad \delta_i=\max_k u_{i-k},
$$

on $\mathbb P^1_{R_2}$, and write $E=\ker\alpha$, $I=\operatorname{im}\alpha$,

$$
 E_2=E\otimes\mathbb F_2,\qquad B_2=\ker(\alpha\otimes\mathbb F_2).
$$

The following degree statement retains the actual torsion annihilator.

**Lifting theorem.** Put $B_2\simeq\bigoplus_j\mathcal O(-d_j^{(2)})$,

$$
 T=B_2/E_2,\quad \tau=\operatorname{length}T
       =S_{\mathbb Q}-S_2,\quad S_2=\sum_jd_j^{(2)}.
$$

For any effective divisor $D$ annihilating $T$, put $a=\deg D$.
Then all free constants modulo two lift to $\Lambda_L$ whenever

$$
 L\ge d_{\max}^{(2)}+a.
\tag{A+}
$$

One may always take $a\le\tau$. Hence the cruder but useful bound is

$$
 L_{\mathrm{full\ odd}}\le d_{\max}^{(2)}+\tau.
$$

**Proof.** The kernel $E$ is locally free: over a regular local ring of
dimension two it is a second syzygy, hence free; at the lower-dimensional
points the assertion is immediate. This is the usual reflexive-sheaf fact
in [Stacks, tag 0B3N](https://stacks.math.columbia.edu/tag/0B3N).

Since $I$ is two-torsion-free, $E_2\hookrightarrow\mathcal O^m$, with
image inside $B_2$; the quotient is $(\operatorname{coker}\alpha)[2]$.
The normalized terminal pivot of L4498 is invertible at $Y=0$, over

$$
 R_2[Y]_{(2,Y)}.
$$

Its original graph has only nonnegative monomial shifts. Thus both kernel
sheaves have the same integral graph near zero, $T$ is supported away
from zero, and the free-coordinate fiber is $\mathbb F_2^r$. Away from
finitely many points they have the same rank; $T$ is a finite-length
sheaf, including any contribution at infinity. Constancy of the degree
of $E$ in this flat family gives the formula for $\tau$.

An annihilator divisor gives an inclusion $B_2(-D)\subset E_2$ with
torsion quotient. If $L\ge d_{\max}^{(2)}+a$, then

$$
 H^1(B_2(L-1-D))=0,
$$

so $H^1(E_2(L-1))=0$. Splitting bundles on $\mathbb P^1$ shows that
every summand of $E_2(L)$ has nonnegative degree. It is therefore globally
generated. In particular, its sections cover the free-coordinate fiber.

For lifting, use $0\to E(L)\xrightarrow{2}E(L)\to E_2(L)\to0$.
The vanishing of $H^1(E_2(L))$ makes multiplication by two surjective on
the finite $R_2$-module $H^1(E(L))$. Nakayama gives $H^1(E(L))=0$,
so every special-fiber section lifts. Clear the lift's odd denominators
to obtain an integral polynomial vector with the same free constants.
At each closed point, the largest torsion invariant exponent is at most
the local length; summing these exponents times residue degrees gives
an annihilator divisor of degree at most $\tau$. This proves A+.

The coarser scalar estimate is also an upper bound. That inequality
is valid as an upper bound, but [[theory/models_computation/burst_compression/L4663_scalar_degree_surrogate/_index|the constant-word counterexample]] refutes the proposed universal
quadratic estimate on its right-hand side. A+ avoids paying the imbalance
among the other (r-1) summands.

## Exact finite tests, including infinity

On the alternating word, all maximal minors were computed over the
integers to obtain $S_{\mathbb Q}$ exactly. Complete polynomial kernel
bases over $\mathbb F_2[Y]$ give $S_2,d_j^{(2)}$. Saturated integral
coefficient kernels at the displayed $L$'s were reduced modulo two.
These generate the affine $E_2$, since $L\ge d_{\max}^{(2)}+\tau$.

Polynomial row reduction gives an affine basis for $E_2$. Expressing it
in a basis for $B_2$, the largest Smith invariant is the affine
annihilator: determinant divided by the gcd of all codimension-one
minors. The difference between $S_{\mathbb Q}$ and the sum of the
reduced affine basis degrees charges the possible infinity torsion.

| n | L used | $d_j^{(2)}$ | $\tau$ | annihilator degree | scalar bound | length bound | A+ bound |
|---|---|---|---|---|---|---|---|
| 6 | 45 | 30,30,30 | 4 | 2 | 34 | 34 | 32 |
| 9 | 110 | 68,70,72,72 | 24 | 10 | 102 | 96 | 82 |

The infinity contribution is zero in both cases. The annihilators are

$$
 1+Y^2,\qquad 1+Y^4+Y^6+Y^{10}=(1+Y^4)(1+Y^6)
$$

over $\mathbb F_2$. This is a test of the local torsion cost, not merely
agreement between two rational-prime diagnostics. A+ is proved; a
uniform quadratic bound on $d_{\max}^{(2)}+\deg D$ is **open**.

**External input.** The Stacks Project, tag 0B3N (text consulted 2026-10-28), supplies the standard local-freeness fact for reflexive sheaves on regular schemes of dimension at most two. The other bundle steps use splitting on the projective line, its elementary cohomology, and Nakayama's lemma. No height conclusion follows from these inputs.
