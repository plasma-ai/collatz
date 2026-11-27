---
name: research/g0_cycles/trace_integrality/cofactor_slices/amplitudes
desc: "Partition-forcing amplitudes give full cut admission and block bounds; binary returns and rank exceptions leave ordinary cut selection open."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/trace_integrality/cofactor_slices/amplitudes

***

Let m>=3 be an odd integer and b an odd integer. Let one positive odd integer
cycle satisfy
`m*x_i+b=2^e_i*x_(i+1)`, with positive letters e, length K, total A and
D=2^A-m^K. For each cyclic start s and a set T of positions, U_T^(s)
denotes its partial carry. Every term has the same positive weight as in
the complete carry, but only positions in T are included. Put

```text
kappa^T_s=b*U_T^(s)/D.
```

The actual source rows imply

```text
x_s=kappa^S_s+kappa^(S^c)_s,
2^e_s*kappa^T_(s+1)=m*kappa^T_s+b*1_T(s).
```

These are partition-forcing amplitudes. They are not automatically the
coefficients on separate phase-shift orbits of a signed source transport.
When such a representation is required, the
[[research/g0_cycles/trace_integrality/cofactor_slices/algebra|full rational source-support condition]]
must also be imposed, including at singular sources.

## Cut recombination and full admission

Take a nonempty proper S and anchor outside it. A height z changes letters to
`v_i=e_i+z*(1_S(i+1)-1_S(i))`. Require all v_i>=1. The unique rational
target is

```text
y_s=2^z*kappa^S_s+kappa^(S^c)_s,       s outside S,
y_s=kappa^S_s+2^(-z)*kappa^(S^c)_s,    s inside S.
```

At the anchor this follows by changing the carry from rho to
rho+(2^z-1)U_S. Reanchoring proves the other rows. Its exact admission is

```text
|D| divides (2^abs(z)-1)*b*U_S,
equivalently |D|/g divides U_S,
g=gcd(|D|, |b|*(2^abs(z)-1)).
```

For negative z the omitted power of two is a unit modulo D. One integral
target state propagates: the recurrence makes the next one dyadic, whereas
its periodic carry has odd denominator dividing D. Thus all are integers
and, by positive letters, odd. This uses the whole modulus, not separate
prime conditions.

The cut also has a boundary form. With source prefixes S_i define
`phi_i=m^(K-i)*2^S_i*x_i`, including its wrapped endpoint. Directly from
the source rows, `phi_(i+1)-phi_i=b*w_i`, where
`w_i=m^(K-1-i)*2^S_i`. Hence b*U_S is the sum of phi_q-phi_p over the
maximal intervals [p,q) of S. The full admission test is consequently a
condition on those boundary states, without losing any source prime power.

## Sign-corrected block bound

Positivity of the source gives b/D>0. Under admission the positive integers
to use are

```text
k_s=g*U_S^(s)/|D|,
k'_s=g*U_(S^c)^(s)/|D|,
x_s=|b|*(k_s+k'_s)/g.
```

Both are integral. For the complement, use source admission D|b*rho and
gcd(|D|,|b|)|g, so that |D|/g also divides rho. The signed normalization
g*U/D would be wrong for b,D<0: on the (5,7) cycle of 3x-1, with word
(1,2), S={1}, D=-1 and g=1, its two values at zero are -2 and -3.

Suppose an S run has length L and ends at s, and the following complementary
run has exponent total N. The homogeneous recurrences give

```text
m^L divides k'_s,       2^N divides k_s,
x_s >= |b|*(m^L+2^N)/g.
```

For an ordinary source with g=1 and maximum M this implies
L<log_3 M and N<log_2 M. If S has r cyclic intervals, summing the bounds
for its runs and complementary runs gives K<2r log_3 M. This does not
exclude every few-interval cut: substituting the available exponential
state bound still permits r=2 asymptotically.

The stronger
[[theory/g0_cycles/L2661_unit_gcd_interval_cut_exclusion/_index|single-interval exclusion]]
uses the two boundary inequalities, all positive words in five exceptional
density cells, and L328's effective tail. It holds for g=1, including
ordinary heights abs(z)=1 or 2 because D is prime to three. No all-length
claim for g>1 is established.

## Maximum and original primitive rank are different tests

The two partial amplitudes are positive. For z>0, outside states increase
strictly and inside states decrease strictly; the signs reverse for z<0.
The maximum is a convex function of z. Admitted heights nearest its real
minimizer can decide maximum decrease, but do not decide primitive rank.

An exact counterexample to that stronger criterion is

```text
m=3, b=295, e=(2,1,2,1,2,2), S={1,2,5}.
```

The only nonzero literal heights are -1 and 1, both admitted:

| z | Word | States | Primitive rank |
| --- | --- | --- | --- |
| -1 | (1,1,3) repeated | (1121,1829,2891) repeated | (3,2891) |
| 0 | (2,1,2,1,2,2) | (1519,1213,1967,1549,2471,1927) | (6,2471) |
| 1 | (3,1,1,1,3,1) | (2315,905,1505,2405,3755,1445) | (6,3755) |

No height lowers the maximum, but z=-1 lowers rank. For a primitive source
and each proper divisor t of K, the equations v_i(z)=v_(i+t)(z) are affine
and have at most one common height, since the source at z=0 is not
t-periodic. Check all these heights separately. The
[[research/g0_cycles/trace_integrality/cofactor_slices/slices|complete slice decoder]]
keeps this proper-period obligation rather than replacing it by a maximum
test.

## Actual integer binary returns

At g=1 and ordinary forcing, an admitted split has integer
0<=kappa_i<=x_i. Its forcing bit is fixed by parity. Thus it is exactly a
periodic point of the source-conditioned partial maps

```text
G_i(n)=(3*n+(n mod 2))/2^e_i,
defined only when the quotient is an integer.
```

The complete composition on 0<=n<=x_0 has two trivial returns, 0 and x_0.
Further returns are exactly the nontrivial integral binary forcing subsets.
They still need a literal cut height and original-rank decrease.

More generally, for m>=3 and b=1 or -1, the corresponding map
`(m*n+b*(n mod 2))/2^e_i` is strictly increasing on its domain: its numerator
increases by at least m-1 between consecutive integers. The full composition
is a strictly increasing partial map, so it has no nontrivial finite cycles.
A return after any number of source-schedule repetitions is already a return
after one schedule. This excludes repetition as a supplier of *new integral
binary amplitudes*; it says nothing about fractional amplitudes for g>1.

The exact test compares all subsets with all integer starting values on the
thirteen retained sources and the ordinary fixed source, and checks two and
three schedule copies. The five-map cycles through 13 and 17 and the minus
cycle through 17 have only the two trivial returns; the minus (5,7) cycle
has four; the positive b=2617 source has 104. No tested source gains a return
on repetition, but only the unit-forcing cases have the uniform proof above.

The simple ordinary split kappa_i=(x_i-1)/2 has forcing
`2^e_i*kappa_(i+1)-3*kappa_i=2-2^(e_i-1)`. On the actual ordinary row
5 -> 1, e=4, this is -6, not a bit. Restricting to letters {1,2} repairs
the bit condition, but its height-minus-one cut is just the one-step rotation
of the original source and supplies no descent.

**Standing and remaining input.** These arguments and finite controls are
author-recorded. Source admission supplies one full-D zero, not an additional
proper subset zero aligned with a rank-decreasing height. Ordinary cut
existence remains open. The
[[research/g0_cycles/trace_integrality/cofactor_slices/projection|multilevel cofactor repair]]
allows a different construction when no such binary split is supplied.
