---
name: theory/models_computation/annular_gluing/L5727_dual_source_cells/_proof
title: "Exact odd endpoint cells and reverse residue pruning \u2014 proof"
desc: "The original source interval and exact word residue are equivalent to a two-sided odd endpoint interval modulo twice the odd multiplier power; reverse suffix classes refine it soundly."
tags: []
sources: []
created: 2026-10-27T13:02:34Z
updated: 2026-10-27T13:02:34Z
---

# Exact odd endpoint cells and reverse residue pruning — proof

## Bijection with the same original cell

Let a nonempty word have length \(L\), total valuation \(A\), and
native affine equation
\[
2^A n=P m+C,\qquad P=d^L.
\]
Here \(C\) is odd. The original interval \(I=[l,u]\) retains all
positive affine-state conditions and all imposed original horizon
and rank constraints. The source residue is
\[
r=(2^A-C)P^{-1}\pmod{2^{A+1}}.
\]
The source construction and its exact-valuation interpretation are
given by
[[theory/models_computation/annular_gluing/L5720_exact_source_cells/_index|L5720]];
the same elementary residue calculation uses \(d,b\) in native arithmetic.

Define
\[
V=\left[
 \left\lceil\frac{Pl+C}{2^A}\right\rceil,
 \left\lfloor\frac{Pu+C}{2^A}\right\rfloor\right],
\quad R=C2^{-A}\pmod P,\quad 0\le R<P.
\]
Let \(\rho=R\) if \(R\) is odd, and \(\rho=R+P\) otherwise.
Then
\[
\{m\in I:m\equiv r\pmod{2^{A+1}}\}
 \longleftrightarrow
\{n\in V:n\equiv\rho\pmod{2P}\}.                         \tag{1}
\]
In the reverse direction \(m=(2^An-C)/P\) is integral and odd,
and \(n\) odd gives exactly the displayed binary residue for \(m\).
This residue forces all intermediate valuations: backwards, the last
inverse numerator is divisible by \(d\); its predecessor is odd and
has exactly the prescribed power of two in \(d m_{\rm prev}+b\).
Repeating yields the whole word. All intermediate positivity conditions
are retained from \(I\). Conversely an actual word produces such an \(n\).
A shift of \(2P\) in \(n\) shifts \(m\) by \(2^{A+1}\), proving
equality of the two counts.

## Reverse suffix extension

For the last \(j\) letters use suffix total \(B\), carry \(C_j\)
and \(P_j=d^j\), starting at \(B=C_0=0,P_0=1\).
Prepending letter \(a\) gives
\[
B'=B+a,\qquad C_{j+1}=2^aC_j+bP_j,\qquad P_{j+1}=dP_j.    \tag{2}
\]
At each stage intersect the odd representative of
\(C_j2^{-B}\pmod{P_j}\), modulo \(2P_j\), with the same \(V\).
Modulo \(P_j\), the next residue reduces to the previous one, and
both are odd, so these endpoint classes are nested.
An empty intersection stays empty. At \(j=L\), (1) gives exact
forward occupancy. No independently chosen endpoint or support is
introduced.

For integer endpoints \(v_-,v_+\), the exact occupancy is
\[
\max\left(0,\
 \left\lfloor\frac{v_+-\rho}{2P}\right\rfloor
 -\left\lceil\frac{v_--\rho}{2P}\right\rceil+1\right).
\]
Checking only whether a least residue exceeds the upper endpoint
does not suffice. For word \((1,4)\) and \(I=[9,11]\),
\(V=[3,3]\) and the odd class is \(1\bmod18\), which misses \(V\)
from below. For word \((1)\) and \(I=[1,1]\), \(V=[2,2]\);
the raw residue is \(2\bmod3\), but the required odd class is
\(5\bmod6\). These examples are algebraic cells, not P16 failures.

## Finite calibrations

| Word and unchanged interval | Length | Total valuation | First empty reverse suffix |
| --- | ---: | ---: | ---: |
| L5013, annulus 37 | 797 | 1260 | 26 |
| L5013, \([207410787791,207488047363]\) | 797 | 1260 | 19 |
| L5013, \([207450897437,207450897439]\) | 797 | 1260 | 3 |
| L5722, \([10383226991,10383226993]\) | 778 | 1032 | 128 |

The retained words come from
[[theory/models_computation/annular_gluing/L5013_periodic_height_coverage/_index|L5013's relaxed failure]]
and
[[theory/models_computation/annular_gluing/L5722_closed_window_period_coverage/_index|L5722's closed-original-window failure]].
Their listed failing cells are reconstructed by the cell compiler.
Applying the same rule at selected supporting prefixes rejects the
L5013 failing cell with 18–20 reverse letters. For L5722,
the old support at 315 remains occupied. At the first new support 340,
the endpoint interval already has lower endpoint 1200332158 and upper
endpoint 1200332157, so it is empty before any reverse letter.

Full actual words at 16408062403, 10383226991, 1224961663 and
7219136416377236271195 remain occupied at every reverse suffix.
Native minimum-rank states 5 and 17 for \(3n-1\), and 13 and 27
for \(5n+1\), likewise remain occupied failures. The last state lies
on the cycle through 17.

**Verification and limitation.** Author-recorded proof and finite
exact replay. This duality supplies a sound reverse pruning operation.
For a fully specified occupied actual singleton it always returns one
member, so neither count equality nor interval width is a strict
induction measure. Uniform rejection of all complete failing literal
cells remains open.
