---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/integral_cone
title: Integral cone forms and their two-coordinate images
desc: Finite Abel nonvanishing, exact integer rounding and odd-denominator lifting isolate the missing supply of small original-source images from actual H2 and divergence.
tags: []
sources: []
created: 2026-10-27T11:58:05Z
updated: 2026-10-27T11:58:05Z
---

# Integral cone forms and their two-coordinate images

***

The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/_index|whole-source sketch]]
seeks integer forms at one original positive source n. The identities
and conditional constructions below are proved at author standing.
The quantitative supply from actual H2 and divergence is open.

## Finite nonvanishing, without a real limit

Use the finite convention of
[[theory/g2_divergence/L4701_finite_abel_carry_certificate/_index|L4701]]:
degree Q<=p<r, cancellation at p,...,r-1, and P of degree strictly
less than p. Let K be the full integer kernel of these equations.
For the positive rational alpha define

$$T_i(Q)=\sum_{k\le i}Q_k\alpha^k.$$

The closed weighted cone is T_i>=0 for every i=0,...,p; its useful
part also has T_p=Q(alpha)>0. L4701 proves that every useful form
has P(alpha)>=0 and is nonzero at every positive real source.
An initial prefix is always pulled back before content removal.
Neither an actual tail value nor a real sum at infinity is used.

This cone may be too restrictive on a given finite window. L4701
also supplies the absolute-value criterion

$$
|Q(\alpha)|(1+S_{r-p})
>\sum_{i<p}|T_i(Q)|(S_{r-i}-S_{r-i-1}). \tag{NV}
$$

If j_0 is the first nonzero index of Q and

$$
\sum_{i>j_0}|Q_i|\alpha^{i-j_0}
\le\theta |Q_{j_0}|,\qquad0\le\theta<1,
$$

then the ratio of each absolute partial sum to |Q(alpha)| is at
most (1+theta)/(1-theta). It suffices that

$$\frac{1+S_r}{1+S_{r-p}}<\frac2{1+\theta}.$$

For fixed binary block length ell and a divergent positive integer
trajectory,
[[theory/g2_divergence/L4702_distinct_orbit_good_windows/_index|L4702 bounds the density of windows failing this inequality]].
For beta=5/2, theta=1/2 and r_j=ceil(beta r_(j-1)), the good set
has lower density at least

$$1-\frac{\log(5/2)}{9\log(4/3)}>0.64.$$

This is on the geometric clock, with p_j=r_j-r_(j-1).
A supply set of lower density greater than the complementary bound,
with surplus tending to infinity on that set, would meet the good
windows infinitely often. Mere cofinality is insufficient. Direct
full-cone supply avoids this synchronization requirement.

For paired blocks 23 and 32 the affine constants are 287 and 251,
the common length is seven and the odd count is five. Writing their
signs as s_j=1 and -1 gives the exact normalization

$$
F_{\rm block}(z)=\frac{269}{243(1-z)}
+\frac2{27}F_{\rm sign}(z),\qquad\alpha=\frac{128}{243}.
$$

Thus a sign-series cancellation polynomial R transports to Q=(1-z)R
for the block series, losing one boundary cancellation row and
requiring the corresponding numerator-degree allowance. The selectors
R=1+z^L in
[[theory/g2_divergence/L798_complement_splice_modular_selection/_index|the complement-splice calibration]]
and R=(1+z^(2L))(1+z^(2M)) in
[[theory/g2_divergence/L773_nested_antiperiodic_selection/_index|the nested anti-periodic calibration]]
are coefficientwise nonnegative. L4701 therefore certifies the
transported forms' positive-source nonvanishing directly. For their
positive gaps the first two coefficients of Q are 1,-1, so the
half-leading-term dominance test fails since alpha>1/2. The cone
repairs that overly restrictive test. This observation concerns the
displayed selectors, not new proofs of those classes' construction,
irrationality conclusions or a universal H2 supplier.

## Rounding in the integer kernel

Choose an integer basis b_1,...,b_d of K. Put t_(ij)=T_i(b_j) and

$$E_i=\frac12\sum_j|t_{ij}|.$$

Suppose a rational coordinate vector u satisfies
sum_j t_(ij)u_j>=E_i for all i, strictly for i=p.
Round each u_j to a nearest integer v_j. Then

$$
T_i\left(\sum_jv_jb_j\right)
\ge\sum_jt_{ij}u_j-\frac12\sum_j|t_{ij}|\ge0,
$$

with strict positivity for i=p. The resulting Q is an integer
kernel vector in the useful cone. This avoids clearing arbitrary
denominators of a selected rational ray.

When the cone lies in a proper face, first impose its forced zero
partial sums and compute the saturated integer lattice in that
face's span. The rows fixed to zero then have E_i=0. A relative
interior point can be scaled to give every other required margin.
This is an existence statement without a uniform size bound.

## Optimize the original image, not basis coordinates

Choose one positive D clearing Q(alpha),P(alpha) for every basis
vector. Form their integer pairs, pull all of them back through the
same initial prefix, and divide by the common positive gcd G of
all image entries. This gives an integer linear map

