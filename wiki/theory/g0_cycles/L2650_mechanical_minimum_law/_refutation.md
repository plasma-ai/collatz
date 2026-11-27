---
name: theory/g0_cycles/L2650_mechanical_minimum_law/_refutation
desc: "A forcing-coprime mechanical minimum law fails even with separated normalized integer gaps. Argument and scope."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2650_mechanical_minimum_law/_refutation

***

For a word e=(e_0,...,e_(K-1)), let A=sum e and
D=2^A-3^K. Literal means that every state is a positive odd integer
and 3x_i+b=2^e_i*x_(i+1), with cyclic indices. Distinct states make
the displayed period primitive. The retained exact words and state
vectors are in `assets/least_sources.json` of the shared evidence.

| K | A | b | m | M | q | least canonical cyclic gap |
|---:|---:|---:|---:|---:|---:|---:|
| 23 | 37 | 272927 | 2266993 | 11301811 | 9 | 20541 |
| 29 | 46 | 39409 | 6220159 | 33974129 | 14 | 418240 |
| 41 | 65 | 17021 | 8013899 | 63027601 | 29 | 538056 |

The latter two rows refute the stated law: their least gaps divided
by b exceed 10 and 31, and their normalized minima exceed 157 and
470. The first row refutes the law without normalized gap separation.
All three b are prime, all three counts are coprime, and all three
canonical successor permutations are j -> j+(A-K) modulo K.

## Exact verification of global leastness

The evidence checks every state, exponent, height, gap, permutation
and primality assertion by exact arithmetic. For each source it also
checks all integers t,n in the full finite domain

    1<=t<=K,   3^t<2^n<=(b+3)^t.

For t<K there is no common divisor of b and 2^n-3^t. At t=K the
only shared cell has n=A. The upper bound covers every positive
3x+b cycle, since its product identity is

    2^n=product_i(3+b/x_i)<=(3+b)^t.

If gcd(b,2^n-3^t)=1, the carry identity
(2^n-3^t)x_0=b*rho_e(3) implies that every x_i is b times a
positive ordinary cycle state. This follows first for x_0 and then
for every rotation of the carry; each rotated numerator is odd and
the exact rows give the asserted positive exponents.

For every 1<=t<=41 the checker verifies

    2^bit_length(3^t) * 10000^t > 30001^t.

An ordinary positive t-cycle with all states at least 10000 would
have 2^n<= (3+1/10000)^t, contradicting this inequality and
2^n>3^t. Hence its minimum is below 10000. Following every odd
start 3<=x<10000 for 41 steps finds no return; 1 is fixed. This
finite reduction proves that every ordinary cycle of period at most
41 is fixed. It therefore excludes every smaller-period 3x+b cycle
for each displayed source, regardless of its maximum.

For the remaining comparison of maxima, the checker enumerates the
entire odd-state functional graph up to the displayed M, separately
for each b. A vertex maps to the odd part of 3x+b; an edge leaving
the interval cannot belong to a cycle contained in it. Current-path
marks are distinct from completed marks, so every cycle inside the
bound is found once. Every one of (M+1)/2 odd vertices is processed.
Among all nonfixed cycles of period at most K in this graph, the
least (period,maximum) is exactly the displayed (K,M). Arithmetic
overflow is excluded before the graph runs by 3M+b<2^64.

Together, the arbitrary-maximum smaller-period reduction and the
complete finite graph prove global leastness, not only minimum within
a declared word family. Discovery searches are unnecessary once these
witnesses and their exhaustive rank checks are retained.

## Consequence and repair boundary

Shape, well separated normalized lifts and forcing-coprime lower
cells do not replace the full ordinary integer lattice. These examples
do not refute an ordinary-only source-conditioned selector or every
larger normalized-minimum threshold.

Requiring all normalized cyclic gaps to be integers is different:
their sum is Z_min/b; successive differences then give every Z_i/b
integral. Since b is odd and Z_i=2^h_i*x_i, every x_i/b is integral.
That proposed repair recovers the ordinary lattice itself.
