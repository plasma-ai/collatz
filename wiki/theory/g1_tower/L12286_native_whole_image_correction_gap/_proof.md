---
name: theory/g1_tower/L12286_native_whole_image_correction_gap/_proof
title: Contact forces an integral coefficient moment of size A
desc: A fixed original image imposes 3 b_(2,0)+2 b_(2,1)=1, and the contact row then forces b_(1,3)=-A b_(2,1), giving a lower bound over the entire integral fiber.
tags: []
sources: []
created: 2026-10-29T10:12:00Z
updated: 2026-10-29T10:12:00Z
---

# Contact forces an integral coefficient moment of size A

This proves [[theory/g1_tower/L12286_native_whole_image_correction_gap/_index|the whole native image-fiber bounds]].
Only the coefficients of F below degree eight enter.

## A real lift of bounded norm

Take Q_1=1/27, Q_2=1/9, Q_3=4/27 and Q_4=-1/27, with all
their positive-degree coefficients zero. Set

$$
 Q_0=-\frac7{27}-\frac{5A}{9}z^2-\frac{A^2}{3}z^4.
$$

Expansion at F=1+A z^2 gives

$$
 \sum_{j=0}^4Q_jF^j=-\frac{A^4}{27}z^8+O(z^8).
$$

Here the displayed leading term describes the polynomial prefix;
an arbitrary O(z^8) tail of F preserves the required contact but can
alter coefficients starting at degree eight. Evaluation gives exactly
v_A, and the norm of Q_1,...,Q_4 is 1/3.

## A constraint on every integral representative

Let q_(j,a) be the coefficient of z^a in Q_j and define

$$
 b_{t,a}=\sum_{j=1}^4\binom jt q_{j,a},\qquad
 B_t=\sum_{j=1}^4\binom jt (v_A)_j.
$$

The binomial coefficient is zero for j<t. In particular B_0=21,
B_1=45 and B_2=27. Since the evaluation weights are 81,54,36,24,

$$
 B_1=81b_{1,0}+54b_{1,1}+36b_{1,2}+24b_{1,3}.
 \tag{1}
$$

The coefficient of z^5 in the contact identity is

$$
 A^2b_{2,1}+A b_{1,3}=0,
 \qquad b_{1,3}=-A b_{2,1}.                    \tag{2}
$$

The uniquely determined Q_0 is minus the part of sum Q_jF^j through
degree four. Its evaluation therefore satisfies

$$
 (v_A)_0=-B_0-A(36b_{1,0}+24b_{1,1}+16b_{1,2})
                   -16A^2 b_{2,0}.
$$

Use (1) and (2) to obtain

$$
 (v_A)_0=-21-20A-A^2\left(16b_{2,0}+\frac{32}{3}b_{2,1}\right).
$$

Comparison with the specified first coordinate of v_A gives

$$
 3b_{2,0}+2b_{2,1}=1.                         \tag{3}
$$

For integral q, (3) makes b_(2,1) nonzero. Hence (2) and the
triangle inequality give

$$
 A\leq |b_{1,3}|
 =\left|\sum_{j=1}^4j q_{j,3}\right|
 \leq4\sum_{j,a}|q_{j,a}|.
$$

This proves the lower bound A/4 for every integral representative of
v_A. The argument constrains neither the other coefficients nor any
choice of a representative in advance.

## An integral representative

The following polynomials have integer coefficients because 6 divides A:

$$
 \begin{aligned}
 Q_0&=1-z-\frac A3z^2-(A+2)z^3
                      +\left(A-\frac{A^2}{3}\right)z^4,\\
 Q_1&=-5+2z+\left(3-\frac{2A}{3}\right)z^2+(A+8)z^3,\\
 Q_2&=7-z-6z^2-12z^3,\\
 Q_3&=-4+4z^2+8z^3,\\
 Q_4&=1-z^2-2z^3.
 \end{aligned}
$$

For the polynomial prefix F=1+A z^2, their contact remainder is
A^4 z^8(1-z^2-2z^3). Adding any O(z^8) tail to F preserves contact
through degree seven. Direct evaluation gives v_A. Since A>=6,
the complete coefficient norm of Q_1,...,Q_4 is 5A/3+58.

Consequently the integral fiber is nonempty and its minimum is attained.
Together with the preceding lower bound, this also shows that its gap
above the real infimum is at least A/4-1/3. No division by the content
of the image or of its inputs has been made.

## Positive literal realizers and the scope boundary

Let r>=2 be even and A=2(2^r-1). Then 6 divides A. Let C be
the least positive residue of -(2^(r+3)+1)/9 modulo 2^(r+9).
The denominator is invertible modulo this power of two. The residue
satisfies C=3 modulo four, so x_0=C-1 is positive with exactly one
initial even step. After that step and two odd steps, the state is

$$
 y=\frac{9C+1}{8}.
$$

The defining congruence implies y=-2^r modulo 2^(r+6). Thus y has
exactly r even steps, after which y/2^r=-1 modulo 2^6 supplies at
least six consecutive odd steps. These are ordinary positive integer
states throughout.

The literal even-letter series therefore begins

$$
 F=1+2(2^r-1)z^2+O(z^8).
$$

For example, r=4 gives A=30 and C=5447. The same contact order
and full image calculations apply to every such r. They make the
integral correction arbitrarily large at n=5 while the real lift above
stays bounded.

The family varies C. It gives no lower bound growing with n along one
fixed divergent orbit and no exclusion of a source-dependent cofinal
estimate. Other original images may have much cheaper integral lifts;
joint selection is still required. The integer-consumer margins and
the signed and multiplier-five controls are not conclusions of this
finite-order algebra.

**Verification record.** The formulas, lower bound over the entire fiber,
and literal realization are author-recorded. No independent or formal
verification is claimed.
