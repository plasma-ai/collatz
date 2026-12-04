---
name: theory/models_computation/L9591_height_multiplication_support/_proof
title: "Proof of L9591"
desc: "Repetition contributes a torsion orbit sum, and a primitive example vanishes on the y=-1 component of its height algebra."
created: 2026-10-28T09:40:00Z
updated: 2026-10-28T09:40:00Z
---

# Proof of L9591

Use [[theory/models_computation/L9586_positive_height_transport/_index|L9586]]:
p0=p/g, k0=k/g, u p0+v k0=1, with basis indexed by odd phase j,

    hbar_j=(-p0 j) mod k0,
    rbar_j=(j+u hbar_j)/k0 mod g.

In the algebra for w^a the torsion order is ag, while p0,k0,u,v stay
unchanged. Advancing one copy of w changes a position t by p and its
odd index j by k. The height k0 t-p0 j is unchanged and the torsion
u t+v j increases by g. Therefore the repeated height element is

    C=C_base sum_(h=0)^(a-1) y^(hg),
    (y^g-1)C=0.

Every multiplication FC/q preserves that annihilator. Multiplication
by y^g shifts the basis index by k with no dyadic scalar. Consequently
any image C' satisfies C'_(j+k)=C'_j. The cyclic weights of K repeat
after k entries as well. If C' is a decoded power vector, its decoded
gap sequence therefore repeats after k odd steps. Its total length is
ap, so each repeated block has length p. Its least period divides p.
This does not prevent a smaller cycle followed by repeated display.

## A primitive singular source

Set p=48,k=30,g=6,p0=8,k0=5,u=2,v=-3. For j=0,...,29 put

    a_j=(0,0,0,1,1,0)_(floor((j+1)/5) mod 6),
    hbar_j=(-8j) mod 5,
    t_j=(hbar_j+5a_j+8j)/5.

The t_j are strictly increasing integers from zero to less than 48.
Placing ones exactly there gives the word in the statement. Checking
the proper divisors of 48 shows that it is primitive. Its height
coefficient in basis j is 2^a_j. At y=-1, the six coefficients at any
fixed height residue are a cyclic shift, up to a common sign, of

    1-1+1-2+2-1=0.

Thus the height element vanishes on the quotient component
Q[x]/(x^5-2) obtained by setting y=-1. This component has dimension
five, so multiplication has rank at most 25. Exact rational elimination
in the retained evidence gives rank 25, without a numerical tolerance.

If A=3^30,Q=2^48 and S is the full affine numerator, the smallest
positive offset admitting ordinary labels is (Q-A)/gcd(Q-A,S).
It is 151470630493. The evidence reconstructs all 48 labels and their
native parities, obtaining the extrema in the statement. In particular
the minimum exceeds sixteen times the offset. Thus neither primitivity
nor a large normalized positive minimum implies invertibility. This
is an offset counterexample, not a nonterminal unit cycle.
