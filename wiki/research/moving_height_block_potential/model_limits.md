---
name: research/moving_height_block_potential/model_limits
desc: |
  The independent-valuation block law and convex entropy calculation, with their exact separation from a theorem about one positive integer.
tags: []
sources: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T23:10:58Z
---

# research/moving_height_block_potential/model_limits

***

This note explains a model calculation, not a premise for the deterministic
block exit. All arguments here are author-recorded.

The [[research/moving_height_block_potential/weighted_population|native weighted construction]]
proves the first-block half-moment bound and a restricted two-block tail.
Its later whole-population comparison is explicitly open, and its small
conditional-cell strengthening has an exact high-height counterexample.
These statements must be kept separate from the independent laws below.

## Conditional mixing requires a native comparison

The shortcut map is not a deterministic quotient modulo M=3^k*2^l
for l>=1. The integers n and n+M have the same residue and parity,
but their shortcut successors differ by M/2 modulo M, for either
parity. Randomly choosing one of these two representatives defines a
surrogate transition. It does not prove that the native surviving
sources use that lift distribution.

An eigenvalue gap alone also supplies no uniform transient estimate
as the number of stored bits grows. In a binary shift queue of length
l that appends a fresh independent bit, the l-th transition power has
identical rows, so every nontrivial eigenvalue is zero. Starting from
the all-zero and all-one queues nevertheless gives disjoint supports
at every time t<l: at least one old bit remains deterministic. This
exact example requires no numerical spectral calculation. A native
comparison and a uniform operator bound are both missing from the
suggested finite-state mixing route.

Likewise a crude Fourier estimate is not a universal obstruction to
native incidence methods. For uniform mass on W distinct residues of
a group of size Q and a fixed target set F, Parseval and Cauchy bound
the correlation error by order sqrt(|F|/W). With the model sizes
W and |F| of order 2^((1-I)h), Q of order 2^h, a sufficient bound
using only the largest nontrivial coefficient loses an exponential
factor compared with the desired main term. Parseval constrains a
maximum, not typical coefficients or their cancellation against F.
In the actual two-block problem F depends on the first word and the
original threshold, and residue multiplicities remain necessary.
No universal lower bound on the needed saving follows from this
crude estimate.

The independent-graft selector of L9776 uses ordinary price in its
defined graph. It defines neither v3(n+1) on real model vertices nor
a Phi-envelope selector. It consequently proves no theorem about
the native residual Phi problem. A native counterexample to D16,
were one found, would not by itself refute merger selection or Collatz.

## Independent valuations

In a model with independent positive geometric valuations
Pr(a=k)=2^(-k), stop at the first sum exceeding h. The joint probability
of t edges and sum a=h+1+o is

\[
\binom h{t-1}2^{-(h+1+o)},\quad 1\le t\le h+1,\quad o\ge0.
\]

Choose the t-1 preterminal renewal positions among 1,...,h; every word
of total a has probability 2^-a. Consequently t-1 is Bin(h,1/2),
independent of the geometric overshoot o on the nonnegative integers.
This is not a conditional law for the next block of a fixed ordinary
integer once its first block is known.

## Convex rate calculation

Let alpha=log2(3), p=1/alpha, H the binary entropy, and I=1-H(p)>0.
On its finite domain 0<=v/(alpha u)<=1 define the convex perspective
F(u,v)=u[1-H(v/(alpha u))], extending it by positive infinity outside.
At (1,1), the tangent coefficients are

\[
c_u=\log_2(2(1-p)),\qquad
c_v=\alpha^{-1}\log_2(p/(1-p)),\qquad c_u+c_v=I.
\]

For u_0=1 and u_1,...,u_J>=1, summing tangent inequalities gives

\[
\sum_{j=1}^J F(u_{j-1},u_j)
\ge JI+I\sum_{j=1}^{J-1}(u_j-1)+c_v(u_J-1)\ge JI.
\]

Equality is attained at u_j=1. An order-height overshoot adds cost o>=0
and replaces v by v+o; its tangent coefficient is 1+c_v>0, so it does
not reduce the minimum. This proves the stationary optimum of that model
functional. It does not prove a counting asymptotic for actual sources,
anticorrelation or independence at later boundaries, or any finite universal
block-descent bound.

The exact rational logarithm enclosure gives

\[
0.050044472811\le I\le0.050044472812,\qquad
19.982226683913\le1/I\le19.982226683920.
\]

In particular 1-20I lies in
[-0.000889456234,-0.000889456233]. Thus twenty is already the least
integer horizon with a negative linear exponent 1-JI in this model;
twenty-one has a larger margin. An O(log h) prefactor does not change
the eventual sign of a strictly negative linear term. The shared
[[theory/models_computation/moving_height_blocks/evidence/_index|exact evidence entry point]]
checks these enclosures from a rational logarithm series. This says
nothing about whether actual D16 is true or false.

## What the initial source interval does provide

