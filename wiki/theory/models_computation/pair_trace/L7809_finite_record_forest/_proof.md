---
name: theory/models_computation/pair_trace/L7809_finite_record_forest/_proof
desc: "Proof of L7809 at author standing, with the stated hypotheses and limitations."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7809_finite_record_forest/_proof

***

## Finite record edges and affine composition

An orbit exits \([1,n]\) or repeats after at most \(n\) distinct states.
This decides \(S(n)\) without unrestricted convergence. A repeat certifies
that no later state exceeds \(n\); every positive cycle is retained.

For odd \(n\), \(S(n)=(3n+1)/2\) has data \((1,1,1)\).
For even \(n\), begin at \(u=n/2\) with data \((0,1,0)\).
Follow previously computed \(S(u)\) while \(u<n\). Intermediate record states
strictly increase. Cemetery or a return to \(n\) gives cemetery;
the first value above \(n\) is \(S(n)\).
Every edge used has a smaller input, so this is an increasing-order algorithm.

Composing accumulated data \((o,m,b)\) with \((a,l,d)\) gives
\[
(o+a,m+l,3^a b+2^m d).
\]
Each edge retains all proper-prefix guards \(T^j(n)\le n\), its complete
parity residue and both affine coordinates.
Its endpoint is at most \((3n+1)/2\), since its last input is at most \(n\).

## Marked recurrence and demand

A source recording \(z\) either begins at \(z\), or has a unique previous
record \(n<z\) with \(S(n)=z\). Its clock is multiplied by \(\kappa_n\)
and its record count increases by one. Hence
\[
P_z(s,t)=s^z+t\sum_{\substack{n<z\\S(n)=z}}\kappa_n^2P_n(s,t).
\]
Every coefficient retains its original source. Merged paths retain different
labels. All labels satisfy \(y\le z\), so the polynomial is finite.

For \(z=(3x+1)/2\), every old source in \(P_z\) first exits \([1,z)\)
through \(x\). If its record exponent is \(r\), its previous record count
was \(r-1\), and its clock before exit was \(2h_z(y)/3\). This proves
the exact demand formula, excluding the self-source \(z\).

## Scalar majorization and conditional consumer

Substitute \(s=1/2,t=1\). Since
\[
\frac{A_y}{(A_y+r-1)(A_y+r)}\le A_y^{-1}=2^{-y}
\quad(r\ge1),
\]
the demand is at most \((4/9)(J_z-2^{-z})\).
Thus \(J_z\le4/3\) implies \(D_R(x)<16/27\).
L7808's dyadic supplier pays it at every noncyclic odd input;
even inputs have no demand. The exception \(z=2\) corresponds to cyclic
input 1 and is not needed. No other positive cycle is excluded.

For a direct consumer, fix a divergent positive source \(y\). Its record
endpoints \(z\) are unbounded. One term of \(J_z\) is
\[
2^{-y}h_z(y)^2=2^{-y}z^2/L_\tau(y)^2.
\]
Every prefix is distinct. L6000 gives \(L_\tau(y)\le y\exp(K/3)\),
where \(K=8/(1-2^{-1/40})\). This term is unbounded, contradicting
the proposed uniform bound.

Under that bound every attained maximum \(Z\ge3\) satisfies
\[
Z\le\sqrt{4/3}\,2^{y/2}y\exp(K/3).
\]
First visits to running maxima are distinct prefixes even if a cycle is
entered later. The bound leaves positive cycles possible. For the unchanged
measure \(1/y^2\), finite source maxima and
\(\sum_{y>Y}y^{-2}\le1/Y\) prove uniform tightness.

## Finite evidence and limits

The evidence checks 512 record edges against direct bounded-interval paths
and 1057 source-record coefficients. Ten complete boundary families are
checked independently by first-exit enumeration. The scalar recurrence gives
\[
\max_{3\le z\le8192}J_z=J_8=\frac{2977}{4096}<\frac43,
\qquad J_2=\frac{11}{8}.
\]
This does not establish an infinite bound.

The actual source \(2^k-1\) follows \(k\) odd record steps to \(3^k-1\),
with squared clock \((9/4)^k\). Thus finite triangular record resolvents
have no uniform unweighted bound for arbitrary unit source impulses.
Its prescribed birth is \(2^{-(2^k-1)}\), however, so this changing-source
family does not refute the scalar supplier. A proof must use the fixed
birth weights and the physical guards.
