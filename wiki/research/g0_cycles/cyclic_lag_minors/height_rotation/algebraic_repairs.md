---
name: research/g0_cycles/cyclic_lag_minors/height_rotation/algebraic_repairs
desc: "Exact unit images, noncoprime positive components, charged block seams and the joint integer endpoint lattice."
tags: []
sources: []
created: 2026-10-28T15:00:00Z
updated: 2026-10-28T15:00:00Z
---

# research/g0_cycles/cyclic_lag_minors/height_rotation/algebraic_repairs

***

## Unit images do not follow a greedy norm obstruction

At65/41 the defect factors exactly as

    D=420491770248316829=19*29*17021*44835377399.

Construct gamma modulo D with gamma^41=2,gamma^65=3. Verified
discrete logarithms and integer Hermite normal form show that the
residues of2,3,theta,theta-1,theta+1,theta^2-theta+1 generate all
of (Z/D)^*. The generator norms have core one, and the image
index is exactly one. For the profile I={1} union[3,23], both F
and its boundary polynomial P lie in this image. Thus the P coset
contains a two-three unit representative of norm core one.
This is a finite existence result, not a uniform unit-image theorem.

Theta^2-theta-1 is not an allowed unit: its norm is740496899 and
its residue is not invertible modulo D. The evidence excludes it
from the generating family after checking its full charge. The
noninvertible F residues present at149/94 require separate treatment.
Failure of a particular greedy sequence of additive coset changes
does not prove a global obstruction to changing the representative.
The product formula charges each move but gives no monotonicity
under arbitrary additive changes.

## Positive field component at noncoprime totals

Let g=gcd(A,K), a=A/g,k=K/g, and use the positive component
X^k=2^a. Since(a,k)=1, it is the degree-k field obtained by
X=theta^a,theta^k=2. Every theta is a dyadic expression in X,
by Bezout. The actual closed odd rows give

    F_+=sum_(t<K)2^B_t X^-t,
    G_+=sum_(t<K)2^B_t x_t X^-t,
    (X-mu)G_+=cF_+.

F_+ is positive at the positive real embedding and is nonzero.
Its field norm, and hence that of G_+ when c is nonzero, is nonzero.
Ordinary labels make G_+ dyadic integral. The defect has absolute
norm|2^a-mu^k|. Literal clearing pays q^k, not q^K. These facts
provide nonzero selection but do not prove uniform strictness.

For5/7 on(1,3), G_+=3/2 has two-three norm one; the useful strict
quantity can lie in another component. On the two singular
full-algebra examples of
[[theory/g0_cycles/L2968_full_phase_algebra_cofactors/_index|L2968]],
the positive-component norms are243/80 and583443/53248, with
cores1/5 and2401/13. The retained words are

    (1,1,3,1,1,2,1,1,3,1,1,4),
    (1,1,1,1,4,1,1,1,1,3,1,1,1,1,4,1,1,1,1,5).

All components remain available; choosing one cannot silently erase
another component's useful denominator.

## An open block pays its actual endpoint seam

For k consecutive actual odd rows of total a, form the analogous
F_block,G_block in X^k=2^a. Direct telescoping gives

    (X-mu)G_block=cF_block+X(x_0-x_k).

Before normalizing by X^(k-1), the seam is2^a(x_0-x_k).
It is an actual label difference, not a free error term. For the
retained485/306 depth-one profile, the declared41-row odd windows
starting at phases1 and44 both have total65. Omitting the seam
would give apparent norms

    12566320190440309/420491770248316829,
    94824925425144931/420491770248316829.

Including the actual seam instead gives two-three norms with
log_2 values455.79954... and456.14926.... Literal q^41-clearing
restores the floor, as do all native ordinary block controls.
This refutes the uncharged open-block renormalization, not every
coupling of blocks. A credible repair must combine their actual
seams before taking norms.

## Joint endpoint lattice

For two equal-total actual blocks put b=2^a,u=3^k,d=b-u,h=b+u.
Their affine equations are

    b y-u x=cS1,  b x-u y=cS2.

Consequently

    U=x+y=c(S1+S2)/d, V=y-x=c(S1-S2)/h,
    d x+b V=cS1, d x-u V=cS2.

Because d and h are odd and a common divisor divides both2b and2u,
gcd(d,h)=1. Ordinary odd endpoints are equivalent to U,V being
even integers and U-V congruent to2 modulo4. This last congruence
is the index-two parity charge; U,V merely integral is insufficient.
For unequal blocks, the integer endpoint matrix has Smith invariants
1 and the full closing defect, since its entries contain coprime
powers of two and three. Changing coordinates alone adds no new
independent closing divisibility.

The two real-charge controls from
[[theory/g0_cycles/L2975_two_ended_real_charge_cover/_index|L2975's failed real supplier]]
still have nonintegral endpoint gaps under these exact equations.
A separate general positive-word collision has

    (a,k)=(12,7), h=6283,
    w1=(3,3,1,1,1,1,2), S1=16177,
    w2=(1,1,1,3,2,1,3), S2=3611,
    S1-S2=2h.

The concatenation is primitive and positive, with endpoints
7985/1909 and11803/1909 and integer gap two. Its first endpoint
is not the source minimum, its word is not asserted to be ballot,
and the sum condition fails. This refutes only an arbitrary positive block or sign-free no-collision law. It does not refute a
ballot/common-minimum repair.

The exact numerator recursion is
S(w)=3^(k-1)+2^e0 S(tail). Thus numerator differences propagate
as2^e S(tail1)-2^f S(tail2), with no prescribed sign. A theorem
making the full joint integer charges incompatible at the same
ordinary unit minimum remains open. The finite ballot no-collision
census and its real relaxation do not provide that theorem.

## Limits of two other proposed obstructions

A Parseval mean-square bound does not imply the corresponding lower
bound on mean absolute value. If each residue modulo D occurs
once, the character sums are D at the trivial character and zero
elsewhere. Their mean absolute value is one, not sqrt(D), although
Parseval holds exactly. This counterexample refutes that inference,
not all character-counting methods.

No proof is supplied that a full field norm is the only expression
independent of the source minimum. Already (theta^A-3)G=cF is
such an expression; its usefulness still needs a quantitative bound.
The open uniform source-selection problem cannot be replaced by an
unsupported exclusivity assertion.
