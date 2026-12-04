---
name: research/spine_potential/reachable_pair_potential/boundary_counts/forest
desc: "Exact first-exit pair births define an unproved summable bank; a concrete infinite family rules out a constant insertion budget."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/spine_potential/reachable_pair_potential/boundary_counts/forest

***

## Finite source trees and the conditional consumer

On [1,N], keep x->T(x) exactly when T(x)<=N. A component is either
closed with a directed cycle, or open with one outgoing root p in
W_N. Let F_p(N) be its number of original positive sources. Then
sum F_p<=N, and S(N)=sum F_p^2 counts ordered original pairs in
the same open component. Every path is bounded by this finite
physical interval; no global convergence assumption is needed.

For a fixed divergent anchor a, take its first-exit predecessor p_N.
Every ancestor that reaches a while remaining in [1,N] then reaches
p_N before exiting, so F_p_N(N)>=pi*_a(N). Consequently a bound
S(N)<=C N^(8/5) would contradict confined thickness
pi*_a(N)>=c_a N^gamma for gamma>4/5. The
[[theory/g2_divergence/b1/L83_asymptotic_size_floor/_index|L83(c) interface records the contextual printed-index reading and numerical LP provenance]];
these qualifications remain. Theorem 6.1's unconfined count does not
settle this confined premise. This route has two open inputs, not a
hidden import of a time or height bound.

Exact finite component witnesses are:

| N=2^k, k | escaping sources | S(N) | max F_p | its p | least source in that tree | greatest depth to p |
| --- | --- | --- | --- | --- | --- | --- |
| 12 | 2496 | 1092832 | 1041 | 3077 | 27 | 76 |
| 16 | 26945 | 1110361 | 723 | 49481 | 703 | 87 |
| 18 | 106059 | 3826037 | 1127 | 252233 | 1819 | 80 |
| 20 | 423768 | 15289124 | 1748 | 708587 | 4255 | 78 |
| 22 | 1698232 | 66355404 | 3262 | 3211973 | 13551 | 117 |

## Exact charges and a candidate bank

[[theory/models_computation/pair_trace/L7845_first_exit_pair_activation_bank/_index|L7845 gives the complete pair accounting]].
Insert the next integer n. If its resulting component remains open,
let a,b be its distinct old component sizes, padding with zero. The
new pair charge is Q_n=1+2(a+b)+2ab. If it closes a component, put
Q_n=0 and let A_n be the sum of squared old open component sizes
absorbed. Count repeated old components only once. Exactly,

    S(n)-S(n-1)=Q_n-A_n.

Original pairs activate at most once. A closed component cannot reopen.
For B_j=sum_(2^j<=n<2^(j+1))Q_n, the candidate is

    K=sum_(j>=0) 2^(-floor(8j/5)) B_j < infinity.       [GAP BANK]

If this series converges, L7845 proves S(N)<=K N^(8/5).
The bank pays every activation, even pairs absorbed before the final
boundary. Thus it is a stronger sufficient construction than an
endpoint moment bound; no converse is asserted. It has no logarithmic
time cutoff. Its finite exact first tests retain both terms of Q_n:

| j | B_j | unary part | binary part |
| --- | --- | --- | --- |
| 11 | 857076 | 381232 | 475844 |
| 12 | 319191 | 180263 | 138928 |
| 15 | 1092189 | 535863 | 556326 |
| 19 | 17961419 | 9295415 | 8666004 |

The partial weighted sum through j=19 is exactly
22596944131/1073741824. Block j=12 absorbs 1380974 old pairs;
ignoring that absorption would confuse positive variation with the
final moment. These finite values prove no infinite summability.

## Failed closures and the surviving arithmetic

A scalar tree supersolution V(x)=C_N*x^beta, C_N>0, would require
V(41)>=1+V(82)+V(27) in the escaping component of [1,82]:
41,62,31,47,71,107. But 2^beta+(27/41)^beta>1 for every real
beta: for nonnegative beta the first term is at least one, and for
negative beta the second exceeds one. This refutes that scalar class.

The root potential Psi_s(N)=sum |C|^2/root(C)^s is nonlocal. Its
old root weights decrease whenever roots increase, but a fixed
budget C/N^s per insertion still fails.
[[theory/models_computation/pair_trace/L7846_unbounded_first_exit_insertion_charge/_index|L7846 supplies an infinite escaping-tree counterexample]]:
at n_h=2(4*3^h-1), one new source joins an open component of size
b_h>=h+2 without changing its root, giving Q_(n_h)=2b_h+1.
The sparse exact sizes for h=1,7,11,14 are respectively 6,274,2264,1641.
This refutes the fixed insertion bank, not the full series K.

The remaining binary arithmetic is precise. A binary merger can
occur only at n=6t+2, joining the old vertex u=n/2=3t+1 and the
old outgoing root v=(2n-1)/3=4t+1. They satisfy

    4u-3v=1.

The component containing u must have a different first-exit root and
stay open after n is inserted. If the old components already coincide,
insertion instead closes a cycle and contributes to A_n. The product
2ab therefore couples two actual guarded components at the same
physical boundary. They cannot be sampled as independent inverse trees.
The unary part 1+2(a+b) must also be paid.

A sufficient next estimate bounds the dyadic sum of both terms by
C*2^((8/5-eta)j), eta>0, or another summable weighted bound. The
separate columns above are first tests of that estimate. The early
inverse-block theorem supplies no such result: acyclicity only bounds
depth by N, and substituting it into 2^(8t/15) loses every power saving.
Truncating at log N would omit the deep confined components at issue.

Connectivity and pair uniqueness alone give sum_(n<=N)Q_n<=N^2,
which is insufficient. For V(x)=x+1 there is one open component
of size N and Q_n=2n-1, so the bank diverges for s=8/5. This
refutes only a generic combinatorial closure; the coupled three-map
arithmetic and the common physical guard remain available.

## Controls and meaning

The direct pair-set audit checks every boundary through 255 for
3x+1, 3x-1, 5x+1 and U(x)=2x+1. It preserves their ordinary
cycles as closed components. Further control forests are computed
through 2^20 and control growing-boundary runs through 2^16-1.
No five-map divergence or uniform control estimate is inferred.

For U(x)=2x+1, Q_n=1+2*nu_2(n+1)-2*1_(n+1 is a power of two),
so B_j=3*2^j-2 and K is finite although every orbit diverges.
The subtraction excludes source zero. This growing ray has only
finitely many predecessors of a fixed anchor and fails the required
thickness premise. Strict loss or a finite bank alone proves no
no-divergence statement.

The [[research/spine_potential/reachable_pair_potential/boundary_counts/evidence/_index|exact evidence recomputes the tables, full guards and controls]].
The counting route uses original integer labels; it does not replace
the fixed inverse-square measure in the paid trace construction.
The 19/56 overlap, successful 386 singleton and persistent n,3n+1
pair are kept in the accompanying path checks. All standing is
author-recorded. The surviving task is a uniform arithmetic bound
on the coupled component sizes, together with the qualified confined
thickness interface; neither is claimed here.
