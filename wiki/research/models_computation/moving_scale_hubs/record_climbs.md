---
name: research/models_computation/moving_scale_hubs/record_climbs
title: "First-exit powers, records and dip-free climbs"
desc: "Eventual hub powers imply polynomial records; dip-free record equivalence needs a finite base argument and supplies no converse to quadratic hub bounds."
created: 2026-10-28T00:18:24Z
updated: 2026-10-28T01:43:19Z
---

# First-exit powers, records and dip-free climbs

Write \(M(y)=\sup_{t\ge0}T^t(y)\), allowing infinity, and
\(M^*(X)=\max_{1\le y\le X}M(y)\). The arguments here are author-recorded.
They give conditional comparisons, not a polynomial record theorem.

## The first-exit power implication

Suppose \(\Phi(A)\le C A^\rho\) for every sufficiently large dyadic \(A\),
where \(0\le\rho<\theta=21/32\).
[[theory/models_computation/moving_scale_hubs/L5299_first_entry_fibre_consumer/_index|L5299]]
gives, whenever \(y\le A/256\) reaches height \(A\),
\[
 2^{-46-2\theta}(A/y)^\theta\le C A^\rho.
\]
Choose a dyadic \(A\) above the eventual threshold, \(256y\), and a
sufficiently large multiple of \(y^{\theta/(\theta-\rho)}\). The displayed
inequality fails, so \(y\) cannot reach \(A\). Hence
\[
 M^*(X)=O\!\left(X^{\theta/(\theta-\rho)}\right).
\]
No finite maximum was assumed before choosing \(A\).
Both the sufficient reinforced-return bound and
[[theory/models_computation/moving_scale_hubs/L8714_finite_pair_consumer/_index|the finite-heavy consumer]]
would supply such an eventual hub power.

There is no supplied converse from polynomial records to L8711 or L8715.
[[theory/models_computation/moving_scale_hubs/L5448_quantified_record_transfer/_index|The separate quantified record transfer]]
uses a larger target-height exponent; it does not bound diagonal first-exit
atoms or their quadratic energy. A cofinal little-o hub bound also has
different quantifiers and supplies no polynomial rate through this comparison.

## Pointwise rate transfer and effective records

Let \(m(A)=\min\{n\ge1:M(n)\ge A\}\), which exists because \(n=A\)
qualifies, and put \(c_*=2^{-46-2\theta}\). The boxed floor gives
\[
 m(A)\le A/256\quad\Longrightarrow\quad
 \Phi(A)\ge c_*(A/m(A))^\theta.
\]
Indeed the orbit of \(m(A)\) reaches a fertile odd point
\(w\le2m(A)\) through a prefix below \(A\). Its boxed predecessors
at \(X=A/2\) lie in the same first-exit fibre. Thus at any supplied height
where \(\Phi(A)\le A^\theta/g(A)\), \(g(A)>0\),
\[
 m(A)\ge\min\{A/256,(c_*g(A))^{1/\theta}\}.
\]
Monotonicity of \(g\) is unnecessary for this pointwise implication.
Eventual dyadic powers permit the next-dyadic choice used above. Sparse
cofinal supplied heights do not give the same polynomial record rate.

Effectivity alone is not an obstruction to this route. For any computable
deterministic map on positive integers, all orbits are bounded if and only
if there is a total computable function bounding every orbit of each finite
initial segment. In the forward direction, follow each of the finitely many
starts until an actual repeated integer and return one plus the largest
value seen. Boundedness guarantees termination. The converse is immediate.
This proves no polynomial rate or useful complexity estimate.

Even a rate-free cofinal condition \(\Phi(A)=o(A^\theta)\) supplies an
effective search using the boxed constants. On input \(x\), enumerate
dyadic \(A\ge256x\), compute its complete finite first-exit graph, and
stop when
\[
 2^{1514}x^{21}\Phi(A)^{32}<A^{21}.
\]
Cofinal little-o guarantees termination. If any \(n\le x\) reached
\(A\), the floor would give
\(\Phi(A)\ge c_*(A/x)^\theta\), contradicting the comparison.
Hence all those orbits stay below \(A\). The large constant is theoretical;
no practical search range is claimed.

A polynomial record consequence is a separate quantitative assertion, and
no converse from boundedness to that assertion is supplied. The existence
of a sufficient record consequence does not prohibit a potential or counting
argument from proving it. It supplies no general stopping theorem for the
hub approach.

