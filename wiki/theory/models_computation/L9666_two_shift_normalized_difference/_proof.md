---
name: theory/models_computation/L9666_two_shift_normalized_difference/_proof
desc: "Bezout attainment gives exact minimum 2 gcd(N,D)/D across both normalized shifts."
tags: []
sources: []
created: 2026-10-29T01:25:00Z
updated: 2026-10-29T01:25:00Z
---

# theory/models_computation/L9666_two_shift_normalized_difference/_proof

***

## What unlimited two-shift mixing actually proves

Assume N!=+-D. Write N-D=S_-H_- and N+D=S_+H_+. Then

    gcd(H_-,H_+)=gcd(N,D)=g.

The minimum nonzero literal difference between normalized images from the
two entire shift families is exactly 2g/D. This supplies no new forcing of
g<D.

For the lower bound, g is prime to six and divides every normalized
numerator. Each numerator is odd, so a nonzero difference is an even
multiple of g. For attainment choose alpha H_-+beta H_+=g and
L=lcm(|H_-|,|H_+|). Set

    t_- = 2alpha + (2L/H_-)k,
    t_+ = -2beta + (2L/H_+)k,
    z_- = D+H_-t_-, z_+ = D+H_+t_+.

They are odd and differ by 2g. Choose k among 0,1,2 so neither is zero
modulo three. Such a choice exists because two forbidden residues cannot
exhaust three. The two nonzero numerators are already primitive, and their
supplied divisions use only the original S_- and S_+ factors. The parameter
bounds

    |t_-| <=2|alpha|+4L/|H_-|,
    |t_+| <=2|beta|+4L/|H_+|

give explicit raw costs, and L9665 gives all source-window costs for
the literal difference. Support is at most seven. A zero shifted
coordinate is excluded from this lemma; it is itself the integer +-1 and
does not provide a nonintegral countercase.


## Dependency and limitation

[[theory/models_computation/L9665_mixed_affine_two_fibre_constructor/_index|The mixed-family constructor]] realizes the two primitive numerators
and supplies the two literal source lifts and their cost bounds. The gcd
identity used here follows from gcd(N-D,N+D)=2g: their two-adic valuations
have minimum one, and no common factor three remains because 3 does not
divide D. Removing their smooth parts therefore leaves gcd(H_-,H_+)=g.
This exact minimum does not establish g<D on any assumed ordinary cycle.
