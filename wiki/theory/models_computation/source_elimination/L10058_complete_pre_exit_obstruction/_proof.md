---
name: theory/models_computation/source_elimination/L10058_complete_pre_exit_obstruction/_proof
desc: "Source 603 has no meeting with any smaller-rank positive original before its actual binary-language exit; its first possible payment is its rank drop at clock 14."
tags: []
sources: []
created: 2026-10-28T20:13:47Z
updated: 2026-10-28T20:13:47Z
---

# theory/models_computation/source_elimination/L10058_complete_pre_exit_obstruction/_proof

***

For a positive integer n let u be its odd part and factor
u+1=2^a*3^b*w, where a>=1 and gcd(w,6)=1. Then
rho(n)=2^(a+b)*w. All possible canonical ranks are positive even integers
prime to 3. For any such Q=2^j*w, its entire positive odd fiber is

\[
\{2^a3^{j-a}w-1:1\le a\le j\}.
\]

Indeed a+b=j is necessary and sufficient, and the factorization is unique.
Thus every odd original of rank below 604 occurs exactly once in the
finite union over even Q<604 with 3 not dividing Q.

The executable check enumerates that union, verifies each full rank, and
finds 400 heads. It follows each head under the literal shortcut map,
retaining every value through the first repeat. Every repeat is verified
to close the 1--2 cycle. The largest stored donor clock is 91. The safety
cap cannot certify a head; reaching it without closure fails the check.
Therefore the union of these stored values contains every future value
of every eligible odd head, at every donor clock.

The source trajectory and its ranks are exactly:

| t | T^t(603) | rho(T^t(603)) |
| ---: | ---: | ---: |
| 0 | 603 | 604 |
| 1 | 905 | 604 |
| 2 | 1358 | 680 |
| 3 | 679 | 680 |
| 4 | 1019 | 680 |
| 5 | 1529 | 680 |
| 6 | 2294 | 1148 |
| 7 | 1147 | 1148 |
| 8 | 1721 | 1148 |
| 9 | 2582 | 1292 |
| 10 | 1291 | 1292 |
| 11 | 1937 | 1292 |
| 12 | 2906 | 1454 |
| 13 | 1453 | 1454 |
| 14 | 2180 | 364 |

The finite set intersection finds none of source clocks 0 through 13 in
any eligible odd head's full future.

To include an arbitrary positive even donor m=2^h*u, before clock h its
values are even aliases of u, all of rank rho(u)<604. None equals a
listed source point of rank at least 604. From clock h onward, its future
is already included in the odd-head union. This handles all even donors
and all independent physical clocks, without a bound on h.

The source's first seven bits form A=1101110. Its next five bits 11011
are a prefix of A, but bit 12 is 0 where that block requires 1. Thus its
maximal allowed prefix has length 12. The donor exclusion extends through
clock 13. At clock 14 the same source is 2180, whose odd part is 545;
546=2*3*7*13 gives rank 364. The head 2180 itself is an eligible donor
at donor clock zero, so the first possible payment is exactly source
clock 14. No favorable replacement source is used.

This refutes the universal pre-exit payment policy only. It is neither a
counterexample to Collatz nor an infinite positive GE survivor. The proof
allows later actual cuts and words chosen using the actual exit.
