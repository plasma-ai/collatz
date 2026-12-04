---
name: theory/models_computation/L9600_full_affine_word_transfer/_proof
title: "Proof of L9600"
desc: "Cancellation of the entire source divisor proves full target divisibility; reduced-denominator arithmetic identifies exactly when native scaling transfers unit integrality."
created: 2026-10-28T18:40:00Z
updated: 2026-10-28T18:40:00Z
---

# Proof of L9600

For a word w of length p with k ones at positions i_j, counted from
zero in temporal order, write

    S(w)=sum_j 3^(k-1-j)2^i_j, D(w)=2^p-3^k.

Its affine composition at offset s is (3^k x+sS(w))/2^p.
A positive fixed point has k>=1 and D(w)>0. The divisor is coprime
to 6. The normalized fixed point is X=S(w)/D(w).

## Full divisibility and literal parities

Assume S_w=DX. The supplied identity gives, after cancellation of D,

    C S_v=D_v(A X+B).

Since gcd(C,D_v)=1, D_v divides S_v. At native offset s, substitute
sS_w=Dn and multiply the original identity by s to obtain

    C sS_v=D_v(A n+sB).

The same cancellation proves D_v divides sS_v. This pays the whole
target divisor, including any part absent from D.

Starting at this integral fixed point, any prescribed prefix produces
a dyadic rational. The same phase is the fixed point of a rotation
of v, with odd denominator dividing D_v. It is therefore integral.
At offset s odd, an even-letter division by 2 is integral only for an
even current label; an odd-letter operation (3x+s)/2 is integral only
for an odd label. Every literal native parity and phase follows.
Positivity comes from the positive word fixed point and its positive
branches. There is no omitted local parity payment.

## Reduced denominators

Let X=a/d in lowest terms. Then gcd(d,6)=1 and

    Z=(A a+B d)/(C d),
    gcd(A a+B d,d)=gcd(A,d).

The target word has reduced denominator coprime to 6. If C is
6-smooth, its factors therefore cancel, leaving exactly
d/gcd(A,d). For slope plus or minus 2^a3^b and additive term in
Z[1/6], choose a common 6-smooth clearing denominator C. The
resulting integral A is also 6-smooth up to sign, hence coprime to d.
The reduced denominator is preserved.

This argument uses only the fixed-word identities. Equal densities
are unnecessary. For equal densities an affine relation between
fixed points also gives the familiar conjugacy of the affine return
maps, since the two compositions have equal slopes and agree at the
fixed point. That conjugacy likewise supplies no target existence.

## Prefix and terminal specializations

Choose an integral b and e>=0 and start at Y=(X-b)/2^e. If a literal
target prefix u of length t with h ones leads to Z, then

    C=2^(e+t), A=3^h, B=2^e S(u)-3^h b,
    Z=(A X+B)/C.

If Z closes the word v, the theorem applies to its entire divisor.
For a pure return u is empty and

    2^e D S_v=D_v(S_w-bD).

If the prefix instead reaches the terminal odd label 1, then

    3^h S_w=D(2^(e+t)-2^e S(u)+3^h b).

Thus D|S_w. A nonunit reduced denominator excludes that terminal hit;
the unit denominator does not. This is a necessary equation for the
specified hit, not a converse asserting termination of an arbitrary
integral source.

## Exact limits of the hypotheses

An unrestricted rational coefficient does not transfer integrality.
For w=101010 and v=111000, both divisors are 37 and

    X=1, Z=19/37=X-18/37.

At offset 37 both cycles are native integral; at unit offset the
target is not. The source here is terminal, so this only refutes an
unrestricted transfer assertion, not a qualified descent theorem.

A different-density word identity can pay a large new cofactor. Take

    w=1000, v=111100111111011011010000,
    D=13, S_w=1,
    D_v=2428309=13*186793, S_v=24469883=131*186793.

Then S_v=(D_v/13)(S_w+10D), so Z=X+10, and the type determinant
4*15-24*1 is 36. This is a native calibration at offset 13, not a
height descent. The cofactor is supplied by the exact word identity;
its size is not a prohibition on such identities.
