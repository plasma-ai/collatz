---
name: theory/g2_divergence/L4803_source_preserving_mixed_channel_identity/_proof
title: "Exact mixed forcing retains a second component of energy N \u2014 proof"
desc: "A unitary root-cycle lift retains the antipodal constraint and both forcing endpoints; its minimum-energy solution differs from the actual graph by energy N per root."
tags: []
sources: []
created: 2026-10-27T09:03:00Z
updated: 2026-10-27T09:03:00Z
---

# Exact mixed forcing retains a second component of energy N — proof

This proves [[theory/g2_divergence/L4803_source_preserving_mixed_channel_identity/_index|L4803]]. All circle measures are normalized.

## The exact parity algebra

Write F(s,u)=E(s,u^2)+uO(s,u^2). Multiplication by a permutes
primitive roots in a cycle of length L. Substitution gives

$$
\frac{f_j+g_j}{2}=E(s,u_j^2),\qquad
\frac{(C(f-g))_j}{2}=u_j^{a+c}O(s,u_j^{2a}).
\tag{1}
$$

Their sum is L_a,c F(s,u_j^2) and their difference inserts
(-1)^x_t in each time coefficient of that image. For one original
orbit its image coefficients are u_j^(2*x_(t+1)); shifting time
therefore gives the stated source and terminal identity. This last
identity fails on a non-orbit tape even though (1) still holds for
the coefficientwise image of any polynomial.

The map C is unitary because it permutes coordinates and multiplies
them by unit phases. Let a_vec=(f+g)/2 and b_vec=(f-g)/2.
Then h=a_vec+C b_vec and k=a_vec-C b_vec, so

$$
\|f\|^2+\|g\|^2=\|h\|^2+\|k\|^2.
\tag{2}
$$

The inverse unitary sends (h,0) to the displayed minimum lift.
The remaining vector is the inverse image of (0,k), with squared
norm ||k||^2. Each time coefficient of every k_j has modulus one.
Time orthogonality gives integral_s ||k||^2=N L, including on a
bounded periodic source. Hence neither exact replacement by the
minimum lift nor a source-dependent bounded quadratic error is
valid on all H2 sources.

## Antipodes and arithmetic twists

Repeated squaring gives order 2^(q-2) for both 3 and 5 modulo
2^q, q>=3. For q>=4 their half-order powers are 1+2^(q-1).
Thus -u_j=u_(j+L/2). The half-cycle permutation J satisfies
J C=-C J because c is odd, while g=J f and J h=h, J k=k.
For J-even h the minimum lift also obeys g_min=J f_min.
The second component is therefore not an artifact of forgetting
this relation. Complex conjugation, in contrast, exchanges the
two distinct primitive multiplicative cycles.

The product of the cyclic weights yields

$$
C^L=\gamma I,\qquad
\gamma=-1\quad(a=3),\qquad
\gamma\in\{i,-i\}\quad(a=5,c=1).
\tag{3}
$$

Indeed the valuation of (3^L-1)/2 is q-1 and that of
(5^L-1)/4 is q-2. These follow inductively by factoring the
difference of successive squares. For c=-1 the ternary product
is still -1. The eigenvalues of the weighted cyclic shift are
all L-th roots of gamma. Since L is even,

$$
\|(I\pm C)^{-1}\|=
\begin{cases}
[2\sin(\pi/(2L))]^{-1},&a=3,\\
[2\sin(\pi/(4L))]^{-1},&a=5.
\end{cases}
\tag{4}
$$

Their determinant moduli are respectively 2 and sqrt(2).
The inverses exist but are not uniformly bounded. These facts
do not imply a logarithmic mass estimate for the actual source.

## Keeping the nonlinear terms

At each coordinate put A=1+|a_vec|^2+|b_vec|^2 and
B=1+|a_vec|^2+|C b_vec|^2. Define, using normalized time and
coordinate averages,

$$
\begin{aligned}
\Phi&=\langle\log(B/A)\rangle,\\
J_{\rm in}&=-\tfrac12\langle\log(1-4\operatorname{Re}(a_{\rm vec}
\overline{b_{\rm vec}})^2/A^2)\rangle,\\
J_{\rm out}&=-\tfrac12\langle\log(1-4\operatorname{Re}(a_{\rm vec}
\overline{C b_{\rm vec}})^2/B^2)\rangle.
\end{aligned}
$$

Both J terms are nonnegative. Let ell_h,ell_k be the averaged
logarithmic weights of h,k and ell_in half the sum for f,g.
Multiplying the two weights in each pair gives exactly

$$
\ell_h-\ell_{\rm in}=\Phi+J_{\rm in}-J_{\rm out}
+\tfrac12(\ell_h-\ell_k).
\tag{5}
$$

The added one makes all logarithms finite. Phi depends on the
matching between a_vec,j and b_vec,j+1, not just their marginal
distributions. The last term retains the original parity signs.
Neither is assigned a favorable sign. Formula (5) repairs the
linear minimum-lift shortcut while leaving the source-dependent
joint estimate open. Signed positive cycles remain admissible;
the quadratic identity alone also holds for five and non-orbits.
