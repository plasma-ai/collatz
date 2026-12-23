---
name: theory/models_computation/tao_power_rate/L14425_sparse_search_for_permanent_odd_sources
desc: |
  Two forward comparisons leave O(X^0.906311) pairs of
  terminals through X and odd depths. Computing the list
  and every exact incoming winner costs O(X^0.97) bit
  operations. Every permanent odd source above one appears.
  The estimate gives no time bound for a later loss.
tags: []
sources: []
id: L14425
statement: |
  For T(2x)=x, T(2x+1)=3x+2 on positive integers, let J_t(v)
  count odd inputs in t steps. On positive odds put
  Sx=(3x+1)/2^(v_2(3x+1)),
  P_d(x)=prod_(0<=i<d)(1+1/(3 S^i x)). For v coprime to six
  let W_d(v) maximize P_d(x) over all positive odd x with
  S^d x=v. Call x permanent if x=W_d(S^d x) for all d>=1.
  In each [2^l,2^(l+1)), l>=1 integral, take v coprime to
  six. Put m=floor(24l/25), D=3+floor(l/512), B=3+floor(sqrt l).
  Group by (floor(v/2^m),J_m(v),T^m v), keeping differences
  from the group minimum below (3/2)^D. Regroup survivors by
  (J_t(v),T^t v) at t=(l+1)^2, keeping differences from the
  new minimum below (3/2)^B. List each survivor with each
  integer depth 1<=d<=min(D,B). For integers X>=2, the pairs
  (v,d) with v<=X and their exact W_d(v) can be generated in
  O(X^0.97) bit operations on indexed memory. Their count is
  O(X^0.906311) using the image bound of L14098, including
  its finite-place rational Subspace Theorem and integer checks.
  The sum of 1/v over all pairs is finite. Every permanent
  x>1 occurs as a listed winner. Both bounds still hold when
  including all l<=u+4+ceil(sqrt(u+4)), u=ceil(log_2 X),
  which covers every permanent 1<x<=X. All positive integers
  reach one iff every listed winner loses at some later depth,
  meaning it then has strictly smaller P than a competitor
  at the same odd depth and endpoint.
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L13876, L14098]
created: 2026-12-23T03:04:24Z
updated: 2026-12-23T03:18:23Z
---

# theory/models_computation/tao_power_rate/L14425_sparse_search_for_permanent_odd_sources

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14425_sparse_search_for_permanent_odd_sources/_proof|_proof]]: Compare offsets at a common continuation. Use a low
binary digit table to enumerate the first groups and
an image estimate to count the second. Bound each gap
of a winning path by its forward index plus five.

***

**A sparse list of exact incoming winners contains every positive
odd source above one that stays optimal forever.** Two comparisons
of forward paths select the terminals before any inverse search.

## Statement

Use binary logarithms and the positive shortcut map
$T(2x)=x$, $T(2x+1)=3x+2$. Write $J_t(v)$ for the number of
odd inputs among the first $t$ steps from $v$. For positive
odd $x$ put
$$
 g(x)=v_2(3x+1),\qquad Sx=\frac{3x+1}{2^{g(x)}},\qquad
 P_d(x)=\prod_{i=0}^{d-1}\left(1+\frac1{3S^i x}\right).
$$
A unit is a positive integer coprime to six. At unit $v$ let
$W_d(v)$ be the unique source maximizing $P_d(x)$ among
**all positive odd** $x$ with $S^d x=v$. Allow multiples of
three as sources and allow earlier visits to $v$. Call $x$
permanent if $W_d(S^d x)=x$ for every integer $d\ge1$.

In each octave $[2^\ell,2^{\ell+1})$, $\ell\ge1$ integral, put
$$
 m=\lfloor24\ell/25\rfloor,\qquad t=(\ell+1)^2,\qquad
 D=3+\lfloor\ell/512\rfloor,\qquad B=3+\lfloor\sqrt\ell\rfloor.
$$
Take the units $v$ in this octave and apply two filters in order.

1. Group by $(\lfloor v/2^m\rfloor,J_m(v),T^m v)$. In each
   group with minimum $z$, keep the $v$ with $v-z<(3/2)^D$.
