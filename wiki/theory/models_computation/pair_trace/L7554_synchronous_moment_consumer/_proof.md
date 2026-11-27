---
name: theory/models_computation/pair_trace/L7554_synchronous_moment_consumer/_proof
desc: "Proof of L7554: An inherited synchronous pair yields a whole-win moment consumer; qualitative source-weighted moments are equivalent to no divergence, while a quantitative version implies degree-80 height control."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/models_computation/pair_trace/L7554_synchronous_moment_consumer/_proof

***

## Completion and the original synchronous pair

Let \(x_M=T^M(n)\), \(A_M=c_M(n)\). For every distinct positive prefix,
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies both the reciprocal bound and the count below a record height]].
With \(K=8/(1-2^{-1/40})\), \(B=e^{K/3}\), the affine carry product
therefore gives

\[
L_M(n)=x_M/A_M\leq Bn. \tag{1}
\]

On a divergent orbit it increases to finite \(L(n)\). At a record peak
\(X=x_M\) of a distinct prefix all its \(M+1\) states are at most
\(X\). Rounding \(X\) upward to a power of two in L6000 gives

\[
M+1\leq4(2X)^{39/40}<8X^{39/40}. \tag{2}
\]

For any odd \(n\), the distinct positive source \(b=3n+1\) has
\(T(b)=T(n)\). Its first edge has coefficient \(1/2\), rather than
\(3/2\); every later edge agrees. Thus for all \(M\geq1\) their
clocks at \(x_M\) are \(A_M\) and \(A_M/3\), respectively, and

\[
R_M(x_M)\geq\tfrac23 A_M^2,\qquad
U_M(x_M)\geq\frac{2A_M^2}{3nb}. \tag{3}
\]

This pair keeps two fixed original sources. It is not a new arrival at
every time, nor a pair of independent words.

## Strength of the quantitative consumer

Assume the bound in the statement with constant \(C\geq1\). Apply it
to an odd start's new record \(X=x_M\), \(M\geq1\), before any
repetition. Equations (1)--(3) give

\[
\frac{2X^2}{3B^2n^2}\leq CX(M+1)<8CX^{79/40},\qquad
X<(12CB^2)^{40}n^{80}. \tag{4}
\]

The starting value also satisfies the displayed upper bound. After a
repetition there can be no new record. For an even starting value, first
halve to its odd part; the intervening values do not exceed the start,
and the same bound with the original \(n\) follows. Hence the bound
controls every orbit's maximum and implies no divergence. Equivalently,
a divergent orbit would have finite \(L(n)\), and (3) at arbitrarily
large records would imply \(X^{1/40}<12CL(n)^2\), a contradiction.

This quantitative premise is unproved. No converse from qualitative no
divergence is known here. Its degree-80 consequence explains why it asks
for more than the qualitative target.

## Qualitative moments: both directions

Positive affine carry gives \(c_M(y)y\leq T^M(y)\). At any fixed
\(M\), a source has one endpoint. Consequently
\(X^{-2}\sum_{x\leq X}D_M(x)\leq\sum_y y^{-2}\); the terms with
source \(y>Y\) are at most \(1/Y\), uniformly in \(X,M\).

For the weighted square, an ordered pair with common endpoint at most
\(X\) contributes after normalization at most \(1/(y^2z^2)\).
Summing over all pairs, a superset of the actual merging pairs, bounds
the full square by \(\zeta(2)^2\). The pairs with \(y>Y\) or
\(z>Y\) have total at most \(2\zeta(2)/Y\). This also bounds the
off-diagonal part \(U_M\).

If no orbit diverges, every orbit is bounded: an unbounded trajectory
that fails to tend to infinity must repeat in a finite set and then be
periodic. For fixed \(Y\), let \(H_Y\) be the maximum over all values
in the finitely many complete orbits starting at \(y\leq Y\).
For \(X>2H_Y\) the retained finite-source terms vanish on \(I_X\)
for every \(M\). The uniform tails just proved, followed by
\(Y\to\infty\), yield both vanishing moment limits.

Conversely a divergent orbit has an odd state; start there, at \(n\).
At arbitrarily large record peaks \(X=x_M\), its original source gives
\(D_M(X)/X^2\geq1/L(n)^2\), while (3) gives
\(U_M(X)/X^2\geq2/[3nbL(n)^2]\). These positive constants refute
either vanishing limit. The record times satisfy (2), so the same proof
works for the restricted suprema. This proves the equivalences, not the
open limits themselves.

## Synchronous phase boundary

For a divergent orbit from odd \(n\), take its eventual-merger class
\(\mathcal D\). If a source first enters \(x_j\) after \(d\) steps,
set \(\delta(y)=d-j\) and \(\Theta(y)=c_d(y)/A_j=L(n)/L(y)\).
Moving to a later endpoint changes both times by the same amount, so
\(\delta\) is intrinsic. At equal time \(M\), a source can hit
\(x_M\) exactly when \(\delta(y)=0\) and it has already entered.
Those captured sets increase with \(M\).

The bounds \(\Theta(y)\leq L(n)/y\) make
\(C_0=\sum_{\delta(y)=0}\Theta(y)/y\) and
\(B_0=\sum_{\delta(y)=0}[\Theta(y)/y]^2\) finite. Monotone convergence
on the captured sets proves

\[
\frac{W_M(x_M)}{A_M}\to C_0,\qquad
\frac{U_M(x_M)}{A_M^2}\to C_0^2-B_0
 \geq\frac{2}{3n(3n+1)}>0. \tag{5}
\]

The last inequality keeps the two sources \(n,b\), with normalized
weights \(1/n,1/(3b)\). The all-depth boundary in
[[theory/models_computation/pair_trace/L7550_stopped_renewal_boundary/_index|L7550 sums every phase and is a different boundary]];
(5) sums only phase zero. Subtracting self-diagonals does not remove the
inherited synchronous partner.

## Controls and limitations

For the five-multiplier map, even \(k\) and
\(n=(2^k-1)/3\) give \(k\) odd steps to \(X=(5^k-1)/3\), clock
\((5/2)^k\), and a synchronous partner with one-fifth that clock.
The ratio of their off-diagonal mass to \(X(k+1)\) is asymptotic to
\((6/5)(5/4)^k/(k+1)\), which is unbounded. This is a finite positive
integer family refuting the five-multiplier quantitative analogue, even
in the polynomial record-time window. It is not a refutation of all
source-weighted qualitative variants.

The minus-sign cycle \(5,7,10\) yields exponentially increasing clocks
and refutes an unrestricted all-depth linear-in-time interval bound;
repeated cycles eventually leave the record-time window, so that example
does not refute the restricted premise stated here. An injective doubling
ray has no distinct synchronous partner, so (3) does not transfer to it.
The full-square alternative on that ray already violates the proposed
quantitative premise.

The proof is author-recorded. Source weights, actual positive paths, and
same-source correlations are essential throughout; no density conclusion
is substituted for an assertion about one integer.
