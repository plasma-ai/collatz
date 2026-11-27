---
name: theory/models_computation/relational_induction/L8250_bounded_prefix_graft/_proof
desc: "A bounded native prefix joins an arbitrarily long odd ray at its first forward step."
created: 2026-10-28T03:25:00Z
updated: 2026-10-28T03:34:59Z
---

# theory/models_computation/relational_induction/L8250_bounded_prefix_graft/_proof

***

Words act from left to right under shortcut 3x+1. Let R>=2 and let u be
a positive integer with u=3 modulo 4. Put n0=2^R u-1, and impose
8n0+3=0 modulo 3^8. Define

    h=(4096n0-5025)/6561.

The guard makes h integral, since

    h+1=2^9(8n0+3)/3^8.

The quotient is positive odd. Hence O^9 is native from h and its image is
3(8n0+3)-1=8(3n0+1). Since R>=2, v2(3n0+1)=1. Exactly four
following E letters reach (3n0+1)/2=T(n0). Also n0>=3 gives
0<h<n0 directly. The actual remaining source word O^(R-1) is native,
so

    h --O^9 E^4 O^(R-1)--> 3^R u-1 = T^R(n0).

The noncommon prefix has length thirteen, and the extra ternary guard
has depth eight, independently of R. For a fixed progression in both
parameters, R=2 modulo 4374 and u=25219 modulo 26244 suffice:
4374=2*3^7 is a period of 2 modulo 3^8, and direct substitution
checks the initial residues. The first instance is
n0=100875,h=62975,R=2,u=25219.

The head joins a forward prefix of the ray. It is not an ancestor of
n0: the guard implies 3 divides n0, so the only integer inverse step
from n0 or any of its doublings is another doubling. All such ancestors
are at least n0.

There is also no fixed native word identity, valid throughout this
unbounded u-progression, taking h to a smaller own-ray member
2^(R-i)u-1, 1<=i<R. Coefficient comparison would force eight O
letters, length 12+i, and carry

    C=9121-2^(12+i).

For i>=2 this is negative, impossible for a positive-sign word. For
i=1 the required triple is (length,odd count,carry)=(13,8,929).
Its only possible input residue is 5631 modulo 8192. Decoding its
native word gives O^9 E^4, with nine O letters and carry 19171.
Thus the proposed uniform identity fails. This coefficient argument
does not exclude an accidental longer meeting for one isolated u.

Consequently a classification allowing only ancestors of n0, smaller
own-ray ancestors, and a common leading odd block omits a valid form.
A complete classification must allow a bounded prefix before the common
odd tail. This is a positive family of clauses, not complete coverage.
