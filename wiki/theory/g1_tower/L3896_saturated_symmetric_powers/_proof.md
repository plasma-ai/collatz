---
name: theory/g1_tower/L3896_saturated_symmetric_powers/_proof
desc: "Triangular coefficient index, exact value ideal and unit-normal tensor estimate, with a shortest-root Gauss comparison."
tags: []
sources: []
created: 2026-10-28T06:19:35Z
updated: 2026-10-28T06:19:35Z
---

# theory/g1_tower/L3896_saturated_symmetric_powers/_proof

***

Identify each affine polynomial with its unique lift in K.
Evaluation at Y is a nonzero linear functional because the lattice has
full rank. Its kernel in the lattice is primitive of rank one. Choose
a generator r and a lattice vector z with value g>0. Then r,z is a
Z-basis: subtracting the appropriate multiple of z leaves a vector in
the kernel. Let rho=||r|| and let u be the unit normal to r oriented
so that <u,z>=h>0. The evaluation functional equals (g/h)<u,->,
so this h is exactly g/||ell_Y||.

## Coefficient index and odd saturation

Take a triangular integer basis (alpha X+beta,gamma). Its symmetric
degree-e powers have a triangular coefficient matrix with diagonal
alpha^(e-j) gamma^j, j=0,...,e. Their product is

    (alpha gamma)^(e(e+1)/2).

The symmetric lattice is independent of the chosen integral basis:
a unimodular basis change and its inverse induce integer changes on
the displayed monomials. Its index is therefore the stated power of
[Z^2:Lambda]. This is a power of two. If an odd integer d times an
integer polynomial belongs to this lattice, multiplication by d is
invertible on the finite power-of-two quotient, so the polynomial
itself belongs. This proves the precise odd-division assertion.

## Value ideal and tensor lower bound

Every element has a unique expression

    T=sum_(j=0)^e c_j sym(r^(e-j) tensor z^j),  c_j in Z,

where sym is the average over all permutations. Its value is c_e g^e,
so the value ideal is exactly g^e Z. The norm-one tensor u^tensor e
has inner product c_e h^e with T. Thus every nonzero value satisfies

    ||T|| >= |c_e|h^e >= h^e.

The e-fold tensor power of a shortest linear nonroot has norm nu^e
and nonzero value. These two observations prove h<=mu_e<=nu.

## The shortest-root case

Suppose r is a shortest lattice vector. Replace z by z-mr so that its
component along r is theta*r with |theta|<=1/2. Then

    ||z||^2=h^2+theta^2 rho^2,  rho<=||z||,
    h^2 >= 3rho^2/4,  ||z||^2<=4h^2/3.

A vector of bank value kg with |k|>=2 has norm at least 2h>||z||.
Among vectors of bank value g, the chosen z minimizes the component
along r. Hence nu=||z|| and h>=(sqrt(3)/2)nu. Combining this with the
tensor comparison proves the constant uniformly for all degrees.

## Scope

The result concerns powers of one fixed complete affine-image lattice,
with one unchanged metric. It does not identify the nonlinear
three-phase moments, normalized affine tails and these symmetric powers.
An integer polynomial outside this lattice may require a nontrivial
binary multiplier to enter it; odd saturation does not erase that price.
Neither the shortest-root hypothesis nor a useful contact-order norm
bound is asserted cofinally on H1. The proof is unchanged for the signed
and quinary charts; their separate source-price hypotheses are not
transferred.
