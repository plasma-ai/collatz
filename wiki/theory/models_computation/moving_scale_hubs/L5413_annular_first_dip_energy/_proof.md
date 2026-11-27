---
name: theory/models_computation/moving_scale_hubs/L5413_annular_first_dip_energy/_proof
title: "Complete annular first-dip energy: argument"
desc: "A chain decomposition, finite ternary cylinders, and exact future-label transport."
created: 2026-10-26T18:54:43Z
updated: 2026-10-26T18:54:43Z
---

# Complete annular first-dip energy: argument

***

Put \(D=A/2\), \(H=2A=4D\), and let \(\mathcal O\) be the
\(N=3A/4\) odd integers in \([D,H)\). Follow each odd vertex through
its odd step and subsequent halvings, stopping at the next odd vertex
in the annulus or at the first boundary crossing. This is a partial
functional graph on \(\mathcal O\).

## 1. The odd graph consists of chains and cycles

An odd predecessor \(u\) of an odd vertex \(v\ge D\), through a path
entirely inside the annulus, satisfies

\[
u=(2^s v-1)/3,\qquad 2^{s-1}v<H.
\]

Because \(v\ge H/4\), necessarily \(s\le2\). For \(s=1\) the
integrality class is \(v=2\pmod3\), and for \(s=2\) it is
\(v=1\pmod3\). These classes are disjoint. Thus each odd vertex
has at most one odd predecessor in the annulus. Its outgoing edge is
also unique. Every component is consequently a finite chain or a cycle,
and a cycle has no attached odd chain.

Different chains cannot share a first boundary value. An upper boundary
value has the unique odd predecessor \((2b-1)/3\). A lower boundary
value \(b\) belongs to \([D/2,D)\). Its last odd predecessor is
\((2^s b-1)/3\), with \(s\le3\); the case \(s=1\) is below \(D\),
and the remaining cases \(s=2,3\) have disjoint integrality classes.
This also proves uniqueness at the lower boundary when \(b\) is even:
the path stops at the first crossing, before any further halvings.

For any subset of odd sources, its boundary-or-cycle energy is therefore
at most the sum of squared numbers of odd vertices in these components.
Every integer is a vertex once; no repeated visit or inverse word is
being counted as a second start.

## 2. A complete bound for long chains

Let \(B_k\) be the set of odd vertices that have at least \(k\)
successive inverse steps inside the annulus, and put \(M=|B_k|\).
Each inverse step is one of

\[
v\longmapsto (2v-1)/3,\qquad
v\longmapsto (4v-1)/3.
\]

For a specified word of \(k\) choices, integer realizability requires
one residue class modulo \(3^k\): the composition is
\((2^S v-B)/3^k\), and \(2^S\) is invertible modulo \(3^k\).
Discarding the intermediate-height conditions only enlarges the count.
Among the \(N\) consecutive odd integers, a class contains at most
\(N/3^k+1\) elements. Hence

\[
M\le 2^k(N/3^k+1).
\]

Take \(k=\lfloor\log_3 N\rfloor\) and \(\sigma=\log_3 2\).
Write \(a=N/3^k\in[1,3)\). Concavity gives
\(a^\sigma\ge(a+1)/2\), the chord through \((1,1)\) and \((3,2)\).
It follows that \(M\le2N^\sigma\).

For a chain of \(\ell\) odd vertices, precisely
\((\ell-k)_+\) vertices belong to \(B_k\), and

\[
\ell^2\le2k\ell+(\ell-k)_+^2.
\]

Every vertex of a cycle belongs to \(B_k\). Sum the chain inequalities,
include the cycle squares, and use that a sum of squares of nonnegative
numbers is at most the square of their sum. The total energy is at most

\[
2kN+M^2\le2kN+4N^{2\sigma}.
\]

This treats arbitrarily long finite chains and all internal cycles.
It is not a finite-horizon approximation.

## 3. The exact selected-source partition

For a selected leaf \(m\) at height \(A\), the integer
\(n=(4m-1)/3\) lies in

\[
\mathcal N_A=\{n:A\le n<2A,\ n\equiv1\pmod4,\ 3n<4A-1\}.
\]

This is a bijection. Its path begins \(n,2m,m\), all below \(2A\).
Thus its complete first-exit label at \(2A\) equals that of \(m\),
and the number of \(\mathcal N_A\) starts at each upper exit is
exactly \((K_A\eta_A)(a)\).

Run these starts first in \([D,H)\), retaining the first boundary
counts \(w_A(b)\). Internal annular cycles never exit \(H\) and
contribute zero. A boundary value \(b\ge H\) is already an upper exit.
For \(b<D\), keep its **complete** label \(\ell_H(b)\), including a
negative cycle label if appropriate. Define \(\pi_A\) as on the card.
Then

\[
U(A)=\sum_{a\ge H}
  \left(\sum_{b:\pi_A(b)=a}w_A(b)\right)^2=D_A+V_A.
\]

All sources in a boundary class have the same future, so the surviving
diagonal is at most the full annular energy just bounded. The off-diagonal
term retains all subsequent mergers, including returns to the annulus
and mergers with a class that exited directly above \(H\).

Finally \(2\sigma=\log_3 4<41/32\), equivalently
\(2^{64}<3^{41}\). Both \(A\log A\) and \(A^{2\sigma}\) are
therefore \(o(A^{41/32}/(\log A)^2)\).

## 4. Failure of a smaller-box substitution and controls

At \(A=128\), the two-band sources \(41\) and \(97\) first meet at
\(47<A/2\). The second path begins

\[
97,146,73,110,55,83,125,188,94,47.
\]

It has already gone below \(A/2\) at \(55\), and then returned above
that cutoff. Both paths eventually first exit \(2A\) at \(350\).
The location of their meeting does not put their incoming paths in the
smaller box.

The annular argument is compatible with the 3x-1 control: its two
integrality classes are interchanged, and cycles remain cycle classes.
The finite evidence also checks the analogous unique-chain count for
5x+1. No implication from an annular estimate alone to boundedness is
asserted for any map. For 3x+1 the literal selected-source identity and
boxed predecessor floor supply the consumer, while \(V_A\) remains open.
