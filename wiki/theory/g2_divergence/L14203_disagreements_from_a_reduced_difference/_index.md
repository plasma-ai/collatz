---
name: theory/g2_divergence/L14203_disagreements_from_a_reduced_difference
desc: |
  Many nonzero cuts relative to the height of the reduced
  difference force many disagreements in the numbered odd
  departures of two shortcut paths. A finite test describes
  the exceptional rational differences. Integer starts
  admit a count lead under a unit condition.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), Theorem 2.3.
id: L14203
statement: |
  Assume Evertse and Ferretti, Theorem 2.3, for (1), (3), (4).
  Use binary logs.
  For positive rationals x,y of odd denominator put x_i=T^i x,
  y_i=T^i y, where T(w)=(3^u w+u)/2 with u the residue of w
  modulo two in {0,1}. For integer n>=1 mark each date 0<=i<n
  with unequal bits or both bits one and a_i!=b_i. Here a_i,b_i
  count prior odd departures on x,y respectively, with an added
  integer lead d>=0 on b_i alone. Let m count marks, D_i=max(a_i,b_i).
  (1) For d=0, x!=y write x-y=p/q reduced, q>0. Let n_* count
  i=1,...,n with 3^(D_i-a_i)x_i!=3^(D_i-b_i)y_i. Put
  h=log(q+abs(p)), L=n_*/h. Uniformly for sufficiently large L,
  m is at least an absolute positive constant times log L log log L.
  (2) With d=0 a given reduced nonzero difference permits n_*<n
  with x_n!=y_n for some x,y,n iff q=3^e, e>=1, and there are two
  strictly increasing lists P,Q of nonnegative integer dates with
  lengths A!=B, max(A,B)=e, such that
  p=sum_(j=1..B) 2^(Q_j) 3^(e-j) - sum_(j=1..A) 2^(P_j) 3^(e-j).
  Dates are at most log(abs(p))+(2e-2)log(1+3^e). Each such difference
  works for all sufficiently large n with varying starts and m<=2e-1.
  (3) Fix positive integers x,y and a lead d>=0. Require
  (x_n,a_n)!=(y_n,b_n). If d>0 also require 3 not dividing y.
  Put H_0=d+log(2+abs(3^d x-y)),
  L_0=n/H_0, G=max_(0<=s<=t<=n) ((a_t-a_s)log 3-(t-s)),
  lambda=max_(0<=i<=n) abs(a_i-b_i), D=G+H_0+lambda+log(m+1).
  Uniformly as L_0 tends to infinity, m is at least an absolute
  positive constant times log L_0 log log L_0 and mD/n tends
  to infinity. If G+H_0=O(sqrt n), m/sqrt n tends to infinity
  as n tends to infinity.
  (4) For each fixed C>0 under the integer hypotheses of (3),
  outside a set of natural density zero of integer indices b>=2,
  uniformly on 2^b<=n<2^(b+1) with G+H_0<=C sqrt(n log log n),
  m is at least a positive constant depending only on C times
  sqrt(n log log n). [map: shortcut T on odd-denominator rationals]
status: proved
tier: 0
depends_on: []
created: 2026-12-22T23:08:33Z
updated: 2026-12-23T02:08:49Z
---

# theory/g2_divergence/L14203_disagreements_from_a_reduced_difference

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14203_disagreements_from_a_reduced_difference/_proof|_proof]]: Delete zero cuts from an integer recurrence. Use the
quantitative Subspace Theorem on its nonzero partial
sums. Splitting marked errors removes the coefficient
cost of later terms for integer starts.

[[theory/g2_divergence/L14203_disagreements_from_a_reduced_difference/evidence/_index|evidence/]]: Check the integer recurrence and zero deletion on paired
shortcut paths, reconstruct the exceptional differences
and test splitting the errors with a count lead.

***

**For two integer starts still apart after $n$ steps, a small
initial difference forces many disagreements in the dates of
their numbered odd departures.**

## Statement

