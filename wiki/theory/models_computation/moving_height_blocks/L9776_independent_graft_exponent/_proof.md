---
name: theory/models_computation/moving_height_blocks/L9776_independent_graft_exponent/_proof
desc: |
  A precisely specified independent-graft surrogate has the same block-survival exponent with unlimited incoming depth.
tags: []
sources: []
created: 2026-10-28T21:00:00Z
updated: 2026-10-28T21:00:00Z
---

# theory/models_computation/moving_height_blocks/L9776_independent_graft_exponent/_proof

***

## The model G0

Select an odd integer x in [2^h,2^(h+1)) and assign its ordinary
residue modulo 3 as an initial label. Only this initial value and
label are native data. The following real-valued random graph is a
surrogate, not the native graph. Its spine is

\[
y_0=x,\qquad y_k=3y_{k-1}/2^{a_k},\qquad
\Pr(a_k=b)=2^{-b}\quad(b=1,2,\ldots),
\]

with independent a_k. Label y_k by (-1)^a_k modulo 3. A block
uses the floor binary logarithm of its actual real starting value,
ending on the first positive number of edges whose valuation sum
exceeds that height. Only blocks starting above x matter on a
boundary-descent failure.

At y_k, for each positive b of the same parity as a_k, b!=a_k,
attach a non-spine root of value 2^b*y_k/3. If b=a_k+2d,
its label is the preceding spine label plus d modulo 3. This is
part of the model definition. At y_0 a nonzero label uses the
independent phase rule below; a zero label has no predecessors.

Every non-spine root carries an independent graft. Vertices in separate
grafts remain distinct even if their real values coincide. A zero-labeled
vertex has no children. At a vertex of label 2 the child exponents
are b=1,3,5,...; at label 1 they are b=2,4,6,... . Their values
are multiplied by 2^b/3. Their labels, in that order, cycle
c,c+1,c+2 modulo 3, with c uniform and independent at each live
vertex. Siblings have correlated labels; phases at different live
vertices and grafts are independent. A hit is a value strictly below
x. At a boundary, incoming paths are paths in this explicitly
defined graph, with the original spine edges counted in their depths.

Let N_J(h) be the sum over the odd x in the height interval of
their failure probabilities. The three consumers are absence of a
smaller endpoint through J, absence of a hit within T_j+q(x)
at every such boundary for any nonnegative initial reserve, and
absence of a hit with unlimited incoming depth. We prove the same
rate for all of them. No integrality of later graph vertices is asserted.

## Infinite graft survival

Normalize values by x. At exponent theta0=3/2, the expected
weighted branching factor following a uniform child label is

\[
M_0=\frac{3^{1/2}}{2^{3/2}-1}<19/20.
\]

For a live root u, the worst first-generation theta0-weight is
a0/(1-1/8), where a0=(3/2)^(3/2)<147/80. Later generations
multiply its expected weight by M0. Thus the expected sum of
v^(-3/2) over all non-root descendants is less than
42*u^(-3/2). A descendant below 1 contributes more than one
unit of weight, so its hitting probability is at most that bound.
This first-moment computation does not require independent siblings.

For u>=4, force phase c=0 at the root and its first two live
children. This event has probability 1/27. The smallest child at
each forced vertex is dead; all vertices exposed in these forced
generations have value at least one. In relative theta0-weight the
worst bounds for live children are

\[
\text{total}=a_0\frac{72}{511}<\frac{26}{100},\quad
\text{first two}=a_0\frac9{64}<\frac{259}{1000},\quad
\text{remaining}<\frac1{1000}.
\]

After these phases the frontier weight is at most
((26/100)(259/1000)+1/1000)*u^(-3/2). The descendant hit
probability conditional on the forced event is consequently at most

\[
42\left(\frac{26}{100}\frac{259}{1000}+\frac1{1000}\right)4^{-3/2}
=\frac{71757}{200000}.
\]

All frontier roots are themselves above one. Multiplying the
complement by 1/27 gives the uniform infinite-survival bound
128243/5400000>1/50 for either live initial label and u>=4.
A zero initial label survives automatically. The evidence checks
the rational comparisons by squaring positive quantities. No
finite-depth numerical survival estimate is used as an infinite bound.