2. Regroup the survivors by $(J_t(v),T^t v)$. In each new
   group with minimum $z$, keep the $v$ with $v-z<(3/2)^B$.

List each remaining $v$ with every integer depth
$1\le d\le\min(D,B)$. Denote the set of these pairs over all
octaves by $\mathcal L$.

For integers $X\ge2$, the pairs with $v\le X$ and the exact
$W_d(v)$ at each pair can be generated in $O(X^{0.97})$ bit
operations on indexed memory. The number of pairs is
$O(X^{0.906311})$ and $\sum_{(v,d)\in\mathcal L}1/v<\infty$.
Only the stronger count uses the image estimate of L14098.

Every permanent odd $x>1$ occurs as $W_d(v)$ somewhere in the
list. For coverage of all such $x\le X$ take all octaves through
$$
 \ell\le u+4+\lceil\sqrt{u+4}\rceil,\qquad u=\lceil\log X\rceil .
$$
Both bounds in terms of $X$ still hold for this enlarged list.

All positive integers reach one if and only if for **each**
$(v,d)\in\mathcal L$ the winner $x=W_d(v)$ loses later.
That is, some integer $n>d$ and positive odd $y$ satisfy
$$
                S^n y=S^{n-d}v,\qquad P_n(y)>P_n(x).
$$

## What it says

The first comparison uses one table of low binary digits per
octave. The second allows different high quotients and gives
the smaller output count. Exact inverse comparison then costs
only a subexponential factor in $\ell$ per pair. The proof also
gives a crossing argument with just two possible depths per
terminal.

## What it does not give

The list can include sources that lose later. The generation
time includes computing the initial winners and excludes waiting
for a loss. No upper bound on that wait follows here.

A terminal cutoff can be smaller than a winning source.
For instance, $11$ and $13$ are the only units in $[8,16)$.
Both widths exceed two, so both survive. The smallest gap
into $13$ is two, giving $W_1(13)=17$ since the one-step
product decreases with the source.

## What was on file and what is new

L13876 gives a convergence criterion at one prescribed depth
at least $128q$ per peak candidate $q\equiv5\pmod{12}$.
[[theory/models_computation/tao_power_rate/L13830_product_on_one_ternary_period/_index|L13830]]
bounds the count of maximizing unit sources in intervals for
one period of targets.
[[theory/models_computation/pair_trace/L14352_least_starts_at_a_common_date/_index|L14352]]
counts endpoint and odd-count pairs in a binary block to study
least starts at a common shortcut date. Here a common date and
odd count allow the deletion of whole ranges of terminals for
several incoming depths. The search includes the inverse
optimization over all odd sources.

**The search behind "new".** The search on 2026-12-23 covered
the ledger, theory, research and library pages for L13876,
permanent sources and maximizers, inverse winners, prescribed
inverse depth, $W_n(q)$, $W_d(v)$ and low-part tables. No
outside literature search was made.

## Standing

Proved, tier 0. The construction comes from working arguments
on short crossings and forward filters. Two separate Astra
readers examined the source arguments independently of this
presentation, including the cost of computing exact winners.
Their independence from the writers of the notes is unspecified.
The [proof](_proof.md) derives the crossing, both filters and
the bit and output bounds. The two results below are taken
at tier 0 without rederiving their proofs.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13876_uniform_odd_meetings/_index|L13876]]
supplies a permanent odd source in each component missing one.
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]]
bounds the common image exponent strictly below $0.906311$.
Only the zero schedule is used. This input rests on the
finite-place rational Subspace Theorem and three integer vector
checks. Its ineffective constants do not enter the algorithm.

## How to verify

Check the last-gap bound at each forward index, including
the first gap when the source is divisible by three. Compare
the two normalized costs at the next common odd site. Check
that the table is built once per octave and that the exponents
have strict margins before enlarging the cutoff.

## Roadmap

To deduce convergence it would suffice to force a later strict
loss for each retained winner. Even after comparing winners
within each group, one candidate per depth in the group can
still require this test.