Assume Evertse and Ferretti, Theorem 2.3, for the quantitative
bounds. Write $\log=\log_2$ and $\theta=\log 3$. For a positive
rational $w$ of odd denominator its bit $u$ is its numerator
modulo two, in $\{0,1\}$. Put $T(w)=(3^u w+u)/2$.
Write $x_i=T^i x$, $y_i=T^i y$ and let $J_i(w)$ count odd
departures strictly before date $i$ from $w$. Use integers
$n\ge1$, $d\ge0$ and
$$
 a_i=J_i(x),\qquad b_i=d+J_i(y),\qquad D_i=\max(a_i,b_i).
$$
Count a date $0\le i<n$ once if the bits differ or both are
one with $a_i\ne b_i$. Let $m$ be the number of these marks.

**Reduced difference.** Take $d=0$ and distinct positive
rational starts $x,y$ of odd denominator. Write $x-y=p/q$
in lowest terms with $q>0$. Set
$$
 z_i=q(3^{D_i-a_i}x_i-3^{D_i-b_i}y_i),\qquad
 n_*=\#\{1\le i\le n\mid z_i\ne0\}.
$$
Uniformly for sufficiently large $L$,
$$
 h=\log(q+|p|),\qquad L=n_*/h,\qquad
 m\gg \log L\log\log L .                                          \tag{1}
$$
The constants are absolute. Meetings are allowed.

**Zero cuts.** For a fixed nonzero reduced difference $p/q$,
some such comparison with $x_n\ne y_n$ has $n_*<n$ if and only
if $q=3^e$ for an integer $e\ge1$ and
$$
 p=\sum_{j=1}^B 2^{Q_j}3^{e-j}
   -\sum_{j=1}^A 2^{P_j}3^{e-j}.                                  \tag{2}
$$
Here $P,Q$ are strictly increasing lists of nonnegative integer
dates, possibly empty, with lengths $A\ne B$ and $\max(A,B)=e$.
Every date is at most $\log|p|+(2e-2)\log(1+3^e)$. If the
test succeeds, for every sufficiently large $n$ there are
starts of this difference with $x_n\ne y_n$, $n_*<n$ and
$m\le 2e-1$. Otherwise $n_*=n$ whenever the endpoints differ.
In particular the latter holds for integer starts. This test
is elementary.

**Integer comparison with a lead.** Take positive integers
$x,y$. Allow any $d\ge0$, requiring $3\nmid y$ if $d>0$
and always requiring $(x_n,a_n)\ne(y_n,b_n)$. Define
$$
 \begin{aligned}
 H_0&=d+\log(2+|3^d x-y|),\qquad L_0=n/H_0,\\
 G&=\max_{0\le s\le t\le n}\{\theta(a_t-a_s)-(t-s)\},\\
 \lambda&=\max_{0\le i\le n}|a_i-b_i|,\qquad
 D=G+H_0+\lambda+\log(m+1).
 \end{aligned}
$$
Uniformly as $L_0\to\infty$,
$$
 m\gg\log L_0\log\log L_0,\qquad mD/n\longrightarrow\infty.        \tag{3}
$$
The implied constant is absolute. In particular if
$G+H_0=O(\sqrt n)$ then $m/\sqrt n\to\infty$ as $n\to\infty$.

**A bound on most scales.** Under the same integer hypotheses,
fix $C>0$. There is a set $E_C$ of integer indices $b\ge2$ with
$\#(E_C\cap[2,B])=o(B)$ as $B\to\infty$. Uniformly for $b\ge2$
outside $E_C$ and $2^b\le n<2^{b+1}$,
$$
 G+H_0\le C\sqrt{n\log\log n}
 \quad\Longrightarrow\quad
 m\gg_C\sqrt{n\log\log n}.                                        \tag{4}
$$

## What it says

A simultaneous odd departure counts as a disagreement when the
two paths have reached different positions in their odd lists.
With this convention $z_i$ obeys an integer recurrence
whose nonzero additive terms occur exactly at marks. Its initial
height can stay bounded even as both starts grow arbitrarily
large. In (3) the maximum interval gain $G$ uses only the first
path. The second path enters through the starting difference,
the lead and the count imbalance.

