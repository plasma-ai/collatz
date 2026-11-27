---
name: theory/g0_cycles/shifted_gcd/L2774_twisted_endpoint_height_bound/_refutation
title: "A twisted closing equation does not bound its initial height"
desc: "Author-recorded refutation of L2774."
tags: []
sources: []
created: "2026-10-27T23:55:44Z"
updated: 2026-10-28T00:02:01Z
---

# A twisted closing equation does not bound its initial height

***

Use the 33-row prefix

    P=(1,4,1,4,1,1,4,1,1,1,7,4,4,7,1,4,4,1,1,1,1,1,1,1,1,4,1,1,1,22,1,1,1),

followed by 163 copies of exponent four and 763 copies of exponent one.
Write its affine map as (3^j*u+c)/2^E, and solve

    (2^(E+15)-3^j)u = 8048*2^E+c.

The exact fraction and both retained paired prefixes are in
`relaxed_height_witness.json`. Direct rational replay gives j=959,
E=1505, 2^436<u<2^437 and 26<min U_i<27. Its denominator is odd and
not one; all physical valuations have their stated values. It also lies
in the retained input cylinder
291321019238786405348844678 modulo 2^90, with the corresponding high
prefix positive and greater than 26. The replay proves

    u > 959*3^152 > 959*exp(152).

The final inequality uses exp(1)<3. Since E+15=1520, this contradicts
the proposed bound. The extra paired-prefix conditions therefore do not
rescue that bound either. This is a rational countermodel, not an ordinary
countercycle and not a refutation of an integer-specific estimate.

The error is to transfer a bound on the minimum of a segment to its initial
endpoint. For a strict twisted crossing in physical coordinates,
n_j=8^l*n_0+b with b=5(8^l-1)-14a>0. The actual product identity gives

    (E+3l)ln2-j ln3
      = sum_(i<j) ln(1+5/(3n_i)) - ln(1+b/(8^l*n_0))
      < 5j/(3 min_(i<j) n_i).

A positive lower bound on the left controls the segment minimum. The
initial endpoint can be much larger because of the descending block.
An accumulated forcing term cannot be discarded from the affine closure.

An exact arithmetic repair for the prefix/run family is retained in the
research account. It uses the full odd closing divisor and proves this
countermodel nonintegral. Extending it to unrestricted return words remains
open; this refutation does not close that route.