For odd sources of height h, the first h shortcut parities consist of a
fixed odd bit followed by h-1 uniformly represented bits. The parity map
is bijective modulo 2^h: on a fixed length-h cylinder the slope is
3^s/2^h, so the other lift modulo 2^(h+1) toggles the next parity.
For a block not already absorbed, its edge count is this odd count plus
at most one. The sufficient first-block inequality
32*3^t<27*2^(h+1) therefore fails on a binomial upper tail with threshold
h/log2(3)+O(1), which tends to zero relative to all odd sources of height h.
Absorbed sources already descend. This is an initial-interval density
upper bound only; a matching lower asymptotic for native non-descending
blocks does not follow from this argument. It supplies no new random bits at a recursively chosen
boundary of one fixed source.

Finite dynamic programs that round logarithmic increments, truncate
overshoots or heights, and use floating arithmetic can explore this model.
They are not exact integer counts, do not establish that integer tails are
never lighter than the model, and do not lower-bound the cost of every
possible counterexample search. The
[[research/moving_height_block_potential/_index|deterministic sketch]]
keeps these missing implications explicit.

## Inverse trees require a conditional law

The unconditioned multiplicative inverse-tree surrogate has transform
M(theta)=3^(theta-1)/(2^theta-1). It equals 1 at theta=1,2 and
is strictly below 1 between them, by strict convexity of log M.
For that surrogate, summing the weighted first moments bounds the
expected number of ancestors below x from a root n by
(x/n)^theta/(1-M(theta)), for 1<theta<2.

This marginal statement does not prove that merger and boundary
descent have the same multi-block survival exponent. A native boundary
tree is conditioned to contain the original x at its original depth T.
Different boundary trees share their ancestors. Even in a model,
marginal upper bounds on hit probabilities do not give a product lower
bound on avoiding all hits: two disjoint exhaustive events may each
have probability 1/2, while their joint avoidance probability is zero.
The required input is a conditional estimate given the forward path and
all preceding exclusions, or a precisely specified joint model with
that estimate proved. The
[[theory/models_computation/moving_height_blocks/L9776_independent_graft_exponent/_index|independent-graft model G0]]
supplies the latter, at author-recorded tier 0. It specifies the spine,
root labels and joint graft law. A three-phase event gives positive
infinite survival for every graft rooted at relative value at least
four. A tilted spine confined to a band of width h^(2/3), with an
initial sublinear climb, gives a matching lower exponent even when
incoming depth is unlimited. For each fixed J its expected height-h
failure counts have rate 1-J*I, the same as its boundary-descent
consumer. This is a theorem about that random graph alone.

G0 uses independent grafts after conditioning on the spine. Native
inverse branches are deterministic and coupled to the same positive
integer. No domination, equality of rates, or integer-exception bound
between G0 and the native graph is proved. A finite numerical graft
survival estimate is also not an infinite survival bound; G0's proof
uses the explicit positive event instead.

Therefore this inverse-tree calculation does not justify changing the
sixteen-boundary merger target to a larger prescribed horizon. Neither
R16 nor any fixed R32 is settled. All sampled failures used as support
must also come from exact exclusions; the
[[research/moving_height_block_potential/native_selection|integer-query safeguards]]
give explicit native counterexamples to floating tolerance and
incorrect exact-depth table truncation.

## Recognized conjectures and the exact direction

The [[../library/lagarias_weiss_1992_stochastic_models/_index|Lagarias-Weiss extremal constant]]
in display (1.2) is a limsup restricted to finite total stopping times.
Its Conjecture 1 alone supplies no bound for nonterminating integers.
The source statement was checked on printed page 230.

The stronger all-integer scaled stopping-constant conjecture is
[[../library/kontorovich_lagarias_2009_stochastic_models/_index|Kontorovich-Lagarias, Definition 2.5 and Conjecture 4.1]],
displays (2.10) and (4.8). The chapter appeared in *The Ultimate
Challenge: The 3x+1 Problem*, AMS (2010). The statement and its
quantifiers were checked on arXiv:0910.1944v1 pages 10 and 25;
these page numbers are not asserted to be the book pagination.
Only the conjecture statement is used, not an unproved source theorem.

Here is the elementary conditional implication. For odd x>1, suppose
its shortcut total stopping time satisfies sigma_inf(x)<=gamma ln x
with gamma<29/ln2. If its first 29 block endpoints were all at least
x, each block would consume at least floor(log2 x)+1 shortcut
steps and would not yet reach 1. Thus

\[
29(\lfloor\log_2x\rfloor+1)<\sigma_\infty(x)
\le\gamma\ln x<29(\lfloor\log_2x\rfloor+1),
\]

a contradiction. The all-integer limsup prediction, whose stated
constant is about 41.677647, therefore implies D29 and R29(4)
for all sufficiently large originals. It gives no threshold of 2^71.
A finite all-integer limsup also implies convergence: one divergent
or nontrivially periodic original would make all its 2^k multiples
nonterminating and contradict finiteness of that limsup. Covering
the remaining finitely many smaller convergent originals then yields
some global finite block horizon, with no specific numerical value.

For the exact D16 or R16 coverage gap, no implication from another
recognized open conjecture is known here. That coverage together with
its explicit finite convergence base implies Collatz. No implication
in either direction with RH or the twin-prime conjecture is known.
The GE_bin floor problem resembles the Z-number problem, but no
implication between them is supplied.
