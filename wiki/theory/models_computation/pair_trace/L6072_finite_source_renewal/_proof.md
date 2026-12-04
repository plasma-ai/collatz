---
name: theory/models_computation/pair_trace/L6072_finite_source_renewal/_proof
desc: "Canonical integer progressions, count thresholds, wrap arrivals, and the finite-source occupation consumer."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L6072_finite_source_renewal/_proof

## Actual integer multiplicities

Use the shortcut map \(T(n)=n/2\) for even \(n\), and
\(T(n)=(3n+1)/2\) for odd \(n\). A word of length \(t\), odd count
\(P\) and carry \(C\) has affine formula

\[
2^t x=3^P m+C.
\]

Its least positive realizing source \(r\in\{1,\ldots,2^t\}\) has
endpoint \(q\). Every positive realization is exactly

\[
(m,x)=(r+k2^t,q+k3^P),\qquad k\ge0.
\]

The canonical range from
[[theory/models_computation/pair_trace/L6070_deep_occupation_split/_index|L6070]]
is \(1\le q<3^P\) when \(P>0\), and \(q=1\) when \(P=0\).
Indeed \(r-2^t\le0\) follows the same parity word, and nonpositive
integers remain nonpositive under \(T\). Its endpoint \(q-3^P\) can be
zero only for the all-even word starting at zero. This proves the strict
upper endpoint for \(P>0\).

The two bounds \(m\le B\) and \(x\le B\) therefore give exactly

\[
Y_w=\min\{B,(3^PB+C)/2^t\},\qquad
N_w=\max\{0,\lfloor(Y_w-q)/3^P\rfloor+1\}.
\]

For \(Y_w\ge0\), the canonical range implies
\(\lvert N_w-Y_w/3^P\rvert<1\), including \(P=0\).
This is an integer progression count, not independent sampling of a
word's binary source and ternary endpoint.

## The paid count ranges

Fix \(1<s<2\), and set

\[
z=2^{-s},\quad a_s=(1-z)^{-1},\quad
\rho=\frac{3^s}{2^s-1},\quad \sigma=\rho/3,\quad
\kappa=\log_3\rho.
\]

Here \(1<\rho<3\), so \(0<\kappa<1\). To see the strict upper
bound, apply strict concavity of \(u^{s-1}\) to \(u=1,3\), which gives
\(1+3^{s-1}<2^s\).

Write a word with \(P\) odd symbols as a leading even run followed by
\(P\) odd symbols, each with its following even run. Summing the weights
\((3^P/2^t)^s\) over all such words gives \(a_s\rho^P\).
For \(K=\lfloor\log_3 B\rfloor\), the main term from \(P\le K\)
is bounded by

\[
B a_s\sum_{P=0}^K\sigma^P=O_s(B).
\]

The total absolute rounding error is at most

\[
a_s\sum_{P=0}^K\rho^P
\le\frac{a_s\rho}{\rho-1}B^\kappa.
\]

For \(P>K\), the endpoint bound \(x\le B<3^P\) allows at most one
positive lift per word. Hence every such count layer is bounded by its
total word weight \(a_s\rho^P\). For \(B\ge2\), put
\(P_1=\lceil\log_\rho B\rceil>K\). Then

\[
\sum_{K<P<P_1}\text{layer}(P)
\le a_s\sum_{P<P_1}\rho^P=O_s(B).
\]

Thus the linear estimate is reduced to the original-source term with
\(P\ge P_1\). For the qualitative target one may instead use, for
sufficiently large \(B\),

\[
P_{1,s}=\left\lfloor\log_\rho
 \frac{B^s}{\log(B+2)}\right\rfloor>K.
\]

The intermediate contribution is then \(O_s(B^s/\log(B+2))=o(B^s)\).
Neither localization bounds the remaining high-count occupation.
At \(s=3/2\), the ceiling cutoffs for \(B=4096,4616,65536\) are
respectively \(8,9,11\). The first qualifying head of original source
27 at \(B=4616\) is \((t,O_t,x_t)=(12,9,137)\); the head
\((45,33,4616)\) remains among the unpaid terms.