For a fixed integer \(n\), define \(V_n(A)\) as its first-exit fibre
size for \(A>n\), and zero if it never reaches \(A\). Then
\(V_n(A)=o(A^\theta)\) for every \(n\) is equivalent to boundedness:
bounded orbits eventually have zero fibres, whereas an unbounded one has
the fixed-root boxed lower bound at all sufficiently large heights. Its
fibres are nested only before absorption. This equivalence supplies no
upper estimate and excludes no arithmetic way of proving one. Independent
inverse-tree laws are heuristic here; they supply neither a conditional
quenched lower law along an unbounded orbit nor an exhaustion of possible
suppliers. No control-map boxed floor is imported in these plus arguments.

## Dip-free excursions

For dyadic \(x\) and \(x\le y<2x\), let \(H(y;x)\) be the supremum of
the values before the first dip below \(x\). If no dip occurs, this is the
full orbit supremum, which need not be infinite. For plus, \(y=x=1\)
has \(H=2\). For minus, \(y=x=5\) has the cycle \(5,7,10\) and \(H=10\).

Suppose \(H(y;x)\le x^\lambda\) for all \(y\in[x,2x)\) at every
sufficiently large dyadic \(x\). Necessarily \(\lambda>1\), since the
starting values already approach \(2x\).
Fix one eligible dyadic \(x_0\). An orbit starting below \(x_0\), when it
first rises above \(x_0\), lands below \(2x_0\) by the literal ternary step
bound. Its excursion until the next dip is bounded by \(x_0^\lambda\).
The same applies at every later return. If there is no dip, the assumed
bound still controls the entire remaining excursion. This proves a finite
base bound for all starts below \(x_0\), without assuming their maxima.

Induction on successive dyadic bands now gives
\[
 \max_{n<2x}M(n)\le
 \max\!\left(\max_{n<x}M(n),x^\lambda\right),
\]
because the first dip lands at an actual smaller positive integer.
Consequently \(M^*(X)=O(X^\lambda)\).
Conversely, \(M^*(X)\le C X^\lambda\) implies the displayed dip-free bound
with every exponent \(\lambda'>\lambda\), eventually.
Existence of some polynomial dip-free bound is therefore equivalent to
existence of some polynomial record bound. This does not establish either
statement or make it equivalent to an unproved diagonal energy estimate.

If every integer below \(x\) has maximum below \(A\), an exiting path
cannot dip below \(x\) before its first crossing of \(A\).
This observation and the complete first-dip partition are exact, but neither
estimates the pre-dip, never-dipping or selected post-dip source terms.
No equivalence between that full hitting recurrence and the dip-free bound
has been proved.

## Algebraic first tests

For a parity word of length \(k\) with \(o\) odd steps,
\[
 2^kz=q^oy+b,\qquad y\equiv-b(q^o)^{-1}\pmod{2^k}.
\]
The finite checker reconstructs the parity-word bijection on all 4096
residues at \(k=12\), for both ternary signs and \(5x+1\).
For \(k=20,24,28\), it follows the actual starts in the four windows
\([x,2x)\), \(x=256,512,1024,2048\). At \(k=28\), the counts of
prefixes with no dip below \(x\) are respectively:

| Map | Counts in the four windows |
|---|---|
| \(3x+1\) | 2, 8, 14, 47 |
| \(3x-1\) | 8, 9, 24, 39 |
| \(5x+1\) | 60, 127, 254, 512 |

These exact residues re-express integer paths; no uniform count or eventual
emptiness theorem follows.

For a plus prefix \(y=x_0,\ldots,x_k=z\),
\[
 \frac{2^kz}{3^oy}
 =\prod_{\substack{0\le i<k\\x_i\ {\rm odd}}}
      \left(1+\frac1{3x_i}\right).
\]
If all \(x_i\ge x\), its logarithm is at most \(o/(3x)\).
At a first crossing of \(y^\lambda\), a proposed logarithmic comparison
also contains \(\log(z/y^\lambda)\), an uncontrolled overshoot.
The starts 27 and 31 first cross their squares at 890 and 1079, with
ratios \(890/729\) and \(1079/961\).
The family \(y=2^k-1,z=3^k-1\) has genuine all-odd prefixes and correction
products tending to one. Members \(k=8,\ldots,12\) are checked exactly.
Small correction alone does not prohibit a finite climb.

Finally, nesting and a predecessor floor alone do not contradict a mass
bound: \(S_A=\{1,\ldots,\lfloor A^\theta\rfloor\}\) is nested, has the
required floor order, and has size at most \(A\). The exact integer values
at \(A=2^{32j}\), \(j=1,\ldots,4\), are checked. This countermodel refutes
only the inference from those three properties, not an arithmetic repair.

All these tests belong to the
[[research/models_computation/moving_scale_hubs/evidence/_index|pairs-only evidence domain]].
Finite quinary escapes prove neither divergence nor failure of every
polynomial dip-free bound. The iid fair-parity moment equation has positive
root one for multiplier three and no positive root for multiplier five,
but that model supplies no actual fixed-integer excursion estimate.
