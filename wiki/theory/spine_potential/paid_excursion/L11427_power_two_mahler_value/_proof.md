---
name: theory/spine_potential/paid_excursion/L11427_power_two_mahler_value/_proof
title: "L11427: Proof"
desc: "A self-contained restricted Mahler argument proves irrationality in Q_2 at q/p for every odd p>q=2^a, a>=1."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L11427: Proof

***

Let q be a positive power of two, p>q odd, beta=q/p, and

    F(z)=prod_(j>=0)(1-z^(2^j))=sum_n (-1)^s2(n) z^n.

Then F(beta) in Q_2 is irrational. Therefore the binary Thue--Morse
series E(z)=(1/(1-z)-F(z))/2 has irrational value at beta as well.
This covers every p>q here, including parameters beyond p<q^2.

## Formal nonvanishing, without importing a purity theorem

F is analytic in the complex unit disk. If zeta is a root of unity of
2-power order, the factors from its order onward are (1-r^(2^j)) at
z=r*zeta. They are positive and at most one, and one tends to zero as
r tends to one from below. The finite preceding product is bounded.
Thus F(r*zeta) tends to zero at infinitely many distinct zeta.

If A(z,F(z))=0 for a nonzero polynomial A, divide out any power of its
second variable so that A(z,0) is a nonzero polynomial. Taking the displayed
radial limits gives A(zeta,0)=0 at infinitely many zeta, a contradiction.
Hence F is transcendental as a formal series over Q(z). This proof of formal
nonvanishing is not yet a statement about the arithmetic value F(beta).

## Auxiliary polynomial and the full rational height

Choose a positive integer D. The (D+1)^2 monomials z^i F(z)^j, 0<=i,j<=D, admit
a nonzero integral linear combination

    E_D(z)=P(z,F(z))

whose first (D+1)^2-1 coefficients vanish, by rational linear algebra and
clearing denominators once. Formal transcendence ensures E_D is not zero.
Let its actual order be N>=(D+1)^2-1, with leading coefficient lambda_N.

Suppose F(beta)=a/b in Q, in lowest terms. F(beta) is a 2-adic unit, so
a,b are odd and a!=0. Iterating F(z)=(1-z)F(z^2) gives

    F(beta^(2^r)) = a p^(2^r-1)/(b U_r),
    U_r=prod_(j<r)(p^(2^j)-q^(2^j)).

Every U_r is odd and 0<U_r<p^(2^r-1). The real finite product
U_r/p^(2^r-1) tends to the positive real product F_R(beta), since
sum_j beta^(2^j) converges. Therefore the rational values on the right
are bounded in the real absolute value. This does NOT identify F_R(beta)
with the assumed rational 2-adic value a/b.

At alpha_r=beta^(2^r), clear E_D(alpha_r) by

    B_r=b^D U_r^D p^(D 2^r).

The resulting N_r is an integer. The polynomial P is fixed, its real
arguments are bounded, and

    0<|N_r| <= C |b|^D p^(2D 2^r)

for all sufficiently large r, where C depends on P,a/b,beta but not r.
Nonvanishing and the exact 2-valuation follow from the leading term of
E_D: all its coefficients are integers, and, for sufficiently large r,

    nu_2(E_D(alpha_r)) = nu_2(lambda_N)+N 2^r log_2(q).

B_r is odd, so the same valuation holds for N_r. Consequently
|N_r|>=q^(N 2^r). This contradicts the real bound whenever

    N log q > 2D log p.

Choose D sufficiently large: N grows quadratically with D and the complete
denominator exponent grows linearly. The rationality assumption is impossible.