## Canonical crossing and wrap entry

For any original positive integer \(m\), the first time with
\(x_t(m)<3^{O_t(m)}\) is precisely its bit length. If \(2^t<m\),
the lift parameter \(k\) is positive, so \(x_t\ge3^{O_t}\).
If \(2^t=m\), the all-even prefix has \(x_t=3^{O_t}=1\).
If \(2^t>m\), then \(m\) is the canonical source, the word has an
odd symbol, and the strict canonical bound applies. The value
\(x_t/3^{O_t}\) at first crossing lies in \([1/2,1)\): at an even
step this coordinate halves, and at an odd step it equals its previous
half plus \(1/(2\cdot3^{O_{t+1}})\). Later extensions remain canonical
for this same source. This crossing statement uses the plus sign; for
\(3x-1\), source 1 crosses to \(1/3\).

For the auxiliary law, use canonical \(q=1\) at count zero. On appending
an odd symbol and \(e\ge0\) even symbols at count \(P\), the new endpoint
is

\[
q'=\frac{3q+1+j3^P}{2^{1+e}},\qquad
0\le j<2^{1+e}.
\]

There is a unique such \(j\) making the numerator divisible by
\(2^{1+e}\). A near transition has \(j=0\); it is an actual odd step
followed by actual halvings of \(q\). A wrap has \(j\ge1\).
The normalized gap weight is \((1-z)z^e\), and the unnormalized edge
weight is \((3/2^{1+e})^s\). Leading even runs have total factor \(a_s\).

A wrap landing at \(q'\le Y\) requires
\(2^{1+e}>3^P/Y\). If \(E\ge0\) is the least integer with
\(2^{1+E}\ge3^P/Y\), its possible last runs have total weight at most

\[
\sum_{e\ge E}(3/2^{1+e})^s=\rho 2^{-sE},\qquad
2^{-sE}\le 2^sY^s/3^{sP}.
\]

Multiplying by the total preceding count weight \(a_s\rho^{P-1}\)
proves

\[
J_P([1,Y])\le a_s2^sY^s(2^s-1)^{-P}.
\]

Summation over \(P>K\) gives \(O_s(B^\kappa)\), since
\(\kappa=s-\log_3(2^s-1)\). This counts the wrap itself, before
later near visits. It is also an upper bound for finite-source wrap
entries, but discards the binary source restriction only for that
positive upper bound. The full auxiliary law is not a closed law for
\(S_{\le}(B)\): it does not retain \(r_w\le B\).

## Consumer and exact remaining scope

The finite sum over endpoints is finite by the all-source finiteness
used in L6070; its nonnegative subseries \(S_{\le}(B)\) is finite too.
A divergent positive orbit has no repeated state.
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds its logarithmic carry]],
so \(L_t=x_t/A_t\) increases to a finite positive limit \(L\).
At the unbounded sequence \(B=x_t\ge m\), its single actual head gives

\[
\frac{S_{\le}(B)}{B^s}\ge L_t^{-s}\ge L^{-s}>0.
\]

This contradicts \(S_{\le}(B)=o(B^s)\). If instead
\(S_{\le}(B)\le CB\), the same head gives
\(x_t^{s-1}\le C L_t^s\). On every nonrepeating prefix, L6000 bounds
\(L_t\le m\exp(K_0/3)\), with \(K_0\) its absolute reciprocal
constant. For \(x_t\ge m\) this yields the claimed polynomial height
bound; smaller states already obey it after adjusting the constant.
No converse from qualitative Collatz convergence to this quantitative
bound is asserted.

A positive cycle has clock below one, so its repeated weighted visits
form a finite geometric sum. This consumer does not exclude nontrivial
positive cycles. For \(3x-1\), the cycle \(5,7,10\) has clock \(9/8\),
and its finite-source occupation is infinite for \(B\ge10\). For
\(5x+1\), the analogous shallow ratio is
\(5^{s-1}/(2^s-1)>1\) for \(1<s<2\), so the sublinear entry payment
does not transfer. The exact missing near-propagation bound is retained
in [limits.md](limits.md).
