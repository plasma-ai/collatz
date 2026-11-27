---
name: research/g0_cycles/phase_sensitive_cycle_counting/integer_windows
desc: "Canonical windows become actual integer cylinders; a compact displacement band gives an exact signed transfer whose strict zero bound remains open."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# research/g0_cycles/phase_sensitive_cycle_counting/integer_windows

***

## Quarter-window runs retain adjacent dependence

For \(N\ge3\) and \(1\le k\le N\), put \(B_0=2^{N-2}\) and let \(r_i\) be the canonical
representative of \(\rho(\sigma^i w)/D\) modulo \(2^N\).
[[theory/g0_cycles/L1145_canonical_window_transfer/_index|L1145]] identifies
the event \(r_0,\ldots,r_{k-1}<B_0\) with actual integer starts
\(a\in[0,B_0)\) whose first \(N\) parities are \(w\), whose first \(k\)
states are below \(B_0\), and whose next \(k-1\) parities repeat the
first \(k-1\) cyclic parities. The wrap condition is essential.

For \(v=w\,w_0\cdots w_{k-2}\) of length \(L=N+k-1\), let \(s_j,\rho_j\)
denote its prefix weight and numerator. Define

\[
a_v=[-\rho_L3^{-s_L}]_{2^L},\qquad
C_v=\max\!\left(0,\min_{0\le j<k}
\left\lceil\frac{2^jB_0-\rho_j}{3^{s_j}}\right\rceil\right).
\]

The exact cylinder contribution is \(1_{a_v<C_v}\).
Its interval contains at most one candidate since \(C_v\le B_0<2^L\).
Thus the discrepancy in a volume replacement is explicitly

\[
E_k=\sum_w\left(1_{a_v<C_v}-C_v/2^L\right).
\]

No useful uniform bound on \(E_k\) is proved. Local pairing of the two
parity extensions does not supply a fair-half estimate inside an interval
that already contains at most one candidate.

The complete \((27,17)\) quarter-window calculation gives:

| Number \(k\) of consecutive states | Size constraints only | Size and cyclic consistency |
| --- | ---: | ---: |
| 1 | 2108510 | 2108510 |
| 2 | 1665635 | 832507 |
| 3 | 1484115 | 370959 |
| 4 | 1375480 | 171937 |
| 5 | 1271925 | 79465 |
| 6 | 1205971 | 37537 |
| 7 | 1143997 | 17678 |

Among the first-window starts, 780718 are even and 1327792 are odd.
All the even starts pass the next size test and 390325 pass consistency.
For the odd starts, 884917 pass size and 442182 pass consistency.
These are consequences of the actual integer transfer, not independent
residue bits. At \(k=4\), dividing the size count by \(2^3\) gives
171935, below the true count 171937; even that upper estimate is false.
The evidence recomputes every start below \(2^{25}\) and checks 8184
small-word cylinder instances separately.

## A smaller exact return band

Use the height window

\[
B=\left\lfloor\frac{2^{N-K}(3^K-2^K)}D\right\rfloor+1,\quad
R=\lfloor(3/2)^K\rfloor-1,\quad J=\lceil\log_2(R+1)\rceil.
\]

