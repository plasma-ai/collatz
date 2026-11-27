---
name: research/g0_cycles/integer_cycle_divisibility/norm_presentations
title: "Word arithmetic and norm presentations"
desc: "Exact rational-word formula, coprime selected-conductor quotient, rotations, norm bounds, and a multiscale construction with its remaining nonvanishing gap."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# Word arithmetic and norm presentations

***

## The actual rational point and the integer condition

Fix a word with A steps and K odd positions
`0=q_0<...<q_(K-1)<A`. Iterating the two affine branches gives

    T^A(x)=(3^K x+rho)/2^A,
    rho=sum_i 3^(K-1-i)2^q_i,
    Delta=2^A-3^K.

Since Delta is odd and nonzero, `x=rho/Delta` is the unique rational
periodic point for those branches. It has the asserted parity itinerary:
if a first wrong branch were taken, the next reduced denominator would be
even. Every later branch would increase its two-adic denominator, so a
return to x would be impossible. Thus the formal word is realized in the
odd-denominator rationals. At each odd position its reduced numerator and
denominator are odd. Integer closure is precisely `Delta|rho`; it is not
automatic from the existence of a rational point.

For the odd entries y_i of a positive integer cycle, multiply
`2^(q_(i+1)-q_i)y_(i+1)=3y_i+1` to get

    2^A=product_i(3+1/y_i).

Each y_i>=1. Hence `K<A<=2K`, and equality on the right forces every
y_i=1, the trivial cycle. Nontrivial integer cycles have `K<A<2K`.
Positive rational cycles can violate that upper bound: the word 100 has
point 1/5.

These calculations rederive the inputs also stated in
[[../library/lagarias_1990_rational_cycles/theorem_2_1|Lagarias's rational-word
theorem]] and [[../library/halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds/equation_2|the
Halbeisen--Hungerbuehler numerator formula]].

## The coprime field keeps individual orbit coordinates

Let `alpha=2^(1/K)`, `R=Z[alpha]`, `beta=alpha^A-3`, and set

    e_i=A(K-1-i)+Kq_i,
    xi=sum_i alpha^e_i,       eta=sum_i y_i alpha^e_i.

Multiplying each odd-to-odd recurrence by alpha^e_i and summing cyclically
gives the exact identity

    xi=beta eta.

If gcd(A,K)=1, the e_i occupy every residue modulo K once. The power-basis
coordinates of eta are then individual y_i multiplied by powers of two.
An odd-denominator y_i lies in Z[1/2] exactly when it is an integer.
Consequently `eta in R[1/2]` is equivalent to original integer closure;
positivity is the positivity of each of these individual coordinates.

The norm of beta is `+/-Delta`. In `R/(beta)` alpha is a unit, since
`alpha^K(alpha^(A-K)-1)=1`. Choose `Ah-Ku=1`. Then

    R[1/2]/(beta) = Z/|Delta|,
    alpha -> G=3^h 2^(-u),       G^K=2,       G^A=3.

Indeed the Bezout identity expresses alpha as that scalar in the quotient,
and the two scalar relations reduce to Delta=0. Two and three are units
modulo Delta. This selected value G, not an arbitrary root of X^K-2,
is what the integer word tests.

Rotating to the j-th odd position gives

    xi_rotated=alpha^(Aj-Kq_j) xi.

This follows term by term from the rotated prefixes, including those that
wrap by A. Therefore rotations change the norm by a power of two only and
preserve the original integrality condition.

## Norm certificates and their exact scope

Write a nonzero `f=sum_(m<K) f_m alpha^m` in R[1/2] and define

    v=min_(f_m!=0)(K v_2(f_m)+m),
    E(f)=4^(-v/K) sum_m f_m^2 4^(m/K).

The minimum is unique because its entries occupy distinct residue classes
modulo K. Dividing f by alpha^v gives an integral polynomial with odd
constant coefficient, whose norm is odd after reducing X^K-2 modulo two.
Thus `v_2(N(f))=v`. Parseval over the K embeddings and AM--GM give

    |N(f)|/2^v <= E(f)^(K/2).

If f is divisible by beta in R[1/2], then the odd part of N(f) is divisible
by Delta. Consequently

    |Delta| <= |N(f)|/2^v <= E(f)^(K/2).

This uses denominator one and coprimality of A,K; it does not use the sign
of the periodic point. Localizing at three as well permits the necessary
condition `Delta|sf_6(N(f))`, where sf_6 removes all factors two and three
from the absolute norm. It supplies no unadjusted coefficient-energy bound
for that stronger normalization.

