---
name: theory/g0_cycles/L9058_repeated_block_divisor_compression/_proof
desc: "A complete repeated-block source has a fixed resultant that bounds every ordinary positive member."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L9058_repeated_block_divisor_compression/_proof

***

For V^n the numerator is the integer geometric sum

$$N(V^n)=N(V)\frac{2^{nA(V)}-3^{nK(V)}}{D(V)}.$$

Composition gives N(UV^n)=3^(nK(V))N(U)+2^A(U)N(V^n).
Substitution proves the determinant identity, also at n=0. Since
D(W_n) is prime to 3, ordinary closure implies D(W_n)|R.

Modulo D(V), D(W_n) is 3^(nK(V))D(U), so its gcd with D(V)
is h=gcd(D(U),D(V)). Taking gcds in the determinant identity gives
gcd(D(W_n),R)=gcd(D(W_n),D(V)N(W_n)), which equals the stated
h*gcd(D(W_n)/h,N(W_n)). Shared primes cannot be discarded when h>1.

When D(V)>0, there is a first n_0 with D(W_n)>0. Thereafter

$$D(W_{n+1})=2^{A(V)}D(W_n)+3^{K(U)+nK(V)}D(V)
             >2^{A(V)}D(W_n).$$

For R!=0 this leaves the finite interval 0<D(W_n)<=|R|. If the first
positive divisor already exceeds |R|, there are no ordinary positive
members. If not, exact divisibility and the exceptional shared-prime
check give a finite remainder. For R=0 the determinant identity gives
the common point N(V)/D(V); it is ordinary exactly when D(V)|N(V).
In particular the argument retains the unit cycle and word 22.

Here (K,A,N,D)(A)=(5,7,251,-115), (K,A,N,D)(B)=(5,8,421,13),
and (K,A,N,D)(B2)=(6,10,1927,295). Rotate to U B^n and compute:

| U | n_0 | R | D(W_(n_0)) |
| --- | ---: | ---: | ---: |
| A | 13 | 51678 | 92992924274172212949676178524199 |
| B2 A | 6 | 28826280 | 420491770248316829 |
| A^2 | 25 | 19172538 | 542939245625015278363357973008429757885525097830013307982690677 |
| B2 A^2 | 19 | 13778324856 | 4483389639004442388280709442303812380810953936563989 |

All four have h=1 and D(W_(n_0))>R>0, proving the four infinite
family exclusions. The 76-letter A B^13 B2 and 141-letter A^2 B^25 B2
are members. Their exclusion does not rely on failed rational target searches.

Automatic emptiness of the finite remainder is false even for a maximal
contracting suffix: U=121,V=2 has R=34 and first positive n=2 with
D=13,N=319. Here 13 does not divide 34, and the next D is295>34,
so its finite remainder also excludes every positive member.

The identity holds for other odd multipliers and native signed forcing
with their own numerators. Exclusion uses positive unit-three word data
and the proved size or divisibility failure. Native 3x-1 and 5x+1
cycles retain D|R; they do not satisfy a false strict inequality.
No uniform choice of a bounded defect U is proved for arbitrary sources.