## A spine band with subexponential cost

Write L=log2(3), theta=log2(L/(L-1)) and beta=theta-1.
Set M=E[2^(beta*(L-a))]=3^(theta-1)/(2^theta-1), with
0<M<1. Under exponential tilting by 2^(beta*(L-a))/M, a
is geometric of mean L and variance L(L-1). Thus increments
L-a have zero mean under the tilted law.

Restrict to originals divisible by 3, a positive asymptotic fraction
of the height interval. Put R=h^(2/3) and force
c=ceil(2R/(L-1)) initial valuations one. This costs 2^-c and
raises the spine by 2R+O(1) binary logarithmic units relative to
x. For sufficiently large h no block has yet ended.

For the next O_J(h) tilted increments, the maximal second-moment
inequality bounds the probability of a deviation of size R-O(1)
by O_J(h/R^2), which tends to zero. On the complementary event,
the spine stays between R and 3R above x. Each valuation is at
most 2R+L+O(1), because consecutive partial sums stay in that
band. Every block through this time has starting height at most
h+3R+O(1) and valuation overshoot at most 2R+O(1), hence
uses at most h+5R+O(1) bits.

Choose a deterministic terminal count N=Jh/L+K_J R+O_J(1),
with K_J sufficiently large. On the band event the total valuation
A_N=N*L-log2(y_N/x) exceeds J(h+5R+O(1)). If fewer than
J blocks had ended, the completed blocks plus the unfinished
portion would use no more than that quantity. Therefore all J
boundaries have occurred by N, and all lie above x.

For the post-climb path, change of measure contributes
M^(N-c)*2^(-beta*(log2(y_N/x)-log2(y_c/x))). Combined
with the forced climb and the band probability, this is at least

\[
2^{-IJh-O_J(h^{2/3})},\qquad I=-\log_3 M.
\]

## Grafts do not change this lower exponent

On the forced climb, non-spine root values relative to x are at
least 4*(3/2)^(k-1)*4^i, for k>=1,i>=0. Their upper bounds
42*u^(-3/2) on hit probabilities are summable over this entire
infinite array. Finitely many small roots each survive with probability
at least 1/50. For the remaining roots the summable bounds are
less than 1/2, so the product of their complementary probabilities
is positive. Independence of the grafts supplies a positive lower
bound for joint climb survival uniform in c and the root labels.

After the climb every root has relative value at least (2/3)*2^R.
Summing the first-moment bounds over the geometric list of roots
at each of N=O_J(h) spine points gives O_J(h*2^(-3R/2)).
A union bound makes joint survival at least 1/2 for large h.
The initial source has label zero and no predecessors. Every spine
point stays at least x. These events therefore exclude every incoming
hit through the Jth boundary, even at unlimited depth. Their
probability retains the lower exponent 2^(-IJh-o(h)).

## Upper bound and the native gap

If all J endpoints are at least x, each block used at least h+1
bits. At the last such endpoint the odd count n has
n>=J(h+1)/L and log2(y_n/x)>=0. Chernoff's inequality and
the union bound over n give

\[
\Pr(\text{boundary failure})
\le\frac{2^{-IJ(h+1)}}{1-M}.
\]

Every incoming-selection failure is a subset of boundary failure,
since a smaller endpoint itself is a depth-zero incoming source.
There are 2^(h-1) odd sources in the height interval. The upper
bound for all of them and the lower bound on its positive fraction
of zero-labeled originals yield, for each stated consumer,

\[
\lim_{h\to\infty}\frac1h\log_2 N_J(h)=1-JI.
\]

The independence and random phases of the grafts are explicit model
assumptions. Native inverse subtrees are deterministic and conditioned
on the same integer history. No comparison theorem between their
failure counts and N_J(h) is supplied. Expected counts, whether
large or small, therefore settle neither D16 nor a prescribed larger
native merger horizon. Native controls and integrality must be tested
in a native argument; this surrogate has replaced them and is not a
candidate proof of convergence.