[[theory/g0_cycles/L1096_norm_divisibility_without_integrality/_index|L1096
refutes the converse from norm divisibility to integer closure]]: the norm
can vanish at a different prime above a conductor prime from the selected
root G. This is a positive rational control, not an integer-cycle witness.

Nor does wide orbit spread alone prevent a norm certificate. For
`A=13,K=8,q=(0,1,2,3,4,7,9,11)`, the odd part of the norm is 1217,
less than Delta=1631, while `max y_i/min y_i=59443/10433>4`. The exact
norm excludes this word despite its wide spread. The evidence recomputes
the resultant and rational orbit.

## A multiscale algebra that retains the conductor

Continue to assume gcd(A,K)=1. Choose coprime integers x,y with
`c=Kx+Ay>0`, choose r,s with `xs-yr=1`, and put `d=Kr+As`. Define

    B=Z[1/6][theta,theta^-1]/(theta^c-2^x3^y),
    h=2^r3^s theta^(-d),       beta_c=h-1.

Exact substitution gives

    2=theta^K h^(-y),       3=theta^A h^x.

The identities `xd-rc=A` and `yd-sc=-K` show that the two monomials in
`(2^x3^y)^d-(2^r3^s)^c` differ in their two and three exponents by A
and -K. Also `gcd(c,d)=gcd(A,K)=1`, since the two coefficient vectors
form a unimodular matrix. The binomial determinant therefore gives

    N(beta_c)=u Delta,

where u is a signed unit generated by two and three. Negative powers only
change u. Setting h=1 recovers theta^K=2 and theta^A=3. Bezout then gives

    B/(beta_c) = Z/|Delta|.

The word element `sum_i theta^e_i` maps to rho in this quotient. Thus
integer closure implies `Delta|sf_6(N(f))` for any representative f of a
unit multiple of that class whose norm is nonzero. The second relation
beta_c is necessary; the single binomial defining B alone does not give
the conductor divisibility.

The evidence compares the unchanged word element at 26 word instances
(one instance repeated), in five cells, against all primitive choices
with `|x|,|y|<=6` and `0<c<=A`. Each cell has nine such choices. The
original degree-K presentation attains the minimum six-free norm every
time. This finite comparison is not an obstruction to other words,
scales, or representatives.

In fact degree one exposes the exact remaining gap. Bezout permits c=1,
where B=Z[1/6] and beta_c=u Delta. For any nonclosing word its ordinary
remainder gives a representative `0<r<|Delta|`, and

    sf_6(N(r)) <= r < |Delta|.

At `A=8,K=5,q=(0,1,2,3,4)`, the original six-free norm is 2401, but
`rho=211=16*13+3`; the degree-one representative 3 has six-free norm 1.
Proving its remainder nonzero uniformly is exactly original nonclosure.
Allowing unrestricted additive reductions therefore creates a
representative/nonvanishing problem; it does not solve that problem.

Multiplication alone cannot reduce the six-free norm in a fixed localized
algebra: those norms multiply, units have six-free norm 1, and nonzero norms
have six-free part at least 1. Additive reduction or an additional arithmetic
relation is needed. The multiscale construction remains available, but no
uniform supplier of useful nonzero representatives is known here.

## Noncoprime coordinates and the full denominator

For g=gcd(A,K)>1 the old field norm is
`N(alpha^A-3)=+/-[2^(A/g)-3^(K/g)]^g`, which need not retain the full
conductor. Several e_i also fall in the same power-basis coordinate.
[[theory/g0_cycles/L1097_noncoprime_grouped_coordinate_loss/_index|L1097]]
gives an actual positive rational orbit whose grouped eta has entirely
nonnegative integer coordinates. Adding Delta to the ideal does not help:
Delta already belongs to (beta).

The existing [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/torsion_carrier/_index|torsion
carrier construction]] retains the missing positions. In its notation,
write A=ag,K=kg, choose sk+ra=1, and use

    O=Z[z,t]/(z^g-1,t^k-2z^(-r)),
    eta=t^a z^(-s),       h=3-eta.

Its multiplication norm is -Delta, its quotient by h is Z/|Delta|,
and the K word positions are distinct. This is a representation repair at
that page's author standing, not a uniform arithmetic exclusion. The
all-cell word-coordinate argument in
[[theory/g0_cycles/L1090_full_tail_head_nonvanishing/_index|L1090]] and
[[theory/g0_cycles/L1091_adjacent_transform_denominators/_index|L1091]]
also retains the positions and gives direct denominator recovery, without
assuming coprimality or using a basin construction.