Take \(J=0\) for \(R=0\). For every positive integer start \(a<B\)
whose first \(N\) parities have weight \(K\),
\[
\delta(a)=T^N(a)-a=\frac{\rho(w)-Da}{2^N},\qquad
|\delta(a)|\le R,\qquad
2^J\mid\delta(a)\ \Longleftrightarrow\ \delta(a)=0.
\]
The endpoint is also below \(B\).
[[theory/g0_cycles/L1148_compact_return_window/_proof|The proof]] uses
the elementary numerator bound and literal unit forcing; it needs no
logarithmic forms estimate. The endpoint counts
\(C_j=\#\{a:2^j\mid\delta(a)\}\) are:

| \((N,K)\) | \(B\) | \(R\) | \(C_0,\ldots,C_J\) |
| --- | ---: | ---: | --- |
| (8,5) | 130 | 6 | 23, 9, 5, 0 |
| (13,8) | 124 | 24 | 4, 2, 0, 0, 0, 0 |
| (16,10) | 573 | 56 | 84, 40, 18, 10, 5, 2, 0 |
| (21,13) | 808 | 193 | 98, 45, 18, 6, 4, 2, 1, 1, 0 |
| (24,15) | 3019 | 436 | 259, 122, 59, 27, 13, 5, 3, 2, 1, 0 |
| (27,17) | 26018 | 984 | 1569, 778, 399, 199, 93, 43, 20, 8, 3, 0, 0 |

At \((21,13)\), the singleton \(573\mapsto445\) has displacement
\(-128\), so two successive nonempty valuation classes have equal size.
The multistep estimate \(C_{j+l}\le2\,2^{-l}C_j\) is false:
\(j=3,l=4\) give \(1>3/4\). The necessary prefactor over subintervals
of this finite profile is \(8/3\), not a universal constant proved here.

## Bounded paths and the failed collision repair

Restrict further to
\[
S_{N,K}=\{a\in\{1,\ldots,B-1\}:
 |w(a)|_1=K,\ T^i(a)<B\ (0\le i\le N)\}.
\]
Every hypothetical integer cycle is retained at every phase.
The \(573\) path leaves this family. At \((27,17)\), its valuation
profile becomes
\[
482,235,111,48,17,7,3,1,0,0,0.
\]

If \(h(d)=\#\{a\in S_{N,K}:\delta(a)=d\}\), then
\(\sum_d h(d)(h(d)-1)<N(N-1)\) would exclude a primitive
integer cycle. The implication is valid, but its uniform premise is false.

| \((N,K)\) | Bounded paths | Ordered collisions | \(N(N-1)\) |
| --- | ---: | ---: | ---: |
| (8,5) | 8 | 18 | 56 |
| (13,8) | 0 | 0 | 156 |
| (16,10) | 30 | 32 | 240 |
| (21,13) | 44 | 6 | 420 |
| (24,15) | 111 | 48 | 552 |
| (27,17) | 482 | 652 | 702 |

Omitting intermediate height constraints gives 2480 collisions at
\((27,17)\). The restriction matters, but
[[theory/g0_cycles/L1149_bounded_path_collision_bound/_refutation|L1149's
retained witness]] at \((46,29)\) defeats it: 1198 starts in 486 groups
give exactly 2070 ordered collisions, equal to \(46\cdot45\).
Every displacement is nonzero and every reduced denominator is the full
\(D=1738366812781\). The height window is \(B=5174657\).
This is a witness subset, not an enumeration of the full window.
Its largest group has six starts; no maximum-multiplicity theorem follows.

## Exact signed transfer and the open link

On \(I=\{1,\ldots,B-1\}\), let \(P_B(z)\) have entry
\(z^{a\bmod2}\) in row \(a\), column \(T(a)\), when \(T(a)\in I\),
and zero otherwise. Define
\[
F_0(a)=X^a,\qquad
F_{n+1}(a)=1_{T(a)\in I}z^{a\bmod2}F_n(T(a)).
\]
Then the exact Laurent polynomial is
\[
Q_{N,K}(X)=[z^K]\sum_{a\in I}X^{-a}F_N(a)
          =\sum_{a\in S_{N,K}}X^{\delta(a)}.
\]
Its support lies in \([-R,R]\). Hence
\[
[X^0]Q_{N,K}
=2^{-J}\sum_{s=0}^{2^J-1}Q_{N,K}(e^{2\pi i s/2^J})
=[z^K]\operatorname{tr}(P_B(z)^N).                 \tag{ZT}
\]

A primitive integer \(N\)-cycle contributes at least \(N\) to this
coefficient. The needed strict bound \([X^0]Q_{N,K}<N\) remains open.
The total trace in cells containing repeated shorter cycles is not
asserted to be a multiple of \(N\); the argument uses only the
contribution of a hypothetical primitive cycle.

Nor does an unproved spectral bound make the gap smaller. For \(z>1\),
each periodic component of the finite functional graph contributes
eigenvalues of radius \(z^{K_{\rm cycle}/N_{\rm cycle}}\).
A nontrivial positive integer cycle has \(K_{\rm cycle}/N_{\rm cycle}>1/2\).
Thus \(\operatorname{spr}(P_B(z))\le\sqrt z\) for every \(B\) and \(z>1\)
is equivalent to L526 by the functional-graph decomposition.
It is a reformulation of the target, not a supplied estimate.
