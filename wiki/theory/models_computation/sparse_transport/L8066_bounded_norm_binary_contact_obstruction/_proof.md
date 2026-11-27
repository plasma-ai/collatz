---
name: theory/models_computation/sparse_transport/L8066_bounded_norm_binary_contact_obstruction/_proof
title: "L8066: A fixed denominator norm cannot cover all binary words \u2014 proof"
desc: "Finite-prefix counting produces binary words with no bounded-norm contact at every sufficiently large order; it makes no infinite integer realization claim."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T15:40:31Z
---

# L8066: A fixed denominator norm cannot cover all binary words — proof

***

[[theory/models_computation/sparse_transport/L8060_mixed_renewal_source_diagonal/_index|L8060 supplies only the finite positive original realization; the counting obstruction is self-contained]].

More generally, fix any finite H. There are at most
(2D+3)^H integer polynomials of degree at most D and norm at most H: encode
one by at most H signed unit monomials, padded by zero tokens. For any
nonzero such Q, the r equations at indices D+1,...,D+r determine r
successive binary coefficients, at most one choice for each, after the
other coefficients have been fixed. Use the first nonzero coefficient of
Q to order these determinations; a vanishing constant term causes no
problem. Thus at most a fraction 2^-r of binary prefixes can have that
contact with this Q.

For D=2r the union bound is at most (4r+3)^H 2^-r. Its tail sum converges.
Choose a starting index where that tail sum is below one, apply the finite
prefix counts, and take an infinite path in the resulting binary prefix
tree. It avoids all these bounded-norm forms for every sufficiently large
r. This is an existence argument about words, not a density argument
discarding any positive source.

The small exact first test used degree<=16, order>=25 and ||Q||_1<=3,
the short-form degree/contact ratio at r=8.
The word

    1100110011100010110101110

has no such form, after checking all 3,553 primitive sign-normalized Q.
Its complete positive original and unchanged companion were also
constructed. Every finite prefix in the counting obstruction remains
literally realizable. No one positive integer is claimed to realize the
infinite counterword. Therefore the conclusion refutes a generic-word
fixed-norm supplier, not a supplier using additional arithmetic of actual
infinite integer continuations.


## Verification scope

This is a complete author argument for the stated scope. Exact finite tests check the displayed identities and retained witnesses; they do not extrapolate to unproved continuations. No independent verification tier is claimed.
