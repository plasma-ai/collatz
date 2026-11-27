---
name: theory/models_computation/source_elimination/L12886_unbounded_paid_carry/_proof
title: "Normalized carry is unbounded with terminating paid inputs: proof"
desc: "Exact ordinary pairs with a terminating head have unbounded normalized synchronous carry; their sources already decrease immediately."
tags: []
sources: []
created: 2026-10-29T19:45:00Z
updated: 2026-10-29T19:45:00Z
---

# Normalized carry is unbounded with terminating paid inputs: proof

***

At equal clocks write V*X-U*Y=c with U=3^max(k,0) and
V=3^max(-k,0). Both coefficients are odd. If the next head parity is
b, the next source parity is b+c modulo 2. Substitution gives:

| Native letters source/head | New k | New c |
| --- | --- | --- |
| E/E | k | c/2 |
| O/O | k | (3c+V-U)/2 |
| O/E | k+1 | (3c+V)/(2g), g=3 if k<0, else 1 |
| E/O | k-1 | (3c-U)/(2g), g=3 if k>0, else 1 |

All divisions are exact at native integer states. The starting pair
(9p+2,p) has k=2,c=2.

For the stated construction, the elementary lifting formula gives
v3(2^J+1)=1+v3(J)=L. Thus B is a positive odd integer and
v2(B+1)=L. The paid prefix E^r O^L reaches

```text
3^L*(B+1)/2^L-1=2^J,
```

which E^J takes to 1. After every source EO pair while the head takes
EE, its multiplier gains one factor 3 and its additive term remains 2.
Since r/2=k-2, the pair after r letters is (3^k*B+2,B).

Here 3^k*B+3=3^k*(B+1)-(3^k-3), and
v2(3^k-3)=v2(3^(2^H)-1)=H+2=L. The first term has binary
valuation L as well, so their difference is divisible by 2^L.
Consequently the following L source O letters are native. At their end

```text
X=3^k*2^J+c_L,
c_L=(3^k-1)-(3/2)^L*(3^k-3).
```

The second summand is odd and the first even, proving integral odd c_L.
It is negative. Since k>=3,

```text
|c_L|/(3^k+1)
 = (3/2)^L*(3^k-3)/(3^k+1) - (3^k-1)/(3^k+1)
 > (6/7)*(3/2)^L - 1.
```

This tends to infinity. The proof uses actual ordinary positive inputs,
not arbitrary hypothetical head bits. The explicit head certificate is
part of the construction.

**Scope.** X0 is even, so its first E already decreases it. This family
refutes a global carry bound; it is not an obstruction after every valid
source-decrease exit has been taken, nor a counterexample to C. The
recurrence also exists for the control maps with their changed constants,
so its mere availability supplies no admission theorem.

[Terminal-head packet failures](terminal_packets.md) retain different
odd-source tests and their full smaller-original repair. Those failures
apply only to the specified forward policies using a distinguished head.