$$\Phi:K\longrightarrow\mathbb Z^2.$$

L4701 gives a uniform precision

$$
M=v_2(D)+
\min_{\substack{j,i\\(b_j)_i\ne0}}
\{v_2((b_j)_i)+\ell i+t_{r-i}\}
+t_0-v_2(G). \tag{2}
$$

For the positive-sign map the useful cone has image A>0,B>=0,
including the original prefix. Write Phi(b_j)=(a_j,b'_j),
h_j=a_j+b'_j and E_H=(1/2)sum_j|h_j|. The rounded vector above
satisfies

$$
0<A+B\le W(u):=\sum_jh_ju_j+E_H.
$$

At the fixed positive integer source, nonvanishing and (2) imply

$$n\ge \frac{2^M}{W(u)}. \tag{3}$$

If instead |u_j|<=R, a coarser upper bound on A+B is
(R+1/2)sum_j(|a_j|+|b'_j|). A bound on basis coordinates need not
measure the primitive image height sharply.

Every common binary divisor has already been subtracted in (2).
Removing any further individual content changes the precision and
height together; an odd factor improves their ratio. It is not valid
to discard the binary part of this final content.

## Odd content and fixed-image lifting

For an odd prime l, restricting integer coordinates to

$$U_{l,k}=\{u:\Phi(u)\in l^k\mathbb Z^2\}$$

is an exact congruence-lattice construction. It can be computed as
the integer kernel of the matrix with blocks Phi and -l^k I_2,
projected to the original coordinates. Dividing the resulting
images by l^k loses no binary precision.

If Lambda=Phi(K) has rank two, its divided image is

$$
\Lambda_k=(\Lambda\cap l^k\mathbb Z^2)/l^k
=\{w\in\mathbb Z^2:l^kw\in\Lambda\}.
$$

These lattices increase and stabilize after the l-primary exponent
of the finite group Z^2/Lambda. When the gcd of all image entries
is one, its Smith factors are 1 and the index, so the index drops
by l^min(k,v_l(index)). This follows by applying the condition
l^k w in Lambda in diagonal integer coordinates. It supplies no
cone preimage.

A stronger repair is
[[theory/g2_divergence/L4703_odd_denominator_cone_lifting/_index|L4703's lifting at a fixed image]].
Let F be a rational cone face and K_F the lattice in its span.
A primitive integer pair w=(A,B) lifts if it has both:

1. A real preimage in relint(F) with Q(alpha)>0.
2. An arithmetic preimage in K_F tensor Z_(2).

The resulting integer cone vector has image d w for odd d.
After primitive normalization its image is exactly w and its
precision is at least the common M. No separate bound on polynomial
coefficient height is needed. A necessary dyadic denominator 2^e
costs e bits and must be retained.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|finite evidence]]
lifts six specified images in seven tests, using both 3-power and
5-power grids on the quinary image. These tests start from retained
small images; they do not claim to find those images from H2.

## Normalization is not an arithmetic gain

For fixed cuts, change (ell,o) by (delta_2,delta_a) and put
kappa=a^delta_a/2^delta_2. Then

$$
F_{\rm new}(z)=F_{\rm old}(\kappa z),\quad
\alpha_{\rm new}=\alpha_{\rm old}/\kappa,\quad
Q_{\rm new}(z)=Q_{\rm old}(\kappa z).
$$

The numerator transforms the same way. Clearing rational
coefficients multiplies both evaluations and all weighted partial
sums by one positive scalar. After complete content removal the
primitive pair and the precision in L4701 are unchanged: the
valuation -i delta_2 in Q's coefficient cancels +i delta_2 in
its endpoint factor. The inverse substitution gives the reverse
correspondence. Thus NV, cone membership and relative leading-term
dominance are invariant for transported forms.

Raw coefficient norms are not invariant. For the binary prefix 110,
p=2,r=3,ell=1,o=1+k, the integer kernel is generated by
(1,0,0) and (0,1,-3^k). Its successive Euclidean minimum ratio is
sqrt(1+3^(2k)). This refutes an intrinsic-balance interpretation of
raw norms, not every fixed-normalization estimate on useful images.

## The open implication

Assume one ordinary positive integer n has a divergent H2 orbit.
Its residues stabilize at n. The remaining requirement is a cofinal
selection of finite windows, faces F and primitive integer images w
meeting both lifting hypotheses, with

$$M-\log_2(|A|+|B|)\longrightarrow+\infty.$$

L4703 would supply integer forms, L4701 would make them nonzero at n,
and the fixed-integer inequality would contradict n. Actual ternary
forcing and shallow returns have not been shown to provide those
small images. Rational feasibility, many kernel columns, odd
saturation and formal growth do not supply that implication.

The next construction can work on the projected real cone and the
two-adic saturation of the original-source image lattice. Its
arithmetic slope must stay coupled to the same n. An integer source
already gives a persistent short source-zero direction (1,-n), so
a balanced two-dimensional lattice cannot be assumed. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/cone_failures|tested finite failures and repairs]]
leave this route open. No strictly weaker keystone or L528 proof
is asserted.
