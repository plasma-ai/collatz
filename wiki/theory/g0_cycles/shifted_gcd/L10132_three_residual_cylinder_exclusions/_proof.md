---
name: theory/g0_cycles/shifted_gcd/L10132_three_residual_cylinder_exclusions/_proof
title: "Three complete residual cylinder exclusions"
desc: "Ten exact affine path certificates exclude three specified 90-bit cylinders; seven other first-test inputs retain their unresolved leaves."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Three complete residual cylinder exclusions

***

For S(l,a), the two ordinary cell coordinates are U=u and V=8^l*u-a.
Their physical numerators are n=14U-5 and n'=14V-5. A row is
n_next=(3n+5)/2^e, with the exact valuation e required to be 1 modulo3.
Both paths use the same ordinary u throughout.

The claimed cylinders, all with modulus 2^90, are:

| (l,a) | residue u | rejecting subcylinders |
| --- | --- | --- |
| (5,8048) | 48316505212346850350113926 | 2 |
| (5,11176) | 65892202892652735983540870 | 6 |
| (5,10472) | 80519321870048552395243684 | 2 |

The exact ten leaves are retained in evidence/assets/closed_cylinders.json.
On a leaf u=r+2^b*z the two numerators are affine ordinary functions
14*2^b*z+14r-5 and 14*8^5*2^b*z+14*(8^5*r-a)-5.
For n=A*z+C, if v2(3C+5)=e<v2(A), this is the exact exponent for
every ordinary z, and the next affine numerator is
(3A/2^e)*z+(3C+5)/2^e. Every recorded prefix uses e=1 modulo3;
its last forced exponent fails that congruence. Thus no integer on
any leaf supports both permitted paths indefinitely.

The checker verifies containment in the claimed parent, pairwise
disjointness and exact total dyadic mass 2^-90, as well as every
physical valuation and last forbidden row. Hence the leaves cover
each parent completely. This is an exclusion of these three cylinders,
not of their whole S(5,a) domains or of all remaining cylinders.

The accompanying partial-cover asset retains the complete first covers
of ten specified residual cylinders: 65927 rejection leaves, 118 leaves
at an existing consumer, and 9468 open leaves. The latter are not
discarded or treated as exclusions. Each leaf retains its dyadic input
and exact path words, with repeated exponents compressed losslessly.
All partial endpoints are reproducible from one common input.
The partial coverage and consumer interfaces are checked separately
from the ten-leaf direct proof. No conclusion about an open leaf is used.

For the longer certificates, a run of h equal exponents e is evaluated
as (3^h*n+5W)/2^(eh), where W=(3^h-2^(eh))/(3-2^e).
The checker requires eh<v2(A), an integral final constant and an odd
final constant. These conditions force every intermediate row: the
final divisibility by 2^(eh), reduced successively modulo 2^e, first
forces each earlier quotient to be integral. Every intermediate quotient
except the last must be odd because the next numerator 3n+5 is divisible
by 2^e; the last is odd by the explicit check. Therefore every row has
exact exponent e. This proves the run-length replay is equivalent to
checking all its adjacent rows, without relying on the producer.

The partial-cover consumer list is the retained input of
[[theory/g0_cycles/shifted_gcd/L2757_higher_pair_exclusion/_index|the fifth-level subset]],
with the sibling interface of L2766 and terminal rules of L2758.
The adjacent checker verifies membership and the exact equal-clock
signature. Those references are not required for the three direct
rejecting covers stated in this claim.
