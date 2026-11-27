---
name: theory/g1_tower/L12569_normal_certificate_information_ceiling/_refutation
desc: |
  A proposed normal-certificate information ceiling, including all quantifiers, costs and scope limitations.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T21:08:21Z
---

# theory/g1_tower/L12569_normal_certificate_information_ceiling/_refutation

***

Take m=33, N=64, and the literal prefix of the repeating parity word
0111 through all deposits with odd index below N. Its complete deposits
are c_(3j)=2^j. A finite prefix can be followed by unit even blocks and
odd runs tending to infinity; the resulting formal word has H1 and
finite real mass. The finite alteration does not affect either property.
No ordinary positive realization of that infinite word is asserted.

The integral form

    A(z,X)=(1-2z^3)X-1

has contact at least N with this prefix, fits all native caps, has actual
maximum z-degree D=3, X-degree e=1, and full weighted norm 70/27.
For EVERY integer C,

    27 A(2/3,-C) = -27-11C != 0.

For each positive integer realizing the prefix, the original source
congruence gives 2^64 dividing this nonzero ordinary integer. It follows
both that C>=2^64/70 from the full coefficient bound, and, more sharply,

    |C| >= (2^64-27)/11 > 2^16.

Thus the proposed ceiling B(A)<=2^((m-1)/2)=2^16 is false.
The minimal-denominator and actual-X-degree costs are both retained.
The literal prefix through index 63 has even clock 22 and total length
86. Its least positive compatible C is

    (-27/11) modulo 2^86 = 21101250669637163776689615.

[[theory/g1_tower/L12568_paid_endpoint_certificates/_index|The periodic-prefix replay]]
checks these exact coefficients, norm, precision and residue. The displayed
counterexample uses no computed minimum or asymptotic extrapolation.

This refutes the stated information ceiling, not L527. Finite-prefix
locality still gives ordinary-realizer lower bounds; it does not prohibit
an estimate using compatible H1 structure at unbounded orders. The
constant in an actual-source asymptotic estimate can depend on the ONE
integer C. Replacing that C at each order invalidates the intended consumer.