## What it does not give

The examples after the proof of (4) show why unequal bits alone
do not suffice and why a positive lead needs $3\nmid y$.
An exceptional difference in (2) allows a zero for *some*
comparisons. It need not give a zero on a prescribed pair.
The exceptional set in (4) concerns indices $b$. It gives no
density bound on the lengths $n$ in the omitted intervals.
There is no upper estimate here forcing few marks on two
segments of a fixed orbit.

## What was on file and what is new

[[theory/g2_divergence/L4350_arbitrary_profile_integral_alignment/_index|L4350]]
aligns several starts on one integer orbit by powers of three.
[[theory/models_computation/tao_power_rate/L13849_gap_differences_at_a_first_meeting/_index|L13849]]
counts differences of gaps between odd departures.
[[theory/g2_divergence/L14026_aligning_shortcut_parities/_index|L14026]]
bounds ordinary edit cost with absolute starting heights and
separation at every aligned cut. We adapt
[[theory/g2_divergence/L14026_aligning_shortcut_parities/_proof|its argument counting exceptional scales]]
to partial sums with a budget on their integer coefficients.
[[theory/models_computation/tao_power_rate/L14027_overlap_of_shortcut_parity_words/_index|L14027]]
bounds a weighted sum over pairs. Here the lower bounds apply
to individual synchronous comparisons and use the reduced
difference. Deleting zero cuts allows meetings, and splitting
an error into two signed terms yields (3) and (4).

**The search behind "new".** The comparison used the ledger,
theory, research and library pages on 2026-12-22, searching for
“reduced difference”, “height of the difference”, “odd departure
dates”, “gap differences”, “aligned cuts”, “edit distance”,
“odd-power clock”, “unequal prior counts” and expressions for
$\log(1+|x-y|)$ and $3^{d_i-a_i}$. This is a comparison of
scope within the corpus. No literature search or priority
assessment was made.

## Standing

Proved at tier 0 on the stated input, recorded by Plasma AI.
The argument comes from work on disagreement of odd departure
dates and sparse partial sums. A separate reader (Astra),
distinct from the source writers and the author of this card,
checked the source arguments, including the zero deletion,
the weight inequalities and the exceptional indices in (4).
The author derived the recurrence, the exception test and the
scale and interval estimates from the input below. There is
no independent verification record or formal proof.

**Dependency roles.** The interval assertion of
[[../library/evertse_ferretti_2013_quantitative_subspace/theorem_2_3|Evertse and Ferretti, Theorem 2.3]],
with the
[[../library/evertse_ferretti_2013_quantitative_subspace/definitions|twisted-height definitions]],
bounds the scales of the partial sums used in (1), (3) and
(4). Over $\mathbb Q$ in dimension $\ell\ge2$ we take
$R=2\ell$, $\delta=1/(256\ell)$ and $Q=2^{64N}$ for
interval length $N$, with nonzero weights only at $2,3,\infty$.
The library records the statements as checked. The proof of
the imported theorem is taken as given. The related claims
above provide comparisons only.

## How to verify

In the [[theory/g2_divergence/L14203_disagreements_from_a_reduced_difference/_proof|proof]]
check the entry exponent in (6), the weak inequality for
paired pivots in (9), and the order of the two terms for a
marked simultaneous departure. In (4) check that the length
used is common to the entire range for one index $b$.
From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14203_disagreements_from_a_reduced_difference/evidence/main.py
~~~

The [[theory/g2_divergence/L14203_disagreements_from_a_reduced_difference/evidence/_index|finite checks]]
cover the recurrence, exceptional words and shifted comparisons.
The asymptotic estimates require the paper proof.

## Roadmap

The bounds hold on the stated input. An application to an
escaping orbit would need comparisons on that same orbit with
an incompatible upper bound on the number of marks.
