---
name: theory/models_computation/L8421_denominator_thirteen_minimum_barrier/_proof
desc: "Finite minimum enumeration and exact denominator preservation give the rational return obstruction."
tags: []
sources: []
created: 2026-10-27T23:00:00Z
updated: 2026-10-27T23:01:52Z
---

# theory/models_computation/L8421_denominator_thirteen_minimum_barrier/_proof

The statement is [[theory/models_computation/L8421_denominator_thirteen_minimum_barrier/_index|L8421]].
This is an author-recorded proof with the finite calculation provided by
the local evidence entry point.

## Native rational convention

For x=n/q in lowest terms with q positive and odd, parity means n mod 2.
Writing the shortcut unit map in numerators gives

    n -> n/2                     if n is even,
    n -> (3n+q)/2                if n is odd.

For q coprime to six, the numerator stays coprime to q. Thus its reduced
denominator is unchanged, and these numerator dynamics have native offset q,
not offset one.

At q=13 the following numerator cycle has minimum 131:

    131,203,311,473,716,358,179,275,419,635,959,1445,
    2174,1087,1637,2462,1231,1853,2786,1393,2096,1048,524,262.

Every row is coprime to thirteen. The next row is again 131, the 24 rows
are distinct, and 15 are odd. Hence the unit rational cycle has primitive
type (24,15) and positive excess 6.

## The complete finite input range

A cycle of the same reduced denominator with smaller minimum must have
minimum numerator n with 1<=n<=130 and gcd(n,13)=1. There are exactly
120 such integers. Starting at each and iterating the native offset-13
map, the local entry point checks repetition after at most 42 transitions.
Every start repeats; the largest transient length is 28. The eventual
cycles, classified by minimum numerator, primitive period and odd count,
have these exact counts:

| Minimum | Period | Odd count | Starts reaching it |
| ---: | ---: | ---: | ---: |
| 1 | 4 | 1 | 92 |
| 131 | 24 | 15 | 26 |
| 211 | 8 | 5 | 1 |
| 259 | 8 | 5 | 1 |

The only reached cycle of minimum below 131 is (1,8,4,2), with excess
-2. If any smaller positive-excess cycle existed, starting at its own
minimum would be one of the 120 checked starts and would remain on that
cycle. This contradicts the verified classification. This argument
does not assume a period bound: the finite execution verifies repetition
for every possible smaller minimum, rather than discarding long orbits.

## Denominator preservation and its consequence

For x=n/q as in the statement,

    F(x)=[a*n+(b-a)*v*q]/(b*q).

The guard makes the square-bracket numerator divisible by b. After that
division its numerator modulo q is a*b^(-1)*n. All three factors are
units modulo q, so no prime factor of q cancels. The reduced denominator
therefore remains exactly q. This argument allows positive or negative
relative powers of two and three, arbitrary integer reference v, and
source-specific endpoint matches; the guard is always paid on the one
original numerator.

A closed chain with output odd-count/time ratio 15/24 has positive
excess. If its charts preserve reduced denominator thirteen and the
output is a positive rational unit cycle, the finite minimum theorem
prevents a strictly smaller minimum. This includes any number of source
traversals. For a chain of affine word identities returning to the same
chart, equality of slopes gives the ratio premise: writing each chart
slope as 3^r/2^h, an edge with source/output odd counts k,k' and lengths
p,p' changes (r,h) by (k'-k,p'-p). Summing around the chain gives equal
total lengths and odd counts over the chosen source traversals.

The conclusion refutes only a supplier asserted for all rational
sources of positive excess. The denominator-one case remains open.
